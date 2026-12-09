#!/usr/bin/env python3
"""Gerador da apresentacao academica de Defesa de Projeto de Monografia (TCC 1).

Cria os 14 assets em 300 DPI em `apresentacao/assets/` (priorizando PNGs originais
e recortando figuras TikZ de `Slides/TCC_Gustavo_Finalizado.pdf`) e gera o arquivo
`Slides/Defesa_TCC1_Gustavo.pptx` (25 slides, 16:9, tema claro, compativel com
Google Slides), com notas cronometradas totalizando exatos 40,0 minutos.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import pymupdf
from PIL import Image, ImageChops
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
PDF_PATH = PROJECT_ROOT / "Slides" / "TCC_Gustavo_Finalizado.pdf"
ORIG_FIG_DIR = PROJECT_ROOT / "Modelo IFNGM" / "figuras"
OUTPUT_PPTX = PROJECT_ROOT / "Slides" / "Defesa_TCC1_Gustavo.pptx"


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
def trim_white_with_padding(img: Image.Image, pad: int = 14, thresh: int = 10) -> Image.Image:
    """Remove bordas brancas excedentes e adiciona margem branca uniforme."""
    rgb = img.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    diff = ImageChops.difference(rgb, bg).convert("L")
    mask = diff.point(lambda p: 255 if p > thresh else 0)
    bbox = mask.getbbox()
    if bbox is None:
        return rgb
    cropped = rgb.crop(bbox)
    out = Image.new("RGB", (cropped.width + 2 * pad, cropped.height + 2 * pad), (255, 255, 255))
    out.paste(cropped, (pad, pad))
    return out


def prepare_assets() -> Dict[str, Dict[str, object]]:
    """Prepara as 14 figuras reais do TCC em PNG 300 DPI dentro de `apresentacao/assets/`."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF nao encontrado: {PDF_PATH}")

    manifest: Dict[str, Dict[str, object]] = {}

    orig_jobs = [
        ("fig_1_1_contextualizacao.png", "fig_intro_contextualizacao.png", None),
        # Cortar estritamente acima da linha divisoria y=832..833 para manter somente painel (a)
        ("fig_3_4a_falhas_3d.png", "fig_cenas_3d_scenecraft_roomplanner.png", (0, 0, 2400, 822)),
        ("fig_3_6_xu_verbrugge_multiandar.png", "fig_xu_verbrugge_multiandar.png", None),
    ]
    for dst_name, src_name, crop_box in orig_jobs:
        src_path = ORIG_FIG_DIR / src_name
        if not src_path.exists():
            raise FileNotFoundError(f"Figura original ausente: {src_path}")
        with Image.open(src_path) as im:
            work = im.convert("RGB")
            if crop_box is not None:
                work = work.crop(crop_box)
            clean = trim_white_with_padding(work, pad=12)
            dst_path = ASSETS_DIR / dst_name
            clean.save(dst_path, format="PNG", dpi=(300, 300))
            manifest[dst_name] = {
                "path": dst_path,
                "source": f"Original ({src_name})",
                "size": clean.size,
            }

    pdf_jobs = [
        ("fig_1_2_inconsistencias.png", 30, 77.0, 209.5),
        ("fig_1_3_ideia_solucao.png", 31, 498.7, 657.8),
        ("fig_2_1_tres_niveis.png", 46, 227.5, 392.0),
        ("fig_2_3_triplice_dissociacao.png", 51, 155.8, 381.0),
        ("fig_4_1_metodo_pesquisa.png", 73, 77.0, 229.3),
        ("fig_4_2_arquitetura_hibrida.png", 75, 77.0, 429.6),
        ("fig_4_3_fluxo_representacoes.png", 76, 77.0, 307.0),
        ("fig_4_4_taxonomia_b2.png", 83, 77.0, 390.8),
        ("fig_4_5_anatomia_prefabs.png", 86, 438.6, 620.0),
        ("fig_4_6_passo_a_passo_c1.png", 89, 102.1, 261.3),
        ("fig_4_7_auditoria_c2.png", 92, 209.6, 369.5),
    ]
    doc = pymupdf.open(str(PDF_PATH))
    try:
        for dst_name, page_num, y0, y1 in pdf_jobs:
            page = doc[page_num - 1]
            clip = pymupdf.Rect(50.0, y0, 545.0, y1)
            pix = page.get_pixmap(dpi=300, clip=clip, alpha=False)
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            clean = trim_white_with_padding(im, pad=14)
            dst_path = ASSETS_DIR / dst_name
            clean.save(dst_path, format="PNG", dpi=(300, 300))
            manifest[dst_name] = {
                "path": dst_path,
                "source": f"Recorte PDF p.{page_num} (300 DPI)",
                "size": clean.size,
            }
    finally:
        doc.close()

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
    slide_num: int,
    kicker: str,
    title: str,
    block_label: str,
) -> None:
    """Aplica cabecalho e rodape consistentes nos slides de conteudo."""
    set_slide_bg(slide, C_BG)
    add_rect(slide, 0.0, 0.0, SLIDE_W, 0.06, fill_color=C_PRIMARY)
    add_textbox(
        slide, 0.60, 0.14, 7.80, 0.24,
        [f"<b>{kicker.upper()}</b>"], font_size=11.0, color=C_SECONDARY, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        slide, 8.60, 0.14, 4.13, 0.24,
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
    add_textbox(
        slide, 10.80, 7.04, 1.93, 0.28,
        [f"<b>{slide_num} / 25</b>"], font_size=10.0, color=C_PRIMARY, align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0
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


def set_notes(
    slide,
    slide_minutes: float,
    time_tracker: List[float],
    script: str,
) -> None:
    """Registra notas de fala objetivas e soma exata do tempo da apresentacao."""
    time_tracker.append(slide_minutes)
    cum = sum(time_tracker)
    header = f"[Slide {len(time_tracker)}/25 | Tempo estimado: {slide_minutes:.1f} min | Acumulado: {cum:.1f} / 40.0 min]\n\n"
    slide.notes_slide.notes_text_frame.text = header + script.strip()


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
        ["<b>DEFESA DE PROJETO DE MONOGRAFIA (TCC 1)</b>"],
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
            "<b>Orientador:</b> Prof. Wagner Ferreira de Barros",
            "<b>Curso:</b> Bacharelado em Ciência da Computação",
            "<b>Local e Data:</b> Montes Claros – MG · Dezembro de 2026",
        ],
        fill_color=C_SURFACE, border_color=C_BORDER, accent_color=C_PRIMARY,
        body_size=14.5, line_spacing=1.22, space_after=6.0
    )

    set_notes(
        s, 1.0, times,
        "Saudacao a banca. Apresentar o titulo do projeto de TCC 1, identificando autor, orientador "
        "e curso (Ciencia da Computacao - IFNMG Montes Claros). Contextualizar em uma frase que a "
        "proposta investiga uma arquitetura hibrida neuro-simbolica na Godot Engine para gerar "
        "layouts de fases 3D estruturalmente validos."
    )


def build_slide_02(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 2, "Bloco 1 · Introdução", "Contextualização e Motivação", "Introdução (1/4)")

    add_image_fit(s, assets["fig_1_1_contextualizacao.png"]["path"], 0.60, 1.04, 12.13, 3.44)
    add_textbox(
        s, 0.60, 4.52, 12.13, 0.26,
        ["<b>Figura 1.1:</b> (a) Ambiente 3D multi-salas (Hammer/L4D2) e (b) partição BSP clássica (a–f) sem regras de missão. <i>Fonte: Xu & Verbrugge (2025b); Shaker et al. (2016).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    cards = [
        (
            "Level Design 3D",
            [
                "• Articula <b>missão</b> (lógica) + <b>espaço</b> (físico) (Dormans, 2010).",
                "• Alto custo manual de posicionamento e validação em ℝ³."
            ],
            C_PRIMARY,
        ),
        (
            "PCG Clássica (BSP e Gramáticas)",
            [
                "• Assegura estrutura geométrica conectada.",
                "• Exige regras rígidas; ignora intenção em texto livre."
            ],
            C_TEAL,
        ),
        (
            "LLMs em Artefatos Funcionais",
            [
                "• Controle intuitivo via <b>linguagem natural</b> sob demanda.",
                "• <b>Artefato funcional:</b> falhas exigem reparo manual custoso."
            ],
            C_SECONDARY,
        ),
    ]
    w_c = 3.91
    for i, (t, lines, acc) in enumerate(cards):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 4.86, w_c, 1.96, t, lines,
            accent_color=acc, title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=6.0
        )

    set_notes(
        s, 1.0, times,
        "Destacar na Figura 1.1 as duas faces do problema: em (a), a estrutura fisica multi-salas "
        "com fluxo de travessia; em (b), a PCG classica por BSP que gera geometria sem nocao de "
        "missao ou dependencias. Explicar que LLMs oferecem interface em linguagem natural, mas "
        "fases nao sao ativos puramente cosmeticos: qualquer colisao ou bloqueio quebra o jogo."
    )


