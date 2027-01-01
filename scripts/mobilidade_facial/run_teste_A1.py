"""
Teste A1 - mobilidade facial (REI-CH-001, Filipe Marques).

Renderiza uma sequencia de 3,5s a 24fps (repouso -> piscada -> olhar sutil ->
sobrancelhas -> sorriso discreto -> repouso), com pequeno movimento rigido de
cabeca (sem distorcao 2D simulando rotacao 3D), usando o rig de
scripts/mobilidade_facial/rig.py. Sem audio, fundo neutro (branco, ja
presente em COR-V01), camera estatica. Sa das sob animation/ (protegido por
.gitignore) - nada aqui e publicado.
"""
import json
import os
import subprocess
import sys
import time

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import rig

BASE_PATH = "references/private/filipe/approved/REI-CH-001-COR-V01.png"
OUT_DIR = "animation/teste_mobilidade_facial/A1"
FRAMES_DIR = os.path.join(OUT_DIR, "frames")

FPS = 24
DURATION_S = 3.5
TARGET_W, TARGET_H = 1280, 720

# (tempo_s, nome_da_pose) - poses interpoladas linearmente (com easing) entre
# pontos-chave consecutivos. "neutral" = vetor vazio (sem deslocamento).
POSE_TIMELINE = [
    (0.00, "neutral"),
    (0.40, "neutral"),
    (0.55, "blink_partial"),
    (0.65, "blink_full"),
    (0.78, "blink_partial"),
    (0.90, "neutral"),
    (1.20, "gaze_shift_R"),
    (1.55, "gaze_shift_R"),
    (1.75, "neutral"),
    (2.00, "brow_up"),
    (2.30, "brow_up"),
    (2.55, "neutral"),
    (2.70, "smile_discreet"),
    (3.05, "smile_discreet"),
    (3.35, "neutral"),
    (3.50, "neutral"),
]

# (tempo_s, angulo_graus, tx_px, ty_px) - movimento rigido (sem warp), aplicado
# sobre o quadro inteiro ja composto.
HEAD_TIMELINE = [
    (0.00, 0.0, 0.0, 0.0),
    (1.10, 0.0, 0.0, 0.0),
    (1.35, -1.2, -2.0, 1.0),
    (1.60, -1.2, -2.0, 1.0),
    (1.90, 0.0, 0.0, 0.0),
    (3.50, 0.0, 0.0, 0.0),
]

def get_pose_at(t: float) -> dict:
    for (t0, p0), (t1, p1) in zip(POSE_TIMELINE, POSE_TIMELINE[1:]):
        if t0 <= t <= t1:
            alpha = 0.0 if t1 == t0 else rig.smoothstep((t - t0) / (t1 - t0))
            # rig.POSES["smile_discreet"] ja esta calibrado (2.2x, ver rig.py);
            # nao reescalar aqui de novo.
            pose_a = dict(rig.POSES[p0])
            pose_b = dict(rig.POSES[p1])
            return rig.lerp_pose(pose_a, pose_b, alpha)
    return {}


def get_head_at(t: float):
    for (t0, a0, x0, y0), (t1, a1, x1, y1) in zip(HEAD_TIMELINE, HEAD_TIMELINE[1:]):
        if t0 <= t <= t1:
            alpha = 0.0 if t1 == t0 else rig.smoothstep((t - t0) / (t1 - t0))
            ang = a0 + (a1 - a0) * alpha
            tx = x0 + (x1 - x0) * alpha
            ty = y0 + (y1 - y0) * alpha
            # balanco minimo continuo ("vida"), amplitude muito pequena
            ang += 0.25 * np.sin(2 * np.pi * t / DURATION_S)
            return ang, tx, ty
    return 0.0, 0.0, 0.0


def pad_to_target(bgr: np.ndarray) -> np.ndarray:
    h, w = bgr.shape[:2]
    scale = TARGET_H / h
    new_w, new_h = round(w * scale), TARGET_H
    resized = cv2.resize(bgr, (new_w, new_h), interpolation=cv2.INTER_AREA)
    canvas = np.full((TARGET_H, TARGET_W, 3), 255, dtype=np.uint8)
    x_off = (TARGET_W - new_w) // 2
    canvas[:, x_off:x_off + new_w] = resized
    return canvas


