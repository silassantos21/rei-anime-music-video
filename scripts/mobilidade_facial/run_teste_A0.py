"""
Teste A0 - validacao estatica preliminar do rig facial (REI-CH-001).

Gera poses estaticas experimentais (neutra, piscada parcial, piscada
completa, sorriso discreto, sobrancelhas) a partir de COR-V01 e produz
comparativos visuais lado a lado, preservando enquadramento/escala/
iluminacao. Nao publica nada: tudo salvo sob animation/ (protegido por
.gitignore).
"""
import os
import sys
import time

import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
import rig

BASE_PATH = "references/private/filipe/approved/REI-CH-001-COR-V01.png"
OUT_DIR = "animation/teste_mobilidade_facial/A0"

POSES_A0 = ["neutral", "blink_partial", "blink_full", "smile_discreet", "brow_up"]


def load_base():
    im = Image.open(BASE_PATH).convert("RGB")
    arr = np.array(im)[:, :, ::-1].copy()  # RGB -> BGR para opencv
    return arr


def to_pil(bgr):
    return Image.fromarray(bgr[:, :, ::-1].copy())


def make_comparison(base_bgr, pose_bgr, label, crop=(250, 30, 960, 1150)):
    x0, y0, x1, y1 = crop
    a = to_pil(base_bgr).crop(crop)
    b = to_pil(pose_bgr).crop(crop)
    w, h = a.size
    canvas = Image.new("RGB", (w * 2 + 20, h + 40), (255, 255, 255))
    canvas.paste(a, (0, 40))
    canvas.paste(b, (w + 20, 40))
    draw = ImageDraw.Draw(canvas)
    draw.text((10, 10), "COR-V01 (neutra)", fill=(0, 0, 0))
    draw.text((w + 30, 10), f"Pose: {label}", fill=(0, 0, 0))
    return canvas


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    base = load_base()
    mask_bbox = rig.build_combined_mask_bbox()

    timings = {}
    renders = {}
    for pose_name in POSES_A0:
        t0 = time.perf_counter()
        disp = rig.POSES[pose_name]
        frame = rig.render_pose(base, disp, mask_bbox)
        timings[pose_name] = time.perf_counter() - t0
        renders[pose_name] = frame
        out_path = os.path.join(OUT_DIR, f"pose_{pose_name}.png")
        cv2.imwrite(out_path, frame)

    # Verificacao automatica: fora da mascara combinada (limiar alto), os
    # pixels devem ser IDENTICOS a base, para qualquer pose.
    x0, y0, x1, y1 = rig.BBOX
    outside = mask_bbox < 0.02
    max_diffs = {}
    for pose_name, frame in renders.items():
        bbox_frame = frame[y0:y1, x0:x1].astype(np.int16)
        bbox_base = base[y0:y1, x0:x1].astype(np.int16)
        diff = np.abs(bbox_frame - bbox_base)
        diff_outside = diff[outside]
        max_diffs[pose_name] = int(diff_outside.max()) if diff_outside.size else 0

    for pose_name in POSES_A0:
        if pose_name == "neutral":
            continue
        comp = make_comparison(base, renders[pose_name], pose_name)
        comp.save(os.path.join(OUT_DIR, f"comparativo_{pose_name}.png"))

    report = {
        "timings_s": timings,
        "max_diff_outside_mask": max_diffs,
        "bbox": rig.BBOX,
    }
    import json
    with open(os.path.join(OUT_DIR, "a0_report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print("OK - A0 gerado em", OUT_DIR)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
