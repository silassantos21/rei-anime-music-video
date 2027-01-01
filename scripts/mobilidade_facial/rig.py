"""
Rig facial 2D por camadas para o Teste A de mobilidade (REI-CH-001, Filipe Marques).

Implementa deformacao local por pontos de controle usando uma Thin Plate
Spline (TPS) escrita em numpy puro (sem scipy, conforme auditoria tecnica em
docs/AUDITORIA_TECNICA_MOBILIDADE_FACIAL.md, secao 5/6) e mapeamento inverso
aplicado com cv2.remap. A deformacao e sempre restrita a uma caixa delimitada
(bounding box) ao redor de olhos/sobrancelhas e boca/bigode, e composta de
volta sobre a base COR-V01 por mascaras com borda suavizada (feather), de modo
que cabelo, orelhas, contorno da mandibula, nariz e o restante do rosto
permanecem pixel-a-pixel identicos a base fora dessas regioes.

COR-V01 e usada como UNICA base de textura facial. Os paineis de expressao e
visema aprovados (EXPR-V01/V02, VIS-V01/V02) foram usados apenas como
referencia geometrica para calibrar as poses abaixo, nunca como fonte de
pixel (ver auditoria, secao 3: risco de resolucao).
"""

from __future__ import annotations

import numpy as np
import cv2

# ---------------------------------------------------------------------------
# Pontos de controle em COR-V01 (1276x1233), lidos visualmente sobre uma
# grade de coordenadas sobreposta a imagem (nenhuma deteccao biometrica
# automatizada foi usada para estes pontos).
# ---------------------------------------------------------------------------

CONTROL_POINTS = {
    # Sobrancelha esquerda (tela)
    "eyebrow_L_outer": (408, 497),
    "eyebrow_L_peak": (470, 483),
    "eyebrow_L_inner": (565, 503),
    # Sobrancelha direita (tela)
    "eyebrow_R_inner": (655, 503),
    "eyebrow_R_peak": (742, 480),
    "eyebrow_R_outer": (852, 497),
    # Olho esquerdo (tela)
    "eye_L_outer": (410, 565),
    "eye_L_upper1": (445, 548),
    "eye_L_upper2": (500, 544),
    "eye_L_inner": (562, 572),
    "eye_L_lower1": (500, 585),
    "eye_L_lower2": (450, 582),
    "eye_L_pupil": (500, 562),
    # Olho direito (tela)
    "eye_R_inner": (655, 567),
    "eye_R_upper1": (700, 541),
    "eye_R_upper2": (760, 543),
    "eye_R_outer": (825, 560),
    "eye_R_lower2": (760, 585),
    "eye_R_lower1": (705, 583),
    "eye_R_pupil": (735, 560),
    # Boca
    "mouth_corner_L": (500, 848),
    "mouth_corner_R": (735, 845),
    "upper_lip_top_L": (560, 833),
    "upper_lip_top_C": (615, 838),
    "upper_lip_top_R": (672, 833),
    "inner_mouth_C": (615, 862),
    "lower_lip_L": (565, 882),
    "lower_lip_C": (615, 892),
    "lower_lip_R": (665, 882),
    # Bigode (movimento bastante amortecido; prioridade de preservacao)
    "mustache_tip_L": (455, 815),
    "mustache_tip_R": (790, 815),
    "mustache_top_C": (615, 778),
    # Ancoras estaticas (deslocamento sempre zero) - "gaiola" ao redor dos
    # olhos/sobrancelhas e da boca/bigode, mantendo o resto do rosto fixo.
    "anchor_eyes_tl": (365, 445),
    "anchor_eyes_tc": (620, 445),
    "anchor_eyes_tr": (875, 445),
    "anchor_eyes_ml": (365, 535),
    "anchor_eyes_mr": (875, 535),
    "anchor_eyes_bl": (365, 625),
    "anchor_eyes_bc": (620, 625),
    "anchor_eyes_br": (875, 625),
    "anchor_glabella": (615, 498),
    "anchor_mouth_tl": (430, 710),
    "anchor_mouth_tc": (615, 705),
    "anchor_mouth_tr": (830, 710),
    "anchor_mouth_ml": (430, 820),
    "anchor_mouth_mr": (830, 820),
    "anchor_mouth_bl": (430, 930),
    "anchor_mouth_bc": (615, 935),
    "anchor_mouth_br": (830, 930),
}

STATIC_ANCHOR_NAMES = {n for n in CONTROL_POINTS if n.startswith("anchor_")}
MOVABLE_NAMES = sorted(n for n in CONTROL_POINTS if n not in STATIC_ANCHOR_NAMES)

# Caixa delimitada (bbox) onde toda a computacao de deformacao ocorre.
# Fora dela, os pixels da base sao usados sem nenhuma alteracao.
BBOX = (330, 410, 910, 950)  # x0, y0, x1, y1

