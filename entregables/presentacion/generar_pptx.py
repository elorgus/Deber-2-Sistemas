#!/usr/bin/env python3
"""Genera la presentación final de Smart Inventory (HU-40) en formato .pptx.

Uso:
    python generar_pptx.py

El contenido es el mismo de `Presentacion-Smart-Inventory.md` y el reparto de
`guion.md`. Las notas del orador de cada diapositiva llevan el guion completo.
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# --------------------------------------------------------------------------
# Paleta
# --------------------------------------------------------------------------
NAVY = RGBColor(0x0F, 0x1B, 0x2D)
INK = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x5B, 0x6B, 0x82)
TEAL = RGBColor(0x0D, 0x94, 0x88)
TEAL_DARK = RGBColor(0x0B, 0x6E, 0x66)
TEAL_LIGHT = RGBColor(0xE6, 0xF7, 0xF4)
AMBER = RGBColor(0xB4, 0x53, 0x09)
AMBER_LIGHT = RGBColor(0xFE, 0xF3, 0xC7)
RED = RGBColor(0xB9, 0x1C, 0x1C)
RED_LIGHT = RGBColor(0xFE, 0xE2, 0xE2)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PAPER = RGBColor(0xF8, 0xFA, 0xFC)
LINE = RGBColor(0xDF, 0xE6, 0xEF)
FONT = "Segoe UI"

OUT = Path(__file__).with_name("Presentacion-Smart-Inventory.pptx")


def new_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def textbox(slide, x, y, w, h, text="", size=14, bold=False, color=INK,
            align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, italic=False,
            line_spacing=1.0, space_after=0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = anchor
    frame.margin_left = frame.margin_right = Inches(0.02)
    frame.margin_top = frame.margin_bottom = Inches(0.01)
    for i, line in enumerate(text.split("\n")):
        para = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        para.alignment = align
        para.line_spacing = line_spacing
        para.space_after = Pt(space_after)
        run = para.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.name = FONT
        run.font.color.rgb = color
    return box


def bullets(slide, x, y, w, h, items, size=14, gap=7, color=INK):
    """items: str o (etiqueta_negrita, resto)."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = Inches(0.02)
    frame.margin_top = frame.margin_bottom = Inches(0.01)
    for i, item in enumerate(items):
        para = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        para.space_after = Pt(gap)
        para.line_spacing = 1.05
        mark = para.add_run()
        mark.text = "▸ "
        mark.font.size = Pt(size)
        mark.font.name = FONT
        mark.font.color.rgb = TEAL
        if isinstance(item, tuple):
            head, rest = item
            r1 = para.add_run()
            r1.text = head
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.name = FONT
            r1.font.color.rgb = NAVY
            r2 = para.add_run()
            r2.text = rest
            r2.font.size = Pt(size)
            r2.font.name = FONT
            r2.font.color.rgb = color
        else:
            run = para.add_run()
            run.text = item
            run.font.size = Pt(size)
            run.font.name = FONT
            run.font.color.rgb = color
    return box


def rect(slide, x, y, w, h, fill=WHITE, line=None, radius=None, line_w=1.0):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius is not None else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None:
        shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(line_w)
    shape.shadow.inherit = False
    return shape


def card(slide, x, y, w, h, title, body, accent=TEAL, fill=PAPER,
         title_size=12.5, body_size=10.5):
    shape = rect(slide, x, y, w, h, fill=fill, line=accent, radius=0.08, line_w=1.25)
    frame = shape.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.TOP
    frame.margin_left = frame.margin_right = Inches(0.14)
    frame.margin_top = Inches(0.1)
    frame.margin_bottom = Inches(0.06)
    p1 = frame.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.space_after = Pt(3)
    r1 = p1.add_run()
    r1.text = title
    r1.font.size = Pt(title_size)
    r1.font.bold = True
    r1.font.name = FONT
    r1.font.color.rgb = accent
    for i, line in enumerate(body.split("\n")):
        para = frame.add_paragraph()
        para.alignment = PP_ALIGN.LEFT
        para.line_spacing = 1.03
        run = para.add_run()
        run.text = line
        run.font.size = Pt(body_size)
        run.font.name = FONT
        run.font.color.rgb = INK
    return shape


def header(slide, kicker, title, number):
    rect(slide, 0, 0, 0.16, 7.5, fill=NAVY)
    textbox(slide, 0.72, 0.42, 10.5, 0.3, kicker.upper(), size=10.5,
            bold=True, color=TEAL)
    textbox(slide, 0.72, 0.72, 11.9, 0.75, title, size=27, bold=True, color=NAVY)
    rect(slide, 0.74, 1.5, 1.15, 0.045, fill=TEAL)
    textbox(slide, 0.72, 7.06, 9.5, 0.28,
            "HU-40 · Smart Inventory · diseno-v1.0.0 · Diseño de Sistemas · USFQ",
            size=8.5, color=MUTED)
    textbox(slide, 11.9, 7.04, 0.75, 0.3, f"{number:02d}", size=9.5,
            bold=True, color=MUTED, align=PP_ALIGN.RIGHT)


