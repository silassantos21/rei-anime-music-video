"""
Teste A2 V02 - auditoria visual e tecnica dos quadros gerados no Teste A1 V02.

Mesma metodologia objetiva da A2 V01 (preservacao de regiao estatica,
tremulacao, movimento real dentro da mascara, desempenho medido), com um
ajuste necessario: durante a janela da piscada ha tambem a sobreposicao de
fechamento total (arte local, sem warp), que muda pixels legitimamente fora
do retangulo de mascara de warp (EYES_MASK_RECT) - confirmado e medido em
A0 (ver a0_v02_report.json -> overlay_fechamento_total). Por isso a regiao
"deve permanecer estatica" desta verificacao exclui tambem a area real do
remendo da palpebra (nao so a mascara de warp), para nao reportar como
"vazamento" um efeito ja validado e esperado.
"""
import json
import os
import sys
import time
import tracemalloc

import numpy as np
import cv2
import psutil

sys.path.insert(0, os.path.dirname(__file__))
import rig_v02

FRAMES_DIR = "animation/teste_mobilidade_facial_v02/A1/frames"
OUT_PATH = "animation/teste_mobilidade_facial_v02/A2_V02_relatorio_tecnico.json"
BASE_PATH = "references/private/filipe/approved/REI-CH-001-COR-V01.png"


