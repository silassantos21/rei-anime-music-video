"""
Teste A0 V02 - validacao estatica do rig facial corrigido (REI-CH-001).

Correcoes em relacao a V01 (ver PROMPT_CLAUDE_TESTE_A_V02.md e
docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md):
  - "blink_full" por warp removido (Jacobiano <=0 comprovado - ver
    jacobian_audit.py); fechamento total agora vem da prancha aprovada
    EYE-V01 (recorte local da palpebra), nao de deformacao.
  - Verificacao de Jacobiano de TODOS os campos de warp efetivamente usados,
    incluindo poses interpoladas (nao so as chaves).
  - Sorriso recalibrado (bochechas + bigode amortecido).
Nao publica nada: tudo salvo sob animation/ (protegido por .gitignore).
"""
import os
import sys
import json
import time

import numpy as np
import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import rig  # V01
import rig_v02
from jacobian_audit import jacobian_stats
import run_teste_A0 as a0_v01  # reaproveita load_base/to_pil/make_comparison

OUT_DIR = "animation/teste_mobilidade_facial_v02/A0"

POSES_A0_V02 = ["neutral", "blink_partial", "gaze_shift_R", "brow_up", "smile_discreet"]

# alphas de interpolacao checados entre neutral e cada pose (alem das chaves)
INTERP_ALPHAS = [0.0, 0.25, 0.5, 0.75, 1.0]


def check_jacobian_all_poses():
    """Verifica Jacobiano nas regioes de olhos e boca para cada pose-chave
    usada efetivamente em V02 E para os passos interpolados entre neutral e
    cada uma (lerp_pose + smoothstep, como no timeline real de A1)."""
    results = {}
    regions = {
        "olhos": rig_v02.EYES_MASK_RECT,
        "boca": rig_v02.MOUTH_MASK_RECT,
    }
    for pose_name in POSES_A0_V02:
        if pose_name == "neutral":
            continue
        pose_entries = []
        target = rig_v02.POSES[pose_name]
        for alpha in INTERP_ALPHAS:
            eased = rig_v02.smoothstep(alpha)
            interp = rig_v02.lerp_pose({}, target, eased)
            map_x, map_y = rig_v02.displacement_field_bbox(interp)
            entry = {"alpha": alpha}
            for rname, rect in regions.items():
                region = (rect["x0"], rect["y0"], rect["x1"], rect["y1"], rig_v02.BBOX[0], rig_v02.BBOX[1])
                entry[rname] = jacobian_stats(map_x, map_y, region)
            pose_entries.append(entry)
        results[pose_name] = pose_entries
    return results


def check_overlay_footprint(base_bgr, overlay_bgr):
    """O teste de Jacobiano nao se aplica a sobreposicao por alpha (sem
    warp); aqui validamos visualmente por mascara: o recorte de palpebra
    fechada so pode alterar pixels dentro da area real de cada remendo
    (calculada a partir dos proprios parametros do patch, com folga), nunca
    em nariz, testa, cabelo ou no restante do rosto."""
    eyev01 = rig_v02._load_eye_v01()
    margin = 20
    safe_boxes = []
    for crop_box, anchor in [(rig_v02._CROP_L, rig_v02._ANCHOR_L), (rig_v02._CROP_R, rig_v02._ANCHOR_R)]:
        patch, mask, center = rig_v02._build_eye_patch(eyev01, crop_box, anchor)
        h, w = patch.shape[:2]
        cx, cy = center
        x0, y0 = cx - w // 2 - margin, cy - h // 2 - margin
        x1, y1 = cx + w // 2 + margin, cy + h // 2 + margin
        safe_boxes.append((x0, y0, x1, y1))
    allowed = np.zeros(base_bgr.shape[:2], dtype=bool)
    for (x0, y0, x1, y1) in safe_boxes:
        allowed[y0:y1, x0:x1] = True
    diff = np.abs(overlay_bgr.astype(np.int16) - base_bgr.astype(np.int16)).max(axis=2)
    outside_max = int(diff[~allowed].max())
    inside_mean = float(diff[allowed].mean())
    return {
        "caixas_seguras": safe_boxes,
        "max_diff_fora_das_caixas": outside_max,
        "media_diff_dentro_das_caixas": inside_mean,
    }


