#!/usr/bin/env python3
"""Gerador da apresentacao academica de Defesa de Projeto de Monografia (TCC 1).

Reaproveita integralmente os 14 assets em 300 DPI de `apresentacao/assets/`
(sem reexportar nem modificar imagens) e gera `apresentacao/Defesa_TCC1_Gustavo.pptx`
(e sincroniza `Slides/Defesa_TCC1_Gustavo.pptx`) com 20 slides principais (23,0 min)
e 4 slides de Apendice ao final, em tema claro compativel com Google Slides.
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
from pptx.enum.shapes import MSO_SHAPE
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
        [f"<b>{title}</b>"], font_size=24.0, color=C_PRIMARY, margin_lr=0.0, margin_tb=0.0
    )
    add_rect(slide, 0.60, 0.92, 12.13, 0.015, fill_color=C_BORDER_SUB)

    add_rect(slide, 0.60, 6.98, 12.13, 0.015, fill_color=C_BORDER_SUB)
    add_textbox(
        slide, 0.60, 7.04, 10.00, 0.28,
        [FOOTER_TEXT], font_size=10.0, color=C_MUTED, margin_lr=0.0, margin_tb=0.0
    )
    page_tag = f"{slide_num} / 20" if isinstance(slide_num, int) else slide_num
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


def build_slide_02(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 2, "Bloco 1 · Introdução", "Contextualização e Motivação", "Introdução (1/4)")

    add_image_fit(s, assets["fig_1_1_contextualizacao.png"]["path"], 0.60, 1.04, 12.13, 4.18)
    add_textbox(
        s, 0.60, 5.24, 12.13, 0.24,
        ["<b>Figura 1.1:</b> (a) Ambiente 3D multi-salas (Hammer/L4D2) e (b) partição BSP clássica sem regras de missão. <i>Fonte: Xu & Verbrugge (2025b); Shaker et al. (2016).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 5.54, 12.13, 1.28, None,
        [
            "• <b><i>Level Design</i> 3D:</b> missão (lógica) + espaço (geometria) com alto custo manual",
            "• <b>PCG clássica:</b> garantias formais, porém regras rígidas e pouco intuitivas",
            "• <b>LLMs:</b> controle via linguagem natural, mas fases exigem validade funcional",
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_PRIMARY,
        body_size=14.0, line_spacing=1.15, space_after=4.0
    )

    set_notes(s, 0.75, times)


def build_slide_03(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 3, "Bloco 1 · Problema de Pesquisa", "Problema de Pesquisa", "Introdução (2/4)")

    add_image_fit(s, assets["fig_1_2_inconsistencias.png"]["path"], 0.60, 1.04, 12.13, 3.24)
    add_textbox(
        s, 0.60, 4.30, 12.13, 0.24,
        ["<b>Figura 1.2:</b> Falhas sem validação acoplada: (a) <i>clipping</i>, (b) corte na <i>NavMesh</i> e (c) erro lógico ilustrativo. <i>Fonte: Autor (2026); (c) via Dormans (2010).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.62, 12.13, 1.06, None,
        [
            "• <b>Falta de <i>Spatial Grounding</i>:</b> LLMs predizem <i>tokens</i> sem modelo geométrico em ℝ³",
            "• <b>Geração direta:</b> causa <i>clipping</i>, obstrução na <i>NavMesh</i> e <i>deadlocks</i> lógicos",
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_RED,
        body_size=14.5, line_spacing=1.16, space_after=5.0
    )

    add_card(
        s, 0.60, 5.78, 12.13, 1.04, "Questão Central de Pesquisa",
        [
            "<i>Arquitetura híbrida aumenta validade simultânea e aderência frente à geração direta?</i>",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=13.5, body_size=14.5, line_spacing=1.15, space_after=2.0
    )

    set_notes(s, 1.0, times)


def build_slide_04(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 4, "Bloco 1 · Hipóteses e Solução", "Hipóteses de Pesquisa (H₁ e H₂) e Ideia da Solução", "Introdução (3/4)")

    add_image_fit(s, assets["fig_1_3_ideia_solucao.png"]["path"], 0.60, 1.04, 12.13, 3.40, pad=0.06)
    add_textbox(
        s, 0.60, 4.52, 12.13, 0.24,
        ["<b>Figura 1.3:</b> Geração Direta (linha de base) vs. Arquitetura Híbrida proposta em <code>dungeon_sample_01</code> (<i>layout</i> 3D ilustrativo). <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.84, 12.13, 1.98, None,
        [
            "• <b><i>H</i><sub>1</sub> (Arquitetura Híbrida):</b> separar lógica (LLM) e espaço (Godot) eleva validade e aderência sob o mesmo nº de chamadas",
            "• <b><i>H</i><sub>2</sub> (Retroalimentação):</b> <i>feedback</i> iterativo reduz falhas sintáticas, topológicas e lógicas nos grafos",
            "• <b>Princípio:</b> LLM gera apenas grafo JSON (sem coordenadas); Godot valida e constrói",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        body_size=14.0, line_spacing=1.18, space_after=6.0
    )

    set_notes(s, 1.0, times)


def build_slide_05(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 5, "Bloco 1 · Objetivos", "Objetivos", "Introdução (4/4)")

    add_card(
        s, 0.60, 1.08, 12.13, 1.38, "Objetivo Geral",
        [
            "• Investigar se a <b>arquitetura híbrida (LLM + Godot)</b> eleva validade simultânea e aderência frente à <b>geração direta</b>",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=15.0, body_size=15.0, line_spacing=1.20, space_after=4.0
    )

    specs = [
        ("OE1 · Paridade (k = 1)", ["Comparar validade lógica, geométrica, navegacional e composta (<i>k</i> = 1)"], C_PRIMARY),
        ("OE2 · Retroalimentação", ["Verificar a contribuição da retroalimentação iterativa nas falhas do grafo"], C_TEAL),
        ("OE3 · Complexidade Estrutural", ["Avaliar impacto da complexidade estrutural global (3 níveis)"], C_SECONDARY),
        ("OE4 · Sucesso Efetivo e Custo", ["Comparar sucesso efetivo, tempo, <i>tokens</i> e inspeção visual descritiva"], C_GREEN),
    ]
    w_c, h_c = 5.95, 1.96
    for idx, (t, lines, acc) in enumerate(specs):
        col = idx % 2
        row = idx // 2
        add_card(
            s, 0.60 + col * (w_c + 0.23), 2.68 + row * (h_c + 0.20), w_c, h_c, t, lines,
            fill_color=C_SURFACE, accent_color=acc, title_size=15.0, body_size=14.8, line_spacing=1.22, space_after=4.0
        )

    set_notes(s, 0.75, times)


def build_slide_06(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 6 (antigo Slide 7): Tríplice Dissociação da Solvabilidade Estrutural."""
    s = blank_slide(prs)
    add_chrome(s, 6, "Bloco 2 · Fundamentação e Relacionados", "Tríplice Dissociação da Solvabilidade Estrutural", "Fundamentação e Relacionados (1/2)")

    add_image_fit(s, assets["fig_2_3_triplice_dissociacao.png"]["path"], 0.60, 1.04, 12.13, 3.88)
    add_textbox(
        s, 0.60, 4.96, 12.13, 0.24,
        ["<b>Figura 2.3:</b> Tríplice dissociação entre validade lógica, validade geométrica e navegabilidade física na <i>NavMesh</i> em fases 3D. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 5.26, 12.13, 1.56, None,
        [
            "• <b>Dimensões independentes:</b> ausência de colisão ≠ navegável ≠ logicamente solúvel",
            "• <b>Solvabilidade Estrutural:</b> Validade Lógica <b>∧</b> Validade Geométrica <b>∧</b> Navegabilidade (<i>A</i>*)",
            "• <b>Escopo:</b> pré-requisito estrutural necessário à jogabilidade",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        body_size=14.2, line_spacing=1.18, space_after=5.0
    )

    set_notes(s, 1.0, times)


def build_slide_07(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 7 (antigo Slide 9): Síntese Comparativa e Posicionamento."""
    s = blank_slide(prs)
    add_chrome(s, 7, "Bloco 2 · Fundamentação e Relacionados", "Síntese Comparativa e Posicionamento", "Fundamentação e Relacionados (2/2)")

    headers = [
        "Trabalho",
        "Entrada / Repr.",
        "Geração Espacial",
        "Colisões",
        "NavMesh / Lógica",
        "Controle",
    ]
    rows = [
        [
            "<b>van der Linden (2013)</b>",
            "Regras; grafo",
            "Grade 2D → 3D",
            "Rígida em grade",
            "Causalidade; sem <i>NavMesh</i>",
            "Gramática manual",
        ],
        [
            "<b>Word2World (2024)</b>",
            "Texto; matriz 2D",
            "Grade 2D",
            "Reparo em matriz",
            "<i>A</i>* 2D; sem 3D",
            "Iterativa 2D",
        ],
        [
            "<b>RoomPlanner (2025)</b>",
            "Texto; nuvem + LLM",
            "Contínua (1 cômodo)",
            "IoU<sub>3D</sub> + remoção",
            "<i>A</i>* 2D",
            "<i>Offline</i> (~20 min)",
        ],
        [
            "<b>Xu & Verbrugge (2025a/b)</b>",
            "GLDL (a) / DB <i>offline</i> (b)",
            "SA arena / DFS+SA",
            "<i>Soft</i> + remoção",
            "9,5% inalc. / 3,47% irrep.",
            "Sob demanda / <i>offline</i>",
        ],
        [
            "<b>UnrealLLM (2025)</b>",
            "Texto; JSON + <i>splines</i>",
            "Procedural UE5",
            "Dispersão UE5",
            "Terreno (sem missão)",
            "Autônoma",
        ],
        [
            "<b>Proposta deste TCC <i>(características previstas)</i></b>",
            "<b>Texto; JSON (sem 3D)</b>",
            "<b>Modular árvore ℝ³</b>",
            "<b>AABBs rígidas</b>",
            "<b>DAG <i>G</i><sub>dep</sub> + <i>NavMesh/A*</i></b>",
            "<b>Godot (<code>.tscn</code>)</b>",
        ],
    ]

    tbl_shape = s.shapes.add_table(7, 6, Inches(0.60), Inches(1.06), Inches(12.13), Inches(4.64))
    tbl = tbl_shape.table
    for ci, cw in enumerate([2.55, 1.90, 1.88, 1.80, 2.25, 1.75]):
        tbl.columns[ci].width = Inches(cw)

    tbl.rows[0].height = Inches(0.42)
    for ci, htxt in enumerate(headers):
        style_cell(
            tbl.cell(0, ci), [f"<b>{htxt}</b>"], font_size=11.5, color=C_WHITE,
            fill_color=C_PRIMARY, align=PP_ALIGN.CENTER, border_hex="1E3A8A"
        )

    for ri, rdata in enumerate(rows, start=1):
        tbl.rows[ri].height = Inches(0.68 if ri == len(rows) else 0.70)
        is_tcc = (ri == len(rows))
        bg = C_TINT_GREEN if is_tcc else (C_WHITE if ri % 2 == 1 else C_SURFACE)
        tc = C_GREEN if is_tcc else C_TEXT
        b_hex = "047857" if is_tcc else "CBD5E1"
        for ci, val in enumerate(rdata):
            style_cell(
                tbl.cell(ri, ci), [val], font_size=11.5, color=tc,
                fill_color=bg, align=PP_ALIGN.LEFT, border_hex=b_hex
            )

    tags = [
        ("Prompt sob demanda 3D", C_PRIMARY, C_TINT_BLUE),
        ("Encaixe rígido sem remoção destrutiva", C_TEAL, C_TINT_TEAL),
        ("DAG + NavMesh/A* na Godot", C_SECONDARY, C_TINT_BLUE),
        ("Cenas\u00a0.tscn editáveis", C_GREEN, C_TINT_GREEN),
    ]
    w_t = 2.91
    for i, (txt, col, bg) in enumerate(tags):
        tx = 0.60 + i * (w_t + 0.163)
        add_rect(s, tx, 5.92, w_t, 0.82, fill_color=bg, border_color=col, border_pt=1.0, rounded=True, radius=0.08)
        add_textbox(
            s, tx + 0.08, 5.96, w_t - 0.16, 0.74, [f"<b>{txt}</b>"],
            font_size=12.5, color=col, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.12
        )

    set_notes(s, 1.5, times)


def build_slide_08(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 8 (antigo Slide 11): Método de Pesquisa em 6 Etapas."""
    s = blank_slide(prs)
    add_chrome(s, 8, "Bloco 3 · Metodologia", "Método de Pesquisa em 6 Etapas", "Metodologia (1/10)")

    add_image_fit(s, assets["fig_4_1_metodo_pesquisa.png"]["path"], 0.60, 1.04, 12.13, 3.88)
    add_textbox(
        s, 0.60, 4.96, 12.13, 0.24,
        ["<b>Figura 4.1:</b> Seis etapas do método de pesquisa para testar <i>H</i><sub>1</sub> e <i>H</i><sub>2</sub>. <i>Fonte: Autor (2026); Wazlawick (2014).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 5.26, 12.13, 1.56, None,
        [
            "• <b>Caracterização:</b> pesquisa aplicada, descritiva e comparativa, experimental controlada (Wazlawick, 2014)",
            "• <b>Abordagem:</b> coleta quantitativa em lote + inspeção qualitativa visual",
            "• <b>Salvaguardas pré-coleta:</b> Etapa 2 (testes <i>ground-truth</i>) e Etapa 4 (piloto + calibração antes de fixar a configuração)",
        ],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        body_size=14.0, line_spacing=1.15, space_after=4.0
    )

    set_notes(s, 1.0, times)


def build_slide_09(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 9 (antigo Slide 12): Visão Geral da Arquitetura Híbrida."""
    s = blank_slide(prs)
    add_chrome(s, 9, "Bloco 3 · Metodologia", "Visão Geral da Arquitetura Híbrida", "Metodologia (2/10)")

    add_image_fit(s, assets["fig_4_2_arquitetura_hibrida.png"]["path"], 0.60, 1.04, 5.55, 5.46)
    add_textbox(
        s, 0.60, 6.54, 5.55, 0.28,
        ["<b>Figura 4.2:</b> Fluxo das Etapas A, B e C na Godot Engine. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    stages = [
        ("Etapa A · LLM Semântico", ["LLM gera grafo lógico em JSON (sem coordenadas 3D)"], C_SECONDARY, C_TINT_BLUE),
        ("Etapa B · Validação e Loop", ["Validação B1/B2 + <i>feedback</i> iterativo (até <i>N</i><sub>max</sub>)"], C_AMBER, C_TINT_AMBER),
        ("Etapa C · 3D e NavMesh/A*", ["Construção modular 3D (C1) + <i>NavMesh/A*</i> (C2) → Cena\u00a0<code>.tscn</code>"], C_TEAL, C_TINT_TEAL),
    ]
    for i, (t, lines, acc, bg) in enumerate(stages):
        add_card(
            s, 6.40, 1.08 + i * 1.94, 6.33, 1.72, t, lines,
            fill_color=bg, border_color=acc, accent_color=acc,
            title_size=15.5, body_size=15.0, line_spacing=1.22, space_after=4.0
        )

    set_notes(s, 1.0, times)


def build_slide_10(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 10 (antigo Slide 13): Fluxo em dungeon_sample_01."""
    s = blank_slide(prs)
    add_chrome(s, 10, "Bloco 3 · Metodologia", "Fluxo em dungeon_sample_01", "Metodologia (3/10)")

    add_image_fit(s, assets["fig_4_3_fluxo_representacoes.png"]["path"], 0.60, 1.04, 8.20, 5.44)
    add_textbox(
        s, 0.60, 6.52, 8.20, 0.30,
        ["<b>Figura 4.3:</b> Transformação progressiva de <code>dungeon_sample_01</code> em 4 quadros. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    items = [
        ("Entrada", ["Requisição em linguagem natural (5 salas, <i>hub</i>, ala opcional, 1 dependência)"], C_PRIMARY, C_SURFACE),
        ("Transformação", ["Texto → Grafo JSON → Validação B1/B2 → <i>Layout</i> 3D + <i>NavMesh</i>"], C_TEAL, C_TINT_TEAL),
        ("Nota Visual", ["Quadro 4 representa o resultado esperado no <b>TCC 2</b>"], C_GREEN, C_TINT_GREEN),
    ]
    for i, (t, lines, acc, bg) in enumerate(items):
        add_card(
            s, 9.00, 1.06 + i * 1.94, 3.73, 1.76, t, lines,
            fill_color=bg, border_color=acc if i > 0 else C_BORDER, accent_color=acc,
            title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=4.0
        )

    set_notes(s, 1.0, times)


def build_slide_11(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 11 (antigo Slide 14): Etapa A: Prompt em Camadas e Esquema JSON."""
    s = blank_slide(prs)
    add_chrome(s, 11, "Bloco 3 · Etapa A (LLM)", "Etapa A: Prompt em Camadas e Esquema JSON", "Metodologia (4/10)")

    topics = [
        ("Prompt (4 Camadas)", ["Sistema (proíbe coords.) • Regras • JSON Schema • Pedido"], C_PRIMARY, C_SURFACE),
        ("Estrutura do Grafo", ["<code>metadata</code>, <code>nodes</code> (5 papéis fechados) e <code>edges</code> bidirecionais"], C_TEAL, C_TINT_TEAL),
        ("Transporte HTTP", ["<i>R</i><sub>api</sub> = 3 (<i>backoff</i>, 60 s) separado das tentativas lógicas <i>k</i>"], C_AMBER, C_TINT_AMBER),
    ]
    for i, (t, lines, acc, bg) in enumerate(topics):
        add_card(
            s, 0.60, 1.06 + i * 1.94, 5.65, 1.76, t, lines,
            fill_color=bg, border_color=acc if i > 0 else C_BORDER, accent_color=acc,
            title_size=14.5, body_size=14.2, line_spacing=1.20, space_after=4.0
        )

    add_rect(s, 6.45, 1.06, 6.28, 5.76, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.9, rounded=True, radius=0.02)
    add_rect(s, 6.45, 1.06, 6.28, 0.38, fill_color=C_PRIMARY)
    add_textbox(
        s, 6.60, 1.11, 5.98, 0.28,
        ["<b>Listagem 4.1 — Grafo JSON <code>dungeon_sample_01</code> (sem coordenadas 3D)</b>"],
        font_size=11.0, color=C_WHITE, margin_lr=0.0, margin_tb=0.0
    )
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
    add_textbox(
        s, 6.58, 1.50, 6.02, 5.22,
        json_lines, font_size=9.5, color=C_TEXT, font_name=FONT_MONO,
        line_spacing=1.12, space_after=0.5, margin_lr=0.04, margin_tb=0.04
    )

    set_notes(s, 1.25, times)


def build_slide_12(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 12 (antigo Slide 15): Etapa B com B1, B2 e Feedback (state-replacement)."""
    s = blank_slide(prs)
    add_chrome(s, 12, "Bloco 3 · Etapa B (Validação)", "Etapa B: Validação (B1/B2) e Feedback Loop", "Metodologia (5/10)")

    add_card(
        s, 0.60, 1.04, 4.35, 1.50, "Camada B1",
        [
            "• Sintaxe JSON + esquema estrito (rejeita campos espaciais)",
            "• Integridade referencial e |<i>C</i><sub>active</sub>| ≤ 10",
        ],
        fill_color=C_SURFACE, accent_color=C_SECONDARY, title_size=14.0, body_size=12.6, line_spacing=1.14, space_after=4.0
    )

    add_card(
        s, 0.60, 2.66, 4.35, 2.48, "Camada B2 (6 Regras Polinomiais)",
        [
            "• Âncoras únicas (<code>start</code>/<code>goal</code>) e árvore conexa (|<i>E</i>| = |<i>V</i>| − 1, planar)",
            "• Rota obrigatória em <i>G</i><sub>req</sub> + DAG causal <i>G</i><sub>dep</sub> (Kahn)",
            "• Alcance total via BFS de ponto fixo + limite de grau <i>k</i><sub>max</sub>(<code>role</code>)",
        ],
        fill_color=C_TINT_AMBER, border_color=C_AMBER, accent_color=C_AMBER,
        title_size=14.0, body_size=12.5, line_spacing=1.14, space_after=4.5
    )

    add_card(
        s, 0.60, 5.26, 4.35, 1.56, "Feedback (State-Replacement)",
        [
            "• Reenvia só contrato + pedido + última saída + erros até <i>N</i><sub>max</sub> ∈ [3, 5] (parada binária)",
        ],
        fill_color=C_TINT_TEAL, border_color=C_TEAL, accent_color=C_TEAL,
        title_size=14.0, body_size=12.6, line_spacing=1.15, space_after=3.0
    )

    add_image_fit(s, assets["fig_4_4_taxonomia_b2.png"]["path"], 5.15, 1.04, 7.58, 5.44)
    add_textbox(
        s, 5.15, 6.50, 7.58, 0.32,
        ["<b>Figura 4.4:</b> Falhas B2: (a) ciclo em <i>G</i><sub>dep</sub>, (b) opcional em <i>G</i><sub>req</sub>, (c) desconexão/ciclo e (d) excesso de grau. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    set_notes(s, 1.75, times)


def build_slide_13(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 13 (antigo Slide 18): Etapa C com microadicao do catalogo greybox e Camada C1."""
    s = blank_slide(prs)
    add_chrome(s, 13, "Bloco 3 · Etapa C (Catálogo e Camada C1)", "Etapa C (Camada C1): Encaixe Rígido, AABBs e Backtracking", "Metodologia (6/10)")

    add_image_fit(s, assets["fig_4_6_passo_a_passo_c1.png"]["path"], 0.60, 1.04, 6.10, 5.44)
    add_textbox(
        s, 0.60, 6.52, 6.10, 0.30,
        ["<b>Figura 4.6:</b> Camada C1: poda/colisão → <i>backtrack</i>, encaixe L e árvore montada. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    items = [
        (
            "Catálogo e CSP em Ordem BFS",
            [
                "• <b>Catálogo <i>greybox</i> (<i>u</i><sub>grid</sub> = 4 m):</b> 4–6 salas, corredor reto/L e <i>wall caps</i> internos (AABB exata a 90°)",
                "• <b>CSP em ordem BFS:</b> predecessor único em árvore, sem fechamento de ciclos",
            ],
            C_PRIMARY, C_SURFACE, 1.74,
        ),
        (
            "Encaixe Fechado",
            [
                "<b>R<sub>Y</sub>(<i>θ</i><sub>v</sub>)·n<sub>cv</sub><sup>loc</sup> = −n<sub>exit</sub><sup>w</sup></b>",
                "<b>p<sub>v</sub> = q<sub>exit</sub><sup>w</sup> − R<sub>Y</sub>(<i>θ</i><sub>v</sub>)·q<sub>cv</sub><sup>loc</sup></b>",
            ],
            C_TEAL, C_TINT_TEAL, 1.30,
        ),
        (
            "Sem Colisões",
            ["AABBs disjuntas (tolerância 2<i>ε</i> = 2 mm), <i>forward checking</i> e <i>backtracking</i> (<i>B</i><sub>max</sub> = 1000)"],
            C_AMBER, C_TINT_AMBER, 1.42,
        ),
        (
            "Falha Formal",
            ["Encerramento explícito sem remoção destrutiva de ativos"],
            C_RED, C_TINT_RED, 1.02,
        ),
    ]
    cur_y = 1.04
    for t, lines, acc, bg, hc in items:
        add_card(
            s, 6.90, cur_y, 5.83, hc, t, lines,
            fill_color=bg, border_color=acc if bg != C_SURFACE else C_BORDER, accent_color=acc,
            title_size=13.8, body_size=12.8, line_spacing=1.14, space_after=4.0
        )
        cur_y += hc + 0.11

    set_notes(s, 1.5, times)


def build_slide_14(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Novo Slide 14 (antigo Slide 19): Etapa C (Camada C2): NavMesh Sincrona e Busca A*."""
    s = blank_slide(prs)
    add_chrome(s, 14, "Bloco 3 · Etapa C (Camada C2)", "Etapa C (Camada C2): NavMesh Síncrona e Busca A*", "Metodologia (7/10)")

    items = [
        ("Geração Síncrona", ["<code>bake_navigation_mesh(false)</code> + sincronização no <code>NavigationServer3D</code>"], C_TEAL, C_SURFACE, 1.56),
        ("Auditoria Bilateral A*", ["Início → objetivo e início → todas as salas (âncoras não projetadas)"], C_PRIMARY, C_TINT_BLUE, 1.66),
        ("Tolerâncias Físicas", ["Faixa livre ≥ 0,90 m • bloqueio de <i>snap</i> (<i>δ</i><sub>nav</sub><sup>xz</sup> = 0,25 m < <i>t</i><sub>wall</sub> = 0,40 m) • pertinência AABB • desacoplamento vertical (0,15 m)"], C_GREEN, C_TINT_GREEN, 2.16),
    ]
    cur_y = 1.06
    for t, lines, acc, bg, hc in items:
        add_card(
            s, 0.60, cur_y, 4.95, hc, t, lines,
            fill_color=bg, border_color=acc if bg != C_SURFACE else C_BORDER, accent_color=acc,
            title_size=14.5, body_size=13.8, line_spacing=1.18, space_after=4.0
        )
        cur_y += hc + 0.16

    add_image_fit(s, assets["fig_4_7_auditoria_c2.png"]["path"], 5.75, 1.04, 6.98, 5.44)
    add_textbox(
        s, 5.75, 6.52, 6.98, 0.30,
        ["<b>Figura 4.7:</b> Auditoria C2: (a) erosão <i>Recast</i> e (b) bloqueio de <i>snap</i>, AABB e vertical. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    set_notes(s, 1.5, times)


def build_slide_15(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 15 (antigo Slide 20): Addon na Godot 4.x e Verificacao Algoritmica."""
    s = blank_slide(prs)
    add_chrome(s, 15, "Bloco 3 · Integração e Verificação", "Addon na Godot 4.x e Verificação Algorítmica", "Metodologia (8/10)")

    add_card(
        s, 0.60, 1.12, 5.92, 5.64, "Addon (EditorPlugin / GDScript)",
        [
            "• <b><i>Dock</i> minimalista:</b> <i>prompt</i>, JSON/diagnósticos e cena <code>.tscn</code> editável",
            "• <b>Herança preservada:</b> <code>owner = edited_scene_root</code> só na raiz e nas <code>PackedScene</code>",
            "• <b><i>Batch runner</i>:</b> execução automática com <i>logs</i> em JSON e CSV",
        ],
        fill_color=C_SURFACE, accent_color=C_PRIMARY, title_size=15.5, body_size=14.8, line_spacing=1.22, space_after=14.0, top_bar=True
    )

    add_card(
        s, 6.81, 1.12, 5.92, 5.64, "Verificação Determinística (Etapa 2)",
        [
            "• <b>Suíte sintética <i>ground-truth</i>:</b> casos positivos e negativos para <b>B1–C2</b>",
            "• <b>Meta:</b> <b>100% de concordância</b> na suíte antes do LLM",
            "• <i>Observação:</i> verifica as regras previstas; <b>não prova ausência geral de erros</b>",
        ],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        title_size=15.5, body_size=14.8, line_spacing=1.22, space_after=14.0, top_bar=True
    )

    set_notes(s, 1.25, times)


def build_slide_16(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 16 (antigo Slide 21): Protocolo Experimental e Cenarios Estratificados."""
    s = blank_slide(prs)
    add_chrome(s, 16, "Bloco 3 · Protocolo Experimental", "Protocolo Experimental e Cenários Estratificados", "Metodologia (9/10)")

    add_card(
        s, 0.60, 1.06, 5.95, 1.72, "Tentativa Lógica Única (Versão fixa M = 1)",
        [
            "• <b>Controle (<i>k</i> = 1, direto)</b> vs. <b>Experimental (<i>k</i> = 1)</b>",
            "• Mesmo LLM (<i>M</i> = 1) e mesmo catálogo modular",
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.0, body_size=13.8, line_spacing=1.18, space_after=6.0
    )
    add_card(
        s, 6.78, 1.06, 5.95, 1.72, "Processo Iterativo (k ≤ N<sub>max</sub>)",
        [
            "• <b>Exp. (<i>k</i> = 1)</b> vs. <b>Exp. (<i>k</i> ≤ <i>N</i><sub>max</sub>)</b>",
            "• Avalia efeito conjunto na recuperação + custo extra (<i>k</i>, <i>tokens</i>, tempo)",
        ],
        fill_color=C_TINT_TEAL, border_color=C_TEAL, accent_color=C_TEAL,
        title_size=14.0, body_size=13.8, line_spacing=1.18, space_after=6.0
    )

    add_rect(s, 0.60, 2.90, 12.13, 0.44, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.8, rounded=True, radius=0.10)
    add_textbox(
        s, 0.78, 2.94, 11.77, 0.36,
        ["<b>Amostra (Tabs. 4.1–4.2):</b> 15 cenários (5/nível) × 5 repetições × 2 grupos = <b>150 execuções</b> + <b>12 de piloto</b>"],
        font_size=13.5, color=C_PRIMARY, valign=MSO_ANCHOR.MIDDLE, margin_lr=0.0, margin_tb=0.0
    )

    tbl_shape = s.shapes.add_table(4, 3, Inches(0.60), Inches(3.48), Inches(12.13), Inches(3.34))
    tbl = tbl_shape.table
    for ci, cw in enumerate([2.70, 5.83, 3.60]):
        tbl.columns[ci].width = Inches(cw)

    t_hdrs = ["Estrato (Complexidade)", "Alvo Estrutural por Prompt (Exemplo)", "Foco Experimental"]
    tbl.rows[0].height = Inches(0.42)
    for ci, h in enumerate(t_hdrs):
        style_cell(tbl.cell(0, ci), [f"<b>{h}</b>"], font_size=11.5, color=C_WHITE, fill_color=C_PRIMARY, align=PP_ALIGN.CENTER, border_hex="1E3A8A")

    t_rows = [
        [
            "<b>Nível 1 (4–6 salas)</b>",
            "ex. |<i>V</i>| = 5, 1 dep., 0 opcionais",
            "Sintaxe JSON e encaixe modular basal",
        ],
        [
            "<b>Nível 2 (7–10 salas)</b>",
            "ex. |<i>V</i>| = 8, 1 junção, 2 opcionais, 2 deps. paralelas",
            "Preservação de <i>G</i><sub>req</sub>, DAG e colisões",
        ],
        [
            "<b>Nível 3 (11–15 salas)</b>",
            "ex. |<i>V</i>| = 13, 2 junções, 2 alas opcionais, 3 deps. em DAG",
            "Estresse de <i>loop</i>, <i>B</i><sub>max</sub> e <i>NavMesh</i>",
        ],
    ]
    for ri, r in enumerate(t_rows, start=1):
        tbl.rows[ri].height = Inches(0.97)
        bg = C_WHITE if ri % 2 == 1 else C_SURFACE
        for ci, val in enumerate(r):
            style_cell(tbl.cell(ri, ci), [val], font_size=13.0, color=C_TEXT, fill_color=bg, align=PP_ALIGN.LEFT)

    set_notes(s, 1.5, times)


def build_slide_17(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 17 (antigo Slide 22): Metricas, Analise Comparativa e Recorte de Escopo."""
    s = blank_slide(prs)
    add_chrome(s, 17, "Bloco 3 · Métricas, Análise e Escopo", "Métricas, Análise Comparativa e Recorte de Escopo", "Metodologia (10/10)")

    cards = [
        (
            "1. Métrica Principal · Sucesso Efetivo",
            [
                "• <b><i>T</i><sub>sucesso</sub>:</b> conjunção por execução (<b><i>s</i><sub>i</sub> = <i>v</i><sub>i</sub> ∧ <i>a</i><sub>i</sub></b>) sobre <i>N</i><sub>exec</sub> e <i>N</i><sub>init</sub>",
                "• Exige critérios exatos do <i>prompt</i> (não basta faixa ou <code>metadata</code>)",
            ],
            C_PRIMARY, C_TINT_BLUE,
        ),
        (
            "2. Métricas Complementares",
            [
                "• <b><i>T</i><sub>val</sub></b> e taxas por camada (globais e condicionais em C1/C2)",
                "• Recuperação <b>Δ<sub>rec</sub></b>, tentativas <i>k</i>, <i>tokens</i> e tempo real",
            ],
            C_TEAL, C_TINT_TEAL,
        ),
        (
            "3. Análise Comparativa Descritiva",
            [
                "• Síntese por cenário (<b>15</b>) e por nível de complexidade (<b>3</b>)",
                "• Média, DP, mediana e IQR + <b>inspeção visual na Godot</b>",
            ],
            C_SECONDARY, C_SURFACE,
        ),
        (
            "4. Recorte TCC 2 vs. Futuros",
            [
                "• <b>TCC 2:</b> pavimento único, árvores bidirecionais e <i>NavMesh</i> estática",
                "• <b>Futuro:</b> ciclos (Boyer–Myrvold), multiandar, portas dinâmicas, múltiplos LLMs e jogadores",
            ],
            C_AMBER, C_SURFACE,
        ),
    ]
    w_c, h_c = 5.95, 2.78
    for idx, (t, lines, acc, bg) in enumerate(cards):
        col = idx % 2
        row = idx // 2
        add_card(
            s, 0.60 + col * (w_c + 0.23), 1.06 + row * (h_c + 0.20), w_c, h_c, t, lines,
            fill_color=bg, border_color=acc if bg != C_SURFACE else C_BORDER, accent_color=acc,
            title_size=15.0, body_size=14.0, line_spacing=1.20, space_after=8.0, top_bar=True
        )

    set_notes(s, 1.25, times)


def build_slide_18(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 18 (antigo Slide 23): Cronograma Tabela 5.1 (M1-M6) com folga para A7 e A8."""
    s = blank_slide(prs)
    add_chrome(s, 18, "Bloco 4 · Cronograma (Obrigatório)", "Cronograma de Execução do TCC 2 (M1 a M6)", "Cronograma (Tabela 5.1)")

    # Tabela nativa estilo Gantt — fidelidade 100% a Tabela 5.1 (Cronograma.tex / PDF p. 84 do TCC)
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
        style_cell(
            tbl.cell(0, ci), [f"<b>{h}</b>"], font_size=11.0, color=C_WHITE,
            fill_color=C_PRIMARY, align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER,
            border_hex="1E3A8A", margin_lr=0.06, margin_tb=0.02
        )

    for ri, (desc, stage, months, row_h) in enumerate(schedule, start=1):
        tbl.rows[ri].height = Inches(row_h)
        row_bg = C_WHITE if ri % 2 == 1 else C_SURFACE
        style_cell(
            tbl.cell(ri, 0), [desc], font_size=10.8, color=C_TEXT, fill_color=row_bg,
            align=PP_ALIGN.LEFT, margin_lr=0.07, margin_tb=0.02
        )
        style_cell(
            tbl.cell(ri, 1), [f"<b>{stage}</b>"], font_size=10.2, color=C_MUTED, fill_color=row_bg,
            align=PP_ALIGN.CENTER, margin_lr=0.03, margin_tb=0.02
        )
        for m_idx in range(1, 7):
            c = tbl.cell(ri, 1 + m_idx)
            if m_idx in months:
                style_cell(
                    c, ["<b>✓</b>"], font_size=12.0, color=C_WHITE, fill_color=C_PRIMARY,
                    align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, border_hex="FFFFFF", margin_lr=0.0, margin_tb=0.0
                )
            else:
                style_cell(
                    c, [""], font_size=10.0, color=C_MUTED, fill_color=row_bg,
                    align=PP_ALIGN.CENTER, border_hex="CBD5E1", margin_lr=0.02, margin_tb=0.02
                )

    add_card(
        s, 0.60, 5.62, 5.95, 1.18, "Marco 1 · Fim de M3",
        ["• <b>A1–A4</b> concluídos antes do experimento piloto (<b>A5</b>)"],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=13.5, body_size=13.5, line_spacing=1.15, space_after=2.0
    )
    add_card(
        s, 6.78, 5.62, 5.95, 1.18, "Marco 2 · Fim de M4",
        ["• <b>150 execuções</b> concluídas; <b>M5–M6</b> para análise, redação e defesa"],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        title_size=13.5, body_size=13.5, line_spacing=1.15, space_after=2.0
    )

    set_notes(s, 1.75, times)


def build_slide_19(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 19 (antigo Slide 24): Contribuicoes e Referencias."""
    s = blank_slide(prs)
    add_chrome(s, 19, "Bloco 4 — Contribuições e Referências", "Contribuições Esperadas e Referências Principais", "Contribuições e Referências")

    contribs = [
        ("1. Evidência Empírica em 3D", ["Evidência empírica da dissociação neuro-simbólica missão–espaço em 3D"], C_PRIMARY),
        ("2. Protocolo Reproduzível", ["Paridade em <i>k</i> = 1 e prioridade ao sucesso efetivo (<b><i>T</i><sub>sucesso</sub></b>)"], C_TEAL),
        ("3. Addon Determinístico Godot", ["Garantias construtivas na Godot 4.x sem remoção destrutiva"], C_GREEN),
    ]
    w_c = 3.91
    for i, (t, lines, acc) in enumerate(contribs):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 1.06, w_c, 2.18, t, lines,
            fill_color=C_TINT_BLUE if i == 0 else C_SURFACE,
            border_color=acc if i == 0 else C_BORDER,
            accent_color=acc, title_size=14.5, body_size=14.0, line_spacing=1.20, space_after=4.0, top_bar=True
        )

    add_rect(s, 0.60, 3.42, 12.13, 3.40, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.85, rounded=True, radius=0.02)
    add_rect(s, 0.60, 3.42, 12.13, 0.38, fill_color=C_PRIMARY)
    add_textbox(
        s, 0.78, 3.47, 11.77, 0.28,
        ["<b>REFERÊNCIAS-CHAVE</b>"],
        font_size=11.5, color=C_WHITE, margin_lr=0.0, margin_tb=0.0
    )

    refs_left = [
        "• <b>Dormans (2010)</b> — Missão e espaço em <i>Level Design</i>",
        "• <b>van der Linden et al. (2013, 2014)</b> — Grafos e masmorras",
        "• <b>Ericson (2004)</b> — <i>Real-Time Collision Detection</i> (AABBs)",
        "• <b>Snook (2000); Hart et al. (1968)</b> — <i>NavMesh</i> e busca <i>A</i>*",
        "• <b>Russell & Norvig (2021)</b> — CSP e <i>backtracking</i>",
        "• <b>Wazlawick (2014)</b> — Metodologia de Pesquisa para CC",
    ]
    refs_right = [
        "• <b>Nasir et al. (2024)</b> — <i>Word2World</i> (2D, reparo PCG e <i>A</i>*)",
        "• <b>Sun et al. (2025)</b> — <i>RoomPlanner</i> (3D, colisão e <i>A</i>*)",
        "• <b>Xu & Verbrugge (2025a, 2025b)</b> — GLDL+SA e Unity",
        "• <b>Tang et al. (2025)</b> — <i>UnrealLLM</i> (LLM + JSON na UE5)",
        "• <b>Feng et al. (2026)</b> — Limitações físicas em geração 3D",
        "• <b>Bandeali (2026)</b> — <i>Generative AI & The Level Designer</i>",
    ]
    add_textbox(
        s, 0.78, 3.94, 5.75, 2.78, refs_left, font_size=13.0, color=C_TEXT,
        line_spacing=1.22, space_after=5.0, margin_lr=0.02, margin_tb=0.02
    )
    add_textbox(
        s, 6.72, 3.94, 5.83, 2.78, refs_right, font_size=13.0, color=C_TEXT,
        line_spacing=1.22, space_after=5.0, margin_lr=0.02, margin_tb=0.02
    )

    set_notes(s, 1.0, times)


def build_slide_20(prs: Presentation, times: List[float]) -> None:
    """Novo Slide 20 (antigo Slide 25): Encerramento."""
    s = blank_slide(prs)
    set_slide_bg(s, C_BG)
    add_rect(s, 0.0, 0.0, SLIDE_W, 0.08, fill_color=C_PRIMARY)
    add_rect(s, 0.0, SLIDE_H - 0.14, SLIDE_W, 0.08, fill_color=C_PRIMARY)
    add_rect(s, 0.0, SLIDE_H - 0.06, SLIDE_W, 0.06, fill_color=C_SECONDARY)

    add_rect(s, 1.50, 1.30, 10.333, 4.85, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=1.0, rounded=True, radius=0.04)
    add_rect(s, 1.50, 1.30, 10.333, 0.09, fill_color=C_PRIMARY)

    add_textbox(
        s, 1.90, 1.65, 9.53, 0.34,
        ["<b>PROJETO DE MONOGRAFIA (TCC 1)</b>"],
        font_size=12.0, color=C_SECONDARY, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 2.12, 9.53, 0.85,
        ["<b>Obrigado pela atenção!</b>"],
        font_size=36.0, color=C_PRIMARY, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 3.05, 9.53, 0.50,
        ["<b>Espaço para dúvidas da banca</b>"],
        font_size=20.0, color=C_TEAL, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_rect(s, 4.80, 3.74, 3.733, 0.03, fill_color=C_BORDER)

    add_textbox(
        s, 1.90, 3.98, 9.53, 0.55,
        ["<i>Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte</i>"],
        font_size=14.0, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 4.62, 9.53, 0.45,
        ["<b>Gustavo Rafael Nunes Durães</b>  ·  Orientador: <b>Prof. Dr. Wagner Ferreira de Barros</b>"],
        font_size=15.0, color=C_TEXT, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 5.14, 9.53, 0.45,
        ["Bacharelado em Ciência da Computação — IFNMG Campus Montes Claros"],
        font_size=13.0, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )

    add_textbox(
        s, 10.80, 7.00, 1.93, 0.28,
        ["<b>20 / 20</b>"], font_size=10.0, color=C_PRIMARY, align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0
    )

    set_notes(s, 0.75, times)


# ---------------------------------------------------------------------------
# APENDICES DE APOIO A ARGUICAO (SLIDES 21 A 24)
# ---------------------------------------------------------------------------
def build_appendix_a(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Apendice A (antigo Slide 6): Dissociacao Missao vs. Espaco (Fig. 2.1)."""
    s = blank_slide(prs)
    add_chrome(s, "Apêndice A", "Apêndice A", "Dissociação Missão vs. Espaço", "Material de Apoio")

    add_image_fit(s, assets["fig_2_1_tres_niveis.png"]["path"], 0.60, 1.04, 12.13, 3.82)
    add_textbox(
        s, 0.60, 4.90, 12.13, 0.24,
        ["<b>Figura 2.1:</b> <code>dungeon_sample_01</code> em 3 níveis: (a) grafo <i>G</i>, (b) planta <i>XZ</i> (<i>u</i><sub>grid</sub> = 4 m) e (c) vista isométrica 3D ilustrativa. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 5.22, 12.13, 1.60, None,
        [
            "• <b>Missão (lógica):</b> topologia de progressão e dependências (Dormans, 2010)",
            "• <b>Espaço (físico):</b> realização modular em grade <i>u</i><sub>grid</sub> = 4 m no plano <i>y</i> = 0",
            "• <b>Desacoplamento:</b> um mesmo grafo admite múltiplas instanciações válidas",
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_PRIMARY,
        body_size=14.5, line_spacing=1.18, space_after=5.0
    )

    set_notes(s, None, times, "Apêndice A — material de apoio para arguição da banca (Dissociação Missão vs. Espaço).")


def build_appendix_b(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Apendice B (antigo Slide 8): Trabalhos Relacionados: Panorama e Limites em 3D (Figs. 3.4a e 3.6)."""
    s = blank_slide(prs)
    add_chrome(s, "Apêndice B", "Apêndice B", "Trabalhos Relacionados: Panorama e Limites em 3D", "Material de Apoio")

    add_card(
        s, 0.60, 1.06, 5.15, 5.76, "Evolução e Limitações",
        [
            "• <b>Clássicos</b> (van der Linden 2013; Tanagra 2010): regras rígidas manuais / 2D",
            "• <b>LLMs em 2D</b> (Word2World 2024; Narrative-to-Scene 2025): restritos a grades planas",
            "• <b>LLMs em 3D:</b> cômodo único <i>offline</i> (RoomPlanner, ~20 min) ou terreno aberto (UnrealLLM)",
            "• <b>Xu & Verbrugge (2025a/b):</b> arena única com SA (<b>25,38%</b> relacional; <b>9,5%</b> inalcançáveis) ou <i>offline</i> sem <i>prompt</i> sob demanda + reparo destrutivo (<b>3,47%</b> irreparáveis)",
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_PRIMARY,
        title_size=15.0, body_size=13.8, line_spacing=1.22, space_after=12.0, top_bar=True
    )

    add_image_fit(s, assets["fig_3_4a_falhas_3d.png"]["path"], 5.95, 1.06, 6.78, 2.48)
    add_textbox(
        s, 5.95, 3.58, 6.78, 0.30,
        ["<b>Fig. 3.4(a):</b> Colisões, oclusão e objetos flutuantes (LayoutGPT/LayoutVLM). <i>Fonte: Feng et al. (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_image_fit(s, assets["fig_3_6_xu_verbrugge_multiandar.png"]["path"], 5.95, 3.96, 6.78, 2.48)
    add_textbox(
        s, 5.95, 6.48, 6.78, 0.34,
        ["<b>Fig. 3.6:</b> Geração multiandar <i>offline</i> com SA e reparo destrutivo na Unity. <i>Fonte: Xu & Verbrugge (2025b).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    set_notes(s, None, times, "Apêndice B — material de apoio para arguição da banca (Trabalhos Relacionados em 3D).")


def build_appendix_c(prs: Presentation, times: List[float]) -> None:
    """Apendice C (antigo Slide 16): Etapa B: Feedback Loop e State-Replacement (Algoritmo 4.1)."""
    s = blank_slide(prs)
    add_chrome(s, "Apêndice C", "Apêndice C", "Etapa B: Feedback Loop e State-Replacement", "Material de Apoio")

    add_rect(s, 0.60, 1.06, 12.13, 2.72, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.85, rounded=True, radius=0.02)
    add_textbox(
        s, 0.78, 1.13, 11.77, 0.26,
        ["<b>Fluxo Compacto do Algoritmo 4.1 (Seção 4.4.3)</b>"],
        font_size=11.5, color=C_PRIMARY, margin_lr=0.0, margin_tb=0.0
    )

    boxes = [
        (0.82, "1. Invocar LLM (k)", ["<i>k</i> = 1: inicial", "<i>k</i> > 1: <i>state-replacement</i>"], C_TINT_BLUE, C_SECONDARY),
        (3.84, "2. Camada B1", ["JSON, esquema estrito", "|<i>C</i><sub>active</sub>| ≤ 10"], C_WHITE, C_AMBER),
        (6.86, "3. Camada B2", ["6 regras polinomiais", "Coleta diagnósticos <i>E</i><sup>(k)</sup>"], C_WHITE, C_AMBER),
        (9.88, "4. Parada Binária", ["<i>E</i><sup>(k)</sup> = ∅ → <code>LOGICAL_OK</code>", "<i>k</i> = <i>N</i><sub>max</sub> → rejeição"], C_TINT_GREEN, C_GREEN),
    ]
    bw, bh, by = 2.62, 1.16, 1.50
    for idx, (bx, bt, blines, bfill, bcol) in enumerate(boxes):
        add_rect(s, bx, by, bw, bh, fill_color=bfill, border_color=bcol, border_pt=1.2, rounded=True, radius=0.06)
        add_textbox(s, bx + 0.08, by + 0.10, bw - 0.16, 0.28, [f"<b>{bt}</b>"], font_size=12.5, color=bcol, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
        add_textbox(s, bx + 0.08, by + 0.42, bw - 0.16, 0.68, blines, font_size=11.0, color=C_TEXT, align=PP_ALIGN.CENTER, line_spacing=1.15, space_after=2.0, margin_lr=0.0, margin_tb=0.0)
        if idx < len(boxes) - 1:
            arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(bx + bw + 0.05), Inches(by + 0.45), Inches(0.30), Inches(0.26))
            arr.fill.solid()
            arr.fill.fore_color.rgb = C_PRIMARY
            arr.line.fill.background()
            disable_shadow(arr)

    add_rect(s, 2.13, 2.86, 9.06, 0.72, fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.0, rounded=True, radius=0.08)
    add_textbox(
        s, 2.28, 2.92, 8.76, 0.60,
        [
            "<b>Retorno se <i>E</i><sup>(k)</sup> ≠ ∅ e <i>k</i> < <i>N</i><sub>max</sub>:</b>  <i>k</i> ← <i>k</i> + 1",
            "Reenvia só contrato + pedido + última resposta <b><i>R</i><sup>(k)</sup></b> + erros <b><i>E</i><sup>(k)</sup></b>",
        ],
        font_size=12.0, color=C_RED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15, space_after=2.0
    )

    cards = [
        ("Diagnóstico Estruturado", ["<code>error_code</code>, camada (B1/B2), entidades e mensagem objetiva"], C_PRIMARY),
        ("State-Replacement", ["Reenvia só contrato + pedido + última resposta + erros"], C_TEAL),
        ("Parada Binária", ["<code>STATUS_LOGICAL_OK</code> ou rejeição em <i>N</i><sub>max</sub> ∈ [3, 5] (sem <i>best effort</i>)"], C_RED),
    ]
    w_c = 3.91
    for i, (t, lines, acc) in enumerate(cards):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 4.02, w_c, 2.76, t, lines,
            accent_color=acc, title_size=15.0, body_size=14.5, line_spacing=1.22, space_after=6.0, top_bar=True
        )

    set_notes(s, None, times, "Apêndice C — material de apoio para arguição da banca (Algoritmo 4.1 e State-Replacement).")


def build_appendix_d(prs: Presentation, assets: Dict, times: List[float]) -> None:
    """Apendice D (antigo Slide 17): Etapa C: Catalogo Modular 3D (Greybox) (Fig. 4.5)."""
    s = blank_slide(prs)
    add_chrome(s, "Apêndice D", "Apêndice D", "Etapa C: Catálogo Modular 3D (Greybox)", "Material de Apoio")

    add_image_fit(s, assets["fig_4_5_anatomia_prefabs.png"]["path"], 0.60, 1.04, 6.75, 5.44)
    add_textbox(
        s, 0.60, 6.52, 6.75, 0.30,
        ["<b>Figura 4.5:</b> Anatomia 3D de <i>prefabs</i> e planta <i>XZ</i> (<i>u</i><sub>grid</sub> = 4 m). <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    items = [
        ("Catálogo Compacto", ["4–6 salas + corredor reto + curva L + <i>wall caps</i> internos"], C_PRIMARY, C_TINT_BLUE),
        ("Grade u<sub>grid</sub> = 4 m", ["Conectores <code>Marker3D</code> nos pontos médios (2 m)"], C_TEAL, C_SURFACE),
        ("Invariantes", ["Planta retangular cheia (AABB exata a 90°) e vãos compatíveis com <i>Recast</i> (<i>w</i><sub>pass</sub> ≥ 2,0 m; <i>t</i><sub>wall</sub> ≥ 0,40 m)"], C_GREEN, C_TINT_GREEN),
    ]
    for i, (t, lines, acc, bg) in enumerate(items):
        add_card(
            s, 7.55, 1.06 + i * 1.94, 5.18, 1.76, t, lines,
            fill_color=bg, border_color=acc if i != 1 else C_BORDER, accent_color=acc,
            title_size=14.5, body_size=14.0, line_spacing=1.20, space_after=4.0
        )

    set_notes(s, None, times, "Apêndice D — material de apoio para arguição da banca (Catálogo Modular Greybox 3D).")


# ---------------------------------------------------------------------------
# VALIDACAO PROGRAMATICA E PONTO DE ENTRADA
# ---------------------------------------------------------------------------
def validate_presentation(prs: Presentation, times: List[float], manifest: Dict[str, Dict[str, object]]) -> None:
    """Verifica 24 slides (20 principais = 23,0 min + 4 apendices), imagens, titulacao e termos banidos."""
    assert len(prs.slides) == 24, f"Esperado 24 slides, obtido {len(prs.slides)}"
    assert len(times) == 20, f"Esperados 20 tempos principais, obtido {len(times)}"
    total_min = sum(times)
    assert abs(total_min - 23.0) < 1e-6, f"Tempo total dos 20 slides principais deve ser 23.0 min, obtido {total_min}"

    forbidden = (
        "\\mathbb", "\\wedge", "\\le ", "\\ge ", "\\text{", "\\mathcal", "\\operatorname",
        "\\neg", "\\iff", "_{", "^{", "**", "<b>", "</b>", "<i>", "</i>",
        "<code>", "</code>", "<sub>", "</sub>", "<sup>", "</sup>", "&lt;", "&gt;", "&amp;",
    )
    banned_terms = (
        "wilson", "fisher", "mcnemar", "mann-whitney", "mann–whitney",
        "manifesto congelado", "congelamento do manifesto",
    )
    pic_count = 0
    for s_idx, slide in enumerate(prs.slides, start=1):
        assert slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip(), f"Slide {s_idx} sem notas"
        note_txt = slide.notes_slide.notes_text_frame.text
        for bterm in banned_terms:
            assert bterm not in note_txt.lower(), f"Termo banido '{bterm}' nas notas do Slide {s_idx}"

        slide_all_txt: List[str] = []
        for shp in slide.shapes:
            if shp.has_text_frame:
                txt = shp.text_frame.text
                slide_all_txt.append(txt)
                for tok in forbidden:
                    assert tok not in txt, f"Token proibido '{tok}' encontrado no Slide {s_idx}: {txt}"
                for bterm in banned_terms:
                    assert bterm not in txt.lower(), f"Termo banido '{bterm}' encontrado no Slide {s_idx}: {txt}"
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        txt = cell.text_frame.text
                        slide_all_txt.append(txt)
                        for tok in forbidden:
                            assert tok not in txt, f"Token proibido '{tok}' em tabela do Slide {s_idx}: {txt}"
                        for bterm in banned_terms:
                            assert bterm not in txt.lower(), f"Termo banido '{bterm}' em tabela do Slide {s_idx}: {txt}"
            if shp.shape_type == 13:  # PICTURE
                pic_count += 1
                ratio_slide = shp.width / shp.height
                matched = any(
                    abs(ratio_slide - (info["size"][0] / info["size"][1])) < 0.01
                    for info in manifest.values()
                )
                assert matched, f"Slide {s_idx}: imagem inserida com proporcao fora do esperado ({ratio_slide:.4f})"

        joined = " ".join(slide_all_txt)
        if s_idx in (1, 20):
            assert "Prof. Dr. Wagner Ferreira de Barros" in joined, (
                f"Slide {s_idx} sem titulacao atualizada 'Prof. Dr. Wagner Ferreira de Barros'"
            )
        if 2 <= s_idx <= 20:
            expected_footer = f"{s_idx} / 20"
            assert expected_footer in joined, f"Slide {s_idx} sem rodape '{expected_footer}'"
        if s_idx == 19:
            assert "BLOCO 4 — CONTRIBUIÇÕES E REFERÊNCIAS" in joined, (
                f"Slide 19 sem rotulo superior 'BLOCO 4 — CONTRIBUIÇÕES E REFERÊNCIAS'"
            )
        if s_idx >= 21:
            ap_tag = f"Apêndice {'ABCD'[s_idx - 21]}"
            assert ap_tag in joined and ap_tag.upper() in joined, f"Slide {s_idx} sem selo/rodape '{ap_tag}'"

    assert len(manifest) == 14, f"Esperadas 14 imagens em assets/, encontradas {len(manifest)}"
    assert pic_count == 14, f"Esperadas 14 imagens nos slides, inseridas {pic_count}"

    for name, info in manifest.items():
        with Image.open(info["path"]) as im:
            dpi = im.info.get("dpi", (0, 0))
            assert round(dpi[0]) == 300 and round(dpi[1]) == 300, f"{name} DPI invalido: {dpi}"


def main() -> int:
    manifest = prepare_assets()

    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)

    times: List[float] = []
    # 20 slides principais (total = 23,0 min)
    build_slide_01(prs, times)
    build_slide_02(prs, manifest, times)
    build_slide_03(prs, manifest, times)
    build_slide_04(prs, manifest, times)
    build_slide_05(prs, times)
    build_slide_06(prs, manifest, times)
    build_slide_07(prs, times)
    build_slide_08(prs, manifest, times)
    build_slide_09(prs, manifest, times)
    build_slide_10(prs, manifest, times)
    build_slide_11(prs, times)
    build_slide_12(prs, manifest, times)
    build_slide_13(prs, manifest, times)
    build_slide_14(prs, manifest, times)
    build_slide_15(prs, times)
    build_slide_16(prs, times)
    build_slide_17(prs, times)
    build_slide_18(prs, times)
    build_slide_19(prs, times)
    build_slide_20(prs, times)

    # 4 slides de Apendice para arguicao (Slides 21 a 24)
    build_appendix_a(prs, manifest, times)
    build_appendix_b(prs, manifest, times)
    build_appendix_c(prs, times)
    build_appendix_d(prs, manifest, times)

    validate_presentation(prs, times, manifest)
    OUTPUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))
    if SLIDES_COPY_PPTX.parent.exists():
        shutil.copy2(OUTPUT_PPTX, SLIDES_COPY_PPTX)

    print(f"PPTX gerado com sucesso: {OUTPUT_PPTX}")
    if SLIDES_COPY_PPTX.exists():
        print(f"Copia sincronizada: {SLIDES_COPY_PPTX}")
    print(f"Total de slides: {len(prs.slides)} (20 principais + 4 apendices) | Tempo total principais: {sum(times):.1f} min")
    print("Mapeamento de assets reaproveitados (300 DPI):")
    for fname, info in sorted(manifest.items()):
        w, h = info["size"]
        print(f"  - {fname:38s} {w:4d}x{h:4d} px <- {info['source']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