def add_table(slide, data, x, y, w, h, widths, font=10.5, header_font=10.5,
              first_col_bold=False, first_col_color=NAVY):
    rows, cols = len(data), len(data[0])
    shape = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    table = shape.table
    table.first_row = True
    table.horz_banding = False
    for i, width in enumerate(widths):
        table.columns[i].width = Inches(width)
    header_h = 0.38
    body_h = max(0.26, (h - header_h) / max(1, rows - 1))
    table.rows[0].height = Inches(header_h)
    for r in range(1, rows):
        table.rows[r].height = Inches(body_h)
    for r in range(rows):
        for c in range(cols):
            cell = table.cell(r, c)
            cell.text = ""
            cell.margin_left = Inches(0.1)
            cell.margin_right = Inches(0.07)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            frame = cell.text_frame
            frame.word_wrap = True
            para = frame.paragraphs[0]
            run = para.add_run()
            run.text = str(data[r][c])
            run.font.name = FONT
            if r == 0:
                run.font.size = Pt(header_font)
                run.font.bold = True
                run.font.color.rgb = WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY
            else:
                run.font.size = Pt(font)
                run.font.bold = first_col_bold and c == 0
                run.font.color.rgb = first_col_color if c == 0 else INK
                cell.fill.solid()
                cell.fill.fore_color.rgb = PAPER if r % 2 == 0 else WHITE
    return table


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# --------------------------------------------------------------------------
# 1 · Portada
# --------------------------------------------------------------------------
def slide_cover(prs):
    s = blank(prs)
    rect(s, 0, 0, 13.333, 7.5, fill=NAVY)
    rect(s, 0, 0, 0.22, 7.5, fill=TEAL)
    textbox(s, 0.95, 0.62, 11.5, 0.35, "DISEÑO DE SISTEMAS · COLEGIO POLITÉCNICO · USFQ",
            size=11, bold=True, color=TEAL)
    textbox(s, 0.92, 1.02, 11.5, 1.0, "Smart Inventory", size=50, bold=True, color=WHITE)
    textbox(s, 0.95, 1.92, 11.5, 0.55,
            "Arquitectura integral y gestión del proyecto", size=21, color=RGBColor(0xC7, 0xD2, 0xE0))
    rect(s, 0.97, 2.55, 1.6, 0.05, fill=TEAL)

    team = [
        ["ID", "Integrante", "GitHub", "Rol en el equipo"],
        ["P1", "Elias Benjamin Viera Cifuentes", "elorgus", "Líder de arquitectura"],
        ["P2", "Esteban Danilo Espinoza Cevallos", "EstebanEsp07", "Product Owner"],
        ["P3", "Richard David Jaramillo Martínez", "RichJ-100", "Scrum Master y versiones"],
        ["P4", "Joshua David Ribadeneira Gómez", "joshdavr", "Catálogo e Inventario"],
        ["P5", "Jessica Pijal", "JessPCL", "Reposición y calidad"],
        ["P6", "Camila Granda", "CamGranda", "Pedidos y Flota"],
        ["P7", "Luis David Borja Pinargote", "luisdavidborjap-web", "Patrones y SOLID"],
    ]
    shape = s.shapes.add_table(8, 4, Inches(0.95), Inches(2.8), Inches(11.45), Inches(3.55))
    table = shape.table
    table.first_row = True
    table.horz_banding = False
    for i, width in enumerate([0.65, 3.55, 2.35, 4.9]):
        table.columns[i].width = Inches(width)
    for r in range(8):
        table.rows[r].height = Inches(0.44)
        for c in range(4):
            cell = table.cell(r, c)
            cell.text = ""
            cell.margin_left = Inches(0.1)
            cell.margin_right = Inches(0.06)
            cell.margin_top = Inches(0.02)
            cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            run = cell.text_frame.paragraphs[0].add_run()
            run.text = team[r][c]
            run.font.name = FONT
            run.font.size = Pt(10 if r else 10)
            run.font.bold = r == 0 or c == 0
            run.font.color.rgb = TEAL if (r and c == 0) else (WHITE if r == 0 else RGBColor(0xE2, 0xE8, 0xF0))
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = RGBColor(0x1B, 0x2A, 0x41)
            else:
                cell.fill.fore_color.rgb = RGBColor(0x14, 0x22, 0x38)
    textbox(s, 0.95, 6.55, 11.5, 0.3,
            "28 de noviembre de 2026  ·  contrato v1.0.0  ·  release diseno-v1.0.0  ·  github.com/elorgus/Deber-2-Sistemas",
            size=9.5, color=RGBColor(0x94, 0xA3, 0xB8))
    notes(s, "P3 · 0:40 — Abre, presenta al equipo y anuncia la historia que van a contar: "
             "recepción → stock → alerta → reposición → cierre. Cada uno expone la parte de la que es dueño.")
    return s