def build_slide_03(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 3, "Bloco 1 · Problema de Pesquisa", "Problema de Pesquisa: Falta de Spatial Grounding em 3D", "Introdução (2/4)")

    add_image_fit(s, assets["fig_1_2_inconsistencias.png"]["path"], 0.60, 1.04, 12.13, 2.64)
    add_textbox(
        s, 0.60, 3.72, 12.13, 0.26,
        ["<b>Figura 1.2:</b> Falhas sem validação acoplada: (a) <i>clipping</i>, (b) corte na <i>NavMesh</i> e (c) erro lógico ilustrativo. <i>Fonte: Autor (2026); (c) via Dormans (2010).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.06, 5.96, 1.32, "Déficit de Spatial Grounding",
        [
            "• Predição autorregressiva (sem motor em <b>ℝ³</b>).",
            "• Sem invariantes métricos/adjacência (Feng et al., 2026)."
        ],
        fill_color=C_SURFACE, accent_color=C_RED, title_size=14.5, body_size=13.5, space_after=5.0
    )
    add_card(
        s, 6.77, 4.06, 5.96, 1.32, "Colapso da Geração Direta (Lógica + Poses)",
        [
            "• Gerar progressão e coordenadas 3D simultaneamente falha.",
            "• Causa <b><i>clipping</i></b>, obstruções na <b><i>NavMesh</i></b> e <b><i>deadlocks</i></b>."
        ],
        fill_color=C_SURFACE, accent_color=C_AMBER, title_size=14.5, body_size=13.8, space_after=5.0
    )

    add_card(
        s, 0.60, 5.50, 12.13, 1.32, "Questão Central de Pesquisa (Seção 1.2)",
        [
            "• <b>Arquitetura híbrida:</b> LLM gera apenas o grafo lógico + algoritmos determinísticos validam, instanciam módulos e auditam <i>NavMesh/A*</i>.",
            "• <b>Questão:</b> em que medida aumenta a proporção de <i>layouts</i> 3D válidos nas 3 classes e aderentes ao pedido frente à <b>geração direta</b>?"
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.0, body_size=13.8, line_spacing=1.15, space_after=4.0
    )

    set_notes(
        s, 1.5, times,
        "Apresentar as tres falhas da Figura 1.2: sobreposicao geometrica (a), passagem obstruida "
        "na NavMesh mesmo sem colisao (b), e erro logico ilustrativo da chave atras da porta (c). "
        "Formular integralmente a questao de pesquisa da Secao 1.2: Em que medida a adocao de uma "
        "arquitetura hibrida (LLM apenas no grafo logico + validacao logica, instanciacao modular "
        "e navegabilidade deterministicas) aumenta a proporcao de layouts 3D que satisfazem "
        "simultaneamente as tres classes de restricoes e aderem ao pedido, frente a geracao direta?"
    )


def build_slide_04(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 4, "Bloco 1 · Hipótese e Solução", "Hipótese de Pesquisa (H₁) e Ideia da Solução", "Introdução (3/4)")

    add_image_fit(s, assets["fig_1_3_ideia_solucao.png"]["path"], 0.60, 1.04, 12.13, 2.92)
    add_textbox(
        s, 0.60, 4.00, 12.13, 0.26,
        ["<b>Figura 1.3:</b> Geração Direta (linha de base) vs. Arquitetura Híbrida proposta em <code>dungeon_sample_01</code> (<i>layout</i> 3D ilustrativo). <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.34, 7.55, 2.46, "Hipótese de Pesquisa (H₁)",
        [
            "• Confinar o LLM ao <b>grafo JSON</b> (sem coordenadas 3D).",
            "• Delegar à Godot: <b>validação lógica</b>, <b>AABBs</b> e auditoria <b><i>NavMesh/A*</i></b>.",
            "• <b>↑ Validade simultânea e sucesso efetivo</b> em chamada única (<b><i>k</i> = 1</b>) frente à geração direta."
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=7.0
    )
    add_card(
        s, 8.35, 4.34, 4.38, 2.46, "Feedback Loop (k ≤ N<sub>max</sub>)",
        [
            "• Diagnósticos determinísticos (B1/B2) acionam correção pelo LLM.",
            "• Reduz falhas sintáticas e lógicas residuais.",
            "• Zero remoção destrutiva de ativos."
        ],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=7.0
    )

    set_notes(
        s, 1.5, times,
        "Comparar as duas faixas da Figura 1.3 sobre dungeon_sample_01: na linha de base (topo), "
        "o LLM emite grafo e poses (x, y, z, theta) de uma vez, expondo a fase a colisoes. Na "
        "arquitetura hibrida (base), o LLM planeja apenas o JSON abstrato e a Godot executa B1/B2, "
        "encaixe modular e NavMesh/A*. Enfatizar as evidencias que sustentam H1: 25,38% de "
        "aderencia relacional e 9,5% de chaves inalcancaveis em Xu & Verbrugge (2025a), e 3,47% "
        "irreparaveis em 2025b. Testamos H1 primeiro em k=1 e depois isolamos k <= N_max."
    )


def build_slide_05(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 5, "Bloco 1 · Objetivos", "Objetivos (Geral e Específicos)", "Introdução (4/4)")

    add_card(
        s, 0.60, 1.06, 12.13, 1.44, "Objetivo Geral (Seção 1.4.1)",
        [
            "• Investigar se a <b>arquitetura híbrida</b> (LLM no grafo JSON + validação, encaixe modular e <i>NavMesh/A*</i> determinísticos na Godot)",
            "• Aumenta a proporção de <i>layouts</i> 3D <b>simultaneamente válidos</b> e <b>aderentes ao pedido</b> frente à <b>geração direta</b>."
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.5, body_size=14.2, line_spacing=1.18, space_after=5.0
    )

    specs = [
        (
            "1. Paridade em Chamada Única (k = 1)",
            [
                "• Comparar validade lógica, geométrica, navegacional e composta.",
                "• Orçamento idêntico (<b><i>k</i> = 1</b>) entre Controle e Experimental."
            ],
            C_PRIMARY,
        ),
        (
            "2. Ablação do Feedback Loop",
            [
                "• Isolar contribuição de <b><i>k</i> = 1</b> vs. <b><i>k</i> ≤ <i>N</i><sub>max</sub></b>.",
                "• Medir redução de falhas sintáticas, topológicas e lógicas."
            ],
            C_TEAL,
        ),
        (
            "3. Complexidade Estrutural (3 Níveis)",
            [
                "• Variar nº de salas, ramificações e alas opcionais.",
                "• Avaliar efeito do encadeamento em DAG sobre a confiabilidade."
            ],
            C_SECONDARY,
        ),
        (
            "4. Sucesso Efetivo, Custo e Visual",
            [
                "• Comparar aderência (<i>T</i><sub>sucesso</sub>), latências por etapa e <i>tokens</i>.",
                "• Complementar com inspeção visual descritiva na Godot."
            ],
            C_GREEN,
        ),
    ]
    w_c, h_c = 5.95, 1.98
    for idx, (t, lines, acc) in enumerate(specs):
        col = idx % 2
        row = idx // 2
        add_card(
            s, 0.60 + col * (w_c + 0.23), 2.68 + row * (h_c + 0.18), w_c, h_c, t, lines,
            fill_color=C_SURFACE, accent_color=acc, title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=6.0
        )

    set_notes(
        s, 1.0, times,
        "Apresentar o Objetivo Geral e os quatro Objetivos Especificos da Secao 1.4. "
        "Destacar a distincao metodologica (Wazlawick, 2014): o addon e os validadores sao "
        "instrumentos experimentais; os objetivos especificos focam nas comparacoes cientificas: "
        "(1) paridade k=1, (2) ablacao do feedback loop, (3) niveis de complexidade e "
        "(4) sucesso efetivo (aderencia), latencia, tokens e inspecao visual."
    )


def build_slide_06(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 6, "Bloco 2 · Fundamentação Teórica", "Dissociação Missão vs. Espaço em Três Níveis", "Fundamentação (1/2)")

    add_image_fit(s, assets["fig_2_1_tres_niveis.png"]["path"], 0.60, 1.04, 12.13, 3.32)
    add_textbox(
        s, 0.60, 4.40, 12.13, 0.26,
        ["<b>Figura 2.1:</b> <code>dungeon_sample_01</code> em 3 níveis: (a) grafo <i>G</i>, (b) planta <i>XZ</i> (<i>u</i><sub>grid</sub> = 4 m) e (c) vista isométrica 3D ilustrativa. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    cards = [
        (
            "Separação Causalidade–Geometria",
            [
                "• <b>Dormans (2010)</b>; <b>van der Linden et al. (2013–14)</b>.",
                "• Dissociar <b>missão</b> e <b>espaço</b> evita impasses."
            ],
            C_PRIMARY,
        ),
        (
            "Múltiplas Realizações em y = 0",
            [
                "• Mesmo grafo <b><i>G</i></b> admite vários <i>layouts</i> válidos.",
                "• Grade modular <b><i>u</i><sub>grid</sub> = 4 m</b> (plano <i>y</i> = 0)."
            ],
            C_TEAL,
        ),
        (
            "Divisão na Arquitetura",
            [
                "• <b>LLM:</b> apenas nível <b>(a)</b> (grafo JSON).",
                "• <b>Godot:</b> níveis <b>(b)</b> e <b>(c)</b> determinísticos."
            ],
            C_GREEN,
        ),
    ]
    w_c = 3.91
    for i, (t, lines, acc) in enumerate(cards):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 4.74, w_c, 2.06, t, lines,
            accent_color=acc, title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=6.0
        )

    set_notes(
        s, 1.5, times,
        "Usar a Figura 2.1 para mostrar como a mesma fase dungeon_sample_01 e vista em tres "
        "camadas de abstracao: grafo logico (a), planta ortogonal na grade de 4 metros (b) e "
        "volume 3D no pavimento y=0 (c). Reforcar o principio classico de Dormans (2010) e van der "
        "Linden et al. (2013, 2014): separar missao e espaco permite que o LLM raciocine apenas no nivel (a)."
    )


def build_slide_07(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 7, "Bloco 2 · Fundamentação Teórica", "Tríplice Dissociação da Solvabilidade Estrutural", "Fundamentação (2/2)")

    add_image_fit(s, assets["fig_2_3_triplice_dissociacao.png"]["path"], 0.60, 1.04, 12.13, 3.38)
    add_textbox(
        s, 0.60, 4.46, 12.13, 0.26,
        ["<b>Figura 2.3:</b> Tríplice dissociação entre validade geométrica, navegabilidade na <i>NavMesh</i> e solvabilidade lógica em 3D. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.80, 5.75, 2.00, "Dimensões Independentes",
        [
            "• <b><i>V</i><sub>overlap</sub> = 0 ≠ navegável</b> (Caso A: estreitamento).",
            "• <b><i>NavMesh/A*</i> ≠ solúvel</b> (Caso B: ciclo/<i>softlock</i>).",
            "• <b>Grafo válido ≠ realizável em ℝ³</b> (Caso C: bloqueio)."
        ],
        fill_color=C_SURFACE, accent_color=C_AMBER, title_size=14.5, body_size=13.8, line_spacing=1.16, space_after=5.0
    )
    add_card(
        s, 6.53, 4.80, 6.20, 2.00, "Solvabilidade Estrutural",
        [
            "• <b>Pré-requisito necessário à jogabilidade</b>.",
            "• Lógica (<b><i>G</i><sub>dep</sub></b> DAG ∧ alcance) <b>∧</b> Geometria (<b><i>V</i><sub>overlap</sub> = 0</b>) <b>∧</b> <b><i>NavMesh</i> (<i>A</i>*)</b>.",
            "• <i>Distinta da jogabilidade plena (combate, ritmo, humanos).</i>"
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.5, body_size=13.8, line_spacing=1.16, space_after=5.0
    )

    set_notes(
        s, 1.5, times,
        "Detalhar os tres casos da Figura 2.3 (Secao 2.6.5): Caso A mostra que ausencia de colisao "
        "nao garante NavMesh conectada; Caso B mostra que A* conectar inicio e fim nao impede deadlock "
        "logico; Caso C mostra que um grafo logico perfeito pode falhar na realizacao espacial. "
        "Concluir definindo Solvabilidade Estrutural como conjuncao necessaria (pre-requisito a jogabilidade)."
    )


def build_slide_08(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 8, "Bloco 2 · Trabalhos Relacionados", "Trabalhos Relacionados: Estado da Arte e Limitações em 3D", "Relacionados (1/2)")

    left_cards = [
        (
            "Clássicos (Grafos e Restrições)",
            [
                "• <b>van der Linden et al. (2013)</b>; <b>Tanagra (2010)</b>.",
                "• Garantias formais, porém regras manuais rígidas ou 2D."
            ],
            C_PRIMARY, 1.40,
        ),
        (
            "LLMs em Grades 2D",
            [
                "• <b>Word2World (2024)</b>; <b>Narrative-to-Scene (2025)</b>.",
                "• Reparo algorítmico e <i>A</i>* limitados a grades planas."
            ],
            C_TEAL, 1.40,
        ),
        (
            "LLMs no Espaço Contínuo 3D",
            [
                "• <b>RoomPlanner (2025):</b> cômodo único (~20 min <i>offline</i>).",
                "• <b>UnrealLLM (2025):</b> terreno aberto UE5 (sem missão).",
                "• <b>Xu & Verbrugge (2025a):</b> arena + SA (<b>25,38%</b> rel.; <b>9,5%</b> inalc.).",
                "• <b>Xu & Verbrugge (2025b):</b> <i>offline</i> + remoção Unity (<b>3,47%</b> irrep.)."
            ],
            C_RED, 2.62,
        ),
    ]
    cur_y = 1.06
    for t, lines, acc, hc in left_cards:
        add_card(
            s, 0.60, cur_y, 5.75, hc, t, lines,
            accent_color=acc, title_size=14.0, body_size=13.3, line_spacing=1.15, space_after=4.5
        )
        cur_y += hc + 0.16

    add_image_fit(s, assets["fig_3_4a_falhas_3d.png"]["path"], 6.55, 1.06, 6.18, 2.38)
    add_textbox(
        s, 6.55, 3.48, 6.18, 0.36,
        ["<b>Fig. 3.4(a):</b> Colisões, oclusão e objetos flutuantes (LayoutGPT/LayoutVLM). <i>Fonte: Feng et al. (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_image_fit(s, assets["fig_3_6_xu_verbrugge_multiandar.png"]["path"], 6.55, 3.92, 6.18, 2.38)
    add_textbox(
        s, 6.55, 6.34, 6.18, 0.40,
        ["<b>Fig. 3.6:</b> Geração multiandar <i>offline</i> com SA e reparo destrutivo na Unity. <i>Fonte: Xu & Verbrugge (2025b).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    set_notes(
        s, 1.5, times,
        "Resumir a evolucao das tres vertentes do Capitulo 3: (1) metodos classicos com garantias "
        "matematicas mas sem linguagem natural; (2) LLMs em 2D com reparo em grade; (3) LLMs em 3D. "
        "Apontar as evidencias visuais na direita: Feng et al. (2026) mostram colisoes e objetos "
        "flutuantes no LayoutGPT; Xu & Verbrugge (2025b) alcancam multiplos andares tirando o LLM "
        "do tempo de execucao e recorrendo a remocao destrutiva na Unity (ainda com 3,47% irreparaveis)."
    )


def build_slide_09(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 9, "Bloco 2 · Trabalhos Relacionados", "Síntese Comparativa e Posicionamento deste TCC", "Relacionados (2/2)")

    headers = [
        "Trabalho",
        "Entrada / Repr.",
        "Geração Espacial",
        "Restrições / Colisão",
        "NavMesh / Lógica",
        "Execução / Controle",
    ]
    rows = [
        [
            "<b>van der Linden et al. (2013)</b>",
            "Regras formais; grafo",
            "Planarização + grade 2D → 3D",
            "Rígidas em grade (≤ 4 con.)",
            "Causalidade; sem <i>NavMesh</i> 3D",
            "Autônoma (gramática manual)",
        ],
        [
            "<b>Nasir et al. (2024)</b> <i>(Word2World)</i>",
            "Texto; matriz 2D",
            "Alocação em grade 2D",
            "Reparo de linhas/duplicatas",
            "Busca <i>A</i>* 2D; sem 3D",
            "Zero-shot iterativa em 2D",
        ],
        [
            "<b>Sun et al. (2025)</b> <i>(RoomPlanner)</i>",
            "Texto; nuvem + LLM",
            "Contínua (cômodo único)",
            "IoU<sub>3D</sub> + remoção pós-hoc",
            "<i>A</i>* em grade 2D",
            "<i>Offline</i> (~20 min/cômodo)",
        ],
        [
            "<b>Xu & Verbrugge (2025a / 2025b)</b>",
            "GLDL (a) / DB <i>offline</i> (b)",
            "SA arena (a) / DFS+SA (b)",
            "Penalidade <i>soft</i> + remoção",
            "9,5% inalc. (a); 3,47% irrep. (b)",
            "Sob demanda (a) / <i>offline</i> (b)",
        ],
        [
            "<b>Tang et al. (2025)</b> <i>(UnrealLLM)</i>",
            "Texto; JSON + <i>splines</i>",
            "Grafos procedurais UE5",
            "Dispersão nativa UE5",
            "Terreno aberto (sem missão)",
            "Autônoma + paramétrica",
        ],
        [
            "<b>Proposta deste TCC</b>",
            "<b>Texto; grafo JSON (sem 3D)</b>",
            "<b>Modular em árvore ℝ³</b>",
            "<b>AABBs rígidas (não destrutivo)</b>",
            "<b>Árvore + DAG G<sub>dep</sub> + NavMesh/A*</b>",
            "<b>Sob demanda Godot (.tscn)</b>",
        ],
    ]

    tbl_shape = s.shapes.add_table(7, 6, Inches(0.60), Inches(1.04), Inches(12.13), Inches(3.86))
    tbl = tbl_shape.table
    for ci, cw in enumerate([2.15, 1.95, 2.02, 2.02, 2.16, 1.83]):
        tbl.columns[ci].width = Inches(cw)

    tbl.rows[0].height = Inches(0.40)
    for ci, htxt in enumerate(headers):
        style_cell(
            tbl.cell(0, ci), [f"<b>{htxt}</b>"], font_size=11.0, color=C_WHITE,
            fill_color=C_PRIMARY, align=PP_ALIGN.CENTER, border_hex="1E3A8A"
        )

    for ri, rdata in enumerate(rows, start=1):
        tbl.rows[ri].height = Inches(0.57)
        is_tcc = (ri == len(rows))
        bg = C_TINT_GREEN if is_tcc else (C_WHITE if ri % 2 == 1 else C_SURFACE)
        tc = C_GREEN if is_tcc else C_TEXT
        b_hex = "047857" if is_tcc else "CBD5E1"
        for ci, val in enumerate(rdata):
            style_cell(
                tbl.cell(ri, ci), [val], font_size=10.8, color=tc,
                fill_color=bg, align=PP_ALIGN.LEFT, border_hex=b_hex
            )

    diffs = [
        ("1. 3D Multi-salas Sob Demanda", ["• <i>Prompt</i> livre em tempo interativo.", "• Dispensa bancos estáticos <i>offline</i>."], C_PRIMARY),
        ("2. Garantias Rígidas (AABBs)", ["• Encaixe modular sem SA.", "• Sem remoção destrutiva de ativos."], C_TEAL),
        ("3. DAG + NavMesh/A* (Godot)", ["• Checagem causal polinomial.", "• <i>Bake</i> síncrono + busca bilateral <i>A</i>*."], C_SECONDARY),
        ("4. Cenas .tscn Editáveis", ["• <i>Addon</i> de iniciativa mista.", "• Preserva herança dos <i>prefabs</i>."], C_GREEN),
    ]
    w_d = 2.89
    for i, (t, lines, acc) in enumerate(diffs):
        add_card(
            s, 0.60 + i * (w_d + 0.19), 5.06, w_d, 1.76, t, lines,
            fill_color=C_SURFACE, accent_color=acc, title_size=13.0, body_size=12.8, line_spacing=1.15, space_after=4.0
        )

    set_notes(
        s, 1.5, times,
        "Consolidar o posicionamento do TCC sobre a Tabela 3.1. Mostrar que nenhuma proposta "
        "anterior reune simultaneamente: (1) prompt sob demanda para masmorras 3D multi-salas, "
        "(2) garantias construtivas rigidas por AABB sem remocao destrutiva, (3) validacao "
        "conjunta de DAG causal + NavMesh/A* na Godot e (4) entrega de cenas .tscn editaveis."
    )


def build_slide_10(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    set_slide_bg(s, C_SURFACE)
    add_rect(s, 0.0, 0.0, 0.44, SLIDE_H, fill_color=C_PRIMARY)
    add_rect(s, 0.44, 0.0, 0.10, SLIDE_H, fill_color=C_SECONDARY)

    add_textbox(
        s, 1.10, 1.55, 10.80, 0.35,
        ["<b>BLOCO 3 · FOCO PRINCIPAL (SLIDES 10 A 22)</b>"],
        font_size=12.0, color=C_SECONDARY, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.10, 2.05, 11.20, 1.25,
        ["<b>Metodologia de Pesquisa e Arquitetura Híbrida</b>"],
        font_size=34.0, color=C_PRIMARY, line_spacing=1.15, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.10, 3.45, 11.00, 0.70,
        ["Método em 6 etapas (Wazlawick, 2014) · Pipeline neuro-simbólico na Godot 4.x · Protocolo controlado"],
        font_size=17.0, color=C_MUTED, line_spacing=1.22, margin_lr=0.0, margin_tb=0.0
    )
    add_rect(s, 1.10, 4.35, 3.60, 0.05, fill_color=C_TEAL)

    pillars = [
        ("1. Método em 6 Etapas", ["• Verificação 100% <i>ground-truth</i>", "• Piloto antes do congelamento"], C_PRIMARY),
        ("2. Etapas A, B e C", ["• JSON sem 3D + validadores B1/B2", "• Encaixe C1 + <i>NavMesh</i> C2"], C_TEAL),
        ("3. Protocolo Experimental", ["• 150 rodadas (3 estratos)", "• Paridade <i>k</i> = 1 e ablação"], C_GREEN),
    ]
    w_p = 3.65
    for i, (t, lines, acc) in enumerate(pillars):
        add_card(
            s, 1.10 + i * (w_p + 0.25), 4.75, w_p, 1.68, t, lines,
            fill_color=C_WHITE, accent_color=acc, title_size=15.0, body_size=14.0, space_after=5.0, top_bar=True
        )

    set_notes(
        s, 0.5, times,
        "Sinalizar a transicao para o bloco principal da defesa (Metodologia, ~22 minutos). "
        "Explicar a organizacao em tres partes: (1) metodo cientifico em 6 etapas, (2) arquitetura "
        "tecnica das Etapas A, B e C na Godot e (3) protocolo experimental controlado e metricas."
    )


def build_slide_11(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 11, "Bloco 3 · Metodologia", "Caracterização e Método de Pesquisa em 6 Etapas", "Metodologia (1/12)")

    add_image_fit(s, assets["fig_4_1_metodo_pesquisa.png"]["path"], 0.60, 1.04, 12.13, 3.24)
    add_textbox(
        s, 0.60, 4.32, 12.13, 0.26,
        ["<b>Figura 4.1:</b> Seis etapas do método de pesquisa para testar <i>H</i><sub>1</sub> (distinto da arquitetura da solução). <i>Fonte: Autor (2026); Wazlawick (2014).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.66, 5.95, 2.16, "Caracterização (Wazlawick, 2014)",
        [
            "• <b>Natureza:</b> pesquisa aplicada (<i>addon</i> como instrumento).",
            "• <b>Tipo:</b> descritiva-explicativa e experimental controlada.",
            "• <b>Abordagem:</b> quantitativa + inspeção visual descritiva."
        ],
        fill_color=C_SURFACE, accent_color=C_PRIMARY, title_size=14.5, body_size=14.0, space_after=5.0
    )
    add_card(
        s, 6.78, 4.66, 5.95, 2.16, "Rigor Pré-Coleta e Calibração",
        [
            "• <b>Etapa 2:</b> <b>100% de concordância</b> <i>ground-truth</i> (antes do LLM).",
            "• <b>Etapa 4:</b> piloto de <b>12 rodadas</b> + auditoria visual Godot.",
            "• Congelamento definitivo do manifesto experimental."
        ],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        title_size=14.5, body_size=14.0, space_after=5.0
    )

    set_notes(
        s, 1.5, times,
        "Distinguir claramente o metodo de pesquisa (Figura 4.1) da arquitetura da solucao. "
        "Destacar dois pontos de rigor segundo Wazlawick (2014): primeiro, a Etapa 2 verifica os "
        "algoritmos deterministicos contra um gabarito ground-truth (100% de concordancia) antes "
        "de gastar chamadas ao LLM; segundo, a Etapa 4 realiza um piloto de 12 rodadas com "
        "inspecao visual na Godot para calibrar limites antes de congelar o manifesto definitivo."
    )


def build_slide_12(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 12, "Bloco 3 · Metodologia", "Visão Geral da Arquitetura Híbrida Proposta", "Metodologia (2/12)")

    add_image_fit(s, assets["fig_4_2_arquitetura_hibrida.png"]["path"], 0.60, 1.06, 7.40, 5.36)
    add_textbox(
        s, 0.60, 6.46, 7.40, 0.36,
        ["<b>Figura 4.2:</b> Fluxo das Etapas A, B e C com estados formais na Godot Engine. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    stages = [
        (
            "Etapa A · LLM Semântico",
            [
                "• <i>Prompt</i> em 4 camadas proíbe coordenadas 3D.",
                "• Emite grafo JSON: <i>G</i> = (<i>V</i>, <i>E</i>, <i>C</i>, <i>λ</i><sub>V</sub>, <i>λ</i><sub>E</sub>)."
            ],
            C_SECONDARY, C_TINT_BLUE,
        ),
        (
            "Etapa B · Validação e Loop",
            [
                "• <b>B1</b> (sintaxe/refs) + <b>B2</b> (6 invariantes polinomiais).",
                "• <i>State-replacement</i> (<i>k</i> ≤ <i>N</i><sub>max</sub>) → <code>STATUS_LOGICAL_FAILURE</code>."
            ],
            C_AMBER, C_TINT_AMBER,
        ),
        (
            "Etapa C · 3D e NavMesh/A*",
            [
                "• <b>C1:</b> AABBs + <i>backtracking</i> → <code>STATUS_GEOMETRIC_FAILURE</code>.",
                "• <b>C2:</b> <i>NavMesh/A*</i> → <code>.tscn</code> ou <code>STATUS_NAV_FAILURE</code>."
            ],
            C_TEAL, C_TINT_TEAL,
        ),
    ]
    for i, (t, lines, acc, bg) in enumerate(stages):
        add_card(
            s, 8.20, 1.06 + i * 1.94, 4.53, 1.78, t, lines,
            fill_color=bg, border_color=acc, accent_color=acc,
            title_size=14.5, body_size=13.5, line_spacing=1.16, space_after=6.0
        )

    set_notes(
        s, 2.0, times,
        "Percorrer o diagrama da Figura 4.2 de cima para baixo: na Etapa A, o LLM atua "
        "estritamente como planejador semantico em JSON sem geometria. Na Etapa B, as camadas "
        "deterministicas B1 e B2 auditam sintaxe, arvore, DAG e alcance; se houver falha e k < N_max, "
        "retroalimenta via state-replacement, caso contrario encerra formalmente em STATUS_LOGICAL_FAILURE. "
        "Na Etapa C, C1 monta os prefabs 3D com AABBs sem remocao destrutiva e C2 audita a NavMesh por A*."
    )


def build_slide_13(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 13, "Bloco 3 · Metodologia", "Fluxo Ponta a Ponta em dungeon_sample_01", "Metodologia (3/12)")

    add_image_fit(s, assets["fig_4_3_fluxo_representacoes.png"]["path"], 0.60, 1.04, 12.13, 4.46)
    add_textbox(
        s, 0.60, 5.54, 12.13, 0.26,
        ["<b>Figura 4.3:</b> Transformação progressiva de <code>dungeon_sample_01</code> ao longo da arquitetura (quadro 6 ilustrativo). <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 5.86, 12.13, 0.96, None,
        [
            "• <b>Fluxo rastreável:</b> Texto (1) → JSON (2) → B1/B2 (3) → Grade 4 m C1 (4) → <i>A</i>* C2 (5) → Cena <code>.tscn</code> (6).",
            "• Quadro 6 ilustra o resultado editável esperado após execução experimental no <b>TCC 2</b>."
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        body_size=13.8, line_spacing=1.15, space_after=4.0
    )

    set_notes(
        s, 1.5, times,
        "Mostrar passo a passo no exemplo concreto dungeon_sample_01 como o dado se transforma: "
        "do pedido em texto (1) para o JSON com 5 nos e 4 arestas sem coordenadas (2), aprovado nas "
        "checagens B1/B2 (3), instanciado em ordem BFS na grade de 4m com corredor reto e em L (4), "
        "auditado por A* na NavMesh (5), resultando na cena .tscn editavel (6, resultado esperado no TCC 2)."
    )


def build_slide_14(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 14, "Bloco 3 · Etapa A (LLM)", "Etapa A: Geração Semântica via LLM e Esquema JSON", "Metodologia (4/12)")

    add_card(
        s, 0.60, 1.06, 5.65, 3.32, "Prompt Programático em 4 Camadas (Seção 4.3.1)",
        [
            "• <b>1. Sistema:</b> planejador lógico; <b>proíbe coordenadas (x, y, z)</b> e texto extra.",
            "• <b>2. Regras:</b> âncoras, árvore (|<i>E</i>| = |<i>V</i>| − 1), <i>k</i><sub>max</sub>, DAG <i>G</i><sub>dep</sub>, <i>G</i><sub>req</sub>.",
            "• <b>3. Schema:</b> <code>metadata</code>, <code>nodes</code> (<code>role</code> fechado) e <code>edges</code>.",
            "• <b>4. Pedido:</b> tema, faixa de salas e intenção estrutural."
        ],
        fill_color=C_SURFACE, accent_color=C_PRIMARY, title_size=14.5, body_size=13.5, line_spacing=1.16, space_after=6.0
    )

    add_card(
        s, 0.60, 4.52, 5.65, 2.30, "Transporte HTTP e Inferência (Seção 4.3.3)",
        [
            "• <b>Parâmetros:</b> <code>temperature</code> ∈ [0,1; 0,3], <code>top_p</code>, <i>T</i><sub>api</sub> = 60 s.",
            "• <b>HTTP:</b> <i>R</i><sub>api</sub> = 3 com <i>backoff</i> exponencial (não consome <i>k</i>).",
            "• <b>Isolamento:</b> <code>STATUS_API_ERROR</code> vai só para <i>T</i><sub>api-err</sub>."
        ],
        fill_color=C_TINT_AMBER, border_color=C_AMBER, accent_color=C_AMBER,
        title_size=14.5, body_size=13.5, line_spacing=1.16, space_after=6.0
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

    set_notes(
        s, 2.0, times,
        "Detalhar a Etapa A: o prompt e montado em 4 camadas programaticamente. Na politica de "
        "transporte, erros de rede/HTTP 429/5xx tentam ate R_api=3 com backoff exponencial sem "
        "queimar o orcamento logico k. A direita, na Listagem 4.1, observar a ausencia total de "
        "coordenadas x, y, z ou rotacoes: ha apenas nos com papeis fechados, tags preferenciais "
        "e arestas bidirecionais com pre-requisitos."
    )


def build_slide_15(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 15, "Bloco 3 · Etapa B (Validação)", "Etapa B: Validação Determinística (Camadas B1 e B2)", "Metodologia (5/12)")

    add_card(
        s, 0.60, 1.06, 5.65, 2.04, "Camada B1 · Sintaxe e Referência",
        [
            "• <i>Parser</i> JSON estrito + esquema obrigatório.",
            "• IDs únicos em <i>V</i>; sem autolaços ou duplicatas.",
            "• Coerência <code>role</code> / <code>is_optional</code> + condições providas.",
            "• Limite de complexidade: <b>|<i>C</i><sub>active</sub>| ≤ <i>C</i><sub>max</sub> (10)</b>."
        ],
        fill_color=C_SURFACE, accent_color=C_SECONDARY, title_size=14.0, body_size=13.2, line_spacing=1.14, space_after=4.0
    )

    add_card(
        s, 0.60, 3.22, 5.65, 3.60, "Camada B2 · 6 Invariantes Polinomiais",
        [
            "• <b>1. Âncoras:</b> exatamente 1 <code>start</code> ≠ 1 <code>goal</code>.",
            "• <b>2. Árvore:</b> BFS + <b>|<i>E</i>| = |<i>V</i>| − 1</b> (planar por teorema).",
            "• <b>3. Rota principal:</b> BFS de ponto fixo em <b><i>G</i><sub>req</sub></b>.",
            "• <b>4. DAG causal:</b> Kahn em <b><i>G</i><sub>dep</sub></b> (<i>τ</i>(<i>c</i><sub>a</sub>) < <i>τ</i>(<i>c</i><sub>b</sub>)).",
            "• <b>5. Alcance:</b> BFS em <i>G</i> — <b>O((|<i>V</i>|+|<i>E</i>|)·(|<i>C</i><sub>active</sub>|+1))</b>.",
            "• <b>6. Grau:</b> <i>d</i>(<i>v</i>) ≤ <i>k</i><sub>max</sub>(role(<i>v</i>)) (junção ≤ 4)."
        ],
        fill_color=C_TINT_AMBER, border_color=C_AMBER, accent_color=C_AMBER,
        title_size=14.0, body_size=13.0, line_spacing=1.14, space_after=4.5
    )

    add_image_fit(s, assets["fig_4_4_taxonomia_b2.png"]["path"], 6.42, 1.06, 6.31, 5.24)
    add_textbox(
        s, 6.42, 6.34, 6.31, 0.46,
        ["<b>Figura 4.4:</b> Falhas na Camada B2: (a) ciclo em <i>G</i><sub>dep</sub>, (b) opcional bloqueando <i>G</i><sub>req</sub>, (c) desconexão/ciclo e (d) excesso de grau. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    set_notes(
        s, 2.0, times,
        "Explicar as duas camadas deterministicas antes da geometria: B1 garante JSON e integridade "
        "referencial (incluindo teto C_max=10 de condicoes ativas). B2 roda seis verificacoes "
        "acumulativas em tempo estritamente polinomial: ancoras, arvore conexa (planar por teorema), "
        "integridade da rota obrigatoria G_req, aciclicidade do DAG G_dep por Kahn, alcance por BFS "
        "de ponto fixo e limite de grau compativel com o catalogo modular (Figura 4.4)."
    )


def build_slide_16(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 16, "Bloco 3 · Etapa B (Feedback Loop)", "Etapa B: Feedback Loop e State-Replacement (Algoritmo 4.1)", "Metodologia (6/12)")

    add_rect(s, 0.60, 1.06, 12.13, 2.68, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.85, rounded=True, radius=0.02)
    add_textbox(
        s, 0.78, 1.13, 11.77, 0.26,
        ["<b>Fluxo Determinístico do Algoritmo 4.1 (Seção 4.4.3)</b>"],
        font_size=11.5, color=C_PRIMARY, margin_lr=0.0, margin_tb=0.0
    )

    boxes = [
        (0.82, "1. Invocar LLM (k)", ["<i>k</i> = 1: chamada inicial", "<i>k</i> > 1: <i>state-replacement</i>", "(<i>backoff</i> HTTP até <i>R</i><sub>api</sub> = 3)"], C_TINT_BLUE, C_SECONDARY),
        (3.84, "2. Camada B1", ["JSON, Schema, Refs", "|<i>C</i><sub>active</sub>| ≤ <i>C</i><sub>max</sub>", "Coleta violações <i>E</i><sup>(k)</sup>"], C_WHITE, C_AMBER),
        (6.86, "3. Camada B2", ["6 invariantes acumulativas", "Árvore, <i>G</i><sub>req</sub>, Kahn DAG,", "BFS ponto fixo, grau"], C_WHITE, C_AMBER),
        (9.88, "4. Parada Binária", ["<i>E</i><sup>(k)</sup> = ∅ → <code>LOGICAL_OK</code>", "<i>E</i><sup>(k)</sup> ≠ ∅ ∧ <i>k</i> = <i>N</i><sub>max</sub>", "→ <code>LOGICAL_FAILURE</code>"], C_TINT_GREEN, C_GREEN),
    ]
    bw, bh, by = 2.62, 1.24, 1.50
    for idx, (bx, bt, blines, bfill, bcol) in enumerate(boxes):
        add_rect(s, bx, by, bw, bh, fill_color=bfill, border_color=bcol, border_pt=1.2, rounded=True, radius=0.06)
        add_textbox(s, bx + 0.08, by + 0.08, bw - 0.16, 0.28, [f"<b>{bt}</b>"], font_size=12.0, color=bcol, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0)
        add_textbox(s, bx + 0.08, by + 0.38, bw - 0.16, 0.80, blines, font_size=10.5, color=C_TEXT, align=PP_ALIGN.CENTER, line_spacing=1.12, space_after=1.0, margin_lr=0.0, margin_tb=0.0)
        if idx < len(boxes) - 1:
            arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(bx + bw + 0.05), Inches(by + 0.48), Inches(0.30), Inches(0.26))
            arr.fill.solid()
            arr.fill.fore_color.rgb = C_PRIMARY
            arr.line.fill.background()
            disable_shadow(arr)

    add_rect(s, 2.13, 2.88, 9.06, 0.70, fill_color=C_TINT_RED, border_color=C_RED, border_pt=1.0, rounded=True, radius=0.08)
    add_textbox(
        s, 2.28, 2.94, 8.76, 0.58,
        [
            "<b>Retorno Estruturado (se <i>E</i><sup>(k)</sup> ≠ ∅ e <i>k</i> < <i>N</i><sub>max</sub>):</b>  <i>k</i> ← <i>k</i> + 1",
            "Reenvia exclusivamente: contrato fixo + pedido original + última resposta <b><i>R</i><sup>(k)</sup></b> + diagnósticos <b><i>E</i><sup>(k)</sup></b>."
        ],
        font_size=11.5, color=C_RED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15, space_after=2.0
    )

    cards = [
        (
            "Diagnóstico em 4 Campos",
            [
                "• <code>error_code</code> + camada (<code>B1</code>/<code>B2</code>).",
                "• <code>entities</code> implicadas.",
                "• <code>message</code> determinística acionável."
            ],
            C_PRIMARY,
        ),
        (
            "State-Replacement",
            [
                "• Reenvia só contrato, pedido, <b><i>R</i><sup>(k)</sup></b> e <b><i>E</i><sup>(k)</sup></b>.",
                "• Evita perda de contexto e crescimento linear de <i>tokens</i>."
            ],
            C_TEAL,
        ),
        (
            "Parada Binária Estrita",
            [
                "• Teto <b><i>N</i><sub>max</sub> ∈ [3, 5]</b> (sem <i>best effort</i>).",
                "• Esgotou → <code>STATUS_LOGICAL_FAILURE</code> (não avança à Etapa C)."
            ],
            C_RED,
        ),
    ]
    w_c = 3.91
    for i, (t, lines, acc) in enumerate(cards):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 3.92, w_c, 2.90, t, lines,
            accent_color=acc, title_size=14.5, body_size=14.0, line_spacing=1.18, space_after=7.0
        )

    set_notes(
        s, 1.5, times,
        "Apresentar o Algoritmo 4.1: se B1 ou B2 detectam erros, o pipeline nao descarta cegamente "
        "nem acumula historico de chat. Pelo metodo de state-replacement, monta uma nova chamada "
        "contendo apenas o contrato fixo, o pedido original, o ultimo JSON R^(k) e a lista de "
        "diagnosticos E^(k). O criterio de parada e binario: sem best effort se atingir N_max."
    )


def build_slide_17(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 17, "Bloco 3 · Etapa C (Catálogo 3D)", "Etapa C: Catálogo Modular 3D (Greybox) e Invariantes de Grade", "Metodologia (7/12)")

    add_image_fit(s, assets["fig_4_5_anatomia_prefabs.png"]["path"], 0.60, 1.04, 12.13, 3.28)
    add_textbox(
        s, 0.60, 4.36, 12.13, 0.26,
        ["<b>Figura 4.5:</b> (a) Anatomia 3D de <i>prefabs</i> (sala e curva em L) e (b) planta <i>XZ</i> na grade <i>u</i><sub>grid</sub> = 4 m. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_rect(s, 0.60, 4.68, 12.13, 0.40, fill_color=C_TINT_BLUE, border_color=C_BORDER, border_pt=0.8, rounded=True, radius=0.10)
    add_textbox(
        s, 0.76, 4.72, 11.81, 0.32,
        ["<b>Catálogo (<code>PackedScene</code>):</b> ~4–6 salas <i>greybox</i> + corredor reto (1×1) + curva em L (1×1) + <i>wall caps</i> internos."],
        font_size=13.0, color=C_PRIMARY, valign=MSO_ANCHOR.MIDDLE, margin_lr=0.0, margin_tb=0.0
    )

    invs = [
        ("1. Grade u<sub>grid</sub> = 4 m", ["• Células inteiras <i>n</i><sub>w</sub>×<i>n</i><sub>l</sub>.", "• Conectores aos <b>2 m</b> (face)."], C_PRIMARY),
        ("2. Planta Retangular", ["• Cheia (inclusive curva em L).", "• AABB exata sob <b>90°</b>."], C_TEAL),
        ("3. Padrão Recast", ["• <i>w</i><sub>pass</sub> ≥ 2,0 m · <i>h</i><sub>pass</sub> ≥ 2,4 m.", "• <i>t</i><sub>wall</sub> ≥ 0,40 m · <code>cell_size</code> ≤ 0,15 m."], C_SECONDARY),
        ("4. Wall Caps Internos", ["• Embutidos na AABB nominal.", "• Zero colisão ou <i>z-fighting</i>."], C_GREEN),
    ]
    w_i = 2.89
    for i, (t, lines, acc) in enumerate(invs):
        add_card(
            s, 0.60 + i * (w_i + 0.19), 5.18, w_i, 1.64, t, lines,
            fill_color=C_SURFACE, accent_color=acc, title_size=13.5, body_size=13.0, line_spacing=1.15, space_after=4.0
        )

    set_notes(
        s, 1.5, times,
        "Apresentar a base fisica da Etapa C (Secao 4.5.1): um catalogo compacto de ~4 a 6 prefabs "
        "de salas, corredor reto, curva em L e wall caps em PackedScene. Destacar as quatro "
        "invariantes de modelagem que viabilizam encaixe e NavMesh confiaveis: grade de 4 metros com "
        "conectores aos 2 metros, planta retangular cheia para AABB exata, dimensoes minimas "
        "compativeis com Recast e wall caps embutidos internamente."
    )


def build_slide_18(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 18, "Bloco 3 · Etapa C (Camada C1)", "Etapa C (Camada C1): Encaixe Rígido, AABBs e Backtracking", "Metodologia (8/12)")

    add_image_fit(s, assets["fig_4_6_passo_a_passo_c1.png"]["path"], 0.60, 1.04, 12.13, 2.90)
    add_textbox(
        s, 0.60, 3.98, 12.13, 0.26,
        ["<b>Figura 4.6:</b> Camada C1 no plano <i>XZ</i>: (1) poda/colisão → <i>backtrack</i>, (2) encaixe rígido em L e (3) árvore com <i>wall caps</i>. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.32, 5.95, 2.50, "CSP em Ordem BFS (Algoritmo 4.2)",
        [
            "• Predecessor único <i>u</i> por sala na árvore (|<i>E</i>| = |<i>V</i>| − 1).",
            "• <b>Forma fechada</b> (<i>θ</i><sub>v</sub> ∈ {0°, 90°, 180°, 270°}):",
            "  <b>R<sub>Y</sub>(<i>θ</i><sub>v</sub>)·n<sub>cv</sub><sup>loc</sup> = −n<sub>exit</sub><sup>w</sup></b>   |   <b>p<sub>v</sub> = q<sub>exit</sub><sup>w</sup> − R<sub>Y</sub>(<i>θ</i><sub>v</sub>)·q<sub>cv</sub><sup>loc</sup></b>",
            "• Corredores retos e em L (2 quiralidades, <i>L</i><sub>corr</sub><sup>max</sup> = 4)."
        ],
        fill_color=C_SURFACE, accent_color=C_PRIMARY, title_size=14.0, body_size=13.2, line_spacing=1.15, space_after=4.5
    )
    add_card(
        s, 6.78, 4.32, 5.95, 2.50, "AABBs, Poda e Falha Formal",
        [
            "• <b>Disjunção:</b> int(AABB<sub>i</sub><sup>ε</sup>) ∩ int(AABB<sub>j</sub><sup>ε</sup>) = ∅ (<i>ε</i> = 10<sup>−3</sup> m).",
            "• <b>Forward checking:</b> exige <i>f</i><sub>livre</sub>(<i>w</i>) ≥ <i>d</i><sub>pend</sub>(<i>w</i>).",
            "• <b><i>Backtracking</i> (<i>B</i><sub>max</sub> = 1.000):</b> → <code>STATUS_GEOMETRIC_FAILURE</code>.",
            "• <b>Sem remoção destrutiva</b> de salas ou ativos."
        ],
        fill_color=C_TINT_RED, border_color=C_RED, accent_color=C_RED,
        title_size=14.0, body_size=13.2, line_spacing=1.15, space_after=4.5
    )

    set_notes(
        s, 2.0, times,
        "Detalhar a Camada C1 (Algoritmo 4.2): formulada como um CSP sobre a ordem BFS da arvore, "
        "onde cada sala tem um unico pai. A rotacao ortogonal theta_v e a posicao do pivo p_v sao "
        "calculadas diretamente em forma fechada alinhando normais opostas. Colisoes usam AABBs "
        "disjuntas com tolerancia epsilon, forward checking poda ramos sem folga e, ao atingir B_max=1000, "
        "encerra em STATUS_GEOMETRIC_FAILURE sem jamais apagar salas ou obstaculos."
    )


def build_slide_19(prs: Presentation, assets: Dict, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 19, "Bloco 3 · Etapa C (Camada C2)", "Etapa C (Camada C2): Auditoria Síncrona de NavMesh e Busca A*", "Metodologia (9/12)")

    add_image_fit(s, assets["fig_4_7_auditoria_c2.png"]["path"], 0.60, 1.04, 12.13, 3.00)
    add_textbox(
        s, 0.60, 4.08, 12.13, 0.26,
        ["<b>Figura 4.7:</b> Auditoria C2: (a) erosão <i>Recast</i> na soleira e (b) bloqueio de <i>snap</i>, pertinência AABB e tolerância vertical. <i>Fonte: Autor (2026).</i>"],
        font_size=10.0, color=C_MUTED, margin_lr=0.02, margin_tb=0.0
    )

    add_card(
        s, 0.60, 4.42, 5.95, 2.40, "Bake Síncrono e Buscas A* (Algoritmo 4.3)",
        [
            "• <code>NavigationRegion3D</code>: <code>bake_navigation_mesh(false)</code>.",
            "• Sincronização: <code>NavigationServer3D.map_force_update()</code>.",
            "• <b>A* bilateral:</b> <code>r_start</code> → <code>r_goal</code> e todas as salas.",
            "• <b>Âncoras nominais não projetadas</b> (<i>a</i><sub>v</sub><sup>geom</sup>, <i>y</i> = 0)."
        ],
        fill_color=C_SURFACE, accent_color=C_TEAL, title_size=14.0, body_size=13.2, line_spacing=1.15, space_after=4.5
    )
    add_card(
        s, 6.78, 4.42, 5.95, 2.40, "Proteções Anti-Falsos Positivos/Negativos",
        [
            "• <b>Soleira útil ≥ 0,90 m:</b> <i>r</i><sub>a</sub> = 0,40 m, <code>cell_size</code> ≤ 0,15 m.",
            "• <b>Bloqueio de <i>snap</i>:</b> <i>δ</i><sub>nav</sub><sup>xz</sup> = 0,25 m < <i>t</i><sub>wall</sub> = 0,40 m.",
            "• <b>Pertinência:</b> pontos finais dentro das <b>AABBs</b>.",
            "• <b>Vertical:</b> |Δ<i>y</i>| ≤ <code>cell_height</code> + <i>ε</i><sub>y</sub> = 0,15 m → <code>STATUS_NAV_FAILURE</code>."
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.0, body_size=13.2, line_spacing=1.15, space_after=4.5
    )

    set_notes(
        s, 2.0, times,
        "Explicar a Camada C2 (Algoritmo 4.3): apos C1 montar sem colisoes, agrupamos os colisores "
        "estaticos em NavigationRegion3D, forcamos bake sincrono e map_force_update para evitar "
        "condicoes de corrida em batch. As buscas A* usam ancoras nominais nao projetadas e aplicam "
        "tres protecoes cruciais (Figura 4.7): faixa util >= 0,90 m, delta horizontal 0,25 m menor "
        "que a parede de 0,40 m com pertinencia as AABBs, e tolerancia vertical de 0,15 m."
    )


def build_slide_20(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 20, "Bloco 3 · Integração e Verificação", "Addon Minimalista na Godot 4.x e Verificação Algorítmica", "Metodologia (10/12)")

    add_card(
        s, 0.60, 1.08, 5.92, 5.72, "Addon Minimalista na Godot 4.x (Seção 4.5.4)",
        [
            "• <b><code>EditorPlugin</code> em GDScript:</b>",
            "  – <i>Dock</i> enxuto: entrada de <i>prompt</i>, botão e <i>log</i> JSON/erros.",
            "",
            "• <b>Cena <code>.tscn</code> editável (herança preservada):</b>",
            "  – <code>owner = edited_scene_root</code> só no raiz e nas <code>PackedScene</code>.",
            "  – Não sobrescreve subnós internos dos <i>prefabs</i>.",
            "",
            "• <b>Executor Automático (<i>Batch Runner</i>):</b>",
            "  – Roda coletas sem intervenção manual.",
            "  – Exporta telemetria em <b>JSON</b>, <b>CSV</b> e cenas <code>.tscn</code>."
        ],
        fill_color=C_SURFACE, accent_color=C_PRIMARY, title_size=15.0, body_size=14.0, line_spacing=1.18, space_after=5.0, top_bar=True
    )

    add_card(
        s, 6.81, 1.08, 5.92, 5.72, "Verificação Determinística · Etapa 2 (Seção 4.5.5)",
        [
            "• <b>Suíte sintética <i>ground-truth</i> ANTES do LLM:</b>",
            "  – Casos positivos e corrompidos para cada regra.",
            "",
            "• <b>Cobertura Etapa B (B1 e B2):</b>",
            "  – JSON, esquema, <i>C</i><sub>max</sub>, âncoras, desconexão.",
            "  – Ciclo espacial (|<i>E</i>| ≥ |<i>V</i>|), <i>G</i><sub>req</sub>, DAG <i>G</i><sub>dep</sub> e grau.",
            "",
            "• <b>Cobertura Etapa C (C1 e C2):</b>",
            "  – Encaixe L (2 quiralidades), AABBs (<i>ε</i>), <i>B</i><sub>max</sub>, <i>wall caps</i>.",
            "  – Soleira <i>Recast</i>, <i>snap</i> em parede fina e tolerância vertical.",
            "",
            "• <b>Critério rígido:</b> <b>100% de concordância</b> (zero FP / FN)."
        ],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        title_size=15.0, body_size=13.5, line_spacing=1.15, space_after=4.0, top_bar=True
    )

    set_notes(
        s, 1.5, times,
        "Na esquerda, detalhar como o prototipo se integra na Godot 4.x como EditorPlugin minimalista "
        "em GDScript: o cuidado critico com owner = edited_scene_root preserva a heranca dos PackedScenes. "
        "Na direita, reforcar a Etapa 2 do metodo de pesquisa: antes de qualquer experimento com LLM, "
        "todos os validadores B1, B2, C1 e C2 passam por suite sintetica ground-truth com 100% de concordancia."
    )


def build_slide_21(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 21, "Bloco 3 · Protocolo Experimental", "Protocolo Experimental, Paridade de Orçamento e Cenários", "Metodologia (11/12)")

    add_card(
        s, 0.60, 1.06, 5.95, 1.76, "Contraste Primário · Orçamento Igual (k = 1)",
        [
            "• <b>Controle (<i>k</i> = 1):</b> geração direta (grafo + poses).",
            "• <b>Experimental (<i>k</i> = 1):</b> arquitetura híbrida em 1 chamada.",
            "• Mesmo LLM (<i>M</i> = 1, <code>temp.</code> ∈ [0,1; 0,3]) e catálogo."
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=14.0, body_size=13.5, line_spacing=1.16, space_after=4.5
    )
    add_card(
        s, 6.78, 1.06, 5.95, 1.76, "Estudo Ablativo · Feedback Loop (k ≤ N<sub>max</sub>)",
        [
            "• <b>Exp. (<i>k</i> = 1)</b> vs. <b>Exp. (<i>k</i> ≤ <i>N</i><sub>max</sub>)</b> (75 execuções pareadas).",
            "• Isola ganho do retorno de erros (<i>E</i><sup>(k)</sup>) na recuperação lógica."
        ],
        fill_color=C_TINT_TEAL, border_color=C_TEAL, accent_color=C_TEAL,
        title_size=14.0, body_size=13.5, line_spacing=1.16, space_after=6.0
    )

    add_rect(s, 0.60, 2.94, 12.13, 0.44, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.8, rounded=True, radius=0.10)
    add_textbox(
        s, 0.78, 2.98, 11.77, 0.36,
        ["<b>Amostra (Tabs. 4.1–4.2):</b> 15 cenários (5/nível) × 5 repetições × 2 grupos = <b>150 rodadas</b> (75 Ctrl + 75 Exp.) + <b>12 piloto</b>."],
        font_size=13.0, color=C_PRIMARY, valign=MSO_ANCHOR.MIDDLE, margin_lr=0.0, margin_tb=0.0
    )

    tbl_shape = s.shapes.add_table(4, 4, Inches(0.60), Inches(3.50), Inches(12.13), Inches(3.32))
    tbl = tbl_shape.table
    for ci, cw in enumerate([2.15, 2.55, 3.65, 3.78]):
        tbl.columns[ci].width = Inches(cw)

    t_hdrs = ["Estrato", "Salas e Topologia (Árvore)", "Dependências e Opcionais", "Foco Experimental"]
    tbl.rows[0].height = Inches(0.42)
    for ci, h in enumerate(t_hdrs):
        style_cell(tbl.cell(0, ci), [f"<b>{h}</b>"], font_size=11.5, color=C_WHITE, fill_color=C_PRIMARY, align=PP_ALIGN.CENTER, border_hex="1E3A8A")

    t_rows = [
        [
            "<b>Nível 1 (Baixa)</b>",
            "4–6 salas; linear ou ramif. simples (|<i>E</i>| = |<i>V</i>| − 1)",
            "0–1 dependência; 0 alas opcionais",
            "Sintaxe JSON, conectividade e encaixe modular basal."
        ],
        [
            "<b>Nível 2 (Média)</b>",
            "7–10 salas; árvore com bifurcações",
            "1–2 deps.; <b>≥ 1 ala opcional</b> (<i>G</i><sub>req</sub> íntegro)",
            "Preservação de <i>G</i><sub>req</sub>, DAG <i>G</i><sub>dep</sub> e colisões."
        ],
        [
            "<b>Nível 3 (Alta)</b>",
            "11–15 salas; árvore densa (<i>k</i><sub>max</sub>)",
            "2–3 deps. em DAG; <b>≥ 2 alas opcionais</b>",
            "Estresse de <i>feedback loop</i>, <i>forward checking</i>, <i>B</i><sub>max</sub> e <i>NavMesh</i>."
        ],
    ]
    for ri, r in enumerate(t_rows, start=1):
        tbl.rows[ri].height = Inches(0.96)
        bg = C_WHITE if ri % 2 == 1 else C_SURFACE
        for ci, val in enumerate(r):
            style_cell(tbl.cell(ri, ci), [val], font_size=12.5, color=C_TEXT, fill_color=bg, align=PP_ALIGN.LEFT)

    set_notes(
        s, 2.0, times,
        "Apresentar os dois contrastes formais do protocolo (Tabelas 4.1 e 4.2): o primario compara "
        "Controle e Experimental ambos em k=1 sob o mesmo LLM congelado; a ablacao isola o efeito "
        "do feedback loop (k=1 vs k<=N_max). Explicar o banco estratificado em 3 niveis: 15 cenarios "
        "x 5 repeticoes x 2 grupos totalizam 150 rodadas definitivas, precedidas por 12 de piloto."
    )


def build_slide_22(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 22, "Bloco 3 · Métricas, Estatística e Escopo", "Métricas Hierárquicas, Protocolo Estatístico e Recorte de Escopo", "Metodologia (12/12)")

    cols = [
        (
            "1. Métricas sobre N<sub>exec</sub> (Tab. 4.3)",
            [
                "• <b>Validade (<i>T</i><sub>val</sub>):</b> B1 ∧ B2 ∧ C1 ∧ C2.",
                "• <b>Sucesso (<i>T</i><sub>sucesso</sub>):</b> <i>T</i><sub>val</sub> ∧ Aderência.",
                "• <b>Não aderentes:</b> <i>T</i><sub>val</sub> − <i>T</i><sub>sucesso</sub> à parte.",
                "• <b>Por camada:</b> <i>T</i><sub>sint</sub>, <i>T</i><sub>log</sub>, <i>T</i><sub>geom</sub>, <i>T</i><sub>nav</sub>.",
                "• <b>Custo:</b> <i>k</i>, tok<sub>in/out</sub>, <i>t</i><sub>A</sub>..<i>t</i><sub>total</sub>, <i>t</i><sub>bake</sub>, <i>T</i><sub>api-err</sub>."
            ],
            C_PRIMARY, C_TINT_BLUE,
        ),
        (
            "2. Estatística e Análise Visual",
            [
                "• Testes sobre <b><i>N</i><sub>exec</sub> incondicional</b>.",
                "• <b>Descritiva:</b> IC Wilson (95%), Md/IQR, média/DP.",
                "• <b>Entre grupos:</b> teste exato de <b>Fisher</b>.",
                "• <b>Pareado:</b> <b>McNemar exato</b> (<i>n</i><sub>10</sub> ≡ 0).",
                "• <b>Latência/tokens:</b> <b>Mann–Whitney U</b>.",
                "• <b>Visual:</b> inspeção descritiva na Godot."
            ],
            C_TEAL, C_SURFACE,
        ),
        (
            "3. Escopo TCC 2 vs. Futuros",
            [
                "• <b>Núcleo TCC 2 (Seção 4.7):</b>",
                "  – Pavimento único (<i>y</i> = 0).",
                "  – Árvores bidirecionais (|<i>E</i>| = |<i>V</i>| − 1).",
                "  – <i>NavMesh</i> estática e <i>M</i> = 1 LLM.",
                "• <b>Trabalhos futuros:</b>",
                "  – Ciclos espaciais + <b>Boyer–Myrvold</b>.",
                "  – Múltiplos andares, portas e combate.",
                "  – Múltiplos LLMs e testes humanos."
            ],
            C_AMBER, C_SURFACE,
        ),
    ]
    w_c = 3.91
    for i, (t, lines, acc, bg) in enumerate(cols):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 1.06, w_c, 5.76, t, lines,
            fill_color=bg, border_color=acc if i == 0 else C_BORDER, accent_color=acc,
            title_size=14.5, body_size=13.5, line_spacing=1.18, space_after=6.5, top_bar=True
        )

    set_notes(
        s, 2.0, times,
        "Destacar tres escolhas metodologicas fundamentais: (1) todas as metricas inferenciais sao "
        "calculadas sobre N_exec incondicional (sem vies de sobrevivencia) e distinguimos T_val "
        "de T_sucesso para nao premiar mapas validos mas infieis ao pedido; (2) estatistica exata e "
        "nao parametrica (Wilson, Fisher, McNemar e Mann-Whitney U) mais inspecao visual descritiva; "
        "(3) recorte realista para o TCC 2 em arvore e pavimento unico, deixando ciclos/Boyer-Myrvold, "
        "multiplos andares, mecanicas dinamicas e usuarios humanos para trabalhos futuros."
    )


def build_slide_23(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 23, "Bloco 4 · Cronograma (Obrigatório)", "Cronograma de Execução do TCC 2 (M1 a M6)", "Cronograma · Tabela 5.1")

    # Tabela nativa estilo Gantt — fidelidade 100% a Tabela 5.1 (Cronograma.tex / PDF p. 108)
    # A1:[M1], A2:[M1,M2], A3:[M2,M3], A4:[M3], A5:[M3,M4], A6:[M4], A7:[M4,M5], A8:[M5,M6], A9:[M6]
    schedule = [
        ("<b>A1 · Catálogo e JSON:</b> ~4–6 salas <i>greybox</i>, reto/L, <i>wall caps</i> (4 m), schema e HTTP.", "Etapa 1", {1}),
        ("<b>A2 · Validadores B1/B2 e <i>loop</i>:</b> árvore, DAG <i>G</i><sub>dep</sub>, <i>G</i><sub>req</sub>, grau e <i>state-replacement</i>.", "Etapa 1", {1, 2}),
        ("<b>A3 · Camadas C1/C2, <i>dock</i> e Controle:</b> AABBs, <i>B</i><sub>max</sub>, <i>NavMesh/A*</i>, <i>batch</i> e <i>baseline</i> (<i>k</i>=1).", "Etapa 1", {2, 3}),
        ("<b>A4 · Verificação <i>ground-truth</i>:</b> suíte positiva/negativa (B1–C2) — <b>100% concordância</b>.", "Etapa 2", {3}),
        ("<b>A5 · <i>Prompts</i>, piloto e calibração:</b> 15 cenários (Níveis 1–3), piloto (12 rod.) e manifesto.", "Etapas 3–4", {3, 4}),
        ("<b>A6 · Experimentos em lote:</b> coleta automática de <b>150 rodadas</b> + JSON/CSV e <code>.tscn</code>.", "Etapa 5", {4}),
        ("<b>A7 · Estatística e qualitativa:</b> <i>T</i><sub>val</sub>, <i>T</i><sub>sucesso</sub>, Wilson, Fisher, McNemar, Mann–Whitney U.", "Etapa 6", {4, 5}),
        ("<b>A8 · Redação do TCC 2:</b> Resultados, Discussão, Conclusão e revisões.", "TCC 2", {5, 6}),
        ("<b>A9 · Submissão e defesa:</b> revisão normativa, entrega à banca e defesa pública.", "TCC 2", {6}),
    ]

    tbl_shape = s.shapes.add_table(10, 8, Inches(0.60), Inches(1.04), Inches(12.13), Inches(4.42))
    tbl = tbl_shape.table
    for ci, cw in enumerate([7.35, 1.24, 0.59, 0.59, 0.59, 0.59, 0.59, 0.59]):
        tbl.columns[ci].width = Inches(cw)

    headers = ["Atividade e Entregável Principal (Tabela 5.1)", "Etapa", "M1", "M2", "M3", "M4", "M5", "M6"]
    tbl.rows[0].height = Inches(0.36)
    for ci, h in enumerate(headers):
        style_cell(
            tbl.cell(0, ci), [f"<b>{h}</b>"], font_size=11.0, color=C_WHITE,
            fill_color=C_PRIMARY, align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER,
            border_hex="1E3A8A", margin_lr=0.06, margin_tb=0.03
        )

    for ri, (desc, stage, months) in enumerate(schedule, start=1):
        tbl.rows[ri].height = Inches(0.45)
        row_bg = C_WHITE if ri % 2 == 1 else C_SURFACE
        style_cell(
            tbl.cell(ri, 0), [desc], font_size=11.0, color=C_TEXT, fill_color=row_bg,
            align=PP_ALIGN.LEFT, margin_lr=0.07, margin_tb=0.02
        )
        style_cell(
            tbl.cell(ri, 1), [f"<b>{stage}</b>"], font_size=10.5, color=C_MUTED, fill_color=row_bg,
            align=PP_ALIGN.CENTER, margin_lr=0.03, margin_tb=0.02
        )
        for m_idx in range(1, 7):
            c = tbl.cell(ri, 1 + m_idx)
            if m_idx in months:
                style_cell(
                    c, [""], font_size=10.0, color=C_WHITE, fill_color=C_PRIMARY,
                    align=PP_ALIGN.CENTER, border_hex="FFFFFF", margin_lr=0.02, margin_tb=0.02
                )
            else:
                style_cell(
                    c, [""], font_size=10.0, color=C_MUTED, fill_color=row_bg,
                    align=PP_ALIGN.CENTER, border_hex="CBD5E1", margin_lr=0.02, margin_tb=0.02
                )

    add_card(
        s, 0.60, 5.58, 5.95, 1.24, "Marco de Controle 1 · Fim de M3",
        [
            "• <b>A1–A3</b> aprovadas com <b>100% de concordância</b> em <b>A4</b>.",
            "• Pré-requisito obrigatório antes de iniciar o piloto (<b>A5</b>)."
        ],
        fill_color=C_TINT_BLUE, border_color=C_SECONDARY, accent_color=C_PRIMARY,
        title_size=13.5, body_size=13.0, line_spacing=1.15, space_after=3.5
    )
    add_card(
        s, 6.78, 5.58, 5.95, 1.24, "Marco de Controle 2 · Fim de M4",
        [
            "• Conclusão integral das <b>150 execuções experimentais (A6)</b>.",
            "• Reserva <b>M5–M6</b> para análise, redação (<b>A7–A8</b>) e defesa (<b>A9</b>)."
        ],
        fill_color=C_TINT_GREEN, border_color=C_GREEN, accent_color=C_GREEN,
        title_size=13.5, body_size=13.0, line_spacing=1.15, space_after=3.5
    )

    set_notes(
        s, 2.5, times,
        "Apresentar o cronograma semestral de TCC 2 (Tabela 5.1) distribuido nos meses M1 a M6: "
        "M1 concentra catalogo/JSON (A1) e inicio dos validadores (A2); M2 conclui B1/B2 e inicia "
        "C1/C2 e dock (A3); M3 fecha A3, executa a verificacao ground-truth (A4) e inicia o piloto (A5) — "
        "Marco de Controle 1. Em M4 concluimos piloto/manifesto (A5), as 150 rodadas (A6) e iniciamos "
        "a analise estatistica (A7) — Marco de Controle 2. M5 e M6 ficam dedicados a analise, redacao (A8) e defesa (A9)."
    )


def build_slide_24(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    add_chrome(s, 24, "Bloco 4 · Contribuições e Referências", "Contribuições Esperadas e Referências Principais", "Contribuições e Referências")

    contribs = [
        (
            "1. Evidência Empírica em 3D",
            [
                "• Teste controlado da dissociação missão–espaço.",
                "• Comparação justa vs. geração direta em ℝ³."
            ],
            C_PRIMARY,
        ),
        (
            "2. Protocolo Reproduzível",
            [
                "• Paridade <b><i>k</i> = 1</b> + ablação do <i>feedback loop</i>.",
                "• Separação estrita entre <b><i>T</i><sub>val</sub></b> e <b><i>T</i><sub>sucesso</sub></b>."
            ],
            C_TEAL,
        ),
        (
            "3. Addon Determinístico Godot",
            [
                "• Garantias construtivas (<b>AABBs + NavMesh/A*</b>).",
                "• Cenas <code>.tscn</code> editáveis sem remoção destrutiva."
            ],
            C_GREEN,
        ),
    ]
    w_c = 3.91
    for i, (t, lines, acc) in enumerate(contribs):
        add_card(
            s, 0.60 + i * (w_c + 0.20), 1.06, w_c, 2.26, t, lines,
            fill_color=C_TINT_BLUE if i == 0 else C_SURFACE,
            border_color=acc if i == 0 else C_BORDER,
            accent_color=acc, title_size=14.5, body_size=13.8, line_spacing=1.18, space_after=6.0, top_bar=True
        )

    add_rect(s, 0.60, 3.48, 12.13, 3.34, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=0.85, rounded=True, radius=0.02)
    add_rect(s, 0.60, 3.48, 12.13, 0.38, fill_color=C_PRIMARY)
    add_textbox(
        s, 0.78, 3.53, 11.77, 0.28,
        ["<b>PRINCIPAIS REFERÊNCIAS BIBLIOGRÁFICAS</b>"],
        font_size=11.5, color=C_WHITE, margin_lr=0.0, margin_tb=0.0
    )

    refs_left = [
        "• <b>Dormans (2010)</b> — Missão e espaço em <i>Level Design</i> (<i>PCGames</i>).",
        "• <b>van der Linden et al. (2013, 2014)</b> — Grafos de ações e masmorras.",
        "• <b>Ericson (2004)</b> — <i>Real-Time Collision Detection</i> (AABBs).",
        "• <b>Snook (2000); Hart et al. (1968)</b> — <i>NavMesh</i> e busca <i>A</i>*.",
        "• <b>Russell & Norvig (2021)</b> — CSP, <i>forward checking</i> e <i>backtracking</i>.",
        "• <b>Wazlawick (2014)</b> — Metodologia de Pesquisa para CC.",
    ]
    refs_right = [
        "• <b>Nasir et al. (2024)</b> — <i>Word2World</i> (2D, reparo PCG e <i>A</i>*).",
        "• <b>Sun et al. (2025)</b> — <i>RoomPlanner</i> (3D, colisão e <i>A</i>*).",
        "• <b>Xu & Verbrugge (2025a, 2025b)</b> — GLDL+SA e multiandar Unity.",
        "• <b>Tang et al. (2025)</b> — <i>UnrealLLM</i> (LLM + JSON na UE5).",
        "• <b>Feng et al. (2026)</b> — Limitações físicas em geração 3D.",
        "• <b>Bandeali (2026)</b> — <i>Generative AI & The Level Designer</i>.",
    ]
    add_textbox(
        s, 0.78, 3.98, 5.75, 2.74, refs_left, font_size=12.5, color=C_TEXT,
        line_spacing=1.20, space_after=5.0, margin_lr=0.02, margin_tb=0.02
    )
    add_textbox(
        s, 6.72, 3.98, 5.83, 2.74, refs_right, font_size=12.5, color=C_TEXT,
        line_spacing=1.20, space_after=5.0, margin_lr=0.02, margin_tb=0.02
    )

    set_notes(
        s, 2.0, times,
        "Sintetizar as tres contribuicoes esperadas ao final do TCC 2: evidencia empirica controlada "
        "sobre a dissociacao missao-espaco em 3D modular, protocolo reproduzivel com distincao "
        "rigorosa entre validade estrutural e sucesso efetivo, e o addon minimalista deterministico "
        "na Godot 4.x. Percorrer brevemente os referenciais teoricos e empiricos que embasam o projeto."
    )


def build_slide_25(prs: Presentation, times: List[float]) -> None:
    s = blank_slide(prs)
    set_slide_bg(s, C_BG)
    add_rect(s, 0.0, 0.0, SLIDE_W, 0.08, fill_color=C_PRIMARY)
    add_rect(s, 0.0, SLIDE_H - 0.14, SLIDE_W, 0.08, fill_color=C_PRIMARY)
    add_rect(s, 0.0, SLIDE_H - 0.06, SLIDE_W, 0.06, fill_color=C_SECONDARY)

    add_rect(s, 1.50, 1.30, 10.333, 4.85, fill_color=C_SURFACE, border_color=C_BORDER, border_pt=1.0, rounded=True, radius=0.04)
    add_rect(s, 1.50, 1.30, 10.333, 0.09, fill_color=C_PRIMARY)

    add_textbox(
        s, 1.90, 1.65, 9.53, 0.34,
        ["<b>DEFESA DE PROJETO DE MONOGRAFIA (TCC 1)</b>"],
        font_size=12.0, color=C_SECONDARY, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 2.12, 9.53, 0.85,
        ["<b>Obrigado pela atenção!</b>"],
        font_size=36.0, color=C_PRIMARY, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 3.05, 9.53, 0.50,
        ["<b>Espaço para Dúvidas e Considerações da Banca</b>"],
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
        ["<b>Gustavo Rafael Nunes Durães</b>  ·  Orientador: <b>Prof. Wagner Ferreira de Barros</b>"],
        font_size=15.0, color=C_TEXT, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )
    add_textbox(
        s, 1.90, 5.14, 9.53, 0.45,
        ["Bacharelado em Ciência da Computação · IFNMG – Campus Montes Claros · Dezembro de 2026"],
        font_size=13.0, color=C_MUTED, align=PP_ALIGN.CENTER, margin_lr=0.0, margin_tb=0.0
    )

    add_textbox(
        s, 10.80, 7.00, 1.93, 0.28,
        ["<b>25 / 25</b>"], font_size=10.0, color=C_PRIMARY, align=PP_ALIGN.RIGHT, margin_lr=0.0, margin_tb=0.0
    )

    set_notes(
        s, 1.5, times,
        "Agradecer aos membros da banca examinadora e ao orientador pela leitura e avaliacao do "
        "projeto. Colocar-se a disposicao para duvidas, sugestoes de calibracao experimental e "
        "consideracoes sobre o cronograma de execucao do TCC 2."
    )


# ---------------------------------------------------------------------------
# VALIDACAO PROGRAMATICA E PONTO DE ENTRADA
# ---------------------------------------------------------------------------
def validate_presentation(prs: Presentation, times: List[float], manifest: Dict[str, Dict[str, object]]) -> None:
    """Verifica contagem de slides, soma de tempos, imagens sem distorcao e ausencia de tags/LaTeX cru."""
    assert len(prs.slides) == 25, f"Esperado 25 slides, obtido {len(prs.slides)}"
    total_min = sum(times)
    assert abs(total_min - 40.0) < 1e-6, f"Tempo total deve ser 40.0 min, obtido {total_min}"

    forbidden = (
        "\\mathbb", "\\wedge", "\\le ", "\\ge ", "\\text{", "\\mathcal", "\\operatorname",
        "\\neg", "\\iff", "_{", "^{", "**", "<b>", "</b>", "<i>", "</i>",
        "<code>", "</code>", "<sub>", "</sub>", "<sup>", "</sup>", "&lt;", "&gt;",
    )
    pic_count = 0
    for s_idx, slide in enumerate(prs.slides, start=1):
        assert slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip(), f"Slide {s_idx} sem notas"
        for shp in slide.shapes:
            if shp.has_text_frame:
                txt = shp.text_frame.text
                for tok in forbidden:
                    assert tok not in txt, f"Token proibido '{tok}' encontrado no Slide {s_idx}: {txt}"
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        txt = cell.text_frame.text
                        for tok in forbidden:
                            assert tok not in txt, f"Token proibido '{tok}' em tabela do Slide {s_idx}: {txt}"
            if shp.shape_type == 13:  # PICTURE
                pic_count += 1
                ratio_slide = shp.width / shp.height
                matched = any(
                    abs(ratio_slide - (info["size"][0] / info["size"][1])) < 0.01
                    for info in manifest.values()
                )
                assert matched, f"Slide {s_idx}: imagem inserida com proporcao fora do esperado ({ratio_slide:.4f})"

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
    build_slide_01(prs, times)
    build_slide_02(prs, manifest, times)
    build_slide_03(prs, manifest, times)
    build_slide_04(prs, manifest, times)
    build_slide_05(prs, times)
    build_slide_06(prs, manifest, times)
    build_slide_07(prs, manifest, times)
    build_slide_08(prs, manifest, times)
    build_slide_09(prs, times)
    build_slide_10(prs, times)
    build_slide_11(prs, manifest, times)
    build_slide_12(prs, manifest, times)
    build_slide_13(prs, manifest, times)
    build_slide_14(prs, times)
    build_slide_15(prs, manifest, times)
    build_slide_16(prs, times)
    build_slide_17(prs, manifest, times)
    build_slide_18(prs, manifest, times)
    build_slide_19(prs, manifest, times)
    build_slide_20(prs, times)
    build_slide_21(prs, times)
    build_slide_22(prs, times)
    build_slide_23(prs, times)
    build_slide_24(prs, times)
    build_slide_25(prs, times)

    validate_presentation(prs, times, manifest)
    OUTPUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))

    print(f"PPTX gerado com sucesso: {OUTPUT_PPTX}")
    print(f"Total de slides: {len(prs.slides)} | Tempo total notas: {sum(times):.1f} min")
    print("Mapeamento de assets (300 DPI):")
    for fname, info in sorted(manifest.items()):
        w, h = info["size"]
        print(f"  - {fname:38s} {w:4d}x{h:4d} px <- {info['source']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
