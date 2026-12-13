#!/usr/bin/env python3
"""Gerador da apresentacao academica de Defesa de Projeto de Monografia (TCC 1) — v3.

Versao reformulada apos a Devolutiva da apresentacao previa (Prof. Dr. Wagner Ferreira de Barros,
11/12/2026): slides mais limpos, fontes maiores, pontes conceituais na Fundamentacao, explicacao de
AABB/NavMesh/A*, mapa macro da arquitetura com "efeito lupa" (minimapa por etapa) e fluxograma da
verificacao algoritmica. Reaproveita os PNGs 300 DPI de `apresentacao/assets/` sem modifica-los e gera
`apresentacao/Defesa_TCC1_Gustavo.pptx` (sincronizado em `Slides/`) com 21 slides principais (26,0 min)
+ 6 apendices, em tema claro compativel com Google Slides.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple, Union

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt


# ---------------------------------------------------------------------------
# CAMINHOS DO PROJETO
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
ASSETS_DIR = SCRIPT_DIR / "assets"
PDF_PATH = PROJECT_ROOT.parent / "TCC_Gustavo_Titulação_Corrigida.pdf"
ORIG_FIG_DIR = PROJECT_ROOT / "Modelo IFNGM" / "figuras"
OUTPUT_PPTX = SCRIPT_DIR / "Defesa_TCC1_Gustavo.pptx"
SLIDES_COPY_PPTX = PROJECT_ROOT / "Slides" / "Defesa_TCC1_Gustavo.pptx"


# ---------------------------------------------------------------------------
# PALETA DE CORES (TEMA CLARO — COMPATIVEL COM GOOGLE SLIDES)
# ---------------------------------------------------------------------------
C_BG = RGBColor(0xFF, 0xFF, 0xFF)          # #FFFFFF
C_SURFACE = RGBColor(0xF8, 0xFA, 0xFC)     # #F8FAFC
C_TEXT = RGBColor(0x0F, 0x17, 0x2A)        # #0F172A
C_MUTED = RGBColor(0x47, 0x55, 0x69)       # #475569
C_PRIMARY = RGBColor(0x1E, 0x3A, 0x8A)     # #1E3A8A
C_SECONDARY = RGBColor(0x25, 0x63, 0xEB)   # #2563EB
C_TEAL = RGBColor(0x0F, 0x76, 0x6E)        # #0F766E
C_GREEN = RGBColor(0x04, 0x78, 0x57)       # #047857
C_RED = RGBColor(0xB9, 0x1C, 0x1C)         # #B91C1C
C_AMBER = RGBColor(0xB4, 0x53, 0x09)       # #B45309
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)      # #CBD5E1
C_BORDER_SUB = RGBColor(0xE2, 0xE8, 0xF0)  # #E2E8F0
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)

C_TINT_BLUE = RGBColor(0xEF, 0xF6, 0xFF)   # #EFF6FF
C_TINT_GREEN = RGBColor(0xEC, 0xFD, 0xF5)  # #ECFDF5
C_TINT_RED = RGBColor(0xFE, 0xF2, 0xF2)    # #FEF2F2
C_TINT_AMBER = RGBColor(0xFF, 0xFB, 0xEB)  # #FFFBEB
C_TINT_TEAL = RGBColor(0xF0, 0xFD, 0xFA)   # #F0FDFA

FONT_SANS = "Arial"
FONT_MONO = "Courier New"

SLIDE_W = 13.333
SLIDE_H = 7.500

FOOTER_TEXT = "Defesa de Projeto (TCC 1) · Gustavo Rafael Nunes Durães · IFNMG Montes Claros"


# ---------------------------------------------------------------------------
# PREPARACAO DOS ASSETS EM 300 DPI
# ---------------------------------------------------------------------------
def prepare_assets() -> Dict[str, Dict[str, object]]:
    """Reaproveita integralmente os 14 PNGs ja prontos em `apresentacao/assets/`."""
    if not ASSETS_DIR.exists():
        raise FileNotFoundError(f"Diretorio de assets nao encontrado: {ASSETS_DIR}")

    asset_names = [
        "fig_1_1_contextualizacao.png",
        "fig_1_2_inconsistencias.png",
        "fig_1_3_ideia_solucao.png",
        "fig_2_1_tres_niveis.png",
        "fig_2_3_triplice_dissociacao.png",
        "fig_3_4a_falhas_3d.png",
        "fig_3_6_xu_verbrugge_multiandar.png",
        "fig_4_1_metodo_pesquisa.png",
        "fig_4_2_arquitetura_hibrida.png",
        "fig_4_3_fluxo_representacoes.png",
        "fig_4_4_taxonomia_b2.png",
        "fig_4_5_anatomia_prefabs.png",
        "fig_4_6_passo_a_passo_c1.png",
        "fig_4_7_auditoria_c2.png",
    ]
    manifest: Dict[str, Dict[str, object]] = {}
    for fname in asset_names:
        fpath = ASSETS_DIR / fname
        if not fpath.exists():
            raise FileNotFoundError(f"Asset obrigatorio ausente em assets/: {fpath}")
        with Image.open(fpath) as im:
            manifest[fname] = {
                "path": fpath,
                "source": "Reaproveitada (assets/ — inalterada)",
                "size": im.size,
            }
    return manifest


# ---------------------------------------------------------------------------
# PARSER SEGURO BASEADO EM TAGS (<b>, <i>, <code>, <sub>, <sup>)
# Imune a asteriscos em `A*` e underscores em identificadores JSON/GDScript.
# ---------------------------------------------------------------------------
_TAG_RE = re.compile(r"<(b|i|code|sub|sup)>(.*?)</\1>", re.DOTALL)


def _emit_runs(
    p,
    text: str,
    font_size: float,
    color: RGBColor,
    font_name: str = FONT_SANS,
    bold: bool = False,
    italic: bool = False,
    baseline: Optional[str] = None,
) -> None:
    """Emite runs aninhados para tags inline sem conflito com `*` ou `_` literais."""
    pos = 0
    for m in _TAG_RE.finditer(text):
        if m.start() > pos:
            _add_plain_run(
                p, text[pos:m.start()], font_size, color, font_name, bold, italic, baseline
            )
        tag, inner = m.group(1), m.group(2)
        if tag == "b":
            _emit_runs(p, inner, font_size, color, font_name, True, italic, baseline)
        elif tag == "i":
            _emit_runs(p, inner, font_size, color, font_name, bold, True, baseline)
        elif tag == "code":
            code_col = C_PRIMARY if color == C_TEXT else color
            _emit_runs(
                p, inner, max(9.5, font_size - 0.5), code_col, FONT_MONO, bold, False, baseline
            )
        elif tag == "sub":
            _emit_runs(p, inner, font_size, color, font_name, bold, italic, "-25000")
        elif tag == "sup":
            _emit_runs(p, inner, font_size, color, font_name, bold, italic, "30000")
        pos = m.end()
    if pos < len(text):
        _add_plain_run(p, text[pos:], font_size, color, font_name, bold, italic, baseline)


def _add_plain_run(
    p,
    txt: str,
    font_size: float,
    color: RGBColor,
    font_name: str,
    bold: bool,
    italic: bool,
    baseline: Optional[str],
) -> None:
    if not txt:
        return
    r = p.add_run()
    r.text = txt
    r.font.name = font_name
    r.font.size = Pt(font_size)
    r.font.color.rgb = color
    r.font.bold = bold
    r.font.italic = italic
    if baseline is not None:
        rPr = r._r.get_or_add_rPr()
        rPr.set("baseline", baseline)


def fill_text_frame(
    tf,
    paragraphs: Sequence[str],
    font_size: float = 14.0,
    color: RGBColor = C_TEXT,
    font_name: str = FONT_SANS,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    line_spacing: float = 1.15,
    space_after: float = 4.0,
    bold_all: bool = False,
) -> None:
    """Preenche um TextFrame com paragrafos ricos formatados com seguranca."""
    tf.word_wrap = True
    for idx, line in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after if idx < len(paragraphs) - 1 else 0)
        _emit_runs(p, line, font_size, color, font_name, bold=bold_all)


# ---------------------------------------------------------------------------
# PRIMITIVAS DE LAYOUT E COMPONENTES NATIVOS
# ---------------------------------------------------------------------------
def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def disable_shadow(shp) -> None:
    """Desativa sombras de tema padrao para renderizacao limpa no LibreOffice e Google Slides."""
    shp.shadow.inherit = False
    spPr = shp._element.spPr
    old = spPr.find(qn("a:effectLst"))
    if old is not None:
        spPr.remove(old)
    spPr.append(parse_xml('<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>'))
    style = shp._element.find(qn("p:style"))
    if style is not None:
        eff_ref = style.find(qn("a:effectRef"))
        if eff_ref is not None:
            eff_ref.set("idx", "0")


def add_rect(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill_color: Optional[RGBColor] = None,
    border_color: Optional[RGBColor] = None,
    border_pt: float = 0.75,
    rounded: bool = False,
    radius: float = 0.04,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill_color is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    else:
        shp.fill.background()
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    disable_shadow(shp)
    return shp


def add_textbox(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    lines: Sequence[str],
    font_size: float = 14.0,
    color: RGBColor = C_TEXT,
    font_name: str = FONT_SANS,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.15,
    space_after: float = 4.0,
    bold_all: bool = False,
    margin_lr: float = 0.04,
    margin_tb: float = 0.03,
):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin_lr)
    tf.margin_right = Inches(margin_lr)
    tf.margin_top = Inches(margin_tb)
    tf.margin_bottom = Inches(margin_tb)
    fill_text_frame(
        tf, lines, font_size=font_size, color=color, font_name=font_name,
        align=align, line_spacing=line_spacing, space_after=space_after, bold_all=bold_all
    )
    return tb


def add_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    title: Optional[str],
    lines: Sequence[str],
    fill_color: RGBColor = C_SURFACE,
    border_color: RGBColor = C_BORDER,
    accent_color: Optional[RGBColor] = C_PRIMARY,
    title_color: Optional[RGBColor] = None,
    title_size: float = 14.5,
    body_size: float = 14.0,
    line_spacing: float = 1.15,
    space_after: float = 4.0,
    top_bar: bool = False,
) -> None:
    """Cria card unificando titulo e corpo no mesmo TextFrame (impede sobreposicao se o titulo quebrar)."""
    add_rect(
        slide, x, y, w, h, fill_color=fill_color, border_color=border_color,
        border_pt=0.85, rounded=True, radius=0.03
    )
    left_pad = 0.14
    top_pad = 0.10
    if accent_color is not None:
        if top_bar:
            add_rect(slide, x + 0.01, y + 0.01, w - 0.02, 0.07, fill_color=accent_color)
            top_pad = 0.14
        else:
            add_rect(slide, x + 0.02, y + 0.08, 0.07, h - 0.16, fill_color=accent_color)
            left_pad = 0.17

    tc = title_color or (accent_color if accent_color else C_PRIMARY)
    tb = slide.shapes.add_textbox(
        Inches(x + left_pad), Inches(y + top_pad),
        Inches(w - left_pad - 0.11), Inches(max(0.30, h - top_pad - 0.08))
    )
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.02)

    p_idx = 0
    if title:
        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.LEFT
        p0.line_spacing = 1.10
        p0.space_after = Pt(5.0 if lines else 0.0)
        _emit_runs(p0, f"<b>{title}</b>", title_size, tc, FONT_SANS)
        p_idx = 1

    for li, line in enumerate(lines):
        p = tf.paragraphs[0] if p_idx == 0 else tf.add_paragraph()
        p_idx += 1
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after if li < len(lines) - 1 else 0.0)
        _emit_runs(p, line, body_size, C_TEXT, FONT_SANS)


def add_chrome(
    slide,
    slide_num: Union[int, str],
    kicker: str,
    title: str,
    block_label: str,
) -> None:
    """Aplica cabecalho e rodape consistentes nos slides principais e apendices."""
    set_slide_bg(slide, C_BG)
    add_rect(slide, 0.0, 0.0, SLIDE_W, 0.06, fill_color=C_PRIMARY)
    add_textbox(
        slide, 0.60, 0.14, 8.00, 0.24,
        [f"<b>{kicker.upper()}</b>"], font_size=11.0, color=C_SECONDARY, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        slide, 8.70, 0.14, 4.03, 0.24,
        [block_label], font_size=10.0, color=C_MUTED, align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        slide, 0.60, 0.38, 12.13, 0.48,
        [f"<b>{title}</b>"], font_size=26.0, color=C_PRIMARY, margin_lr=0.0, margin_tb=0.0
    )
    add_rect(slide, 0.60, 0.92, 12.13, 0.015, fill_color=C_BORDER_SUB)

    add_rect(slide, 0.60, 6.98, 12.13, 0.015, fill_color=C_BORDER_SUB)
    add_textbox(
        slide, 0.60, 7.04, 10.00, 0.28,
        [FOOTER_TEXT], font_size=10.0, color=C_MUTED, margin_lr=0.0, margin_tb=0.0
    )
    page_tag = f"{slide_num} / 21" if isinstance(slide_num, int) else slide_num
    add_textbox(
        slide, 10.80, 7.04, 1.93, 0.28,
        [f"<b>{page_tag}</b>"], font_size=10.0, color=C_PRIMARY, align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0
    )


def add_image_fit(
    slide,
    img_path: Path,
    x: float,
    y: float,
    w: float,
    h: float,
    frame: bool = True,
    pad: float = 0.04,
) -> Tuple[float, float, float, float]:
    """Insere imagem mantendo exatamente o aspect ratio dentro de (x, y, w, h)."""
    with Image.open(img_path) as im:
        px_w, px_h = im.size
    avail_w = max(0.1, w - 2 * pad)
    avail_h = max(0.1, h - 2 * pad)
    scale = min(avail_w / px_w, avail_h / px_h)
    fit_w = px_w * scale
    fit_h = px_h * scale
    left = x + (w - fit_w) / 2.0
    top = y + (h - fit_h) / 2.0
    if frame:
        add_rect(slide, x, y, w, h, fill_color=C_WHITE, border_color=C_BORDER_SUB, border_pt=0.75, rounded=True, radius=0.02)
    slide.shapes.add_picture(str(img_path), Inches(left), Inches(top), width=Inches(fit_w), height=Inches(fit_h))
    return (left, top, fit_w, fit_h)


def set_cell_border(cell, color_hex: str = "CBD5E1", width_emu: int = 6350) -> None:
    """Define bordas finas e compativeis com Google Slides/LibreOffice em celulas de tabela."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        old = tcPr.find(qn(tag))
        if old is not None:
            tcPr.remove(old)
        ln = parse_xml(
            f'<{tag} xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" w="{width_emu}" cap="flat" cmpd="sng" algn="ctr">'
            f'<a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill>'
            f'</{tag}>'
        )
        tcPr.append(ln)