# --------------------------------------------------------------------------
# 2 · Problema y visión
# --------------------------------------------------------------------------
def slide_problem(prs):
    s = blank(prs)
    header(s, "El problema y la visión", "Tres dolores, una promesa y un MVP acotado", 2)

    card(s, 0.75, 1.8, 5.55, 1.02, "No sabemos qué hay ni dónde",
         "Stock disperso entre racks, lotes y ubicaciones; el saldo no es confiable.", accent=RED, fill=RED_LIGHT)
    card(s, 0.75, 2.95, 5.55, 1.02, "Lo que vence se pierde",
         "Sin visibilidad de fechas de vencimiento, el lote sale tarde o no sale.", accent=AMBER, fill=AMBER_LIGHT)
    card(s, 0.75, 4.1, 5.55, 1.02, "Los pedidos se pierden en el camino",
         "Reservas, preparación, muelles y camiones sin un estado único y visible.", accent=AMBER, fill=AMBER_LIGHT)

    box = rect(s, 0.75, 5.35, 5.55, 1.35, fill=NAVY, radius=0.07)
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = Inches(0.18)
    frame.margin_top = Inches(0.12)
    p = frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = "La visión"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = TEAL
    p2 = frame.add_paragraph()
    p2.alignment = PP_ALIGN.LEFT
    p2.line_spacing = 1.05
    r2 = p2.add_run()
    r2.text = ("Saber qué hay, dónde, de qué lote y cuándo vence; y actuar antes de que falte, "
               "con decisiones trazables.")
    r2.font.size = Pt(13)
    r2.font.name = FONT
    r2.font.color.rgb = WHITE

    textbox(s, 6.75, 1.78, 5.8, 0.3, "MVP · 19 HISTORIAS MUST", size=10.5, bold=True, color=TEAL)
    bullets(s, 6.75, 2.1, 5.8, 2.85, [
        ("Catálogo y ubicaciones", " · SKU, zonas, capacidad y estado"),
        ("Inventario y lotes", " · saldo físico, reservado y disponible"),
        ("Reposición y compras", " · mínimo, alerta, sugerencia y OC"),
        ("Pedidos", " · reserva FEFO, preparación y despacho"),
        ("Flota y operación", " · AMR, camiones, muelles y patio"),
        ("Dashboard y roles", " · vistas en vivo y permisos por rol"),
    ], size=11.5, gap=6)

    card(s, 6.75, 5.1, 5.8, 0.85, "Flujos que lo prueban",
         "A recepción · B reposición · C reserva, preparación y despacho", accent=TEAL, fill=TEAL_LIGHT)
    card(s, 6.75, 6.05, 5.8, 0.65, "Fuera del MVP",
         "Pronóstico de demanda y analítica avanzada: el MVP solo ingesta al Lakehouse.", accent=MUTED, fill=PAPER)

    notes(s, "P2 · 1:00 — Problema en lenguaje de negocio. El MVP son 19 historias Must; "
             "la analítica del MVP solo ingesta al Lakehouse. Cierra nombrando a P1.")
    return s