def main():
    os.makedirs(FRAMES_DIR, exist_ok=True)
    im = Image.open(BASE_PATH).convert("RGB")
    base = np.array(im)[:, :, ::-1].copy()
    mask_bbox = rig.build_combined_mask_bbox()

    n_frames = int(round(DURATION_S * FPS))
    render_times = []
    key_frames = {}  # label -> frame index, para extrair quadros relevantes

    # Verificacao de isolamento do warp: diferenca maxima (0-255) fora da
    # mascara de ativacao, ANTES do movimento rigido de cabeca (que desloca
    # toda a imagem de proposito e por isso e medido/reportado a parte).
    x0, y0, x1, y1 = rig.BBOX
    outside_bbox_mask = mask_bbox < 0.02
    base_bbox = base[y0:y1, x0:x1].astype(np.int16)
    warp_isolation_max_diff = []
    head_params_log = []

    t_render_start = time.perf_counter()
    for i in range(n_frames):
        t = i / FPS
        t0 = time.perf_counter()
        pose = get_pose_at(t)
        frame = rig.render_pose(base, pose, mask_bbox)

        diff_bbox = np.abs(frame[y0:y1, x0:x1].astype(np.int16) - base_bbox)
        warp_isolation_max_diff.append(int(diff_bbox[outside_bbox_mask].max()))

        ang, tx, ty = get_head_at(t)
        head_params_log.append([round(ang, 4), round(tx, 3), round(ty, 3)])
        frame = rig.apply_head_rigid(frame, ang, tx, ty)
        frame_out = pad_to_target(frame)
        render_times.append(time.perf_counter() - t0)
        cv2.imwrite(os.path.join(FRAMES_DIR, f"frame_{i:04d}.png"), frame_out)

    total_render_s = time.perf_counter() - t_render_start

    # quadros-chave relevantes (picos de cada pose)
    for label, t_peak in [
        ("neutro", 0.10), ("piscada", 0.65), ("olhar", 1.40),
        ("sobrancelhas", 2.15), ("sorriso", 2.85),
    ]:
        idx = int(round(t_peak * FPS))
        idx = max(0, min(n_frames - 1, idx))
        src = os.path.join(FRAMES_DIR, f"frame_{idx:04d}.png")
        dst = os.path.join(OUT_DIR, f"quadro_chave_{label}.png")
        Image.open(src).save(dst)
        key_frames[label] = idx

    # contact sheet (12 quadros uniformemente espacados)
    sample_idx = np.linspace(0, n_frames - 1, 12).astype(int)
    thumbs = []
    for idx in sample_idx:
        img = Image.open(os.path.join(FRAMES_DIR, f"frame_{idx:04d}.png"))
        thumbs.append(img.resize((320, 180)))
    cols, rows = 4, 3
    sheet = Image.new("RGB", (320 * cols, 180 * rows), (255, 255, 255))
    for k, th in enumerate(thumbs):
        x = (k % cols) * 320
        y = (k // cols) * 180
        sheet.paste(th, (x, y))
    sheet.save(os.path.join(OUT_DIR, "contact_sheet_A1.png"))

    # assemblar video mudo via ffmpeg (ja instalado)
    video_path = os.path.join(OUT_DIR, "teste_A1_mobilidade.mp4")
    cmd = [
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", video_path,
    ]
    ffmpeg_result = subprocess.run(cmd, capture_output=True, text=True)

    report = {
        "n_frames": n_frames,
        "fps": FPS,
        "duration_s": DURATION_S,
        "resolution": [TARGET_W, TARGET_H],
        "tempo_total_renderizacao_s": total_render_s,
        "tempo_medio_por_quadro_s": float(np.mean(render_times)),
        "tempo_max_por_quadro_s": float(np.max(render_times)),
        "quadros_chave": key_frames,
        "isolamento_do_warp": {
            "descricao": "Diferenca maxima (0-255) de cada quadro contra a base COR-V01, medida fora da mascara de ativacao, ANTES do movimento rigido de cabeca (isola o efeito do warp local, sem o deslocamento de cabeca proposital).",
            "max_diff_observado": max(warp_isolation_max_diff),
            "media_diff_observado": float(np.mean(warp_isolation_max_diff)),
        },
        "movimento_rigido_de_cabeca": {
            "descricao": "[angulo_graus, tx_px, ty_px] por quadro, aplicado uniformemente a imagem inteira (sem distorcao facial) para o pequeno movimento de cabeca.",
            "max_angulo_graus": max(abs(a) for a, _, _ in head_params_log),
            "max_translacao_px": max(max(abs(x), abs(y)) for _, x, y in head_params_log),
            "serie": head_params_log,
        },
        "ffmpeg_ok": ffmpeg_result.returncode == 0,
        "ffmpeg_stderr_tail": ffmpeg_result.stderr[-800:] if ffmpeg_result.returncode != 0 else None,
    }
    with open(os.path.join(OUT_DIR, "a1_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