def style_cell(
    cell,
    lines: Sequence[str],
    font_size: float = 11.0,
    color: RGBColor = C_TEXT,
    fill_color: Optional[RGBColor] = None,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.MIDDLE,
    bold_all: bool = False,
    border_hex: str = "CBD5E1",
    margin_lr: float = 0.06,
    margin_tb: float = 0.04,
) -> None:
    if fill_color is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill_color
    cell.vertical_anchor = valign
    cell.margin_left = Inches(margin_lr)
    cell.margin_right = Inches(margin_lr)
    cell.margin_top = Inches(margin_tb)
    cell.margin_bottom = Inches(margin_tb)
    set_cell_border(cell, color_hex=border_hex)
    tf = cell.text_frame
    tf.clear()
    fill_text_frame(
        tf, lines, font_size=font_size, color=color, align=align,
        line_spacing=1.10, space_after=1.5, bold_all=bold_all
    )


def _fmt_minutes(minutes: float) -> str:
    if int(round(minutes * 100)) % 10 != 0:
        return f"{minutes:.2f}".replace(".", ",")
    return f"{minutes:.1f}".replace(".", ",")


def set_notes(
    slide,
    slide_minutes: Optional[float],
    time_tracker: List[float],
    note_text: str = "",
) -> None:
    """Registra apenas uma linha curta com o tempo-alvo (ou nota de Apendice)."""
    if slide_minutes is None:
        slide.notes_slide.notes_text_frame.text = note_text or "Apêndice — material de apoio para arguição da banca"
        return
    time_tracker.append(slide_minutes)
    slide.notes_slide.notes_text_frame.text = f"Tempo estimado: {_fmt_minutes(slide_minutes)} min"