# Mascaras (regiao dura + margem de suavizacao), em coordenadas da imagem cheia.
EYES_MASK_RECT = dict(x0=385, y0=465, x1=855, y1=615, feather=25)
MOUTH_MASK_RECT = dict(x0=455, y0=735, x1=805, y1=905, feather=25)

# ---------------------------------------------------------------------------
# Poses (vetores de deslocamento, em pixels, relativos a COR-V01 neutra).
# Calibradas usando EXPR-V01/V02 e VIS-V01/V02 como referencia GEOMETRICA
# (angulos/proporcoes), nunca como fonte de textura.
# ---------------------------------------------------------------------------

POSES: dict[str, dict[str, tuple[float, float]]] = {
    "neutral": {},
    "blink_partial": {
        "eye_L_upper1": (0, 14), "eye_L_upper2": (0, 15),
        "eye_R_upper1": (0, 14), "eye_R_upper2": (0, 15),
        "eye_L_lower1": (0, -3), "eye_L_lower2": (0, -3),
        "eye_R_lower1": (0, -3), "eye_R_lower2": (0, -3),
    },
    # ATENCAO (achado de A0): testes empiricos mostraram que, acima de
    # ~22-24px de deslocamento da palpebra superior, a TPS comeca a dobrar
    # sobre si mesma (duplicacao/espiral da iris) - ver secao de limitacoes
    # em docs/RELATORIO_TESTE_A_MOBILIDADE_FACIAL.md. "blink_full" aqui e o
    # maximo de fechamento seguro obtido por warp puro (palpebra quase
    # fechada, nao 100% fechada) - fechamento total exigiria uma camada
    # artistica dedicada de palpebra, nao autorizada nesta etapa.
    "blink_full": {
        "eye_L_upper1": (0, 20), "eye_L_upper2": (0, 22),
        "eye_R_upper1": (0, 20), "eye_R_upper2": (0, 22),
        "eye_L_lower1": (0, -4), "eye_L_lower2": (0, -4),
        "eye_R_lower1": (0, -4), "eye_R_lower2": (0, -4),
    },
    "gaze_shift_R": {
        "eye_L_pupil": (5, 1),
        "eye_R_pupil": (5, 1),
    },
    "brow_up": {
        "eyebrow_L_outer": (0, -7), "eyebrow_L_peak": (0, -9), "eyebrow_L_inner": (0, -5),
        "eyebrow_R_inner": (0, -5), "eyebrow_R_peak": (0, -9), "eyebrow_R_outer": (0, -7),
        "eye_L_upper1": (0, -2), "eye_L_upper2": (0, -2),
        "eye_R_upper1": (0, -2), "eye_R_upper2": (0, -2),
    },
    # Amplitude calibrada empiricamente (testes em
    # scratchpad/tune_smile.py): 1x era visualmente quase imperceptivel;
    # 2.2x produz um sorriso discreto nitido e natural, compativel com o
    # quadro "sorriso discreto" de EXPR-V02 (usado so como guia geometrico),
    # sem dobras na malha de deformacao.
    "smile_discreet": {
        "mouth_corner_L": (-17.6, -19.8), "mouth_corner_R": (17.6, -19.8),
        "upper_lip_top_L": (-6.6, -8.8), "upper_lip_top_R": (6.6, -8.8),
        "upper_lip_top_C": (0, -4.4),
        "lower_lip_L": (-4.4, -6.6), "lower_lip_R": (4.4, -6.6),
        "mustache_tip_L": (-4.4, -6.6), "mustache_tip_R": (4.4, -6.6),
        "mustache_top_C": (0, -2.2),
        "eye_L_lower1": (0, -4.4), "eye_R_lower1": (0, -4.4),
    },
}


def _rect_mask(shape_hw, rect):
    h, w = shape_hw
    mask = np.zeros((h, w), dtype=np.float32)
    x0, y0, x1, y1 = rect["x0"], rect["y0"], rect["x1"], rect["y1"]
    mask[y0:y1, x0:x1] = 1.0
    f = rect["feather"]
    if f > 0:
        k = f * 2 + 1
        mask = cv2.GaussianBlur(mask, (k, k), f / 2.0)
    return np.clip(mask, 0.0, 1.0)


def build_combined_mask_bbox():
    """Mascara (0..1) combinada, ja recortada para BBOX."""
    x0, y0, x1, y1 = BBOX
    h, w = y1 - y0, x1 - x0
    full_h, full_w = 1233, 1276
    eyes_m = _rect_mask((full_h, full_w), EYES_MASK_RECT)
    mouth_m = _rect_mask((full_h, full_w), MOUTH_MASK_RECT)
    combined = np.maximum(eyes_m, mouth_m)
    return combined[y0:y1, x0:x1]


