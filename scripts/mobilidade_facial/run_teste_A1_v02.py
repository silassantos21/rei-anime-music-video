"""
Teste A1 V02 - mobilidade facial corrigida (REI-CH-001, Filipe Marques).

Diferencas principais em relacao a V01 (ver PROMPT_CLAUDE_TESTE_A_V02.md e
docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md):
  - Piscada usa blink_partial (warp, seguro por Jacobiano) + uma sobreposicao
    de fechamento total por arte local da prancha aprovada EYE-V01 (sem
    warp), em crossfade progressivo (entra/segura ~2 quadros/sai), em vez de
    uma pose "blink_full" por warp que dobrava a malha.
  - Sorriso recalibrado (bochechas + bigode amortecido).
  - Auditoria de Jacobiano registrada quadro a quadro (nao so nas poses-chave).

Mesma duracao/resolucao/fps da V01 (3,5s, 1280x720, 24fps, sem audio, fundo
neutro, camera estatica) para permitir comparacao direta. Saidas sob
animation/ (protegido por .gitignore) - nada aqui e publicado.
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
import rig_v02
from jacobian_audit import jacobian_stats

BASE_PATH = "references/private/filipe/approved/REI-CH-001-COR-V01.png"
OUT_DIR = "animation/teste_mobilidade_facial_v02/A1"
FRAMES_DIR = os.path.join(OUT_DIR, "frames")

FPS = 24
DURATION_S = 3.5
TARGET_W, TARGET_H = 1280, 720

POSE_TIMELINE = [
    (0.00, "neutral"),
    (0.40, "neutral"),
    (0.55, "blink_partial"),
    (0.75, "blink_partial"),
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

# Crossfade para o fechamento TOTAL (arte local de EYE-V01), sobreposto
# apenas dentro da janela isolada da piscada. alpha=0 -> quadro so com warp
# (blink_partial); alpha=1 -> sobreposicao de fechamento total.
CLOSURE_TIMELINE = [
    (0.00, 0.0),
    (0.54, 0.0),
    (0.625, 1.0),
    (0.667, 1.0),   # mantem fechamento real por ~2 quadros (24fps)
    (0.75, 0.0),
    (3.50, 0.0),
]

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
            alpha = 0.0 if t1 == t0 else rig_v02.smoothstep((t - t0) / (t1 - t0))
            pose_a = dict(rig_v02.POSES[p0])
            pose_b = dict(rig_v02.POSES[p1])
            return rig_v02.lerp_pose(pose_a, pose_b, alpha)
    return {}


def get_closure_alpha_at(t: float) -> float:
    for (t0, a0), (t1, a1) in zip(CLOSURE_TIMELINE, CLOSURE_TIMELINE[1:]):
        if t0 <= t <= t1:
            alpha = 0.0 if t1 == t0 else rig_v02.smoothstep((t - t0) / (t1 - t0))
            return a0 + (a1 - a0) * alpha
    return 0.0


def get_head_at(t: float):
    for (t0, a0, x0, y0), (t1, a1, x1, y1) in zip(HEAD_TIMELINE, HEAD_TIMELINE[1:]):
        if t0 <= t <= t1:
            alpha = 0.0 if t1 == t0 else rig_v02.smoothstep((t - t0) / (t1 - t0))
            ang = a0 + (a1 - a0) * alpha
            tx = x0 + (x1 - x0) * alpha
            ty = y0 + (y1 - y0) * alpha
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
    mask_bbox = rig_v02.build_combined_mask_bbox()
    closed_overlay = rig_v02.render_closed_eyes_overlay(base)  # calculado 1x, reaproveitado

    n_frames = int(round(DURATION_S * FPS))
    render_times = []
    key_frames = {}

    x0, y0, x1, y1 = rig_v02.BBOX
    outside_bbox_mask = mask_bbox < 0.02
    base_bbox = base[y0:y1, x0:x1].astype(np.int16)
    warp_isolation_max_diff = []
    head_params_log = []
    jacobian_log = []  # por quadro: {olhos:{n_nao_positivas,det_minimo}, boca:{...}}
    closure_alpha_log = []

    eyes_region = (rig_v02.EYES_MASK_RECT["x0"], rig_v02.EYES_MASK_RECT["y0"],
                   rig_v02.EYES_MASK_RECT["x1"], rig_v02.EYES_MASK_RECT["y1"], x0, y0)
    mouth_region = (rig_v02.MOUTH_MASK_RECT["x0"], rig_v02.MOUTH_MASK_RECT["y0"],
                    rig_v02.MOUTH_MASK_RECT["x1"], rig_v02.MOUTH_MASK_RECT["y1"], x0, y0)

    t_render_start = time.perf_counter()
    for i in range(n_frames):
        t = i / FPS
        t0p = time.perf_counter()
        pose = get_pose_at(t)
        frame = rig_v02.render_pose(base, pose, mask_bbox)

        diff_bbox = np.abs(frame[y0:y1, x0:x1].astype(np.int16) - base_bbox)
        warp_isolation_max_diff.append(int(diff_bbox[outside_bbox_mask].max()))

        if pose:
            map_x, map_y = rig_v02.displacement_field_bbox(pose)
            je = jacobian_stats(map_x, map_y, eyes_region)
            jm = jacobian_stats(map_x, map_y, mouth_region)
        else:
            je = {"n_nao_positivas": 0, "det_minimo": 1.0}
            jm = {"n_nao_positivas": 0, "det_minimo": 1.0}
        jacobian_log.append({
            "olhos_n_nao_positivas": je["n_nao_positivas"], "olhos_det_minimo": je["det_minimo"],
            "boca_n_nao_positivas": jm["n_nao_positivas"], "boca_det_minimo": jm["det_minimo"],
        })

        closure_alpha = get_closure_alpha_at(t)
        closure_alpha_log.append(round(closure_alpha, 4))
        if closure_alpha > 0:
            frame = rig_v02.crossfade(frame, closed_overlay, closure_alpha)

        ang, tx, ty = get_head_at(t)
        head_params_log.append([round(ang, 4), round(tx, 3), round(ty, 3)])
        frame = rig_v02.apply_head_rigid(frame, ang, tx, ty)
        frame_out = pad_to_target(frame)
        render_times.append(time.perf_counter() - t0p)
        cv2.imwrite(os.path.join(FRAMES_DIR, f"frame_{i:04d}.png"), frame_out)

    total_render_s = time.perf_counter() - t_render_start

    for label, t_peak in [
        ("neutro", 0.10), ("piscada_parcial", 0.58), ("piscada_fechada", 0.645),
        ("olhar", 1.40), ("sobrancelhas", 2.15), ("sorriso", 2.85),
    ]:
        idx = int(round(t_peak * FPS))
        idx = max(0, min(n_frames - 1, idx))
        src = os.path.join(FRAMES_DIR, f"frame_{idx:04d}.png")
        dst = os.path.join(OUT_DIR, f"quadro_chave_{label}.png")
        Image.open(src).save(dst)
        key_frames[label] = idx

    sample_idx = np.linspace(0, n_frames - 1, 12).astype(int)
    thumbs = []
    timecodes = []
    for idx in sample_idx:
        img = Image.open(os.path.join(FRAMES_DIR, f"frame_{idx:04d}.png"))
        thumbs.append(img.resize((320, 180)))
        timecodes.append(f"{idx/FPS:.2f}s (f{idx})")
    cols, rows = 4, 3
    sheet = Image.new("RGB", (320 * cols, (180 + 18) * rows), (255, 255, 255))
    from PIL import ImageDraw
    draw = ImageDraw.Draw(sheet)
    for k, th in enumerate(thumbs):
        x = (k % cols) * 320
        y = (k // cols) * (180 + 18)
        sheet.paste(th, (x, y))
        draw.text((x + 4, y + 180 + 2), timecodes[k], fill=(0, 0, 0))
    sheet.save(os.path.join(OUT_DIR, "contact_sheet_A1_V02.png"))

    # quadros criticos da transicao da piscada (todas, com timecode, p/ A2)
    blink_dir = os.path.join(OUT_DIR, "transicao_piscada")
    os.makedirs(blink_dir, exist_ok=True)
    for idx in range(int(0.50 * FPS), int(0.80 * FPS) + 1):
        src = os.path.join(FRAMES_DIR, f"frame_{idx:04d}.png")
        dst = os.path.join(blink_dir, f"t{idx/FPS:.3f}s_frame_{idx:04d}.png")
        Image.open(src).save(dst)

    video_path = os.path.join(OUT_DIR, "teste_A1_V02_mobilidade.mp4")
    cmd = [
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", video_path,
    ]
    ffmpeg_result = subprocess.run(cmd, capture_output=True, text=True)

    jac_fails = [
        {"frame": i, **jl} for i, jl in enumerate(jacobian_log)
        if jl["olhos_n_nao_positivas"] > 0 or jl["boca_n_nao_positivas"] > 0
    ]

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
            "descricao": "Diferenca maxima (0-255) de cada quadro contra a base COR-V01, medida fora da mascara de ativacao, ANTES da sobreposicao de fechamento e do movimento rigido de cabeca.",
            "max_diff_observado": max(warp_isolation_max_diff),
            "media_diff_observado": float(np.mean(warp_isolation_max_diff)),
        },
        "jacobiano_por_quadro": {
            "descricao": "Determinante do Jacobiano do campo de warp (map_x,map_y) efetivamente usado em cada quadro (todas as poses interpoladas da timeline, nao so as chaves), nas regioes retangulares centrais das mascaras de olhos e boca (antes do feather). Nao se aplica aos quadros em que a sobreposicao de fechamento (sem warp) esta ativa.",
            "quadros_com_falha": jac_fails,
            "n_quadros_com_falha": len(jac_fails),
        },
        "fechamento_total_por_sobreposicao": {
            "descricao": "alpha de crossfade (0=so warp, 1=sobreposicao de arte EYE-V01) por quadro; nao avaliado por Jacobiano (sem warp) - validado por mascara em A0.",
            "serie": closure_alpha_log,
            "quadros_totalmente_fechados": [i for i, a in enumerate(closure_alpha_log) if a >= 0.999],
        },
        "movimento_rigido_de_cabeca": {
            "descricao": "[angulo_graus, tx_px, ty_px] por quadro, aplicado uniformemente a imagem inteira (sem distorcao facial).",
            "max_angulo_graus": max(abs(a) for a, _, _ in head_params_log),
            "max_translacao_px": max(max(abs(x), abs(y)) for _, x, y in head_params_log),
            "serie": head_params_log,
        },
        "ffmpeg_ok": ffmpeg_result.returncode == 0,
        "ffmpeg_stderr_tail": ffmpeg_result.stderr[-800:] if ffmpeg_result.returncode != 0 else None,
    }
    with open(os.path.join(OUT_DIR, "a1_v02_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print("n_quadros_com_falha_jacobiano:", len(jac_fails))
    print("isolamento_do_warp max:", report["isolamento_do_warp"]["max_diff_observado"])
    print("ffmpeg_ok:", report["ffmpeg_ok"])


if __name__ == "__main__":
    main()