# --------------------------------------------------------------------------
# 3 · Arquitectura C4 N2
# --------------------------------------------------------------------------
def slide_architecture(prs):
    s = blank(prs)
    header(s, "Arquitectura general · C4 Nivel 2", "Monolito modular evolutivo: cinco unidades de despliegue", 3)

    card(s, 0.75, 1.78, 5.55, 0.95, "UD-4 · Acceso",
         "TRX-01 Dashboard  ·  TRX-02 Capa de Aplicación", accent=NAVY, fill=PAPER, title_size=12, body_size=10)
    card(s, 6.55, 1.78, 6.0, 0.95, "La decisión: monolito modular evolutivo (ADR-001)",
         "Un dueño por dato · sin escritura cruzada (PRI-02) · mismos contratos en monolito y microservicios (PRI-09)",
         accent=TEAL, fill=TEAL_LIGHT, title_size=11.5, body_size=9.5)

    bar = rect(s, 0.75, 2.9, 11.8, 0.48, fill=NAVY, radius=0.12)
    frame = bar.text_frame
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = Inches(0.2)
    p = frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = "TRX-03 Broker de eventos  ·  hechos de negocio, entrega al menos una vez, consumidores idempotentes"
    r.font.size = Pt(10.5)
    r.font.name = FONT
    r.font.color.rgb = WHITE

    # UD-1
    rect(s, 0.75, 3.6, 7.05, 1.78, fill=PAPER, line=TEAL, radius=0.05, line_w=1.25)
    textbox(s, 0.92, 3.68, 4.5, 0.3, "UD-1 · Núcleo transaccional", size=11.5, bold=True, color=TEAL_DARK)
    textbox(s, 5.3, 3.7, 2.35, 0.28, "monolito modular", size=8.5, italic=True, color=MUTED, align=PP_ALIGN.RIGHT)
    mods = ["SVC-01\nCatálogo", "SVC-02\nInventario", "SVC-03\nReposición", "SVC-04\nPedidos"]
    for i, label in enumerate(mods):
        x = 0.92 + i * 1.69
        box = rect(s, x, 4.05, 1.56, 0.98, fill=WHITE, line=LINE, radius=0.08)
        frame = box.text_frame
        frame.word_wrap = True
        frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        frame.margin_left = frame.margin_right = Inches(0.05)
        for j, line in enumerate(label.split("\n")):
            para = frame.paragraphs[0] if j == 0 else frame.add_paragraph()
            para.alignment = PP_ALIGN.CENTER
            run = para.add_run()
            run.text = line
            run.font.size = Pt(9.5 if j == 0 else 9)
            run.font.bold = j == 0
            run.font.name = FONT
            run.font.color.rgb = NAVY if j == 0 else MUTED

    card(s, 7.98, 3.6, 1.95, 1.78, "UD-2 · Flota",
         "SVC-05\n\nTelemetría y hardware; su caída no afecta el inventario.",
         accent=AMBER, fill=AMBER_LIGHT, title_size=10.5, body_size=9)
    card(s, 10.1, 3.6, 2.45, 1.78, "UD-3 · Analítica",
         "SVC-06\nTRX-05\n\nCargas pesadas, otro ritmo de cambio.",
         accent=MUTED, fill=PAPER, title_size=10.5, body_size=9)

    card(s, 0.75, 5.52, 3.55, 0.85, "UD-5 · Proyección de lectura",
         "TRX-04 · consumidor reconstruible (CQRS)", accent=TEAL, fill=TEAL_LIGHT, title_size=10.5, body_size=9)

    textbox(s, 4.38, 5.52, 0.95, 0.3, "EXT →", size=9, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
    exts = [("EXT-01", "ERP"), ("EXT-02", "Transportistas"), ("EXT-03", "AMR"), ("EXT-04", "IdP"), ("EXT-05", "Garita")]
    for i, (eid, name) in enumerate(exts):
        x = 5.45 + i * 1.43
        box = rect(s, x, 5.52, 1.33, 0.85, fill=WHITE, line=LINE, radius=0.08)
        frame = box.text_frame
        frame.word_wrap = True
        frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        frame.margin_left = frame.margin_right = Inches(0.04)
        p1 = frame.paragraphs[0]
        p1.alignment = PP_ALIGN.CENTER
        r1 = p1.add_run()
        r1.text = eid
        r1.font.size = Pt(8.5)
        r1.font.bold = True
        r1.font.name = FONT
        r1.font.color.rgb = TEAL_DARK
        p2 = frame.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = name
        r2.font.size = Pt(8.5)
        r2.font.name = FONT
        r2.font.color.rgb = MUTED

    textbox(s, 0.75, 6.55, 11.8, 0.32,
            "Cada módulo tiene su esquema y su credencial (ADR-002). Extraer un módulo cambia el despliegue, no las interacciones.",
            size=9.5, italic=True, color=MUTED)

    notes(s, "P1 · 1:10 — Explicar solo la idea: UD-1 agrupa el núcleo por transacciones locales; "
             "Flota y Analítica se separan por ritmo y hardware; UD-4 acceso; UD-5 proyección. "
             "Cierra con PRI-02 y PRI-09 y pasa a P4.")
    return s


# --------------------------------------------------------------------------
# 4 · Recorrido vertical
# --------------------------------------------------------------------------
def slide_flow(prs):
    s = blank(prs)
    header(s, "El corazón · Flujo vertical", "Recepción → stock → alerta → reposición → cierre", 4)

    steps = [
        ("PASO 1", "Recepción", "ROL-01 → SVC-02", "TX-01 · EVT-04 · EVT-05", TEAL,
         "El operador registra lote y vencimiento."),
        ("PASO 2", "Stock y consumo", "SVC-04 → SVC-02", "INT-19 · EVT-08 · EVT-11", TEAL,
         "Reservas y salidas bajan el disponible."),
        ("PASO 3", "Alerta", "SVC-03", "EVT-14 · EVT-16", AMBER,
         "Se detecta el riesgo y nace la sugerencia."),
        ("PASO 4", "Reposición", "ROL-03 → SVC-03", "TX-04 · EVT-17 · EVT-19", AMBER,
         "El comprador aprueba y nace la OC."),
        ("PASO 5", "Cierre de la OC", "SVC-05 + SVC-02 + SVC-03", "EVT-33 · EVT-20 · EVT-15", NAVY,
         "Se recibe la OC y el riesgo se resuelve."),
    ]
    width = 2.12
    gap = 0.27
    for i, (kicker, title, owner, events, accent, desc) in enumerate(steps):
        x = 0.75 + i * (width + gap)
        box = rect(s, x, 1.85, width, 2.05, fill=WHITE, line=accent, radius=0.07, line_w=1.5)
        frame = box.text_frame
        frame.word_wrap = True
        frame.vertical_anchor = MSO_ANCHOR.TOP
        frame.margin_left = frame.margin_right = Inches(0.12)
        frame.margin_top = Inches(0.12)
        p0 = frame.paragraphs[0]
        r0 = p0.add_run()
        r0.text = kicker
        r0.font.size = Pt(8.5)
        r0.font.bold = True
        r0.font.name = FONT
        r0.font.color.rgb = accent
        p1 = frame.add_paragraph()
        p1.space_before = Pt(2)
        r1 = p1.add_run()
        r1.text = title
        r1.font.size = Pt(13.5)
        r1.font.bold = True
        r1.font.name = FONT
        r1.font.color.rgb = NAVY
        p2 = frame.add_paragraph()
        p2.space_before = Pt(6)
        r2 = p2.add_run()
        r2.text = owner
        r2.font.size = Pt(9.5)
        r2.font.name = FONT
        r2.font.color.rgb = INK
        p3 = frame.add_paragraph()
        p3.space_before = Pt(4)
        r3 = p3.add_run()
        r3.text = events
        r3.font.size = Pt(8.5)
        r3.font.name = FONT
        r3.font.color.rgb = MUTED
        p4 = frame.add_paragraph()
        p4.space_before = Pt(9)
        p4.line_spacing = 1.0
        r4 = p4.add_run()
        r4.text = desc
        r4.font.size = Pt(9)
        r4.font.name = FONT
        r4.font.color.rgb = INK
        if i < len(steps) - 1:
            textbox(s, x + width - 0.02, 2.6, gap + 0.04, 0.4, "→", size=15,
                    bold=True, color=MUTED, align=PP_ALIGN.CENTER)

    card(s, 0.75, 4.15, 11.8, 0.95, "El flujo C consume stock en el medio",
         "Una reserva FEFO (INT-19) y una salida (INT-30) bajan el disponible; eso es lo que dispara la alerta del paso 3.",
         accent=TEAL, fill=TEAL_LIGHT, title_size=11.5, body_size=10.5)

    box = rect(s, 0.75, 5.3, 11.8, 1.35, fill=NAVY, radius=0.06)
    frame = box.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.25)
    p = frame.paragraphs[0]
    r = p.add_run()
    r.text = "Regla de oro"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = TEAL
    p2 = frame.add_paragraph()
    p2.line_spacing = 1.05
    r2 = p2.add_run()
    r2.text = ("Cada paso tiene un dueño, una interacción (INT) y un evento (EVT). "
               "El dashboard no ejecuta ni decide: solo muestra lo que ya ocurrió.")
    r2.font.size = Pt(13.5)
    r2.font.name = FONT
    r2.font.color.rgb = WHITE

    notes(s, "P4 · 0:40 — Mapa general: cinco pasos, dueños distintos, una cadena de eventos. "
             "No leer la tabla; señalar la cadena y pasar al paso 1.")
    return s


