"""
Rig facial 2D V02 (REI-CH-001, Filipe Marques) - mobilidade ocular corrigida.

Reutiliza de rig.py (V01, mantido intocado e reproduzivel): pontos de
controle base, bbox, mascaras de boca, solver/avaliador TPS em numpy puro,
deslocamento por bbox, interpolacao de poses e movimento rigido de cabeca.

Motivado pela auditoria independente do ChatGPT (ver
references/private/filipe/updates/teste_a_v02/PROMPT_CLAUDE_TESTE_A_V02.md,
secao 2): a pose "blink_full" da V01 (palpebra superior deslocada ~20-22px)
tem determinante Jacobiano <= 0 em 463 amostras da regiao retangular central
da mascara dos olhos (minimo ~-4,92) - uma dobra real da malha de
deformacao, nao apenas um defeito cosmetico. Reproduzido exatamente por
scripts/mobilidade_facial/jacobian_audit.py. Medir vazamento fora da mascara
(como a V01 fez) NAO prova ausencia de dobra dentro dela.

Varredura de amplitude (ver docs/RELATORIO_TESTE_A_V02_MOBILIDADE_FACIAL.md)
mostrou que o Jacobiano desse campo e sensivel e NAO monotonico com a
amplitude da palpebra superior: a unica configuracao testada com folga
segura e reprodutivel continua sendo a propria "blink_partial" da V01
(deslocamento vertical 14/15px, desde que upper1/upper2 guardem
exatamente essa relacao); tentativas de aprofundar o fechamento por warp
puro (mesmo redistribuindo parte do deslocamento para a palpebra inferior)
voltam a dobrar a malha. Por isso, o fechamento TOTAL nesta versao nao e
obtido por warp: usa a nova prancha aprovada REI-CH-001-EYE-V01.png (estado
"04 FECHADOS"), recortada localmente (so a prega/cilio da palpebra, nao o
olho nem o rosto inteiro), alinhada por correspondencia de 2 pontos-ancora
por olho (cantos externo/interno em X; prega superior/fundo do cilio em Y)
e composta com cv2.seamlessClone (NORMAL_CLONE) - que demonstrou beneficio
visual claro ao adaptar automaticamente tom de pele/iluminacao entre as duas
pranchas (ver scratchpad desta sessao: feather simples deixava halo de cor
visivel; MIXED_CLONE deixava vazar azul da iris; NORMAL_CLONE ficou limpo).
"""
from __future__ import annotations

import os
import sys

import numpy as np
import cv2

sys.path.insert(0, os.path.dirname(__file__))
import rig  # V01 - reutilizado, nao modificado

# ---------------------------------------------------------------------------
# Pontos de controle: os de rig.py (COR-V01) + bochechas (novas, para o
# sorriso recalibrado). Lidos visualmente como os demais (ver rig.py).
# ---------------------------------------------------------------------------
CONTROL_POINTS = dict(rig.CONTROL_POINTS)
CONTROL_POINTS["cheek_L"] = (470, 760)
CONTROL_POINTS["cheek_R"] = (765, 757)

STATIC_ANCHOR_NAMES = rig.STATIC_ANCHOR_NAMES
BBOX = rig.BBOX
EYES_MASK_RECT = rig.EYES_MASK_RECT
MOUTH_MASK_RECT = rig.MOUTH_MASK_RECT  # cheek_L/R ja caem dentro deste retangulo