def blank_slide(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


# ---------------------------------------------------------------------------
# CONSTRUTORES DOS 25 SLIDES
# ---------------------------------------------------------------------------
def build_slide_01(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    set_slide_bg(s, C_BG)
    add_rect(s, 0.0, 0.0, 0.34, SLIDE_H, fill_color=C_PRIMARY)
    add_rect(s, 0.34, 0.0, 0.09, SLIDE_H, fill_color=C_SECONDARY)

    add_rect(s, 10.35, 0.0, 2.983, SLIDE_H, fill_color=C_SURFACE)
    add_rect(s, 10.35, 0.0, 0.02, SLIDE_H, fill_color=C_BORDER_SUB)
    for gx, gy, gw, gh, fc, bc in [
        (10.80, 1.05, 1.05, 1.05, C_TINT_BLUE, C_BORDER),
        (11.85, 1.05, 1.05, 1.05, C_WHITE, C_BORDER),
        (10.80, 2.10, 1.05, 1.05, C_WHITE, C_BORDER),
        (11.85, 2.10, 1.05, 1.05, C_TINT_GREEN, C_GREEN),
        (10.80, 3.15, 2.10, 1.05, C_TINT_BLUE, C_SECONDARY),
        (10.80, 4.20, 1.05, 1.05, C_TINT_AMBER, C_AMBER),
        (11.85, 4.20, 1.05, 1.05, C_WHITE, C_BORDER),
        (10.80, 5.25, 1.05, 1.05, C_WHITE, C_BORDER),
        (11.85, 5.25, 1.05, 1.05, C_TINT_BLUE, C_BORDER),
    ]:
        add_rect(s, gx, gy, gw, gh, fill_color=fc, border_color=bc, border_pt=0.8)

    add_rect(s, 0.90, 0.85, 8.95, 0.42, fill_color=C_TINT_BLUE, border_color=C_BORDER, border_pt=0.8, rounded=True, radius=0.15)
    add_textbox(
        s, 1.05, 0.90, 8.65, 0.32,
        ["<b>INSTITUTO FEDERAL DO NORTE DE MINAS GERAIS (IFNMG) · CAMPUS MONTES CLAROS</b>"],
        font_size=11.0, color=C_PRIMARY, valign=MSO_ANCHOR.MIDDLE, margin_lr=0.0, margin_tb=0.0
    )

    add_textbox(
        s, 0.90, 1.52, 8.95, 0.36,
        ["<b>PROJETO DE MONOGRAFIA (TCC 1)</b>"],
        font_size=14.0, color=C_TEAL, margin_lr=0.0, margin_tb=0.0
    )

    add_textbox(
        s, 0.90, 2.00, 9.05, 2.05,
        ["<b>Geração de <i>Layouts</i> de Fases 3D Assistida por Modelos de Linguagem de Grande Porte</b>"],
        font_size=30.0, color=C_PRIMARY, line_spacing=1.18, margin_lr=0.0, margin_tb=0.0
    )

    add_rect(s, 0.90, 4.18, 3.00, 0.05, fill_color=C_SECONDARY)

    add_card(
        s, 0.90, 4.48, 8.95, 2.18, None,
        [
            "<b>Autor:</b> Gustavo Rafael Nunes Durães",
            "<b>Orientador:</b> Prof. Dr. Wagner Ferreira de Barros",
            "<b>Curso:</b> Bacharelado em Ciência da Computação",
            "<b>Local e Data:</b> Montes Claros – MG · Dezembro de 2026",
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_PRIMARY,
        body_size=14.5, line_spacing=1.22, space_after=6.0
    )

    set_notes(s, 0.5, times)



# ---------------------------------------------------------------------------
# HELPERS VISUAIS ADICIONAIS (v3 — devolutiva da apresentacao previa)
# ---------------------------------------------------------------------------
C_SOFT_NODE = RGBColor(0xF1, 0xF5, 0xF9)   # #F1F5F9
C_SOFT_TEXT = RGBColor(0x64, 0x74, 0x8B)   # #64748B
C_HERO_LABEL = RGBColor(0x93, 0xC5, 0xFD)  # #93C5FD
C_NAV_FILL = RGBColor(0x99, 0xF6, 0xE4)    # #99F6E4
C_WALL = RGBColor(0x47, 0x55, 0x69)        # #475569
C_OVERLAP = RGBColor(0xFC, 0xA5, 0xA5)     # #FCA5A5

NBSP = "\u00a0"
TSCN = f"Cena{NBSP}.tscn"

Item = Union[str, Tuple[str, float, RGBColor]]


def add_mixed_textbox(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[Item],
    default_size: float = 15.0,
    default_color: RGBColor = C_TEXT,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.12,
    space_after: float = 3.0,
    font_name: str = FONT_SANS,
):
    """Caixa de texto com paragrafos de tamanhos/cores distintos (titulo + corpo)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = Inches(0.0)
    tf.margin_top = tf.margin_bottom = Inches(0.0)
    for idx, it in enumerate(items):
        if isinstance(it, str):
            txt, size, col = it, default_size, default_color
        else:
            txt, size, col = it
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after if idx < len(items) - 1 else 0.0)
        _emit_runs(p, txt, size, col, font_name)
    return tb


def add_shape_generic(slide, shape_type, x, y, w, h, fill_color=None, border_color=None, border_pt=1.0):
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill_color is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    else:
        shp.fill.background()
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    disable_shadow(shp)
    return shp


def add_box(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[Item],
    fill_color: Optional[RGBColor] = C_WHITE,
    border_color: Optional[RGBColor] = C_BORDER,
    default_size: float = 15.0,
    default_color: RGBColor = C_TEXT,
    border_pt: float = 1.25,
    dash: bool = False,
    align: PP_ALIGN = PP_ALIGN.CENTER,
    valign: MSO_ANCHOR = MSO_ANCHOR.MIDDLE,
    pad: float = 0.08,
    radius: float = 0.08,
    rounded: bool = True,
    line_spacing: float = 1.10,
    space_after: float = 2.0,
):
    """Retangulo (arredondado) com texto centralizado por cima."""
    shp = add_rect(
        slide, x, y, w, h, fill_color=fill_color, border_color=border_color,
        border_pt=border_pt, rounded=rounded, radius=radius
    )
    if dash and border_color is not None:
        shp.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    if items:
        add_mixed_textbox(
            slide, x + pad, y + 0.03, max(0.1, w - 2 * pad), max(0.1, h - 0.06), items,
            default_size=default_size, default_color=default_color, align=align, valign=valign,
            line_spacing=line_spacing, space_after=space_after
        )
    return shp


def add_arrow(slide, x: float, y: float, w: float, h: float, color: RGBColor = C_PRIMARY, direction: str = "right"):
    shape_map = {
        "right": MSO_SHAPE.RIGHT_ARROW,
        "left": MSO_SHAPE.LEFT_ARROW,
        "down": MSO_SHAPE.DOWN_ARROW,
        "up": MSO_SHAPE.UP_ARROW,
    }
    return add_shape_generic(slide, shape_map[direction], x, y, w, h, fill_color=color)


def add_line(slide, x1, y1, x2, y2, color: RGBColor = C_PRIMARY, width_pt: float = 2.0, dash: bool = False):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = color
    conn.line.width = Pt(width_pt)
    if dash:
        conn.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    disable_shadow(conn)
    return conn


def add_pill(slide, x, y, w, h, text, fill_color, text_color, border_color=None, font_size=11.5):
    return add_box(
        slide, x, y, w, h, [(f"<b>{text}</b>", font_size, text_color)],
        fill_color=fill_color, border_color=border_color, border_pt=1.0, radius=0.30, pad=0.06
    )


def add_band(
    slide, x, y, w, h, items: Sequence[Item], fill_color: RGBColor, accent_color: RGBColor,
    font_size: float = 16.0, text_color: RGBColor = C_TEXT, align: PP_ALIGN = PP_ALIGN.LEFT,
):
    """Faixa de destaque com barra lateral de acento e texto centralizado verticalmente."""
    add_rect(slide, x, y, w, h, fill_color=fill_color, border_color=accent_color, border_pt=1.0, rounded=True, radius=0.06)
    add_rect(slide, x + 0.03, y + 0.10, 0.08, h - 0.20, fill_color=accent_color)
    add_mixed_textbox(
        slide, x + 0.28, y + 0.06, w - 0.45, h - 0.12, items, default_size=font_size,
        default_color=text_color, align=align, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.12, space_after=2.0
    )


def add_hero(slide, x, y, w, h, label: str, text: str, font_size: float = 19.0):
    """Faixa-heroi azul-marinho (questao central / objetivo geral)."""
    add_rect(slide, x, y, w, h, fill_color=C_PRIMARY, rounded=True, radius=0.05)
    add_rect(slide, x, y, 0.12, h, fill_color=C_SECONDARY)
    add_mixed_textbox(
        slide, x + 0.40, y + 0.16, w - 0.70, h - 0.28,
        [(f"<b>{label}</b>", 11.5, C_HERO_LABEL), (text, font_size, C_WHITE)],
        valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15, space_after=6.0
    )


# Minimapa do "Efeito Lupa" (mesma ordem do mapa macro do Slide 12)
ARCH_STAGES = [
    ("pedido", "Pedido", None),
    ("A", "A · LLM", C_SECONDARY),
    ("B", "B · Validação", C_AMBER),
    ("C1", "C1 · 3D Modular", C_TEAL),
    ("C2", "C2 · NavMesh + A*", C_GREEN),
    ("saida", TSCN, None),
]


def add_arch_minimap(slide, active: str, panel_title: str) -> RGBColor:
    """Desenha o minimapa (todo) com a etapa ativa destacada e o painel ampliado (lupa)."""
    n = len(ARCH_STAGES)
    x0, total, nw = 0.60, 12.13, 1.78
    gap = (total - n * nw) / (n - 1)
    y, h = 0.98, 0.50
    active_col = C_PRIMARY
    for i, (key, label, col) in enumerate(ARCH_STAGES):
        nx = x0 + i * (nw + gap)
        if key == active and col is not None:
            active_col = col
            add_box(slide, nx, y, nw, h, [(f"<b>{label}</b>", 11.5, C_WHITE)],
                    fill_color=col, border_color=col, border_pt=1.5, radius=0.25, pad=0.04)
            add_shape_generic(slide, MSO_SHAPE.FLOWCHART_MERGE, nx + nw / 2 - 0.16, y + h + 0.03, 0.32, 0.18, fill_color=col)
        else:
            add_box(slide, nx, y, nw, h, [(label, 11.0, C_SOFT_TEXT)],
                    fill_color=C_SOFT_NODE, border_color=C_BORDER, border_pt=0.75, radius=0.25, pad=0.04)
        if i < n - 1:
            add_arrow(slide, nx + nw + gap / 2 - 0.09, y + h / 2 - 0.08, 0.18, 0.16, color=C_BORDER)

    add_rect(slide, 0.60, 1.72, 12.13, 5.12, fill_color=C_WHITE, border_color=active_col, border_pt=1.75, rounded=True, radius=0.02)
    label = f"LUPA · {panel_title}"
    add_pill(slide, 0.82, 1.84, 0.40 + 0.088 * len(label), 0.32, label, fill_color=active_col, text_color=C_WHITE, font_size=11.0)
    return active_col


def add_caption(slide, x, y, w, text: str) -> None:
    add_textbox(slide, x, y, w, 0.28, [text], font_size=10.5, color=C_MUTED, margin_lr=0.02, margin_tb=0.0)


# ---------------------------------------------------------------------------
# BLOCO 1 — CONTEXTUALIZACAO
# ---------------------------------------------------------------------------
def build_slide_02(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 2, "Bloco 1 · Contextualização", "O Desafio do Level Design 3D", "Contextualização (1/1)")

    add_image_fit(s, assets["fig_1_1_contextualizacao.png"]["path"], 0.60, 1.55, 7.75, 3.45)
    add_caption(
        s, 0.60, 5.06, 7.75,
        "<b>Fig. 1.1:</b> (a) Ambiente 3D multi-salas (Hammer/L4D2) e (b) partição BSP sem regras de missão. "
        "<i>Fonte: Xu &amp; Verbrugge (2025b); Shaker et al. (2016).</i>".replace("&amp;", "&")
    )

    cards = [
        ("Level Design 3D", "Exige coerência <b>lógica</b> (missão) e <b>física</b> (espaço 3D)", C_PRIMARY, C_TINT_BLUE),
        ("PCG Clássica", "Garante estrutura, mas usa <b>regras rígidas e manuais</b>", C_AMBER, C_TINT_AMBER),
        ("LLMs em Jogos", "Controle por <b>linguagem natural</b>, mas <b>sem garantias 3D</b>", C_TEAL, C_TINT_TEAL),
    ]
    for i, (t, body, acc, bg) in enumerate(cards):
        add_card(
            s, 8.55, 1.10 + i * 1.86, 4.18, 1.66, t, [body],
            fill_color=bg, border_color=acc, accent_color=acc,
            title_size=17.0, body_size=15.5, line_spacing=1.18, space_after=4.0
        )

    set_notes(s, 2.0, times)


# ---------------------------------------------------------------------------
# BLOCO 2 — PROBLEMA E IDEIA DA SOLUCAO
# ---------------------------------------------------------------------------
def _problem_card_frame(s, cx: float, accent: RGBColor, title: str, body: str) -> Tuple[float, float]:
    add_rect(s, cx, 1.12, 3.88, 4.30, fill_color=C_SURFACE, border_color=accent, border_pt=1.2, rounded=True, radius=0.03)
    add_rect(s, cx + 0.02, 1.14, 3.84, 0.08, fill_color=accent)
    add_rect(s, cx + 0.15, 1.34, 3.58, 2.05, fill_color=C_WHITE, border_color=C_BORDER_SUB, border_pt=0.75, rounded=True, radius=0.03)
    add_mixed_textbox(
        s, cx + 0.22, 3.55, 3.44, 1.75,
        [(f"<b>{title}</b>", 18.0, accent), (body, 15.5, C_TEXT)],
        line_spacing=1.15, space_after=6.0
    )
    return cx + 0.15, 1.34


def build_slide_03(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 3, "Bloco 2 · Problema de Pesquisa", "O Problema: Falta de Ancoragem Espacial em ℝ³", "Problema e Solução (1/2)")

    xs = [0.60, 4.725, 8.85]

    # Card 1 — Colisao 3D (clipping)
    dx, dy = _problem_card_frame(s, xs[0], C_RED, "1. Colisão 3D (Clipping)", "Salas sobrepostas e conectores desalinhados")
    add_rect(s, dx + 0.35, dy + 0.62, 1.65, 1.15, fill_color=C_TINT_BLUE, border_color=C_SECONDARY, border_pt=1.5)
    sb = add_rect(s, dx + 1.45, dy + 0.28, 1.80, 1.10, fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.5)
    sb.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    add_box(s, dx + 1.45, dy + 0.62, 0.55, 0.76, [("<b>✗</b>", 18.0, C_RED)],
            fill_color=C_OVERLAP, border_color=C_RED, border_pt=1.0, rounded=False, pad=0.0)
    add_textbox(s, dx + 0.42, dy + 1.38, 1.0, 0.32, ["<b>Sala A</b>"], font_size=12.5, color=C_SECONDARY, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, dx + 2.18, dy + 0.36, 1.0, 0.32, ["<b>Sala B</b>"], font_size=12.5, color=C_RED, margin_lr=0.0, margin_tb=0.0)

    # Card 2 — NavMesh obstruida
    dx, dy = _problem_card_frame(s, xs[1], C_AMBER, "2. NavMesh Obstruída", "Sem colisão, mas a passagem fica bloqueada ao agente")
    add_box(s, dx + 0.15, dy + 0.50, 0.95, 0.95, [("<b>Início</b>", 12.0, C_GREEN)], fill_color=C_TINT_GREEN, border_color=C_GREEN, border_pt=1.5, pad=0.03)
    add_rect(s, dx + 1.10, dy + 0.80, 1.38, 0.35, fill_color=C_TINT_TEAL, border_color=C_TEAL, border_pt=1.0)
    add_line(s, dx + 1.14, dy + 0.975, dx + 1.58, dy + 0.975, color=C_RED, width_pt=2.0, dash=True)
    add_box(s, dx + 1.60, dy + 0.67, 0.40, 0.61, [("<b>✗</b>", 15.0, C_WHITE)], fill_color=C_RED, border_color=None, rounded=False, pad=0.0)
    add_box(s, dx + 2.48, dy + 0.50, 0.95, 0.95, [("<b>Objetivo</b>", 11.0, C_SECONDARY)], fill_color=C_TINT_BLUE, border_color=C_SECONDARY, border_pt=1.5, pad=0.02)
    add_textbox(s, dx + 0.10, dy + 1.60, 3.38, 0.30, ["sem sobreposição — mas sem rota"], font_size=11.5, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)

    # Card 3 — Deadlock logico
    dx, dy = _problem_card_frame(s, xs[2], C_PRIMARY, "3. Deadlock Lógico", "Chave presa atrás da própria porta que ela abre")
    add_box(s, dx + 0.15, dy + 0.62, 1.00, 0.95, [("<b>Início</b>", 12.0, C_GREEN)], fill_color=C_TINT_GREEN, border_color=C_GREEN, border_pt=1.5, pad=0.03)
    add_line(s, dx + 1.15, dy + 1.095, dx + 2.15, dy + 1.095, color=C_MUTED, width_pt=2.0)
    add_box(s, dx + 1.47, dy + 0.87, 0.36, 0.45, [("<b>!</b>", 14.0, C_WHITE)], fill_color=C_RED, border_color=None, rounded=False, pad=0.0)
    add_textbox(s, dx + 1.10, dy + 0.42, 1.10, 0.32, ["<b>req. <i>c</i><sub>1</sub></b>"], font_size=12.0, color=C_RED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_rect(s, dx + 2.15, dy + 0.30, 1.28, 1.50, fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.5)
    add_textbox(s, dx + 2.15, dy + 0.45, 1.28, 0.32, ["<b>Objetivo</b>"], font_size=12.0, color=C_RED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_box(s, dx + 2.24, dy + 1.12, 1.10, 0.42, [("<b>Chave <i>c</i><sub>1</sub></b>", 11.5, C_AMBER)], fill_color=C_TINT_AMBER, border_color=C_AMBER, border_pt=1.0, pad=0.02, radius=0.25)

    add_band(
        s, 0.60, 5.62, 12.13, 1.18,
        ["<b>Causa raiz:</b> LLMs predizem sequências de texto — <b>não possuem motor geométrico nativo em ℝ³</b>."],
        fill_color=C_TINT_RED, accent_color=C_RED, font_size=17.5
    )

    set_notes(s, 1.5, times)


def _lane_boxes(s, y: float, h: float, specs: Sequence[Tuple[float, float, Sequence[Item], RGBColor, RGBColor, bool]], arrow_col: RGBColor) -> None:
    prev_end = None
    for (bx, bw, items, fill, border, dash) in specs:
        if prev_end is not None:
            gap = bx - prev_end
            add_arrow(s, prev_end + gap / 2 - 0.16, y + h / 2 - 0.13, 0.32, 0.26, color=arrow_col)
        add_box(s, bx, y, bw, h, items, fill_color=fill, border_color=border, border_pt=1.5, dash=dash, pad=0.08)
        prev_end = bx + bw


def build_slide_04(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 4, "Bloco 2 · Ideia da Solução", "A Solução: Geração Direta × Arquitetura Híbrida", "Problema e Solução (2/2)")

    # Trilha 1 — Geracao direta
    add_rect(s, 0.60, 1.08, 12.13, 2.08, fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.0, rounded=True, radius=0.04)
    add_textbox(s, 0.85, 1.15, 8.0, 0.32, ["<b>GERAÇÃO DIRETA (LINHA DE BASE)</b>"], font_size=12.5, color=C_RED, margin_lr=0.0, margin_tb=0.0)
    _lane_boxes(s, 1.55, 1.38, [
        (0.85, 2.55, [("<b>Pedido em texto</b>", 16.0, C_TEXT)], C_WHITE, C_BORDER, False),
        (3.95, 3.55, [("<b>LLM</b>", 17.0, C_TEXT), ("lógica <b>+ coordenadas 3D</b>", 15.0, C_RED)], C_WHITE, C_RED, False),
        (8.05, 4.43, [("<b>Alto risco de falha</b>", 17.0, C_RED), ("<i>clipping</i> · <i>NavMesh</i> · <i>deadlock</i>", 14.5, C_RED)], C_WHITE, C_RED, True),
    ], arrow_col=C_RED)

    # Trilha 2 — Arquitetura hibrida
    add_rect(s, 0.60, 3.32, 12.13, 2.26, fill_color=C_TINT_GREEN, border_color=C_GREEN, border_pt=1.0, rounded=True, radius=0.04)
    add_textbox(s, 0.85, 3.39, 8.0, 0.32, ["<b>ARQUITETURA HÍBRIDA PROPOSTA</b>"], font_size=12.5, color=C_GREEN, margin_lr=0.0, margin_tb=0.0)
    bw = 2.53
    xs = [0.85 + i * (bw + 0.50) for i in range(4)]
    _lane_boxes(s, 3.78, 1.25, [
        (xs[0], bw, [("<b>Pedido em texto</b>", 16.0, C_TEXT)], C_WHITE, C_BORDER, False),
        (xs[1], bw, [("<b>LLM</b>", 17.0, C_SECONDARY), ("só o <b>grafo JSON</b>", 15.0, C_TEXT)], C_WHITE, C_SECONDARY, False),
        (xs[2], bw, [("<b>Godot</b>", 17.0, C_TEAL), ("valida + 3D + <i>NavMesh</i>", 15.0, C_TEXT)], C_WHITE, C_TEAL, False),
        (xs[3], bw, [(f"<b>{TSCN} válida</b>", 16.0, C_WHITE)], C_GREEN, C_GREEN, False),
    ], arrow_col=C_GREEN)
    add_pill(
        s, xs[1] + 0.35, 5.11, xs[2] + bw - xs[1] - 0.70, 0.36,
        "← retroalimentação lógica se houver erro (<i>k</i> ≤ <i>N</i><sub>max</sub>)",
        fill_color=C_WHITE, text_color=C_TEAL, border_color=C_TEAL, font_size=12.0
    )

    add_band(
        s, 0.60, 5.74, 12.13, 1.06,
        ["<b>Por que delegar as coordenadas ao algoritmo?</b> Restrições geométricas exatas são "
         "<b>decidíveis por código</b>, não por probabilidade textual."],
        fill_color=C_TINT_BLUE, accent_color=C_PRIMARY, font_size=16.5
    )

    set_notes(s, 1.5, times)


# ---------------------------------------------------------------------------
# BLOCO 3 — QUESTAO, HIPOTESES E OBJETIVOS
# ---------------------------------------------------------------------------
def build_slide_05(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 5, "Bloco 3 · Questão e Hipóteses", "Questão de Pesquisa e Hipóteses", "Hipóteses e Objetivos (1/2)")

    add_hero(
        s, 0.60, 1.10, 12.13, 1.86, "QUESTÃO CENTRAL DE PESQUISA",
        "Uma <b>arquitetura híbrida</b> (LLM no grafo lógico + validação e construção 3D na Godot) eleva a "
        "<b>validade simultânea</b> e a <b>aderência</b> frente à geração direta?",
        font_size=19.5
    )

    add_card(
        s, 0.60, 3.20, 5.95, 3.60, "<i>H</i><sub>1</sub> — Arquitetura Híbrida",
        [
            "• Confinar o LLM ao <b>grafo JSON</b> (sem coordenadas)",
            "• Delegar validação, 3D e <i>NavMesh</i> à <b>Godot</b>",
            "• <b>Esperado:</b> mais validade e aderência sob o <b>mesmo orçamento (<i>k</i> = 1)</b>",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_SECONDARY,
        title_size=20.0, body_size=17.0, line_spacing=1.18, space_after=9.0, top_bar=True
    )
    add_card(
        s, 6.78, 3.20, 5.95, 3.60, "<i>H</i><sub>2</sub> — Retroalimentação Iterativa",
        [
            "• Devolver <b>diagnósticos determinísticos</b> ao LLM",
            "• Corrigir apenas o grafo lógico (<i>k</i> ≤ <i>N</i><sub>max</sub>)",
            "• <b>Esperado:</b> menos falhas sintáticas, topológicas e lógicas",
        ],
        fill_color=C_TINT_TEAL, border_color=C_TEAL, accent_color=C_TEAL,
        title_size=20.0, body_size=17.0, line_spacing=1.18, space_after=9.0, top_bar=True
    )

    set_notes(s, 1.25, times)


def build_slide_06(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 6, "Bloco 3 · Objetivos", "Objetivos do Trabalho", "Hipóteses e Objetivos (2/2)")

    add_hero(
        s, 0.60, 1.08, 12.13, 1.64, "OBJETIVO GERAL",
        "Investigar se a <b>arquitetura híbrida (LLM + Godot)</b> aumenta a <b>validade estrutural simultânea</b> "
        "e a <b>aderência ao pedido</b> em comparação à geração direta.",
        font_size=19.0
    )

    pillars = [
        ("01", "Comparar em paridade (<i>k</i> = 1)", "Validade lógica, geométrica, navegacional e composta", C_PRIMARY),
        ("02", "Isolar a retroalimentação", "Ganho do laço iterativo nas falhas do grafo lógico", C_TEAL),
        ("03", "Variar a complexidade", "Efeito de 3 níveis crescentes de complexidade estrutural", C_SECONDARY),
        ("04", "Avaliar sucesso efetivo e custo", "Aderência exata, tempo, <i>tokens</i> e inspeção visual", C_GREEN),
    ]
    w_c, h_c = 5.95, 1.82
    for idx, (num, title, body, acc) in enumerate(pillars):
        cx = 0.60 + (idx % 2) * (w_c + 0.23)
        cy = 2.92 + (idx // 2) * (h_c + 0.16)
        add_rect(s, cx, cy, w_c, h_c, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.9, rounded=True, radius=0.04)
        add_box(s, cx + 0.18, cy + 0.26, 1.00, 1.30, [(f"<b>{num}</b>", 26.0, C_WHITE)], fill_color=acc, border_color=None, radius=0.10, pad=0.0)
        add_mixed_textbox(
            s, cx + 1.40, cy + 0.20, w_c - 1.58, h_c - 0.36,
            [(f"<b>{title}</b>", 17.5, acc), (body, 15.5, C_TEXT)],
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15, space_after=6.0
        )

    set_notes(s, 1.25, times)


# ---------------------------------------------------------------------------
# BLOCO 4 — FUNDAMENTACAO TEORICA (PONTES CONCEITUAIS)
# ---------------------------------------------------------------------------
def build_slide_07(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 7, "Bloco 4 · Fundamentação Teórica", "Pilar 1: Dissociação Missão × Espaço", "Fundamentação (1/3)")

    add_box(
        s, 0.60, 1.06, 12.13, 0.50,
        [("<b>Como tirar o LLM do ℝ³?</b> Separando a <b>missão</b> (lógica) do <b>espaço</b> (geometria) — Dormans (2010)", 15.5, C_PRIMARY)],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, border_pt=1.0, radius=0.25
    )
    add_image_fit(s, assets["fig_2_1_tres_niveis.png"]["path"], 0.60, 1.68, 12.13, 3.58)
    add_caption(
        s, 0.60, 5.28, 12.13,
        "<b>Fig. 2.1:</b> <code>dungeon_sample_01</code> em 3 níveis: (a) grafo <i>G</i>, (b) planta <i>XZ</i> "
        "(<i>u</i><sub>grid</sub> = 4 m) e (c) vista 3D ilustrativa. <i>Fonte: Autor (2026).</i>"
    )
    add_band(
        s, 0.60, 5.64, 5.95, 1.16,
        ["<b>Missão (grafo lógico):</b> salas, conexões e dependências → <b>papel do LLM</b>"],
        fill_color=C_TINT_BLUE, accent_color=C_SECONDARY, font_size=16.0
    )
    add_band(
        s, 6.78, 5.64, 5.95, 1.16,
        ["<b>Espaço (grade 4 m):</b> encaixe modular no plano <i>y</i> = 0 → <b>papel da Godot</b>"],
        fill_color=C_TINT_GREEN, accent_color=C_GREEN, font_size=16.0
    )

    set_notes(s, 1.0, times)


def _concept_column(s, cx: float, accent: RGBColor, bg: RGBColor, title: str, what: str, why: str) -> Tuple[float, float]:
    add_rect(s, cx, 1.08, 3.88, 4.55, fill_color=bg, border_color=accent, border_pt=1.2, rounded=True, radius=0.03)
    add_rect(s, cx + 0.02, 1.10, 3.84, 0.08, fill_color=accent)
    add_rect(s, cx + 0.15, 1.28, 3.58, 1.82, fill_color=C_WHITE, border_color=C_BORDER_SUB, border_pt=0.75, rounded=True, radius=0.03)
    add_mixed_textbox(
        s, cx + 0.22, 3.22, 3.44, 2.32,
        [(f"<b>{title}</b>", 17.5, accent), (f"<b>O que é:</b> {what}", 15.0, C_TEXT), (f"<b>Função:</b> {why}", 15.0, C_TEXT)],
        line_spacing=1.12, space_after=6.0
    )
    return cx + 0.15, 1.28


def build_slide_08(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 8, "Bloco 4 · Fundamentação Teórica", "Pilar 2: AABBs, NavMesh e Algoritmo A*", "Fundamentação (2/3)")
    xs = [0.60, 4.725, 8.85]

    # AABB
    dx, dy = _concept_column(
        s, xs[0], C_PRIMARY, C_TINT_BLUE, "AABB",
        "caixa envoltória alinhada aos eixos", "teste de colisão exato e rápido → <b>impede <i>clipping</i></b>"
    )
    add_rect(s, dx + 0.25, dy + 0.40, 0.75, 0.65, fill_color=C_TINT_BLUE, border_color=C_SECONDARY, border_pt=1.5)
    add_rect(s, dx + 1.10, dy + 0.65, 0.60, 0.65, fill_color=C_TINT_GREEN, border_color=C_GREEN, border_pt=1.5)
    add_textbox(s, dx + 0.10, dy + 1.40, 1.75, 0.30, ["<b>✓ disjuntas</b>"], font_size=12.0, color=C_GREEN, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_line(s, dx + 1.85, dy + 0.20, dx + 1.85, dy + 1.62, color=C_BORDER, width_pt=1.0, dash=True)
    add_rect(s, dx + 2.00, dy + 0.40, 0.75, 0.65, fill_color=C_TINT_BLUE, border_color=C_SECONDARY, border_pt=1.5)
    add_rect(s, dx + 2.45, dy + 0.65, 0.75, 0.65, fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.5)
    add_rect(s, dx + 2.45, dy + 0.65, 0.30, 0.40, fill_color=C_OVERLAP, border_color=C_RED, border_pt=1.0)
    add_textbox(s, dx + 1.88, dy + 1.40, 1.65, 0.30, ["<b>✗ colisão</b>"], font_size=12.0, color=C_RED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)

    # NavMesh
    dx, dy = _concept_column(
        s, xs[1], C_TEAL, C_TINT_TEAL, "NavMesh",
        "malha da área <b>realmente caminhável</b>", "revela portas estreitas e bloqueios invisíveis à geometria"
    )
    add_rect(s, dx + 0.20, dy + 0.18, 1.40, 1.10, fill_color=C_WHITE, border_color=C_WALL, border_pt=3.0)
    add_rect(s, dx + 1.98, dy + 0.18, 1.40, 1.10, fill_color=C_WHITE, border_color=C_WALL, border_pt=3.0)
    add_rect(s, dx + 1.56, dy + 0.56, 0.46, 0.34, fill_color=C_WHITE)
    add_line(s, dx + 1.60, dy + 0.56, dx + 1.98, dy + 0.56, color=C_WALL, width_pt=3.0)
    add_line(s, dx + 1.60, dy + 0.90, dx + 1.98, dy + 0.90, color=C_WALL, width_pt=3.0)
    add_rect(s, dx + 0.33, dy + 0.31, 1.14, 0.84, fill_color=C_NAV_FILL)
    add_rect(s, dx + 2.11, dy + 0.31, 1.14, 0.84, fill_color=C_NAV_FILL)
    add_rect(s, dx + 1.45, dy + 0.64, 0.68, 0.18, fill_color=C_NAV_FILL)
    add_textbox(s, dx + 0.05, dy + 1.40, 3.48, 0.30, ["<b>margem = raio do agente</b>"], font_size=12.0, color=C_TEAL, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)

    # A*
    dx, dy = _concept_column(
        s, xs[2], C_GREEN, C_TINT_GREEN, "Algoritmo A*",
        "busca heurística de <b>caminho mínimo</b>", "<b>prova a alcançabilidade</b> entre início, salas e objetivo"
    )
    add_rect(s, dx + 0.15, dy + 0.18, 3.28, 1.15, fill_color=C_NAV_FILL, rounded=True, radius=0.06)
    add_rect(s, dx + 1.45, dy + 0.18, 0.55, 0.62, fill_color=C_WALL)
    add_line(s, dx + 0.47, dy + 0.73, dx + 1.13, dy + 1.03, color=C_GREEN, width_pt=3.0)
    add_line(s, dx + 1.13, dy + 1.03, dx + 2.38, dy + 1.03, color=C_GREEN, width_pt=3.0)
    add_line(s, dx + 2.38, dy + 1.03, dx + 3.12, dy + 0.55, color=C_GREEN, width_pt=3.0)
    add_shape_generic(s, MSO_SHAPE.OVAL, dx + 0.30, dy + 0.56, 0.34, 0.34, fill_color=C_GREEN)
    add_shape_generic(s, MSO_SHAPE.OVAL, dx + 1.05, dy + 0.95, 0.16, 0.16, fill_color=C_GREEN)
    add_shape_generic(s, MSO_SHAPE.OVAL, dx + 2.30, dy + 0.95, 0.16, 0.16, fill_color=C_GREEN)
    add_shape_generic(s, MSO_SHAPE.OVAL, dx + 2.95, dy + 0.38, 0.34, 0.34, fill_color=C_RED)
    add_textbox(s, dx + 0.05, dy + 1.40, 1.00, 0.30, ["<b>Início</b>"], font_size=12.0, color=C_GREEN, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, dx + 1.00, dy + 1.40, 1.60, 0.30, ["caminho mínimo"], font_size=11.5, color=C_GREEN, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, dx + 2.55, dy + 1.40, 1.00, 0.30, ["<b>Objetivo</b>"], font_size=12.0, color=C_RED, align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0)

    add_band(
        s, 0.60, 5.78, 12.13, 1.04,
        ["<b>Por que essa escolha?</b>  <b>Determinísticos</b> · <b>nativos na Godot (Recast)</b> · "
         "<b>rápidos e auditáveis</b> — dispensam simulação estocástica de agentes."],
        fill_color=C_TINT_BLUE, accent_color=C_PRIMARY, font_size=16.0
    )

    set_notes(s, 1.5, times)


def build_slide_09(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 9, "Bloco 4 · Fundamentação Teórica", "Pilar 3: Solvabilidade Estrutural", "Fundamentação (3/3)")

    pillars = [
        ("Validade Lógica", "Árvore conexa, DAG de dependências sem ciclos e alcance total", C_SECONDARY, C_TINT_BLUE),
        ("Validade Geométrica", "Encaixe modular exato, sem sobreposição (<i>V</i><sub>overlap</sub> = 0)", C_TEAL, C_TINT_TEAL),
        ("Navegabilidade", "Rota <i>A</i>* confirmada na <i>NavMesh</i> da Godot", C_GREEN, C_TINT_GREEN),
    ]
    w_c, gap = 3.60, (12.13 - 3 * 3.60) / 2
    for i, (t, body, acc, bg) in enumerate(pillars):
        cx = 0.60 + i * (w_c + gap)
        add_card(
            s, cx, 1.12, w_c, 2.50, t, [body], fill_color=bg, border_color=acc, accent_color=acc,
            title_size=18.0, body_size=15.5, line_spacing=1.18, space_after=4.0, top_bar=True
        )
        if i < 2:
            add_textbox(s, cx + w_c, 1.92, gap, 0.70, ["<b>∧</b>"], font_size=32.0, color=C_PRIMARY,
                        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_lr=0.0, margin_tb=0.0)

    add_arrow(s, 6.37, 3.74, 0.60, 0.42, color=C_PRIMARY, direction="down")
    add_rect(s, 0.60, 4.24, 12.13, 1.28, fill_color=C_PRIMARY, rounded=True, radius=0.06)
    add_mixed_textbox(
        s, 0.90, 4.30, 11.53, 1.16,
        [("<b>= SOLVABILIDADE ESTRUTURAL</b>", 21.0, C_WHITE),
         ("Sem colisão ≠ navegável · navegável ≠ logicamente solúvel → <b>as 3 dimensões são independentes</b>", 15.5, C_WHITE)],
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.12, space_after=5.0
    )
    add_band(
        s, 0.60, 5.72, 12.13, 1.06,
        ["<b>Escopo claro:</b> é um <b>pré-requisito necessário</b> à jogabilidade — não mede diversão nem balanceamento."],
        fill_color=C_TINT_AMBER, accent_color=C_AMBER, font_size=16.0
    )

    set_notes(s, 1.0, times)


# ---------------------------------------------------------------------------
# BLOCO 5 — TRABALHOS RELACIONADOS E LACUNA
# ---------------------------------------------------------------------------
def build_slide_10(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 10, "Bloco 5 · Trabalhos Relacionados", "Diferenças entre Abordagens e a Lacuna", "Trabalhos Relacionados (1/1)")

    headers = ["Abordagem", "Prompt sob demanda", "3D multi-salas + missão", "Sem remoção destrutiva", "DAG + NavMesh/A*"]
    Y, P, N = "y", "p", "n"
    rows = [
        (["<b>PCG clássica</b>", "<i>van der Linden et al. (2013)</i>"],
         [(N, "Gramática manual"), (P, "Grade 2D → 3D"), (Y, "Grade rígida"), (P, "Sem <i>NavMesh</i>")]),
        (["<b>LLM em 2D</b>", "<i>Word2World (Nasir et al., 2024)</i>"],
         [(Y, "Texto"), (N, "Grade 2D"), (P, "Reparo 2D"), (P, "<i>A</i>* só 2D")]),
        (["<b>LLM 3D · cômodo</b>", "<i>RoomPlanner (Sun et al., 2025)</i>"],
         [(P, "<i>Offline</i> (~20 min)"), (N, "1 cômodo"), (N, "Remoção"), (P, "<i>A</i>* 2D")]),
        (["<b>LLM 3D · jogos</b>", "<i>Xu &amp; Verbrugge (2025a/b)</i>".replace("&amp;", "&")],
         [(P, "(a) sim · (b) <i>offline</i>"), (P, "Arena / <i>offline</i>"), (N, "Reparo destrutivo"), (P, "Falhas residuais")]),
        (["<b>Este TCC (previsto)</b>", "<i>LLM + Godot 4.x</i>"],
         [(Y, "Sob demanda"), (Y, "Multi-salas + DAG"), (Y, "AABBs rígidas"), (Y, f"Godot ({TSCN.split(NBSP)[1]})")]),
    ]
    sym = {Y: ("✓", C_GREEN, C_TINT_GREEN), P: ("~", C_AMBER, C_TINT_AMBER), N: ("✗", C_RED, C_TINT_RED)}

    tbl_shape = s.shapes.add_table(6, 5, Inches(0.60), Inches(1.06), Inches(12.13), Inches(4.30))
    tbl = tbl_shape.table
    for ci, cw in enumerate([3.33, 2.20, 2.20, 2.20, 2.20]):
        tbl.columns[ci].width = Inches(cw)
    tbl.rows[0].height = Inches(0.55)
    for ci, htxt in enumerate(headers):
        style_cell(tbl.cell(0, ci), [f"<b>{htxt}</b>"], font_size=13.0, color=C_WHITE, fill_color=C_PRIMARY,
                   align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER, border_hex="1E3A8A")
    for ri, (name_lines, cells) in enumerate(rows, start=1):
        is_tcc = ri == len(rows)
        tbl.rows[ri].height = Inches(0.75)
        style_cell(tbl.cell(ri, 0), name_lines, font_size=13.5 if not is_tcc else 14.0,
                   color=C_PRIMARY if is_tcc else C_TEXT, fill_color=C_TINT_BLUE if is_tcc else C_WHITE,
                   border_hex="1E3A8A" if is_tcc else "CBD5E1")
        for ci, (kind, label) in enumerate(cells, start=1):
            mark, col, bg = sym[kind]
            style_cell(tbl.cell(ri, ci), [f"<b>{mark}</b>  {label}"], font_size=13.0, color=col, fill_color=bg,
                       align=PP_ALIGN.CENTER, border_hex="1E3A8A" if is_tcc else "CBD5E1")

    add_band(
        s, 0.60, 5.56, 12.13, 1.24,
        ["<b>Lacuna:</b> falta geração 3D multi-salas <b>sob demanda</b> que una <b>missão causal</b>, "
         "<b>encaixe rígido sem remoção destrutiva</b> e <b>auditoria <i>NavMesh</i>/<i>A</i>*</b> em cena editável."],
        fill_color=C_TINT_BLUE, accent_color=C_PRIMARY, font_size=16.0
    )

    set_notes(s, 2.5, times)


# ---------------------------------------------------------------------------
# BLOCO 6 — METODOLOGIA COM EFEITO LUPA
# ---------------------------------------------------------------------------
def build_slide_11(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 11, "Bloco 6 · Metodologia", "Método de Pesquisa em 6 Etapas", "Metodologia (1/8)")

    add_image_fit(s, assets["fig_4_1_metodo_pesquisa.png"]["path"], 0.60, 1.06, 12.13, 4.28)
    add_caption(
        s, 0.60, 5.38, 12.13,
        "<b>Fig. 4.1:</b> Seis etapas do método de pesquisa para testar <i>H</i><sub>1</sub> e <i>H</i><sub>2</sub>. "
        "<i>Fonte: Autor (2026); Wazlawick (2014).</i>"
    )
    badges = [
        ("Pesquisa experimental controlada", "(Wazlawick, 2014)", C_PRIMARY, C_TINT_BLUE),
        ("Verificação dos algoritmos antes do LLM", "(Etapa 2)", C_GREEN, C_TINT_GREEN),
        ("Piloto fixa a configuração antes da coleta", "(Etapa 4)", C_AMBER, C_TINT_AMBER),
    ]
    for i, (t, sub, acc, bg) in enumerate(badges):
        add_box(s, 0.60 + i * 4.125, 5.78, 3.88, 0.98, [(f"<b>{t}</b>", 14.5, acc), (sub, 12.5, C_MUTED)],
                fill_color=bg, border_color=acc, border_pt=1.0, radius=0.12)

    set_notes(s, 0.75, times)


def build_slide_12(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 12, "Bloco 6 · Metodologia · Visão Geral", "Arquitetura Híbrida: Visão do Todo", "Metodologia (2/8)")

    nodes = [
        ("Pedido", "Texto livre", "", C_SURFACE, C_BORDER, C_TEXT),
        ("Etapa A", "LLM · grafo JSON", "sem 3D", C_TINT_BLUE, C_SECONDARY, C_SECONDARY),
        ("Etapa B", "Validação B1/B2", "+ feedback loop", C_TINT_AMBER, C_AMBER, C_AMBER),
        ("Etapa C1", "Construção 3D", "grade 4 m + AABB", C_TINT_TEAL, C_TEAL, C_TEAL),
        ("Etapa C2", "NavMesh + A*", "auditoria Godot", C_TINT_GREEN, C_GREEN, C_GREEN),
        ("Saída", TSCN, "editável", C_GREEN, C_GREEN, C_WHITE),
    ]
    nw = 1.70
    gap = (12.13 - 6 * nw) / 5
    by, bh = 1.40, 1.62
    centers = []
    for i, (t, main, sub, fill, border, tc) in enumerate(nodes):
        nx = 0.60 + i * (nw + gap)
        centers.append(nx + nw / 2)
        items: List[Item] = [(f"<b>{t}</b>", 16.0, tc), (main, 14.0, C_WHITE if tc == C_WHITE else C_TEXT)]
        if sub:
            items.append((f"<i>{sub}</i>", 12.0, C_WHITE if tc == C_WHITE else C_MUTED))
        add_box(s, nx, by, nw, bh, items, fill_color=fill, border_color=border, border_pt=1.75, pad=0.06, space_after=3.0)
        if i < 5:
            add_arrow(s, nx + nw + gap / 2 - 0.14, by + bh / 2 - 0.12, 0.28, 0.24, color=C_PRIMARY)

    # Laco de retroalimentacao B -> A
    yb = by + bh
    add_line(s, centers[2], yb, centers[2], yb + 0.52, color=C_RED, width_pt=2.25)
    add_line(s, centers[1], yb + 0.52, centers[2], yb + 0.52, color=C_RED, width_pt=2.25)
    add_arrow(s, centers[1] - 0.12, yb + 0.04, 0.24, 0.48, color=C_RED, direction="up")
    add_textbox(s, centers[1] - 0.45, yb + 0.60, centers[2] - centers[1] + 0.90, 0.34,
                ["<b>erro lógico → diagnóstico ao LLM</b>"],
                font_size=13.0, color=C_RED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)

    # Rejeicoes formais C1 / C2
    for ci, label in ((3, "Falha<br>geométrica"), (4, "Falha de<br>navegabilidade")):
        add_arrow(s, centers[ci] - 0.10, yb + 0.06, 0.20, 0.32, color=C_RED, direction="down")
        l1, l2 = label.split("<br>")
        add_box(s, centers[ci] - nw / 2, yb + 0.42, nw, 0.62, [(f"<b>{l1}</b>", 12.0, C_RED), (f"<b>{l2}</b>", 12.0, C_RED)],
                fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.0, dash=True, pad=0.04, space_after=0.0, line_spacing=1.0)

    # Faixas neuro x simbolico
    x_a = 0.60 + 1 * (nw + gap)
    x_b = 0.60 + 2 * (nw + gap)
    x_c2_end = 0.60 + 4 * (nw + gap) + nw
    add_box(s, x_a, 4.38, nw, 0.56, [("<b>Neural (LLM)</b>", 13.5, C_WHITE)], fill_color=C_SECONDARY, border_color=None, radius=0.20)
    add_box(s, x_b, 4.38, x_c2_end - x_b, 0.56, [("<b>Simbólico / determinístico (Godot)</b>", 13.5, C_WHITE)],
            fill_color=C_TEAL, border_color=None, radius=0.20)

    add_band(
        s, 0.60, 5.72, 12.13, 1.06,
        ["<b>Efeito lupa:</b> nos próximos 4 slides, ampliamos cada etapa — <b>A → B → C1 → C2</b> — sem perder o todo de vista."],
        fill_color=C_TINT_BLUE, accent_color=C_PRIMARY, font_size=16.5
    )

    set_notes(s, 0.75, times)


def build_slide_13(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 13, "Bloco 6 · Metodologia · Lupa na Etapa A", "Etapa A: Planejamento Lógico via LLM", "Metodologia (3/8)")
    add_arch_minimap(s, "A", "ETAPA A — GERAÇÃO SEMÂNTICA")

    add_textbox(s, 0.85, 2.32, 5.45, 0.36, ["<b>Prompt em 4 camadas</b>"], font_size=16.0, color=C_SECONDARY, margin_lr=0.0, margin_tb=0.0)
    layers = [
        ("<b>1 · Sistema</b> — proíbe coordenadas 3D", C_TINT_RED, C_RED),
        ("<b>2 · Regras</b> de domínio", C_TINT_BLUE, C_SECONDARY),
        ("<b>3 · Esquema JSON</b> estrito", C_TINT_BLUE, C_SECONDARY),
        ("<b>4 · Pedido</b> do usuário", C_SURFACE, C_BORDER),
    ]
    for i, (txt, bg, bd) in enumerate(layers):
        add_box(s, 0.85, 2.76 + i * 0.76, 5.45, 0.64, [(txt, 15.5, C_TEXT)], fill_color=bg, border_color=bd,
                border_pt=1.0, align=PP_ALIGN.LEFT, pad=0.20, radius=0.10)
    add_textbox(
        s, 0.85, 5.92, 5.45, 0.70,
        ["Falhas de rede tratadas à parte (<i>R</i><sub>api</sub> = 3, 60 s) — não contam como erro lógico"],
        font_size=13.5, color=C_MUTED, line_spacing=1.12, margin_lr=0.0, margin_tb=0.0
    )

    add_rect(s, 6.55, 2.32, 5.95, 3.30, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.9, rounded=True, radius=0.03)
    add_rect(s, 6.55, 2.32, 5.95, 0.40, fill_color=C_SECONDARY)
    add_textbox(s, 6.72, 2.37, 5.60, 0.30, ["<b>Trecho do grafo JSON · <code>dungeon_sample_01</code></b>"],
                font_size=12.0, color=C_WHITE, margin_lr=0.0, margin_tb=0.0)
    code = [
        '"nodes": [',
        '  {"id": "r_start", "role": "start"},',
        '  {"id": "r_hub",   "role": "junction"},',
        '  {"id": "r_trial", "role": "progression",',
        '   "provides_conditions": ["cond_mechanism_a"]},',
        '  ...',
        '],',
        '"edges": [',
        '  {"source": "r_hub", "target": "r_goal",',
        '   "required_conditions": ["cond_mechanism_a"]}',
        ']',
    ]
    add_textbox(s, 6.70, 2.82, 5.70, 2.75, code, font_size=12.5, color=C_TEXT, font_name=FONT_MONO,
                line_spacing=1.05, space_after=0.0, margin_lr=0.02, margin_tb=0.02)
    add_box(s, 6.55, 5.78, 5.95, 0.58, [("<b>✓ ZERO coordenadas (x, y, z, θ) no JSON</b>", 15.5, C_GREEN)],
            fill_color=C_TINT_GREEN, border_color=C_GREEN, border_pt=1.25, radius=0.20)
    add_textbox(s, 6.55, 6.42, 5.95, 0.28, ["Listagem completa no Apêndice B"], font_size=11.0, color=C_MUTED,
                align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0)

    set_notes(s, 1.25, times)


def build_slide_14(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 14, "Bloco 6 · Metodologia · Lupa na Etapa B", "Etapa B: Validação (B1/B2) e Feedback Loop", "Metodologia (4/8)")
    add_arch_minimap(s, "B", "ETAPA B — VALIDAÇÃO DETERMINÍSTICA")

    x0, w0 = 0.85, 5.50
    add_box(s, x0, 2.30, w0, 0.88, [("<b>Camada B1 · sintaxe e esquema</b>", 15.0, C_AMBER),
                                   ("JSON válido, sem campos 3D, |<i>C</i><sub>active</sub>| ≤ 10", 13.5, C_TEXT)],
            fill_color=C_TINT_AMBER, border_color=C_AMBER, border_pt=1.25, pad=0.12)
    add_arrow(s, x0 + w0 / 2 - 0.12, 3.20, 0.24, 0.24, color=C_AMBER, direction="down")
    add_box(s, x0, 3.46, w0, 0.88, [("<b>Camada B2 · 6 regras polinomiais</b>", 15.0, C_AMBER),
                                   ("árvore conexa · rota obrigatória · DAG · alcance · grau", 13.5, C_TEXT)],
            fill_color=C_TINT_AMBER, border_color=C_AMBER, border_pt=1.25, pad=0.12)
    add_arrow(s, x0 + 0.85 - 0.12, 4.36, 0.24, 0.24, color=C_AMBER, direction="down")
    add_box(s, x0, 4.62, 1.70, 0.60, [("<b>Válido?</b>", 15.0, C_WHITE)], fill_color=C_AMBER, border_color=None, radius=0.30)
    add_arrow(s, x0 + 1.78, 4.80, 0.36, 0.24, color=C_GREEN)
    add_box(s, x0 + 2.22, 4.62, w0 - 2.22, 0.60, [("<b>Sim → segue para a Etapa C</b>", 14.5, C_GREEN)],
            fill_color=C_TINT_GREEN, border_color=C_GREEN, border_pt=1.0, radius=0.20)
    add_arrow(s, x0 + 0.85 - 0.12, 5.24, 0.24, 0.26, color=C_RED, direction="down")
    add_textbox(s, x0 + 1.05, 5.22, 0.8, 0.28, ["<b>Não</b>"], font_size=12.5, color=C_RED, margin_lr=0.0, margin_tb=0.0)
    add_box(s, x0, 5.52, w0, 1.10, [("<b>State-replacement → reenvia ao LLM</b>", 15.0, C_RED),
                                   ("contrato + pedido + última saída + erros, até <i>N</i><sub>max</sub> ∈ [3, 5]", 13.5, C_TEXT)],
            fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.25, pad=0.12)

    add_image_fit(s, assets["fig_4_4_taxonomia_b2.png"]["path"], 6.60, 1.92, 5.95, 4.50, frame=False)
    add_caption(s, 6.60, 6.44, 5.95, "<b>Fig. 4.4:</b> Os 4 erros estruturais barrados pela Camada B2. <i>Fonte: Autor (2026).</i>")

    set_notes(s, 1.5, times)


def build_slide_15(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 15, "Bloco 6 · Metodologia · Lupa na Etapa C1", "Etapa C1: Construção Modular 3D", "Metodologia (5/8)")
    add_arch_minimap(s, "C1", "ETAPA C1 — CONSTRUÇÃO 3D")

    cards = [
        ("Catálogo greybox (4 m)", "4–6 salas, corredor reto e em L, <i>wall caps</i> internos", C_TEAL, C_TINT_TEAL),
        ("Encaixe rígido + AABBs", "Ordem BFS, AABBs disjuntas e <i>backtracking</i>", C_PRIMARY, C_TINT_BLUE),
        ("Sem remoção destrutiva", "Sem encaixe possível → <b>falha formal</b> (nenhuma sala é apagada)", C_RED, C_TINT_RED),
    ]
    for i, (t, body, acc, bg) in enumerate(cards):
        add_card(s, 0.85, 2.30 + i * 1.47, 5.30, 1.35, t, [body], fill_color=bg, border_color=acc, accent_color=acc,
                 title_size=16.5, body_size=15.0, line_spacing=1.15, space_after=3.0)

    add_image_fit(s, assets["fig_4_6_passo_a_passo_c1.png"]["path"], 6.40, 1.90, 6.15, 4.55, frame=False)
    add_caption(s, 6.40, 6.46, 6.15, "<b>Fig. 4.6:</b> Poda/<i>backtrack</i>, encaixe em L e árvore montada. Equações no Apêndice C.")

    set_notes(s, 1.25, times)


def build_slide_16(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 16, "Bloco 6 · Metodologia · Lupa na Etapa C2", "Etapa C2: Auditoria NavMesh + A* na Godot", "Metodologia (6/8)")
    add_arch_minimap(s, "C2", "ETAPA C2 — NAVEGABILIDADE")

    steps = [
        ("1", "Bake síncrono", "Gera a <i>NavMesh</i> da cena montada (<code>NavigationRegion3D</code>)", C_TEAL, C_TINT_TEAL),
        ("2", "Buscas A* bilaterais", "Rotas início → objetivo\ne início → todas as salas", C_GREEN, C_TINT_GREEN),
        ("3", "Proteções de borda", "Passagem livre ≥ 0,90 m e bloqueio de <i>snap</i> através de paredes", C_PRIMARY, C_TINT_BLUE),
    ]
    w_c, gap = 3.61, 0.45
    for i, (num, t, body, acc, bg) in enumerate(steps):
        cx = 0.80 + i * (w_c + gap)
        add_rect(s, cx, 2.35, w_c, 2.75, fill_color=bg, border_color=acc, border_pt=1.25, rounded=True, radius=0.04)
        add_shape_generic(s, MSO_SHAPE.OVAL, cx + 0.22, 2.55, 0.62, 0.62, fill_color=acc)
        add_textbox(s, cx + 0.22, 2.55, 0.62, 0.62, [f"<b>{num}</b>"], font_size=20.0, color=C_WHITE,
                    align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_lr=0.0, margin_tb=0.0)
        add_mixed_textbox(s, cx + 0.98, 2.58, w_c - 1.15, 0.60, [(f"<b>{t}</b>", 17.0, acc)], valign=MSO_ANCHOR.MIDDLE)
        add_mixed_textbox(s, cx + 0.22, 3.38, w_c - 0.40, 1.60, [(body, 15.5, C_TEXT)], line_spacing=1.18)
        if i < 2:
            add_arrow(s, cx + w_c + gap / 2 - 0.15, 3.60, 0.30, 0.26, color=C_GREEN)

    add_band(
        s, 0.80, 5.38, 11.73, 1.22,
        [(f"<b>Aprovado em C2 → {TSCN} editável na Godot</b>", 16.5, C_GREEN),
         ("Exemplo ponta a ponta no Apêndice A · parâmetros exatos no Apêndice D", 13.0, C_MUTED)],
        fill_color=C_TINT_GREEN, accent_color=C_GREEN
    )

    set_notes(s, 1.25, times)


def build_slide_17(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 17, "Bloco 6 · Metodologia · Verificação (Etapa 2)", "Verificação Algorítmica e Addon na Godot", "Metodologia (7/8)")

    by, bh = 1.25, 1.22
    b1 = (0.60, 3.00)
    b2 = (4.05, 3.00)
    b3 = (7.50, 2.38)
    b4 = (10.33, 2.40)
    add_box(s, b1[0], by, b1[1], bh, [("<b>1 · Suíte sintética</b>", 16.0, C_PRIMARY), ("casos positivos e negativos", 14.0, C_TEXT)],
            fill_color=C_TINT_BLUE, border_color=C_PRIMARY, border_pt=1.5)
    add_box(s, b2[0], by, b2[1], bh, [("<b>2 · Executa validadores</b>", 16.0, C_PRIMARY), ("B1 · B2 · C1 · C2", 14.0, C_TEXT)],
            fill_color=C_TINT_BLUE, border_color=C_PRIMARY, border_pt=1.5)
    add_box(s, b3[0], by, b3[1], bh, [("<b>3 · 100% igual ao gabarito?</b>", 15.5, C_WHITE)],
            fill_color=C_AMBER, border_color=None, radius=0.20)
    add_box(s, b4[0], by, b4[1], bh, [("<b>Sim</b>", 15.0, C_WHITE), ("<b>libera testes com o LLM</b>", 14.0, C_WHITE)],
            fill_color=C_GREEN, border_color=None)
    for (xa, wa), (xb, _) in ((b1, b2), (b2, b3), (b3, b4)):
        add_arrow(s, xa + wa + (xb - xa - wa) / 2 - 0.15, by + bh / 2 - 0.13, 0.30, 0.26, color=C_PRIMARY)

    # Retorno "Nao"
    c2 = b2[0] + b2[1] / 2
    c3 = b3[0] + b3[1] / 2
    yl = by + bh + 0.62
    add_line(s, c3, by + bh, c3, yl, color=C_RED, width_pt=2.25)
    add_line(s, c2, yl, c3, yl, color=C_RED, width_pt=2.25)
    add_arrow(s, c2 - 0.12, by + bh + 0.04, 0.24, yl - by - bh - 0.04, color=C_RED, direction="up")
    add_box(s, (c2 + c3) / 2 - 1.30, yl - 0.25, 2.60, 0.50, [("<b>Não → corrige e reexecuta</b>", 13.5, C_RED)],
            fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.0, radius=0.25)
    add_textbox(s, 0.60, 3.48, 12.13, 0.34,
                ["Executada <b>antes</b> da coleta com LLM: confirma os validadores nos casos previstos (não prova ausência geral de erros)."],
                font_size=13.0, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)

    add_textbox(s, 0.60, 4.10, 12.13, 0.38, ["<b>Addon na Godot 4.x</b>  (<code>EditorPlugin</code> em GDScript)"],
                font_size=16.0, color=C_PRIMARY, margin_lr=0.0, margin_tb=0.0)
    add_card(s, 0.60, 4.58, 5.95, 2.20, "Dock interativo", [f"Recebe o <i>prompt</i>, mostra diagnósticos e gera a {TSCN} editável"],
             fill_color=C_SURFACE, accent_color=C_PRIMARY, title_size=17.0, body_size=15.5, line_spacing=1.18, top_bar=True)
    add_card(s, 6.78, 4.58, 5.95, 2.20, "Batch runner experimental", ["Executa lotes automáticos e salva <i>logs</i> JSON/CSV e cenas"],
             fill_color=C_SURFACE, accent_color=C_TEAL, title_size=17.0, body_size=15.5, line_spacing=1.18, top_bar=True)

    set_notes(s, 1.25, times)


def build_slide_18(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 18, "Bloco 6 · Metodologia · Protocolo e Métricas", "Protocolo Experimental, Métricas e Escopo", "Metodologia (8/8)")

    add_card(
        s, 0.60, 1.06, 5.95, 2.45, "Comparação justa (mesmo LLM, mesmo catálogo)",
        [
            "<b>1 · Paridade:</b> Direto (<i>k</i> = 1) × Híbrido (<i>k</i> = 1)",
            "<b>2 · Retroalimentação:</b> Híbrido (<i>k</i> = 1) × Híbrido (<i>k</i> ≤ <i>N</i><sub>max</sub>)",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=16.5, body_size=15.5, line_spacing=1.18, space_after=10.0, top_bar=True
    )
    add_card(
        s, 6.78, 1.06, 5.95, 2.45, "Amostra estratificada (3 níveis)",
        [
            "<b>15 cenários</b> (4–6 · 7–10 · 11–15 salas)",
            "× 5 repetições × 2 grupos = <b>150 execuções</b> (+ 12 de piloto)",
        ],
        fill_color=C_TINT_TEAL, border_color=C_TEAL, accent_color=C_TEAL,
        title_size=16.5, body_size=15.5, line_spacing=1.18, space_after=10.0, top_bar=True
    )

    cards = [
        ("Métrica principal", ["<b><i>T</i><sub>sucesso</sub></b> = validade composta (<i>T</i><sub>val</sub>) <b>∧</b> aderência exata ao pedido"], C_GREEN, C_TINT_GREEN),
        ("Análise comparativa", ["<b>Descritiva</b> por cenário e nível (média, DP, mediana, IQR) + tempo, <i>tokens</i> e <b>inspeção visual</b>"], C_PRIMARY, C_SURFACE),
        ("Recorte do TCC 2", ["Pavimento único (<i>y</i> = 0), topologia em árvore e <i>NavMesh</i> estática (futuros no Apêndice E)"], C_AMBER, C_TINT_AMBER),
    ]
    for i, (t, lines, acc, bg) in enumerate(cards):
        add_card(s, 0.60 + i * 4.125, 3.72, 3.88, 3.06, t, lines, fill_color=bg, border_color=acc, accent_color=acc,
                 title_size=17.0, body_size=15.0, line_spacing=1.20, space_after=4.0, top_bar=True)

    set_notes(s, 1.5, times)


# ---------------------------------------------------------------------------
# BLOCO 7 — CRONOGRAMA, CONTRIBUICOES E ENCERRAMENTO
# ---------------------------------------------------------------------------
def build_slide_19(prs: Presentation, times: List[float]) -> None:
    """Cronograma: fidelidade 100% a Tabela 5.1 (Cronograma.tex / pag. 84 do TCC)."""
    s = blank_slide(prs)
    add_chrome(s, 19, "Bloco 7 · Cronograma (Obrigatório)", "Cronograma de Execução do TCC 2 (M1 a M6)", "Cronograma (Tabela 5.1)")

    # A1:[M1], A2:[M1,M2], A3:[M2,M3], A4:[M3], A5:[M3,M4], A6:[M4], A7:[M4,M5], A8:[M5,M6], A9:[M6]
    schedule = [
        ("<b>A1 ·</b> Catálogo modular, esquema JSON e comunicação com LLM", "Etapa 1", {1}, 0.40),
        ("<b>A2 ·</b> Validadores lógicos e mecanismo de retroalimentação", "Etapa 1", {1, 2}, 0.40),
        ("<b>A3 ·</b> Construção 3D, navegabilidade, Godot e geração direta", "Etapa 1", {2, 3}, 0.40),
        ("<b>A4 ·</b> Verificação dos algoritmos (casos positivos e negativos)", "Etapa 2", {3}, 0.40),
        ("<b>A5 ·</b> <i>Prompts</i>, piloto, calibração e fixação da configuração", "Etapas 3–4", {3, 4}, 0.40),
        ("<b>A6 ·</b> Execução dos 150 experimentos e registro dos resultados", "Etapa 5", {4}, 0.40),
        ("<b>A7 ·</b> Análise comparativa descritiva, inspeção qualitativa e discussão (<i>H</i><sub>1</sub> e <i>H</i><sub>2</sub>)", "Etapa 6", {4, 5}, 0.54),
        ("<b>A8 ·</b> Redação dos capítulos finais e revisão com o orientador", "TCC 2", {5, 6}, 0.46),
        ("<b>A9 ·</b> Revisão final, entrega e defesa do TCC 2", "TCC 2", {6}, 0.40),
    ]
    total_tbl_h = 0.34 + sum(item[3] for item in schedule)
    tbl_shape = s.shapes.add_table(10, 8, Inches(0.60), Inches(1.02), Inches(12.13), Inches(total_tbl_h))
    tbl = tbl_shape.table
    for ci, cw in enumerate([7.45, 1.14, 0.59, 0.59, 0.59, 0.59, 0.59, 0.59]):
        tbl.columns[ci].width = Inches(cw)
    headers = ["Atividade (Tabela 5.1 — Pág. 84)", "Etapa", "M1", "M2", "M3", "M4", "M5", "M6"]
    tbl.rows[0].height = Inches(0.34)
    for ci, h in enumerate(headers):
        style_cell(tbl.cell(0, ci), [f"<b>{h}</b>"], font_size=11.5, color=C_WHITE, fill_color=C_PRIMARY,
                   align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER, border_hex="1E3A8A", margin_lr=0.06, margin_tb=0.02)
    for ri, (desc, stage, months, row_h) in enumerate(schedule, start=1):
        tbl.rows[ri].height = Inches(row_h)
        row_bg = C_WHITE if ri % 2 == 1 else C_SURFACE
        style_cell(tbl.cell(ri, 0), [desc], font_size=11.5, color=C_TEXT, fill_color=row_bg, margin_lr=0.07, margin_tb=0.02)
        style_cell(tbl.cell(ri, 1), [f"<b>{stage}</b>"], font_size=10.8, color=C_MUTED, fill_color=row_bg,
                   align=PP_ALIGN.CENTER, margin_lr=0.03, margin_tb=0.02)
        for m_idx in range(1, 7):
            c = tbl.cell(ri, 1 + m_idx)
            if m_idx in months:
                style_cell(c, ["<b>✓</b>"], font_size=12.0, color=C_WHITE, fill_color=C_PRIMARY, align=PP_ALIGN.CENTER,
                           valign=MSO_ANCHOR.MIDDLE, border_hex="FFFFFF", margin_lr=0.0, margin_tb=0.0)
            else:
                style_cell(c, [""], font_size=10.0, color=C_MUTED, fill_color=row_bg, align=PP_ALIGN.CENTER,
                           border_hex="CBD5E1", margin_lr=0.02, margin_tb=0.02)

    add_card(s, 0.60, 5.62, 5.95, 1.18, "Marco 1 · Fim de M3", ["• <b>A1–A4</b> concluídos antes do experimento piloto (<b>A5</b>)"],
             fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY, title_size=14.5, body_size=14.0,
             line_spacing=1.15, space_after=2.0)
    add_card(s, 6.78, 5.62, 5.95, 1.18, "Marco 2 · Fim de M4", ["• <b>150 execuções</b> concluídas; <b>M5–M6</b> para análise, redação e defesa"],
             fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN, title_size=14.5, body_size=14.0,
             line_spacing=1.15, space_after=2.0)

    set_notes(s, 1.25, times)


def build_slide_20(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 20, "Bloco 7 · Contribuições", "Contribuições Esperadas", "Contribuições (1/1)")

    contribs = [
        ("01", "Evidência empírica em 3D", "Avaliação controlada da separação neuro-simbólica missão–espaço em ambientes modulares 3D", C_PRIMARY, C_TINT_BLUE),
        ("02", "Protocolo reproduzível", "Comparação justa em chamada única (<i>k</i> = 1), priorizando o sucesso efetivo (<b><i>T</i><sub>sucesso</sub></b>)", C_TEAL, C_TINT_TEAL),
        ("03", "Addon na Godot 4.x", "Pipeline determinístico com garantias construtivas, sem remoção destrutiva", C_GREEN, C_TINT_GREEN),
    ]
    w_c = 3.85
    gap = (12.13 - 3 * w_c) / 2
    for i, (num, t, body, acc, bg) in enumerate(contribs):
        cx = 0.60 + i * (w_c + gap)
        add_rect(s, cx, 1.30, w_c, 4.55, fill_color=bg, border_color=acc, border_pt=1.25, rounded=True, radius=0.04)
        add_rect(s, cx + 0.02, 1.32, w_c - 0.04, 0.09, fill_color=acc)
        add_textbox(s, cx + 0.30, 1.62, 1.40, 0.70, [f"<b>{num}</b>"], font_size=34.0, color=acc, margin_lr=0.0, margin_tb=0.0)
        add_mixed_textbox(s, cx + 0.30, 2.52, w_c - 0.55, 3.20, [(f"<b>{t}</b>", 19.0, acc), (body, 16.5, C_TEXT)],
                          line_spacing=1.20, space_after=10.0)

    add_textbox(s, 0.60, 6.20, 12.13, 0.34, ["Principais referências bibliográficas no Apêndice F."], font_size=12.0,
                color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)

    set_notes(s, 0.75, times)


def build_slide_21(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    set_slide_bg(s, C_BG)
    add_rect(s, 0.0, 0.0, SLIDE_W, 0.08, fill_color=C_PRIMARY)
    add_rect(s, 0.0, SLIDE_H - 0.14, SLIDE_W, 0.08, fill_color=C_PRIMARY)
    add_rect(s, 0.0, SLIDE_H - 0.06, SLIDE_W, 0.06, fill_color=C_SECONDARY)
    add_rect(s, 1.50, 1.30, 10.333, 4.85, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=1.0, rounded=True, radius=0.04)
    add_rect(s, 1.50, 1.30, 10.333, 0.09, fill_color=C_PRIMARY)
    add_textbox(s, 1.90, 1.65, 9.53, 0.34, ["<b>PROJETO DE MONOGRAFIA (TCC 1)</b>"], font_size=12.0, color=C_SECONDARY,
                align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, 1.90, 2.12, 9.53, 0.85, ["<b>Obrigado pela atenção!</b>"], font_size=38.0, color=C_PRIMARY,
                align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, 1.90, 3.05, 9.53, 0.50, ["<b>Espaço para dúvidas da banca</b>"], font_size=20.0, color=C_TEAL,
                align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_rect(s, 4.80, 3.74, 3.733, 0.03, fill_color=C_BORDER)
    add_textbox(s, 1.90, 3.98, 9.53, 0.55, ["<i>Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte</i>"],
                font_size=14.0, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, 1.90, 4.62, 9.53, 0.45,
                ["<b>Gustavo Rafael Nunes Durães</b>  ·  Orientador: <b>Prof. Dr. Wagner Ferreira de Barros</b>"],
                font_size=15.0, color=C_TEXT, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, 1.90, 5.14, 9.53, 0.45, ["Bacharelado em Ciência da Computação — IFNMG Campus Montes Claros"],
                font_size=13.0, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
    add_textbox(s, 10.80, 7.00, 1.93, 0.28, ["<b>21 / 21</b>"], font_size=10.0, color=C_PRIMARY, align=PP_ALIGN.RIGHT,
                margin_lr=0.0, margin_tb=0.0)
    set_notes(s, 0.5, times)


# ---------------------------------------------------------------------------
# APENDICES (SLIDES 22 A 27) — APOIO A ARGUICAO DA BANCA
# ---------------------------------------------------------------------------
def build_appendix_a(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, "Apêndice A", "Apêndice A", "Exemplo Ponta a Ponta: dungeon_sample_01", "Material de Apoio")
    add_image_fit(s, assets["fig_4_3_fluxo_representacoes.png"]["path"], 0.60, 1.04, 8.00, 5.44)
    add_caption(s, 0.60, 6.52, 8.00, "<b>Fig. 4.3:</b> Transformação progressiva de <code>dungeon_sample_01</code> em 4 quadros. <i>Fonte: Autor (2026).</i>")
    items = [
        ("Entrada", ["Pedido em linguagem natural: 5 salas, <i>hub</i>, ala opcional e 1 dependência"], C_PRIMARY, C_SURFACE),
        ("Transformação", ["Texto → grafo JSON → validação B1/B2 → <i>layout</i> 3D + <i>NavMesh</i>"], C_TEAL, C_TINT_TEAL),
        ("Nota", ["O quadro 4 é <b>ilustrativo</b>: resultado esperado no TCC 2"], C_GREEN, C_TINT_GREEN),
    ]
    for i, (t, lines, acc, bg) in enumerate(items):
        add_card(s, 8.85, 1.06 + i * 1.94, 3.88, 1.76, t, lines, fill_color=bg, border_color=acc, accent_color=acc,
                 title_size=15.0, body_size=14.0, line_spacing=1.18, space_after=4.0)
    set_notes(s, None, times, "Apêndice A — exemplo ponta a ponta (Fig. 4.3).")


def build_appendix_b(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, "Apêndice B", "Apêndice B", "Listagem 4.1 Completa e Transporte HTTP", "Material de Apoio")
    topics = [
        ("Prompt (4 camadas)", ["Sistema (proíbe coords.) • Regras • JSON Schema • Pedido"], C_PRIMARY, C_SURFACE),
        ("Estrutura do grafo", ["<code>metadata</code>, <code>nodes</code> (5 papéis fechados) e <code>edges</code> bidirecionais"], C_TEAL, C_TINT_TEAL),
        ("Transporte HTTP", ["<i>R</i><sub>api</sub> = 3 (<i>backoff</i> exponencial, <i>T</i><sub>api</sub> = 60 s); <code>STATUS_API_ERROR</code> fora das métricas lógicas"], C_AMBER, C_TINT_AMBER),
    ]
    for i, (t, lines, acc, bg) in enumerate(topics):
        add_card(s, 0.60, 1.06 + i * 1.94, 5.65, 1.76, t, lines, fill_color=bg, border_color=acc if i > 0 else C_BORDER,
                 accent_color=acc, title_size=14.5, body_size=14.0, line_spacing=1.20, space_after=4.0)
    add_rect(s, 6.45, 1.06, 6.28, 5.76, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.9, rounded=True, radius=0.02)
    add_rect(s, 6.45, 1.06, 6.28, 0.38, fill_color=C_PRIMARY)
    add_textbox(s, 6.60, 1.11, 5.98, 0.28, ["<b>Listagem 4.1 — Grafo JSON <code>dungeon_sample_01</code> (sem coordenadas 3D)</b>"],
                font_size=11.0, color=C_WHITE, margin_lr=0.0, margin_tb=0.0)
    json_lines = [
        '{',
        '  "metadata": {',
        '    "level_id": "dungeon_sample_01",',
        '    "theme": "ancient_ruins",',
        '    "target_room_count": 5, "max_branch_degree": 4,',
        '    "description": "Masmorra com hub, ala opcional e dep."',
        '  },',
        '  "nodes": [',
        '    {"id": "r_start",  "role": "start",       "is_optional": false,',
        '     "provides_conditions": [], "tags": ["entrance"]},',
        '    {"id": "r_hub",    "role": "junction",    "is_optional": false,',
        '     "provides_conditions": [], "tags": ["hall", "junction"]},',
        '    {"id": "r_trial",  "role": "progression", "is_optional": false,',
        '     "provides_conditions": ["cond_mechanism_a"], "tags": ["arena"]},',
        '    {"id": "r_alcove", "role": "optional",    "is_optional": true,',
        '     "provides_conditions": [], "tags": ["side_chamber"]},',
        '    {"id": "r_goal",   "role": "goal",        "is_optional": false,',
        '     "provides_conditions": [], "tags": ["sanctum", "goal"]}',
        '  ],',
        '  "edges": [',
        '    {"source": "r_start", "target": "r_hub",    "required_conditions": []},',
        '    {"source": "r_hub",   "target": "r_trial",  "required_conditions": []},',
        '    {"source": "r_hub",   "target": "r_alcove", "required_conditions": []},',
        '    {"source": "r_hub",   "target": "r_goal",',
        '     "required_conditions": ["cond_mechanism_a"]}',
        '  ]',
        '}',
    ]
    add_textbox(s, 6.58, 1.50, 6.02, 5.22, json_lines, font_size=9.5, color=C_TEXT, font_name=FONT_MONO,
                line_spacing=1.12, space_after=0.5, margin_lr=0.04, margin_tb=0.04)
    set_notes(s, None, times, "Apêndice B — Listagem 4.1 completa e política HTTP.")


def build_appendix_c(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, "Apêndice C", "Apêndice C", "Catálogo Greybox e Formulação da Camada C1", "Material de Apoio")
    add_image_fit(s, assets["fig_4_5_anatomia_prefabs.png"]["path"], 0.60, 1.04, 6.40, 5.44)
    add_caption(s, 0.60, 6.52, 6.40, "<b>Fig. 4.5:</b> Anatomia 3D de <i>prefabs</i> e planta <i>XZ</i> (<i>u</i><sub>grid</sub> = 4 m). <i>Fonte: Autor (2026).</i>")
    items = [
        ("Invariantes do catálogo", ["Conectores <code>Marker3D</code> nos pontos médios (2 m); AABB exata a 90°; <i>w</i><sub>pass</sub> ≥ 2,0 m, <i>h</i><sub>pass</sub> ≥ 2,4 m, <i>t</i><sub>wall</sub> ≥ 0,40 m"], C_TEAL, C_TINT_TEAL, 1.54),
        ("Encaixe fechado (CSP em ordem BFS)", [
            "<b>R<sub>Y</sub>(<i>θ</i><sub>v</sub>)·n<sub>cv</sub><sup>loc</sup> = −n<sub>exit</sub><sup>w</sup></b>",
            "<b>p<sub>v</sub> = q<sub>exit</sub><sup>w</sup> − R<sub>Y</sub>(<i>θ</i><sub>v</sub>)·q<sub>cv</sub><sup>loc</sup></b>",
        ], C_PRIMARY, C_TINT_BLUE, 1.42),
        ("Sem colisões", ["int(AABB<sub>i</sub><sup><i>ε</i></sup>) ∩ int(AABB<sub>j</sub><sup><i>ε</i></sup>) = ∅ (2<i>ε</i> = 2 mm), <i>forward checking</i> (<i>f</i><sub>livre</sub> ≥ <i>d</i><sub>pend</sub>) e <i>backtracking</i> até <i>B</i><sub>max</sub> = 1000"], C_AMBER, C_TINT_AMBER, 1.54),
        ("Falha formal", ["<code>STATUS_GEOMETRIC_FAILURE</code> sem remoção destrutiva de ativos"], C_RED, C_TINT_RED, 0.86),
    ]
    cur_y = 1.04
    for t, lines, acc, bg, hc in items:
        add_card(s, 7.20, cur_y, 5.53, hc, t, lines, fill_color=bg, border_color=acc, accent_color=acc,
                 title_size=13.8, body_size=12.8, line_spacing=1.14, space_after=4.0)
        cur_y += hc + 0.10
    set_notes(s, None, times, "Apêndice C — catálogo greybox e equações da Camada C1.")


def build_appendix_d(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, "Apêndice D", "Apêndice D", "Parâmetros e Proteções da Camada C2", "Material de Apoio")
    items = [
        ("Geração síncrona", ["<code>bake_navigation_mesh(false)</code> + sincronização forçada no <code>NavigationServer3D</code>"], C_TEAL, C_SURFACE, 1.50),
        ("Auditoria bilateral A*", ["Início → objetivo e início → todas as salas (âncoras nominais não projetadas)"], C_PRIMARY, C_TINT_BLUE, 1.50),
        ("Tolerâncias físicas", ["Faixa livre ≥ 0,90 m (<i>r</i><sub>a</sub> = 0,40 m, <code>cell_size</code> ≤ 0,15 m) • <i>δ</i><sub>nav</sub><sup>xz</sup> = 0,25 m &lt; <i>t</i><sub>wall</sub> = 0,40 m • pertinência AABB • <code>cell_height</code> + <i>ε</i><sub>y</sub> = 0,15 m".replace("&lt;", "<")], C_GREEN, C_TINT_GREEN, 2.42),
    ]
    cur_y = 1.06
    for t, lines, acc, bg, hc in items:
        add_card(s, 0.60, cur_y, 4.95, hc, t, lines, fill_color=bg, border_color=acc if bg != C_SURFACE else C_BORDER,
                 accent_color=acc, title_size=14.5, body_size=13.8, line_spacing=1.18, space_after=4.0)
        cur_y += hc + 0.16
    add_image_fit(s, assets["fig_4_7_auditoria_c2.png"]["path"], 5.75, 1.04, 6.98, 5.44)
    add_caption(s, 5.75, 6.52, 6.98, "<b>Fig. 4.7:</b> (a) erosão <i>Recast</i> e (b) bloqueio de <i>snap</i>, AABB e vertical. <i>Fonte: Autor (2026).</i>")
    set_notes(s, None, times, "Apêndice D — parâmetros e proteções da Camada C2 (Fig. 4.7).")


def build_appendix_e(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, "Apêndice E", "Apêndice E", "Trabalhos Relacionados (Detalhes) e Trabalhos Futuros", "Material de Apoio")
    add_card(
        s, 0.60, 1.06, 5.15, 3.30, "Números-chave da literatura",
        [
            "• <b>RoomPlanner</b> (Sun et al., 2025): cômodo único, ~20 min <i>offline</i>",
            "• <b>UnrealLLM</b> (Tang et al., 2025): terreno aberto, sem missão",
            "• <b>Xu &amp; Verbrugge (2025a)</b>: arena única + SA; 25,38% de aderência relacional; 9,5% de chaves inalcançáveis".replace("&amp;", "&"),
            "• <b>Xu &amp; Verbrugge (2025b)</b>: <i>offline</i>, reparo destrutivo na Unity; 3,47% irreparáveis".replace("&amp;", "&"),
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_PRIMARY,
        title_size=14.5, body_size=12.8, line_spacing=1.15, space_after=5.0, top_bar=True
    )
    add_card(
        s, 0.60, 4.52, 5.15, 2.30, "Trabalhos futuros",
        ["• Ciclos espaciais (planaridade — Boyer–Myrvold) e múltiplos pavimentos",
         "• Portas/mecânicas dinâmicas, múltiplos LLMs e avaliação com jogadores"],
        fill_color=C_TINT_AMBER, border_color=C_AMBER, accent_color=C_AMBER,
        title_size=14.5, body_size=12.8, line_spacing=1.15, space_after=5.0, top_bar=True
    )
    add_image_fit(s, assets["fig_3_4a_falhas_3d.png"]["path"], 5.95, 1.06, 6.78, 2.48)
    add_caption(s, 5.95, 3.58, 6.78, "<b>Fig. 3.4(a):</b> Colisões, oclusão e objetos flutuantes (LayoutGPT/LayoutVLM). <i>Fonte: Feng et al. (2026).</i>")
    add_image_fit(s, assets["fig_3_6_xu_verbrugge_multiandar.png"]["path"], 5.95, 3.96, 6.78, 2.48)
    add_caption(s, 5.95, 6.48, 6.78, "<b>Fig. 3.6:</b> Geração multiandar <i>offline</i> com SA e reparo destrutivo. <i>Fonte: Xu &amp; Verbrugge (2025b).</i>".replace("&amp;", "&"))
    set_notes(s, None, times, "Apêndice E — detalhes dos trabalhos relacionados e trabalhos futuros.")


def build_appendix_f(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, "Apêndice F", "Apêndice F", "Referências Bibliográficas Principais", "Material de Apoio")
    refs_left = [
        "• <b>Dormans (2010)</b> — Missão e espaço em <i>Level Design</i>",
        "• <b>van der Linden et al. (2013, 2014)</b> — Grafos e masmorras",
        "• <b>Ericson (2004)</b> — <i>Real-Time Collision Detection</i> (AABBs)",
        "• <b>Snook (2000); Hart et al. (1968)</b> — <i>NavMesh</i> e busca <i>A</i>*",
        "• <b>Russell &amp; Norvig (2021)</b> — CSP e <i>backtracking</i>".replace("&amp;", "&"),
        "• <b>Wazlawick (2014)</b> — Metodologia de Pesquisa para CC",
    ]
    refs_right = [
        "• <b>Nasir et al. (2024)</b> — <i>Word2World</i> (2D, reparo PCG e <i>A</i>*)",
        "• <b>Sun et al. (2025)</b> — <i>RoomPlanner</i> (3D, colisão e <i>A</i>*)",
        "• <b>Xu &amp; Verbrugge (2025a, 2025b)</b> — GLDL+SA e Unity".replace("&amp;", "&"),
        "• <b>Tang et al. (2025)</b> — <i>UnrealLLM</i> (LLM + JSON na UE5)",
        "• <b>Feng et al. (2026)</b> — Limitações físicas em geração 3D",
        "• <b>Bandeali (2026)</b> — <i>Generative AI &amp; The Level Designer</i>".replace("&amp;", "&"),
    ]
    add_rect(s, 0.60, 1.10, 12.13, 5.70, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.85, rounded=True, radius=0.02)
    add_textbox(s, 0.85, 1.35, 5.80, 5.30, refs_left, font_size=14.5, line_spacing=1.25, space_after=12.0, margin_lr=0.02, margin_tb=0.02)
    add_textbox(s, 6.80, 1.35, 5.80, 5.30, refs_right, font_size=14.5, line_spacing=1.25, space_after=12.0, margin_lr=0.02, margin_tb=0.02)
    set_notes(s, None, times, "Apêndice F — referências bibliográficas principais.")


# ---------------------------------------------------------------------------
# VALIDACAO PROGRAMATICA E PONTO DE ENTRADA
# ---------------------------------------------------------------------------
N_MAIN = 21
N_APPENDIX = 6
TARGET_MIN = 26.0


def _slide_texts(slide) -> List[str]:
    out: List[str] = []
    for shp in slide.shapes:
        if shp.has_text_frame:
            out.append(shp.text_frame.text)
        if getattr(shp, "has_table", False) and shp.has_table:
            for row in shp.table.rows:
                for cell in row.cells:
                    out.append(cell.text_frame.text)
    return out


def validate_presentation(prs: Presentation, times: List[float], manifest: Dict[str, Dict[str, object]]) -> Dict[int, int]:
    """27 slides (21 principais = 26,0 min + 6 apendices), imagens sem distorcao, titulacao e termos banidos."""
    assert len(prs.slides) == N_MAIN + N_APPENDIX, f"Esperado {N_MAIN + N_APPENDIX} slides, obtido {len(prs.slides)}"
    assert len(times) == N_MAIN, f"Esperados {N_MAIN} tempos principais, obtido {len(times)}"
    assert abs(sum(times) - TARGET_MIN) < 1e-6, f"Tempo total deve ser {TARGET_MIN} min, obtido {sum(times)}"

    forbidden = (
        "\\mathbb", "\\wedge", "\\le ", "\\ge ", "\\text{", "\\mathcal", "\\operatorname",
        "\\neg", "\\iff", "_{", "^{", "**", "<b>", "</b>", "<i>", "</i>", "<br>",
        "<code>", "</code>", "<sub>", "</sub>", "<sup>", "</sup>", "&lt;", "&gt;", "&amp;",
    )
    banned_terms = (
        "wilson", "fisher", "mcnemar", "mann-whitney", "mann–whitney",
        "manifesto congelado", "congelamento do manifesto",
    )
    words: Dict[int, int] = {}
    pic_count = 0
    for s_idx, slide in enumerate(prs.slides, start=1):
        assert slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip(), f"Slide {s_idx} sem notas"
        texts = _slide_texts(slide)
        for txt in texts + [slide.notes_slide.notes_text_frame.text]:
            for tok in forbidden:
                assert tok not in txt, f"Token proibido '{tok}' no Slide {s_idx}: {txt}"
            for bterm in banned_terms:
                assert bterm not in txt.lower(), f"Termo banido '{bterm}' no Slide {s_idx}: {txt}"
        for shp in slide.shapes:
            if shp.shape_type == 13:  # PICTURE
                pic_count += 1
                ratio_slide = shp.width / shp.height
                assert any(abs(ratio_slide - info["size"][0] / info["size"][1]) < 0.01 for info in manifest.values()), (
                    f"Slide {s_idx}: imagem com proporcao fora do esperado ({ratio_slide:.4f})"
                )
        joined = " ".join(texts)
        if s_idx in (1, N_MAIN):
            assert "Prof. Dr. Wagner Ferreira de Barros" in joined, f"Slide {s_idx} sem 'Prof. Dr. Wagner Ferreira de Barros'"
        if 2 <= s_idx <= N_MAIN:
            assert f"{s_idx} / {N_MAIN}" in joined, f"Slide {s_idx} sem rodape '{s_idx} / {N_MAIN}'"
        if s_idx > N_MAIN:
            ap_tag = f"Apêndice {'ABCDEF'[s_idx - N_MAIN - 1]}"
            assert ap_tag in joined and ap_tag.upper() in joined, f"Slide {s_idx} sem selo/rodape '{ap_tag}'"
        if s_idx <= N_MAIN:
            content = [t for t in texts if t != FOOTER_TEXT and not re.fullmatch(r"\d+ / \d+", t.strip())]
            words[s_idx] = sum(len(t.split()) for t in content)

    assert len(manifest) == 14, f"Esperadas 14 imagens em assets/, encontradas {len(manifest)}"
    assert pic_count == 10, f"Esperadas 10 imagens nos slides, inseridas {pic_count}"
    for name, info in manifest.items():
        with Image.open(info["path"]) as im:
            dpi = im.info.get("dpi", (0, 0))
            assert round(dpi[0]) == 300 and round(dpi[1]) == 300, f"{name} DPI invalido: {dpi}"
    return words


def main() -> int:
    manifest = prepare_assets()

    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)

    times: List[float] = []
    # 21 slides principais (total = 26,0 min)
    build_slide_01(prs, times)
    build_slide_02(prs, manifest, times)
    build_slide_03(prs, manifest, times)
    build_slide_04(prs, manifest, times)
    build_slide_05(prs, times)
    build_slide_06(prs, times)
    build_slide_07(prs, manifest, times)
    build_slide_08(prs, times)
    build_slide_09(prs, times)
    build_slide_10(prs, times)
    build_slide_11(prs, manifest, times)
    build_slide_12(prs, times)
    build_slide_13(prs, times)
    build_slide_14(prs, manifest, times)
    build_slide_15(prs, manifest, times)
    build_slide_16(prs, times)
    build_slide_17(prs, times)
    build_slide_18(prs, times)
    build_slide_19(prs, times)
    build_slide_20(prs, times)
    build_slide_21(prs, times)

    # 6 apendices para arguicao (Slides 22 a 27)
    build_appendix_a(prs, manifest, times)
    build_appendix_b(prs, times)
    build_appendix_c(prs, manifest, times)
    build_appendix_d(prs, manifest, times)
    build_appendix_e(prs, manifest, times)
    build_appendix_f(prs, times)

    words = validate_presentation(prs, times, manifest)
    OUTPUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))
    if SLIDES_COPY_PPTX.parent.exists():
        shutil.copy2(OUTPUT_PPTX, SLIDES_COPY_PPTX)

    print(f"PPTX gerado com sucesso: {OUTPUT_PPTX}")
    if SLIDES_COPY_PPTX.exists():
        print(f"Copia sincronizada: {SLIDES_COPY_PPTX}")
    print(f"Total de slides: {len(prs.slides)} ({N_MAIN} principais + {N_APPENDIX} apendices) | "
          f"Tempo total principais: {sum(times):.1f} min")
    print("Palavras por slide principal (inclui titulo e cabecalho):")
    for idx in sorted(words):
        print(f"  Slide {idx:2d}: {words[idx]:3d} palavras | {_fmt_minutes(times[idx - 1])} min")
    return 0


if __name__ == "__main__":
    sys.exit(main())