# --------------------------------------------------------------------------
# 5-8 · Pasos del recorrido
# --------------------------------------------------------------------------
def step_slide(prs, number, kicker, title, facts, owner_title, owner_name, owner_note,
               chain, accent=TEAL, note_text="", failure=""):
    s = blank(prs)
    header(s, kicker, title, number)
    add_table(s, facts, 0.75, 1.8, 7.55, 3.95, [1.75, 5.8], font=11, header_font=10.5,
              first_col_bold=True)
    fills = {TEAL: TEAL_LIGHT, AMBER: AMBER_LIGHT, NAVY: PAPER}
    card(s, 8.55, 1.8, 4.0, 1.22, owner_title, f"{owner_name}\n{owner_note}",
         accent=accent, fill=fills.get(accent, PAPER), title_size=11, body_size=11)
    card(s, 8.55, 3.14, 4.0, 1.5, "Por qué importa",
         note_text, accent=MUTED, fill=PAPER, title_size=11, body_size=10.5)
    if failure:
        card(s, 8.55, 4.78, 4.0, 0.97, "Si algo falla",
             failure, accent=RED, fill=RED_LIGHT, title_size=10.5, body_size=9.5)

    strip = rect(s, 0.75, 5.95, 11.8, 0.9, fill=TEAL_LIGHT, radius=0.1, line=TEAL, line_w=1.0)
    frame = strip.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.2)
    p = frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = chain
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = TEAL_DARK
    return s


def slide_step1(prs):
    s = step_slide(
        prs, 5, "Recorrido · Paso 1", "Recepción y actualización de stock",
        [
            ["Campo", "Detalle"],
            ["Quién", "ROL-01 · Operador de bodega, desde el dashboard"],
            ["Interacciones", "INT-01 (TRX-01 → TRX-02) · INT-06 (TRX-02 → SVC-02) · INT-07 · INT-08"],
            ["Transacción", "TX-01: lote + movimiento + saldo + outbox, todo o nada"],
            ["Eventos", "EVT-04 RecepcionRegistrada · EVT-05 SaldoActualizado"],
            ["Dashboard", "VL-01 unidades · VL-04 planta interna · VL-06 actividad"],
        ],
        "Dueño del saldo", "SVC-02 Inventario",
        "Nadie más escribe lote, movimiento ni saldo.",
        "ROL-01 → INT-01 → TRX-02 → INT-06 → SVC-02 (TX-01) → INT-07 → TRX-03 → INT-08 → TRX-04",
        note_text="Si el broker cae (FAL-01), el evento espera en el outbox: la recepción confirmada no se pierde.",
        failure="Broker caído → los eventos esperan en el outbox; la recepción no se pierde (FAL-01).",
    )
    # La primera fila vacía se usa como encabezado visual
    notes(s, "P4 · 0:55 — TX-01 es la clave: el hecho y su aviso se guardan juntos. "
             "SVC-02 es el único dueño del saldo; el dashboard solo se actualiza por INT-08.")
    return s


def slide_step2(prs):
    s = step_slide(
        prs, 6, "Recorrido · Paso 2", "La alerta: alguien se da cuenta antes del quiebre",
        [
            ["Campo", "Detalle"],
            ["Quién detecta", "SVC-03 Reposición y Compras, no el dashboard"],
            ["Cómo lo sabe", "Consume EVT-05 por INT-10 y lo compara con la política del SKU"],
            ["Con qué dato", "Su réplica local del disponible (ADR-009); no consulta a SVC-02"],
            ["Eventos", "EVT-14 RiesgoAgotamientoDetectado · EVT-16 SugerenciaReposicionGenerada (INT-11)"],
            ["Dónde se ve", "VL-02 alerta y acción · VL-01 «productos bajo mínimo»"],
        ],
        "Quien detecta", "SVC-03 Reposición",
        "El dueño de la política, no la vista.",
        "EVT-05 → INT-10 → SVC-03 → EVT-14 · EVT-16 → INT-11 → TRX-03 → VL-02",
        accent=AMBER,
        note_text="Objetivo ≤ 5 s desde EVT-05 (CE-03). Reponer es una decisión de horas: unos segundos de retraso no dañan el negocio.",
        failure="Réplica atrasada → la alerta se difiere unos segundos; no se pierde (CE-03).",
    )
    notes(s, "P5 · 0:55 — La detección vive en el dueño de la política. El dashboard consolida; no detecta. "
             "Si preguntan por qué no Inventario: ADR-006.")
    return s