# ---------------------------------------------------------------------------
# Poses V02. blink_partial/gaze_shift_R/brow_up reaproveitados literalmente
# da V01 (auditoria de Jacobiano: 0 amostras nao positivas, ver
# jacobian_audit.py). smile_discreet recalibrado (bochechas + bigode mais
# amortecido). Nao existe mais "blink_full" por warp - fechamento total e
# feito por render_closed_eyes_overlay(), nao por uma pose de deslocamento.
# ---------------------------------------------------------------------------
POSES: dict[str, dict[str, tuple[float, float]]] = {
    "neutral": {},
    "blink_partial": dict(rig.POSES["blink_partial"]),
    "gaze_shift_R": dict(rig.POSES["gaze_shift_R"]),
    "brow_up": dict(rig.POSES["brow_up"]),
    # Recalibrado com EXPR-V02 como guia GEOMETRICO (nao fonte de pixel):
    # elevacao mais vertical que horizontal dos cantos (menos "esticado"),
    # resposta leve de bochecha, bigode bem mais amortecido que a V01
    # (metade da amplitude), leve resposta do olho inferior. Verificado sem
    # nenhuma amostra de Jacobiano nao positiva nas regioes de olhos e boca
    # (ver jacobian_audit.py / relatorio).
    "smile_discreet": {
        "mouth_corner_L": (-10, -20), "mouth_corner_R": (10, -20),
        "upper_lip_top_L": (-4, -9), "upper_lip_top_R": (4, -9),
        "upper_lip_top_C": (0, -5),
        "lower_lip_L": (-3, -7), "lower_lip_R": (3, -7),
        "mustache_tip_L": (-2.2, -3.3), "mustache_tip_R": (2.2, -3.3),
        "mustache_top_C": (0, -1.1),
        "eye_L_lower1": (0, -3), "eye_R_lower1": (0, -3),
        "cheek_L": (-2, -6), "cheek_R": (2, -6),
    },
}


def displacement_field_bbox(pose_disp: dict[str, tuple[float, float]]):
    """Identico a rig.displacement_field_bbox, mas usando CONTROL_POINTS
    estendido (com bochechas) desta V02."""
    x0, y0, x1, y1 = BBOX
    names = list(CONTROL_POINTS.keys())
    base = np.array([CONTROL_POINTS[n] for n in names], dtype=np.float64)
    disp = np.array([pose_disp.get(n, (0.0, 0.0)) for n in names], dtype=np.float64)
    dst = base + disp
    inv_disp = -disp
    w_x, a_x = rig._tps_solve(dst, inv_disp[:, 0])
    w_y, a_y = rig._tps_solve(dst, inv_disp[:, 1])
    xs = np.arange(x0, x1, dtype=np.float64)
    ys = np.arange(y0, y1, dtype=np.float64)
    X, Y = np.meshgrid(xs, ys)
    inv_dx = rig._tps_eval(X, Y, dst, w_x, a_x)
    inv_dy = rig._tps_eval(X, Y, dst, w_y, a_y)
    return (X + inv_dx).astype(np.float32), (Y + inv_dy).astype(np.float32)


def build_combined_mask_bbox():
    return rig.build_combined_mask_bbox()


def render_pose(base_img: np.ndarray, pose_disp: dict[str, tuple[float, float]],
                 combined_mask_bbox: np.ndarray) -> np.ndarray:
    """Igual a rig.render_pose, mas usando o campo de deslocamento desta V02
    (control points com bochechas)."""
    x0, y0, x1, y1 = BBOX
    bbox_src = base_img[y0:y1, x0:x1]
    if not pose_disp:
        return base_img.copy()
    map_x, map_y = displacement_field_bbox(pose_disp)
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


lerp_pose = rig.lerp_pose
smoothstep = rig.smoothstep
apply_head_rigid = rig.apply_head_rigid

# ---------------------------------------------------------------------------
# Fechamento total via arte local aprovada (EYE-V01, estado "04 FECHADOS"),
# nao por warp. Recortes e parametros de alinhamento calibrados
# visualmente nesta sessao (scratchpad/tune_closed_eye*.py) e congelados
# aqui para reprodutibilidade.
# ---------------------------------------------------------------------------
EYE_V01_PATH = "references/private/filipe/updates/teste_a_v02/REI-CH-001-EYE-V01.png"

# Recortes em coordenadas absolutas de EYE-V01 (linha "04 FECHADOS"), restritos
# a pele abaixo das sobrancelhas (para nao importar pelos de sobrancelha da
# outra prancha) ate a bochecha.
_CROP_L = (470, 756, 910, 878)
_CROP_R = (1000, 760, 1420, 880)

# Correspondencia de 2 pontos-ancora por olho: cantos externo/interno (eixo X)
# e prega superior / fundo do cilio (eixo Y), entre EYE-V01 (abs) e COR-V01
# (pontos de controle do proprio rig). Ver analise visual desta sessao.
_ANCHOR_L = dict(src_x=(592, 788), src_y=(770, 836),
                  dst_x=(CONTROL_POINTS["eye_L_outer"][0], CONTROL_POINTS["eye_L_inner"][0]),
                  dst_y=(CONTROL_POINTS["eye_L_upper2"][1], CONTROL_POINTS["eye_L_lower1"][1]))