def make_triple_comparison(cor_v01, v01_pose, v02_pose, crop=(330, 480, 910, 660)):
    a = a0_v01.to_pil(cor_v01).crop(crop)
    b = a0_v01.to_pil(v01_pose).crop(crop)
    c = a0_v01.to_pil(v02_pose).crop(crop)
    w, h = a.size
    canvas = Image.new("RGB", (w * 3 + 40, h + 40), (255, 255, 255))
    canvas.paste(a, (0, 40))
    canvas.paste(b, (w + 20, 40))
    canvas.paste(c, (2 * w + 40, 40))
    draw = ImageDraw.Draw(canvas)
    draw.text((10, 10), "COR-V01 (neutra)", fill=(0, 0, 0))
    draw.text((w + 30, 10), "V01: blink_full (warp, dobra)", fill=(0, 0, 0))
    draw.text((2 * w + 50, 10), "V02: blink_closed (arte EYE-V01)", fill=(0, 0, 0))
    return canvas


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    base = a0_v01.load_base()
    mask_bbox = rig_v02.build_combined_mask_bbox()

    timings = {}
    renders = {}
    for pose_name in POSES_A0_V02:
        t0 = time.perf_counter()
        disp = rig_v02.POSES[pose_name]
        frame = rig_v02.render_pose(base, disp, mask_bbox)
        timings[pose_name] = time.perf_counter() - t0
        renders[pose_name] = frame
        cv2.imwrite(os.path.join(OUT_DIR, f"pose_{pose_name}.png"), frame)

    # fechamento total (overlay de arte, sem warp)
    t0 = time.perf_counter()
    closed = rig_v02.render_closed_eyes_overlay(base)
    timings["blink_closed"] = time.perf_counter() - t0
    renders["blink_closed"] = closed
    cv2.imwrite(os.path.join(OUT_DIR, "pose_blink_closed.png"), closed)

    # "quase fechada": crossfade entre blink_partial (warp) e blink_closed
    # (arte) - nao e uma pose geometrica nova, entao nao pode dobrar a malha.
    almost = rig_v02.crossfade(renders["blink_partial"], closed, 0.55)
    renders["blink_almost_closed"] = almost
    cv2.imwrite(os.path.join(OUT_DIR, "pose_blink_almost_closed.png"), almost)

    # --- Jacobiano (poses de warp + interpolacao) ---
    jac = check_jacobian_all_poses()
    jac_fail = []
    for pose_name, entries in jac.items():
        for entry in entries:
            for rname in ("olhos", "boca"):
                if entry[rname]["n_nao_positivas"] > 0:
                    jac_fail.append((pose_name, entry["alpha"], rname, entry[rname]["n_nao_positivas"]))

    # --- preservacao fora da mascara (poses de warp) ---
    x0, y0, x1, y1 = rig_v02.BBOX
    outside = mask_bbox < 0.02
    max_diffs = {}
    for pose_name in POSES_A0_V02:
        frame = renders[pose_name]
        bbox_frame = frame[y0:y1, x0:x1].astype(np.int16)
        bbox_base = base[y0:y1, x0:x1].astype(np.int16)
        diff = np.abs(bbox_frame - bbox_base)
        diff_outside = diff[outside]
        max_diffs[pose_name] = int(diff_outside.max()) if diff_outside.size else 0

    # --- validacao da sobreposicao (sem Jacobiano, por mascara) ---
    overlay_check = check_overlay_footprint(base, closed)

    # --- comparativos lado a lado COR-V01 vs pose ---
    for pose_name in ["blink_partial", "blink_almost_closed", "blink_closed", "gaze_shift_R", "brow_up", "smile_discreet"]:
        comp = a0_v01.make_comparison(base, renders[pose_name], pose_name)
        comp.save(os.path.join(OUT_DIR, f"comparativo_{pose_name}.png"))

    # --- comparativo dedicado V01 vs V02 na piscada (exigido pelo prompt) ---
    v01_mask_bbox = rig.build_combined_mask_bbox()
    v01_blink_full = rig.render_pose(base, rig.POSES["blink_full"], v01_mask_bbox)
    triple = make_triple_comparison(base, v01_blink_full, closed)
    triple.save(os.path.join(OUT_DIR, "comparativo_V01_vs_V02_piscada.png"))

    report = {
        "timings_s": timings,
        "max_diff_outside_mask_warp_poses": max_diffs,
        "jacobiano": {k: v for k, v in jac.items()},
        "jacobiano_falhas": jac_fail,
        "overlay_fechamento_total": overlay_check,
        "bbox": rig_v02.BBOX,
        "gate_A0_aprovado": len(jac_fail) == 0 and overlay_check["max_diff_fora_das_caixas"] <= 4,
    }
    with open(os.path.join(OUT_DIR, "a0_v02_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print("OK - A0 V02 gerado em", OUT_DIR)
    print("Jacobiano - falhas encontradas:", len(jac_fail))
    print("Overlay - max diff fora das caixas seguras:", overlay_check["max_diff_fora_das_caixas"])
    print("GATE A0 aprovado:", report["gate_A0_aprovado"])


if __name__ == "__main__":
    main()