def slide_step3(prs):
    s = step_slide(
        prs, 7, "Recorrido · Paso 3", "La reposición: del aviso a la orden de compra",
        [
            ["Campo", "Detalle"],
            ["Quién decide", "ROL-03 · Comprador (OPS-03: aprobar sugerencia y emitir OC)"],
            ["Interacción", "INT-12 (S): el comando va a SVC-03, nunca a la proyección"],
            ["Transacción", "TX-04: sugerencia Aprobada + OC Emitida + outbox"],
            ["Eventos", "EVT-17 SugerenciaReposicionAprobada · EVT-19 OrdenCompraEmitida"],
            ["Salida externa", "INT-14 (A con reintentos) · PuertoErp → AdaptadorErp → EXT-01"],
        ],
        "Quien decide", "ROL-03 Comprador",
        "La aprobación se valida en SVC-03, no en la vista.",
        "VL-02 → INT-12 → SVC-03 (TX-04) → EVT-17 · EVT-19 → INT-13 / INT-14 → EXT-01",
        accent=AMBER,
        note_text="State: una sugerencia Reemplazada se rechaza al aprobar. Strategy: la cantidad la calcula una estrategia sin cambiar el flujo.",
        failure="ERP caído → la OC queda Emitida pendiente de envío, con reintentos (FAL-05).",
    )
    notes(s, "P5 · 1:00 — Hay un humano que decide y el estado vigente manda. "
             "La OC nace en TX-04 y sale al ERP por el puerto; si el ERP cae, queda pendiente de envío (FAL-05).")
    return s


def slide_step4(prs):
    s = step_slide(
        prs, 8, "Recorrido · Paso 4", "El cierre: llega el camión y el riesgo desaparece",
        [
            ["Campo", "Detalle"],
            ["Llega el camión", "EXT-05 → INT-28 → SVC-05 registra la visita: EVT-33 VehiculoArribado"],
            ["Se asigna muelle", "INT-33 / EVT-34 MuelleAsignado · se ve en VL-05"],
            ["Se recibe contra la OC", "INT-06 + TX-01 otra vez · EVT-04 con la OC"],
            ["Se cierra la compra", "INT-09 → EVT-20 OrdenCompraCerrada"],
            ["Se resuelve el riesgo", "INT-10 → EVT-15 RiesgoAgotamientoResuelto"],
        ],
        "Quien cierra", "SVC-03 Reposición",
        "SVC-05 informa; SVC-02 mueve; SVC-03 cierra.",
        "EXT-05 → INT-28 → SVC-05 (EVT-33) → INT-06 → SVC-02 (TX-01) → EVT-04 → INT-09 → SVC-03 (EVT-20 · EVT-15)",
        accent=NAVY,
        note_text="La alerta desaparece de VL-02. Nadie escribió datos ajenos: cada módulo hizo solo lo suyo.",
        failure="Garita caída → registro manual de la llegada por ROL-04 (INT-33).",
    )
    notes(s, "P6 · 0:55 — Cerrar la historia: el riesgo desaparece porque el stock volvió. "
             "Enfatizar lo que NO pasó: Flota no tocó el saldo, Inventario no cerró la compra.")
    return s


# --------------------------------------------------------------------------
# 9 · Dashboard
# --------------------------------------------------------------------------
def slide_dashboard(prs):
    s = blank(prs)
    header(s, "Dashboard · Planta interna y externa", "Dos modos, un solo dato y una frescura honesta", 9)

    card(s, 0.75, 1.8, 5.6, 1.15, "Modo Planta interna",
         "VL-04 al centro: racks, ocupación por zona, lotes, AMR y misiones.",
         accent=TEAL, fill=TEAL_LIGHT, title_size=11.5, body_size=10)
    card(s, 0.75, 3.05, 5.6, 1.15, "Modo Planta externa",
         "VL-05 al centro: muelles, camiones en acceso, patio y zona de espera.",
         accent=TEAL, fill=TEAL_LIGHT, title_size=11.5, body_size=10)
    card(s, 0.75, 4.3, 5.6, 1.05, "Vistas compartidas",
         "VL-01 KPIs · VL-02 alertas y acciones · VL-03 flujo de pedidos · VL-06 actividad.",
         accent=NAVY, fill=PAPER, title_size=11.5, body_size=10)
    textbox(s, 0.75, 5.44, 5.6, 0.42,
            "Al cambiar de modo solo cambia el mapa central; el resto conserva su frescura.",
            size=9.5, italic=True, color=MUTED)

    add_table(s, [
        ["Estado", "Condición", "Qué ve el usuario"],
        ["● En vivo", "Retraso ≤ objetivo de la vista (2 s AMR · 5 s resto)", "Verde y «Actualizado hace X s»"],
        ["● Con retraso", "Retraso > objetivo y ≤ 60 s", "Ámbar y hora del último dato"],
        ["● Desactualizada", "> 60 s o conexión perdida", "Banner rojo; acciones disponibles"],
    ], 6.65, 1.8, 5.9, 2.55, [1.45, 2.55, 1.9], font=10, header_font=10)

    card(s, 6.65, 4.5, 5.9, 1.15, "Solo lectura · CQRS",
         "TRX-04 proyecta desde eventos (INT-03). No recibe comandos ni decide (PRI-05).\nUna vista desactualizada no bloquea la acción: se valida en el dueño.",
         accent=NAVY, fill=PAPER, title_size=11.5, body_size=10)

    strip = rect(s, 0.75, 5.95, 11.8, 0.9, fill=NAVY, radius=0.1)
    frame = strip.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.22)
    p = frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = "Toda acción se valida en el dueño (PRI-07):  «Aprobar» viaja a SVC-03 por INT-12, no a la proyección."
    r.font.size = Pt(12.5)
    r.font.name = FONT
    r.font.color.rgb = WHITE

    notes(s, "P2 · 1:00 — Dos modos y vistas compartidas; la frescura es la forma honesta de mostrar "
             "consistencia eventual; el dashboard es solo lectura y nunca autoriza.")
    return s


