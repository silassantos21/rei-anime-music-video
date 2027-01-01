"""
Auditoria de Jacobiano do campo de deformacao (TPS inverso) usado por rig.py /
rig_v02.py, reproduzindo a metodologia da auditoria independente do ChatGPT
citada em references/private/filipe/updates/teste_a_v02/PROMPT_CLAUDE_TESTE_A_V02.md
(secao 2): "determinante Jacobiano <= 0 em amostras da regiao retangular
central das mascaras" para a pose blink_full da V01.

O campo (map_x, map_y) retornado por rig.displacement_field_bbox() e o mapa
INVERSO usado por cv2.remap: para cada pixel de saida (x,y), diz de onde
amostrar na imagem base. Esse mapa e uma funcao suave R^2 -> R^2; seu
Jacobiano J(x,y) = [[d map_x/dx, d map_x/dy], [d map_y/dx, d map_y/dy]].
Quando det(J) <= 0 em algum ponto, o mapa deixa de ser localmente inversivel
(dobra/duplicacao de textura) - e exatamente o artefato de dobra observado
visualmente em A0 da V01 na piscada completa.

Calculo por diferencas finitas centrais (np.gradient) sobre a grade de
pixels do dominio avaliado, em coordenadas consistentes com o proprio campo
(absolutas da imagem, nao locais do bbox do remap).
"""
from __future__ import annotations

import numpy as np


def jacobian_stats(map_x: np.ndarray, map_y: np.ndarray, region=None):
    """map_x, map_y: arrays 2D (mesma grade, coordenadas absolutas) retornados
    por displacement_field_bbox(). region, se informado, e uma tupla
    (x0,y0,x1,y1) em coordenadas ABSOLUTAS (mesmo referencial de BBOX) para
    restringir a analise (ex.: o retangulo duro de uma mascara, antes do
    feather), recortada para a grade recebida via BBOX_origin.
    """
    dmxdy, dmxdx = np.gradient(map_x)
    dmydy, dmydx = np.gradient(map_y)
    det = dmxdx * dmydy - dmxdy * dmydx

    if region is not None:
        x0, y0, x1, y1, bbox_x0, bbox_y0 = region
        rx0, ry0 = x0 - bbox_x0, y0 - bbox_y0
        rx1, ry1 = x1 - bbox_x0, y1 - bbox_y0
        rx0, ry0 = max(0, rx0), max(0, ry0)
        rx1, ry1 = min(det.shape[1], rx1), min(det.shape[0], ry1)
        det_region = det[ry0:ry1, rx0:rx1]
        offset = (rx0, ry0)
    else:
        det_region = det
        offset = (0, 0)

    n_total = det_region.size
    nonpos_mask = det_region <= 0
    n_nonpos = int(np.count_nonzero(nonpos_mask))
    min_val = float(det_region.min()) if n_total else float("nan")
    loc = None
    if n_nonpos:
        iy, ix = np.unravel_index(np.argmin(det_region), det_region.shape)
        loc = (int(ix + offset[0]), int(iy + offset[1]))  # coord local ao bbox da grade recebida
    return {
        "n_amostras": n_total,
        "n_nao_positivas": n_nonpos,
        "fracao_nao_positiva": (n_nonpos / n_total) if n_total else 0.0,
        "det_minimo": min_val,
        "localizacao_minimo_local_ao_bbox": loc,
    }


def audit_pose(rig_module, pose_name: str, region_rect: dict | None):
    """region_rect: dict com x0,y0,x1,y1 em coordenadas absolutas (ex.:
    rig.EYES_MASK_RECT, sem a margem de feather) ou None para usar o BBOX
    inteiro."""
    pose_disp = rig_module.POSES[pose_name]
    map_x, map_y = rig_module.displacement_field_bbox(pose_disp)
    bbox_x0, bbox_y0, _, _ = rig_module.BBOX
    if region_rect is not None:
        region = (region_rect["x0"], region_rect["y0"], region_rect["x1"], region_rect["y1"], bbox_x0, bbox_y0)
    else:
        region = None
    return jacobian_stats(map_x, map_y, region)


if __name__ == "__main__":
    import sys
    import os
    import json

    sys.path.insert(0, os.path.dirname(__file__))
    import rig as rig_v01

    print("=== Reproducao do diagnostico independente (ChatGPT) sobre rig.py V01 ===")
    resultados = {}
    for pose_name in ["blink_partial", "blink_full", "brow_up", "smile_discreet", "gaze_shift_R"]:
        stats_eyes = audit_pose(rig_v01, pose_name, rig_v01.EYES_MASK_RECT)
        stats_mouth = audit_pose(rig_v01, pose_name, rig_v01.MOUTH_MASK_RECT)
        resultados[pose_name] = {"regiao_olhos": stats_eyes, "regiao_boca": stats_mouth}
        print(f"\nPose: {pose_name}")
        print("  regiao olhos  :", stats_eyes)
        print("  regiao boca   :", stats_mouth)

    os.makedirs("animation/teste_mobilidade_facial_v02", exist_ok=True)
    with open("animation/teste_mobilidade_facial_v02/jacobian_V01_reproducao.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)
    print("\nSalvo em animation/teste_mobilidade_facial_v02/jacobian_V01_reproducao.json")