_ANCHOR_R = dict(src_x=(1090, 1290), src_y=(773, 838),
                  dst_x=(CONTROL_POINTS["eye_R_inner"][0], CONTROL_POINTS["eye_R_outer"][0]),
                  dst_y=(CONTROL_POINTS["eye_R_upper1"][1], CONTROL_POINTS["eye_R_lower1"][1]))


def _affine_params(anchor):
    sx0, sx1 = anchor["src_x"]
    sy0, sy1 = anchor["src_y"]
    dx0, dx1 = anchor["dst_x"]
    dy0, dy1 = anchor["dst_y"]
    sx = (dx1 - dx0) / (sx1 - sx0)
    sy = (dy1 - dy0) / (sy1 - sy0)
    tx = dx0 - sx0 * sx
    ty = dy0 - sy0 * sy
    return sx, sy, tx, ty


def _build_eye_patch(eye_v01_bgr, crop_box, anchor, shrink=0.88):
    sx, sy, tx, ty = _affine_params(anchor)
    cx0, cy0, cx1, cy1 = crop_box
    patch = eye_v01_bgr[cy0:cy1, cx0:cx1]
    new_w = max(1, int(round((cx1 - cx0) * sx)))
    new_h = max(1, int(round((cy1 - cy0) * sy)))
    patch_rs = cv2.resize(patch, (new_w, new_h), interpolation=cv2.INTER_LANCZOS4)
    px = int(round(cx0 * sx + tx))
    py = int(round(cy0 * sy + ty))
    mask = np.zeros((new_h, new_w), dtype=np.uint8)
    inset_x = int(new_w * (1 - shrink) / 2)
    inset_y = int(new_h * (1 - shrink) / 2)
    cv2.rectangle(mask, (inset_x, inset_y), (new_w - inset_x, new_h - inset_y), 255, -1)
    mask = cv2.GaussianBlur(mask, (15, 15), 6)
    center = (px + new_w // 2, py + new_h // 2)
    return patch_rs, mask, center


_eye_v01_cache = None


def _load_eye_v01():
    global _eye_v01_cache
    if _eye_v01_cache is None:
        _eye_v01_cache = cv2.imread(EYE_V01_PATH, cv2.IMREAD_COLOR)
        if _eye_v01_cache is None:
            raise FileNotFoundError(EYE_V01_PATH)
    return _eye_v01_cache


def render_closed_eyes_overlay(base_bgr: np.ndarray) -> np.ndarray:
    """Retorna uma copia de base_bgr com AMBOS os olhos totalmente fechados,
    usando o recorte local da palpebra fechada de EYE-V01 (so a prega/cilio,
    nao o olho nem o rosto inteiro) composto com cv2.seamlessClone
    (NORMAL_CLONE - unico modo sem vazamento de cor da iris nos testes
    desta sessao)."""
    eyev01 = _load_eye_v01()
    patch_l, mask_l, center_l = _build_eye_patch(eyev01, _CROP_L, _ANCHOR_L)
    patch_r, mask_r, center_r = _build_eye_patch(eyev01, _CROP_R, _ANCHOR_R)
    out = base_bgr.copy()
    out = cv2.seamlessClone(patch_l, out, mask_l, center_l, cv2.NORMAL_CLONE)
    out = cv2.seamlessClone(patch_r, out, mask_r, center_r, cv2.NORMAL_CLONE)
    return out


def crossfade(img_a: np.ndarray, img_b: np.ndarray, alpha: float) -> np.ndarray:
    """Mistura linear de pixels entre dois quadros ja renderizados (usado
    para ocluir/revelar progressivamente entre a pose 'quase fechada' por
    warp e a sobreposicao de fechamento total por arte, em vez de um corte
    seco ou de mais warp agressivo)."""
    alpha = max(0.0, min(1.0, alpha))
    out = img_a.astype(np.float32) * (1 - alpha) + img_b.astype(np.float32) * alpha
    return np.clip(out, 0, 255).astype(np.uint8)
