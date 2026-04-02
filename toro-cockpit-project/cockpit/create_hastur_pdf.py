#!/usr/bin/env python3
"""
HASTUR MVP Cycle - Professional PDF Diagram
El Rey de Amarillo - Diagrama del Ciclo Completo MVP
"""

from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime

# HASTUR Colors
HASTUR_GOLD = HexColor("#FFD700")
HASTUR_DARK = HexColor("#1A1A2E")
HASTUR_ORANGE = HexColor("#FFA500")
COSMIC_BLUE = HexColor("#2D2D44")
WHITE = HexColor("#FFFFFF")
LIGHT_GRAY = HexColor("#F5F5F5")

def create_hastur_pdf():
    """Create a professional HASTUR MVP Cycle diagram PDF"""

    filename = "HASTUR_MVP_Cycle_Diagram.pdf"
    doc = SimpleDocTemplate(filename, pagesize=landscape(letter), topMargin=0.5*inch, bottomMargin=0.5*inch)

    # Story container
    story = []

    # Define styles
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=36,
        textColor=HASTUR_DARK,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=HASTUR_GOLD,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    heading_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=WHITE,
        spaceAfter=12,
        fontName='Helvetica-Bold'
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HASTUR_DARK,
        spaceAfter=8,
        alignment=TA_LEFT
    )

    # PAGE 1: Header + Phases
    story.append(Spacer(1, 0.2*inch))

    # Header
    story.append(Paragraph("👑 HASTUR", title_style))
    story.append(Paragraph("El Rey de Amarillo — MVP Cycle Visualization", subtitle_style))
    story.append(Spacer(1, 0.15*inch))

    # 6 Phases in Grid
    phases_data = [
        ("1️⃣ PRE-BN Phase", "Documentación\nREADME, ARCHITECTURE,\nSTACK, ROADMAP"),
        ("2️⃣ BN Generation", "HASTUR analiza\ny genera Bloques\nNegros del MVP"),
        ("3️⃣ Kanban Pipeline", "BNs en 6 estados\nDistribución\na equipo"),
        ("4️⃣ Execution", "Agentes ejecutan\nClaude, Rosario,\nGemini"),
        ("5️⃣ Information Capture", "Cada BN documenta:\n✓ Cómo finalizó\n✓ Qué se creó\n✓ Qué quedó hecho"),
        ("6️⃣ MVP Complete", "MVP = 100% ✅\nProducto listo\nVisible para equipo"),
    ]

    # Create phase cards
    phase_cells = []
    for phase_title, phase_desc in phases_data:
        cell_text = f"<font color='#FFD700'><b>{phase_title}</b></font><br/><br/><font color='#1A1A2E'>{phase_desc}</font>"
        phase_cells.append(Paragraph(cell_text, body_style))

    # 2x3 grid
    phases_table = Table([
        [phase_cells[0], phase_cells[1], phase_cells[2]],
        [phase_cells[3], phase_cells[4], phase_cells[5]],
    ], colWidths=[2.2*inch, 2.2*inch, 2.2*inch])

    phases_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT_GRAY),
        ('TEXTCOLOR', (0, 0), (-1, -1), HASTUR_DARK),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 12),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1.5, HASTUR_GOLD),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [LIGHT_GRAY, HexColor("#FFFAF0")]),
    ]))

    story.append(phases_table)
    story.append(Spacer(1, 0.2*inch))

    # Flow diagram text
    flow_text = """
    <b>El Flujo Completo:</b> Documentación → BN Generation → Kanban Pipeline → Ejecución → Captura de Info → MVP 100%
    """
    story.append(Paragraph(flow_text, body_style))

    story.append(PageBreak())

    # PAGE 2: Kanban + Information Capture
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Kanban Pipeline — Estados del BN", heading_style))

    # Kanban columns
    kanban_data = [
        ("⏳ Pendiente", "BN-001\nBN-002"),
        ("➡️ En Cola", "BN-003"),
        ("⚙️ Ejecutando", "BN-004"),
        ("👁️ Revisión", "BN-005"),
        ("✅ Completado", "BN-006\nBN-007\nBN-008"),
        ("❌ Fallido", "-"),
    ]

    kanban_cells = []
    color_hexes = ["#95a5a6", "#3498db", "#f39c12", "#9b59b6", "#2ecc71", "#e74c3c"]

    for i, (col_name, items) in enumerate(kanban_data):
        cell_text = f"<font color='{color_hexes[i]}'><b>{col_name}</b></font><br/><br/><font size='9'>{items}</font>"
        kanban_cells.append(Paragraph(cell_text, body_style))

    kanban_table = Table([kanban_cells], colWidths=[1.5*inch]*6)
    kanban_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT_GRAY),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('PADDING', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, HASTUR_GOLD),
        ('MINHEIGHT', (0, 0), (-1, -1), 1*inch),
    ]))

    story.append(kanban_table)
    story.append(Spacer(1, 0.25*inch))

    # Information Capture
    story.append(Paragraph("💾 Información Capturada en Cada BN", heading_style))

    capture_data = [
        ["1️⃣ Cómo Finalizó", "Status, duración, agente, logs, métricas"],
        ["2️⃣ Qué Se Creó", "Archivos, código, docs, tests, mockups"],
        ["3️⃣ Qué Quedó Hecho", "Features, APIs, UI funcional, integraciones"],
    ]

    capture_table = Table(capture_data, colWidths=[1.8*inch, 4.5*inch])
    capture_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), HASTUR_DARK),
        ('TEXTCOLOR', (0, 0), (-1, -1), HASTUR_GOLD),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('PADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, HASTUR_GOLD),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [HASTUR_DARK, HexColor("#2A2A42")]),
    ]))

    story.append(capture_table)
    story.append(Spacer(1, 0.2*inch))

    # Stats
    story.append(Paragraph("📊 HASTUR MVP Status", heading_style))

    stats_data = [
        ["Bloques Negros (BN)", "6/6", "100%"],
        ["UI/UX Improvements (UP)", "8/8", "100%"],
        ["API Endpoints", "7/7", "100%"],
        ["MVP Completado", "✅", "LISTO"],
    ]

    stats_table = Table(stats_data, colWidths=[2.5*inch, 2*inch, 2*inch])
    stats_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HASTUR_GOLD),
        ('BACKGROUND', (0, 1), (-1, -1), LIGHT_GRAY),
        ('TEXTCOLOR', (0, 0), (-1, 0), HASTUR_DARK),
        ('TEXTCOLOR', (0, 1), (-1, -1), HASTUR_DARK),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('PADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1.5, HASTUR_GOLD),
    ]))

    story.append(stats_table)
    story.append(Spacer(1, 0.3*inch))

    # BN Types
    story.append(Paragraph("🎨 Tipos de Bloques Negros (No solo Código)", heading_style))

    bn_types = [
        "💻 Código", "🧪 Testing", "📝 Documentación", "🎨 Diseño",
        "⚙️ DevOps", "🔗 Integración", "👁️ Code Review", "📊 Analytics"
    ]

    bn_text = " • ".join(bn_types)
    story.append(Paragraph(bn_text, body_style))

    story.append(Spacer(1, 0.2*inch))

    # Footer
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=9,
        textColor=HASTUR_GOLD,
        alignment=TA_CENTER,
    )

    footer_text = f"HASTUR MVP Cycle — Diagrama Completo | Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')} | 🟢 LISTO PARA PRODUCCIÓN"
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(footer_text, footer_style))

    # Build PDF
    doc.build(story)
    print(f"✅ PDF creado: {filename}")
    return filename

if __name__ == "__main__":
    create_hastur_pdf()