# --------------------------------------------------------------------------
# 10 · Patrones y SOLID
# --------------------------------------------------------------------------
def slide_patterns(prs):
    s = blank(prs)
    header(s, "Diseño de software", "Seis patrones con problema real y SOLID con ejemplo", 10)

    add_table(s, [
        ["Patrón", "Problema que resuelve", "Dónde"],
        ["Strategy", "Cambiar la política de reposición sin tocar el flujo", "SVC-03 · EstrategiaReposicion"],
        ["Outbox + idempotencia", "No perder el evento si el broker cae (FAL-01)", "SVC-02 · TX-01 · INT-07"],
        ["CQRS", "Separar consulta de escritura y mostrar frescura", "TRX-04 · ADR-005"],
        ["State", "Rechazar la aprobación de una sugerencia reemplazada", "SVC-03 · EstadoSugerencia"],
        ["Puertos y adaptadores", "Cambiar ERP o transportista sin tocar el dominio", "PuertoErp · PuertoTransportista"],
        ["Circuit Breaker", "No acumular esperas si Inventario no responde", "SVC-04 · INT-19 · FAL-02"],
    ], 0.75, 1.8, 7.75, 4.0, [1.85, 3.55, 2.35], font=9.5, header_font=9.5, first_col_bold=True)

    card(s, 8.75, 1.8, 3.8, 1.2, "LSP · Flota",
         "PuertoTransportista con dos adaptadores intercambiables: propio y externo.",
         accent=TEAL, fill=TEAL_LIGHT, title_size=10.5, body_size=9.5)
    card(s, 8.75, 3.12, 3.8, 1.2, "ISP · Inventario",
         "ConsultaExistencias, RegistroMovimientos y GestionReservas: puertos separados.",
         accent=TEAL, fill=TEAL_LIGHT, title_size=10.5, body_size=9.5)
    card(s, 8.75, 4.44, 3.8, 1.36, "DIP · Pedidos",
         "Pedidos depende de PuertoReservasInventario; extraer Inventario no lo rediseña.",
         accent=NAVY, fill=PAPER, title_size=10.5, body_size=9.5)

    strip = rect(s, 0.75, 6.0, 11.8, 0.82, fill=AMBER_LIGHT, radius=0.1, line=AMBER, line_w=1.0)
    frame = strip.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.22)
    p = frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = "Un patrón se justifica por el problema que resuelve, no por su nombre.  Cada uno tiene su diagrama y su ADR."
    r.font.size = Pt(11.5)
    r.font.name = FONT
    r.font.color.rgb = AMBER

    notes(s, "P7 · 1:00 — Un patrón = un problema concreto. En SOLID usar solo el ejemplo de Flota (LSP), "
             "Inventario (ISP) y Pedidos (DIP). No recitar los cinco principios.")
    return s