def _tps_solve(centers: np.ndarray, values: np.ndarray, reg: float = 1e-3):
    n = centers.shape[0]
    diff = centers[:, None, :] - centers[None, :, :]
    r2 = np.sum(diff * diff, axis=2)
    with np.errstate(divide="ignore"):
        K = r2 * np.log(r2, where=r2 > 0, out=np.zeros_like(r2))
    K[np.diag_indices(n)] += reg
    P = np.hstack([np.ones((n, 1)), centers])
    A = np.zeros((n + 3, n + 3))
    A[:n, :n] = K
    A[:n, n:] = P
    A[n:, :n] = P.T
    b = np.zeros(n + 3)
    b[:n] = values
    sol = np.linalg.solve(A, b)
    return sol[:n], sol[n:]


def _tps_eval(X: np.ndarray, Y: np.ndarray, centers: np.ndarray, w: np.ndarray, a: np.ndarray):
    out = a[0] + a[1] * X + a[2] * Y
    for i in range(centers.shape[0]):
        dx = X - centers[i, 0]
        dy = Y - centers[i, 1]
        r2 = dx * dx + dy * dy
        with np.errstate(divide="ignore"):
            U = np.where(r2 > 0, r2 * np.log(r2, where=r2 > 0, out=np.zeros_like(r2)), 0.0)
        out = out + w[i] * U
    return out


def displacement_field_bbox(pose_disp: dict[str, tuple[float, float]]):
    """Retorna (map_x, map_y) para cv2.remap, ja no recorte de BBOX."""
    x0, y0, x1, y1 = BBOX
    names = list(CONTROL_POINTS.keys())
    base = np.array([CONTROL_POINTS[n] for n in names], dtype=np.float64)
    disp = np.array([pose_disp.get(n, (0.0, 0.0)) for n in names], dtype=np.float64)
    dst = base + disp  # onde o ponto termina

    # TPS ajustada nos pontos de DESTINO, valor = deslocamento inverso (src-dst)
    inv_disp = -disp
    w_x, a_x = _tps_solve(dst, inv_disp[:, 0])
    w_y, a_y = _tps_solve(dst, inv_disp[:, 1])

    xs = np.arange(x0, x1, dtype=np.float64)
    ys = np.arange(y0, y1, dtype=np.float64)
    X, Y = np.meshgrid(xs, ys)

    inv_dx = _tps_eval(X, Y, dst, w_x, a_x)
    inv_dy = _tps_eval(X, Y, dst, w_y, a_y)

    map_x = (X + inv_dx).astype(np.float32)
    map_y = (Y + inv_dy).astype(np.float32)
    return map_x, map_y


def render_pose(base_img: np.ndarray, pose_disp: dict[str, tuple[float, float]],
                 combined_mask_bbox: np.ndarray) -> np.ndarray:
    """Aplica uma pose (dict nome->deslocamento) sobre base_img (COR-V01 RGB)."""
    x0, y0, x1, y1 = BBOX
    bbox_src = base_img[y0:y1, x0:x1]

    if not pose_disp:
        return base_img.copy()

    map_x, map_y = displacement_field_bbox(pose_disp)
    # cv2.remap indexa bbox_src em coordenadas LOCAIS (0..largura/altura do
    # recorte), enquanto displacement_field_bbox retorna coordenadas
    # absolutas da imagem inteira - converter subtraindo a origem do bbox.
    map_x_local = map_x - x0
    map_y_local = map_y - y0
    warped_bbox = cv2.remap(bbox_src, map_x_local, map_y_local, interpolation=cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_REPLICATE)

    mask3 = combined_mask_bbox[:, :, None]
    composited_bbox = (warped_bbox.astype(np.float32) * mask3 +
                        bbox_src.astype(np.float32) * (1 - mask3))
    composited_bbox = np.clip(composited_bbox, 0, 255).astype(np.uint8)

    out = base_img.copy()
    out[y0:y1, x0:x1] = composited_bbox
    return out


def lerp_pose(pose_a: dict, pose_b: dict, alpha: float) -> dict:
    keys = set(pose_a) | set(pose_b)
    out = {}
    for k in keys:
        ax, ay = pose_a.get(k, (0.0, 0.0))
        bx, by = pose_b.get(k, (0.0, 0.0))
        out[k] = (ax + (bx - ax) * alpha, ay + (by - ay) * alpha)
    return out


def smoothstep(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 3 * t * t - 2 * t * t * t


def apply_head_rigid(img: np.ndarray, angle_deg: float, tx: float, ty: float,
                      center=(615, 725)) -> np.ndarray:
    if angle_deg == 0 and tx == 0 and ty == 0:
        return img
    M = cv2.getRotationMatrix2D(center, angle_deg, 1.0)
    M[0, 2] += tx
    M[1, 2] += ty
    h, w = img.shape[:2]
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR,
                           borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))