def build_overlay_footprint_mask_working_res(base_bgr):
    """Mascara (bool) no espaco de trabalho original (1233 altura) cobrindo a
    area real onde a sobreposicao de fechamento pode alterar pixels (mesmo
    calculo de A0: caixa do patch + folga)."""
    eyev01 = rig_v02._load_eye_v01()
    margin = 20
    h, w = base_bgr.shape[:2]
    mask = np.zeros((h, w), dtype=bool)
    for crop_box, anchor in [(rig_v02._CROP_L, rig_v02._ANCHOR_L), (rig_v02._CROP_R, rig_v02._ANCHOR_R)]:
        patch, _, center = rig_v02._build_eye_patch(eyev01, crop_box, anchor)
        ph, pw = patch.shape[:2]
        cx, cy = center
        x0, y0 = max(0, cx - pw // 2 - margin), max(0, cy - ph // 2 - margin)
        x1, y1 = min(w, cx + pw // 2 + margin), min(h, cy + ph // 2 + margin)
        mask[y0:y1, x0:x1] = True
    return mask


def main():
    process = psutil.Process(os.getpid())
    tracemalloc.start()
    cpu_time_start = process.cpu_times()
    wall_start = time.perf_counter()

    files = sorted(f for f in os.listdir(FRAMES_DIR) if f.endswith(".png"))
    frames = [cv2.imread(os.path.join(FRAMES_DIR, f)) for f in files]

    with open("animation/teste_mobilidade_facial_v02/A1/a1_v02_report.json", encoding="utf-8") as f:
        a1_report = json.load(f)
    head_params = a1_report["movimento_rigido_de_cabeca"]["serie"]
    closure_alphas = a1_report["fechamento_total_por_sobreposicao"]["serie"]

    from PIL import Image
    base = np.array(Image.open(BASE_PATH).convert("RGB"))[:, :, ::-1].copy()
    closed_overlay = rig_v02.render_closed_eyes_overlay(base)
    overlay_footprint = build_overlay_footprint_mask_working_res(base)

    base_h, base_w = base.shape[:2]
    full_warp_mask = np.zeros((base_h, base_w), dtype=np.float32)
    x0, y0, x1, y1 = rig_v02.BBOX
    full_warp_mask[y0:y1, x0:x1] = rig_v02.build_combined_mask_bbox()

    dynamic_mask_working = (full_warp_mask >= 0.02) | overlay_footprint

    target_h = 720
    scale = target_h / base_h
    new_w = round(base_w * scale)
    dynamic_resized = cv2.resize(dynamic_mask_working.astype(np.uint8) * 255, (new_w, target_h),
                                  interpolation=cv2.INTER_AREA)
    canvas_dynamic = np.zeros((720, 1280), dtype=np.uint8)
    x_off = (1280 - new_w) // 2
    canvas_dynamic[:, x_off:x_off + new_w] = dynamic_resized
    outside = canvas_dynamic < 5  # regiao que deve permanecer estatica (warp + overlay excluidos)

    new_w_ref = round(base_w * scale)
    x_off_ref = (1280 - new_w_ref) // 2

    def build_reference(ang, tx, ty, closure_alpha):
        """Reproduz EXATAMENTE a ordem de operacoes do pipeline real (A1):
        crossfade -> movimento rigido (na resolucao de trabalho, 1233px) ->
        pad_to_target (resize + padding). Rotacionar so depois de reduzir a
        resolucao (como uma primeira versao desta verificacao fazia)
        introduz ruido de reamostragem na silhueta do cabelo que nao existe
        no pipeline real - por isso a ordem importa aqui."""
        rest = rig_v02.crossfade(base, closed_overlay, closure_alpha) if closure_alpha > 0 else base
        rest = rig_v02.apply_head_rigid(rest, ang, tx, ty)
        resized = cv2.resize(rest, (new_w_ref, target_h), interpolation=cv2.INTER_AREA)
        canvas = np.full((target_h, 1280, 3), 255, dtype=np.uint8)
        canvas[:, x_off_ref:x_off_ref + new_w_ref] = resized
        return canvas

    max_diff_vs_ref = []
    refs = []
    for i, fr in enumerate(frames):
        ang, tx, ty = head_params[i]
        ref = build_reference(ang, tx, ty, closure_alphas[i])
        refs.append(ref)
        d = np.abs(fr.astype(np.int16) - ref.astype(np.int16))
        max_diff_vs_ref.append(int(d[outside].max()))

    flicker_outside = []
    for i in range(1, len(frames)):
        comp_a = frames[i - 1].astype(np.int16) - refs[i - 1].astype(np.int16)
        comp_b = frames[i].astype(np.int16) - refs[i].astype(np.int16)
        d = np.abs(comp_b - comp_a)
        flicker_outside.append(int(d[outside].max()))

    inside = canvas_dynamic >= 128
    motion_inside = []
    for i in range(1, len(frames)):
        d = np.abs(frames[i].astype(np.int16) - frames[i - 1].astype(np.int16))
        motion_inside.append(float(d[inside].mean()))

    wall_elapsed = time.perf_counter() - wall_start
    cpu_time_end = process.cpu_times()
    mem_current, mem_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    jac = a1_report["jacobiano_por_quadro"]

    report = {
        "quadros_analisados": len(frames),
        "resolucao": [1280, 720],
        "preservacao_regiao_estatica": {
            "descricao": "Diferenca maxima (0-255) de cada quadro contra uma referencia reconstruida (repouso + a MESMA sobreposicao de fechamento daquele instante, reprojetada com o mesmo angulo/translacao de cabeca), fora da uniao (mascara de warp, footprint real da sobreposicao de fechamento). Isola o que nao e explicado por nenhum dos dois efeitos propositais.",
            "max_diff_observado": max(max_diff_vs_ref),
            "media_diff_observado": float(np.mean(max_diff_vs_ref)),
        },
        "tremulacao_fora_da_mascara": {
            "descricao": "Diferenca maxima entre quadros consecutivos, fora da uniao (mascara de warp, footprint da sobreposicao).",
            "max_diff_observado": max(flicker_outside),
            "media_diff_observado": float(np.mean(flicker_outside)),
        },
        "movimento_dentro_da_mascara": {
            "descricao": "Diferenca media (0-255) entre quadros consecutivos, dentro da uniao (mascara de warp, footprint da sobreposicao) - confirma presenca real de movimento.",
            "media_geral": float(np.mean(motion_inside)),
            "maximo": float(np.max(motion_inside)),
        },
        "jacobiano_por_quadro_resumo": {
            "descricao": "Reaproveitado de A1/a1_v02_report.json (calculado quadro a quadro, nao so nas poses-chave); nao se aplica aos quadros de sobreposicao (sem warp).",
            "n_quadros_com_falha": jac["n_quadros_com_falha"],
        },
        "comparacao_V01_vs_V02": {
            "descricao": "Diagnostico qualitativo registrado no relatorio; a piscada da V01 tinha dobra comprovada por Jacobiano (463 amostras, det minimo -4.92) e a da V02 tem 0 amostras nao positivas em todos os 84 quadros. Ver docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md.",
        },
        "desempenho_medido_nesta_analise": {
            "tempo_total_s": wall_elapsed,
            "cpu_user_s": cpu_time_end.user - cpu_time_start.user,
            "cpu_system_s": cpu_time_end.system - cpu_time_start.system,
            "memoria_pico_mb": mem_peak / (1024 * 1024),
            "obs": "Medido apenas para a etapa de analise A2 (leitura + diffs dos 84 quadros ja renderizados, incluindo reconstrucao de 84 referencias); tempo de renderizacao do A1 esta em A1/a1_v02_report.json.",
        },
        "custo_adicional_reais": 0,
        "dependencias_usadas": ["numpy", "opencv-python (core)", "Pillow", "psutil", "ffmpeg (externo, ja instalado)"],
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