# --------------------------------------------------------------------------
# 11 · Gestión
# --------------------------------------------------------------------------
def slide_management(prs):
    s = blank(prs)
    header(s, "Gestión del proyecto", "Cuatro sprints, 141 puntos y evidencia versionada", 11)

    sprints = [
        ("S1", "Acordar qué se diseña, para quién y cómo se reparte", "diseno-v0.1.0", "2026-11-23"),
        ("S2", "Hacer visible la arquitectura: C4, datos, flujos y ADR", "diseno-v0.2.0", "2026-11-27"),
        ("S3", "Cerrar interacciones, calidad, patrones y SOLID", "diseno-v0.3.0", "2026-11-27"),
        ("S4", "Entregar un paquete coherente, trazable y presentable", "diseno-v1.0.0", "2026-11-28"),
    ]
    for i, (sid, goal, tag, date) in enumerate(sprints):
        x = 0.75 + i * 3.02
        box = rect(s, x, 1.8, 2.85, 1.62, fill=PAPER, line=TEAL if i < 3 else NAVY, radius=0.07, line_w=1.25)
        frame = box.text_frame
        frame.word_wrap = True
        frame.vertical_anchor = MSO_ANCHOR.TOP
        frame.margin_left = frame.margin_right = Inches(0.12)
        frame.margin_top = Inches(0.14)
        p = frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = f"{sid}  ·  {date}"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.name = FONT
        r.font.color.rgb = TEAL_DARK if i < 3 else NAVY
        p2 = frame.add_paragraph()
        p2.alignment = PP_ALIGN.LEFT
        p2.space_before = Pt(4)
        p2.line_spacing = 1.03
        r2 = p2.add_run()
        r2.text = goal
        r2.font.size = Pt(10)
        r2.font.name = FONT
        r2.font.color.rgb = INK
        p3 = frame.add_paragraph()
        p3.alignment = PP_ALIGN.LEFT
        p3.space_before = Pt(6)
        r3 = p3.add_run()
        r3.text = tag
        r3.font.size = Pt(9.5)
        r3.font.bold = True
        r3.font.name = "Consolas"
        r3.font.color.rgb = MUTED

    bullets(s, 0.75, 3.95, 6.2, 1.3, [
        ("Tablero:", " Backlog · Listo · En curso · En revisión · Terminado"),
        ("Ramas:", " una por HU (`hu-NN-…`); PR con revisor y checklist §6.3"),
        ("ADR:", " inmutables; se reemplazan, no se editan"),
        ("Release:", " tag por sprint y `CHANGELOG.md` por versión"),
    ], size=11, gap=5)

    card(s, 0.75, 5.42, 6.2, 0.95, "Evidencia en el repositorio",
         "Cuatro actas de sprint · tablero · tags · CHANGELOG · ADR · matriz de trazabilidad.",
         accent=TEAL, fill=TEAL_LIGHT, title_size=10.5, body_size=9.5)

    stats = [("141", "puntos planificados"), ("4", "sprints cerrados"), ("19/19", "HN Must trazadas"), ("9", "ADR registrados")]
    for i, (value, label) in enumerate(stats):
        x = 7.35 + (i % 2) * 2.65
        y = 3.95 + (i // 2) * 1.15
        card(s, x, y, 2.45, 0.98, value, label, accent=TEAL, fill=WHITE, title_size=19, body_size=8.5)

    notes(s, "P3 · 0:40 — El proceso dejó evidencia: tags, actas, ADR y CHANGELOG. "
             "La matriz de trazabilidad cubre 19/19 historias Must.")
    return s


# --------------------------------------------------------------------------
# 12 · Contribuciones y cierre
# --------------------------------------------------------------------------
def slide_contributions(prs):
    s = blank(prs)
    header(s, "Contribuciones individuales", "Quién hizo qué, según los CONTRIBUCIONES.md", 12)

    add_table(s, [
        ["#", "Integrante", "Aporte principal"],
        ["P1", "Elias Viera", "Contrato maestro, C4 N2, ADR-001/002/004/009, revisión integral y documento consolidado"],
        ["P2", "Esteban Espinoza", "Visión y MVP, épicas e historias, dashboard v1/v2, seguridad y presentación"],
        ["P3", "Richard Jaramillo", "Repositorio y tablero, cuatro actas, versionamiento, release y verificación final"],
        ["P4", "Joshua Ribadeneira", "Glosario y dominio, propiedad de datos, C4 de Inventario, estados y trazabilidad"],
        ["P5", "Jessica Pijal", "Flujos A y B, riesgos, 33 RNF e informe final"],
        ["P6", "Camila Granda", "Flujo C, C4 de Flota, matriz de interacciones, estados de operación y recorrido integral"],
        ["P7", "Luis David Borja", "C4 N1 y N3 de Reposición, patrones, SOLID y CQRS"],
    ], 0.75, 1.78, 11.8, 3.55, [0.6, 2.35, 8.85], font=9.5, header_font=9.5, first_col_bold=True)

    box = rect(s, 0.75, 5.55, 11.8, 1.25, fill=NAVY, radius=0.07)
    frame = box.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.25)
    p = frame.paragraphs[0]
    r = p.add_run()
    r.text = "Tres ideas para llevarse"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.name = FONT
    r.font.color.rgb = TEAL
    p2 = frame.add_paragraph()
    p2.line_spacing = 1.05
    r2 = p2.add_run()
    r2.text = "Un dueño por dato  ·  el dashboard informa, no decide  ·  cada paso tiene dueño, interacción y evento."
    r2.font.size = Pt(13)
    r2.font.name = FONT
    r2.font.color.rgb = WHITE
    p3 = frame.add_paragraph()
    r3 = p3.add_run()
    r3.text = "Gracias. ¿Preguntas?"
    r3.font.size = Pt(10.5)
    r3.font.bold = True
    r3.font.name = FONT
    r3.font.color.rgb = RGBColor(0xC7, 0xD2, 0xE0)

    notes(s, "P3 · 0:25 presenta la tabla; cada integrante dice su línea en una frase (≈8 s); "
             "P1 cierra con las tres ideas y abre las preguntas.")
    return s


def build():
    prs = new_deck()
    slide_cover(prs)
    slide_problem(prs)
    slide_architecture(prs)
    slide_flow(prs)
    slide_step1(prs)
    slide_step2(prs)
    slide_step3(prs)
    slide_step4(prs)
    slide_dashboard(prs)
    slide_patterns(prs)
    slide_management(prs)
    slide_contributions(prs)
    prs.save(OUT)
    print(f"Generado: {OUT} ({len(prs.slides)} diapositivas)")


if __name__ == "__main__":
    build()
