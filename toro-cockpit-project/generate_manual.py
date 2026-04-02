#!/usr/bin/env python3
"""
Genera un manual de usuario profesional en PDF para TORO Cockpit
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Image, KeepTogether
)
from reportlab.pdfgen import canvas
from datetime import datetime

# Colores TORO
COLOR_DARK = HexColor('#07070b')
COLOR_SURFACE = HexColor('#0d0d12')
COLOR_PRIMARY = HexColor('#3b82f6')
COLOR_ACCENT = HexColor('#60a5fa')
COLOR_SUCCESS = HexColor('#10b981')
COLOR_WARNING = HexColor('#f59e0b')

def create_manual_pdf():
    """Crea el manual de usuario en PDF"""

    filename = "TORO_Cockpit_Manual_Usuario.pdf"
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=1*inch,
        bottomMargin=0.75*inch,
    )

    # Estilos personalizados
    styles = getSampleStyleSheet()

    # Título principal
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=48,
        textColor=COLOR_PRIMARY,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
    )

    # Subtítulo
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=16,
        textColor=HexColor('#a1a1a1'),
        spaceAfter=24,
        alignment=TA_CENTER,
    )

    # Heading 1
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=COLOR_PRIMARY,
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold',
    )

    # Heading 2
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=COLOR_ACCENT,
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold',
    )

    # Body text
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HexColor('#ffffff'),
        alignment=TA_JUSTIFY,
        spaceAfter=10,
        leading=14,
    )

    # Bullet style
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        fontSize=11,
        textColor=HexColor('#ffffff'),
        leftIndent=20,
        spaceAfter=6,
        leading=12,
    )

    # Keyboard shortcut style
    shortcut_style = ParagraphStyle(
        'Shortcut',
        parent=styles['Normal'],
        fontSize=10,
        textColor=COLOR_SUCCESS,
        fontName='Courier-Bold',
    )

    story = []

    # ===== PORTADA =====
    story.append(Spacer(1, 1.5*inch))
    story.append(Paragraph("TORO COCKPIT", title_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Manual de Usuario v1.0", subtitle_style))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(
        "Orquestador Inteligente para Agentes IA",
        ParagraphStyle('subtitle2', parent=styles['Normal'], fontSize=14, textColor=COLOR_ACCENT, alignment=TA_CENTER)
    ))
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph(
        f"<i>Última actualización: {datetime.now().strftime('%d de %B de %Y')}</i>",
        ParagraphStyle('footer', parent=styles['Normal'], fontSize=10, textColor=HexColor('#6b6b7a'), alignment=TA_CENTER)
    ))

    story.append(PageBreak())

    # ===== ÍNDICE =====
    story.append(Paragraph("ÍNDICE", heading1_style))
    story.append(Spacer(1, 0.2*inch))

    toc_items = [
        "1. Bienvenida",
        "2. Primeros Pasos",
        "3. Interfaz Principal",
        "4. Vista Orquestar",
        "5. Vista Trabajos",
        "6. Vista Documentos",
        "7. Vista Temas",
        "8. Atajos de Teclado",
        "9. Preguntas Frecuentes",
    ]

    for item in toc_items:
        story.append(Paragraph(item, bullet_style))

    story.append(PageBreak())

    # ===== SECCIÓN 1: BIENVENIDA =====
    story.append(Paragraph("1. BIENVENIDA", heading1_style))
    story.append(Paragraph(
        "TORO Cockpit es un sistema inteligente de orquestación de agentes IA que te permite "
        "generar, ejecutar y gestionar flujos de trabajo automáticos. Con una interfaz moderna "
        "y oscura, puedes crear bloques de trabajo, monitorear su ejecución y personalizar "
        "completamente el sistema de diseño.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Características Principales:", heading2_style))

    features = [
        "✓ Generación automática de bloques usando Claude API",
        "✓ Pipeline Kanban para gestionar flujos de trabajo",
        "✓ Editor visual de temas y tokens de diseño",
        "✓ Integración con múltiples agentes IA",
        "✓ Persistencia automática de datos",
        "✓ Atajos de teclado para mayor productividad",
    ]

    for feature in features:
        story.append(Paragraph(feature, bullet_style))

    story.append(PageBreak())

    # ===== SECCIÓN 2: PRIMEROS PASOS =====
    story.append(Paragraph("2. PRIMEROS PASOS", heading1_style))
    story.append(Paragraph(
        "Para comenzar a usar TORO Cockpit, asegúrate de tener acceso a la aplicación. "
        "La interfaz se divide en 4 vistas principales accesibles desde el menú de navegación.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Estructura de la Aplicación:", heading2_style))

    structure_data = [
        ["Elemento", "Descripción"],
        ["Barra Lateral Izquierda", "Navegación rápida entre vistas (Orquestar, Trabajos, Docs, Temas)"],
        ["Barra Superior", "Logo, pestañas de vista, acciones comunes (Save, Undo, Redo)"],
        ["Área Principal", "Contenido de la vista activa"],
        ["Panel Terminal", "Logs del sistema (expandible/contraíble)"],
    ]

    table = Table(structure_data, colWidths=[1.8*inch, 3.5*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_PRIMARY),
        ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), COLOR_SURFACE),
        ('TEXTCOLOR', (0, 1), (-1, -1), HexColor('#ffffff')),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [COLOR_SURFACE, HexColor('#1a1a22')]),
        ('GRID', (0, 0), (-1, -1), 1, HexColor('#2a2a3a')),
    ]))
    story.append(table)

    story.append(PageBreak())

    # ===== SECCIÓN 3: INTERFAZ PRINCIPAL =====
    story.append(Paragraph("3. INTERFAZ PRINCIPAL", heading1_style))

    story.append(Paragraph("Navegación", heading2_style))
    story.append(Paragraph(
        "Usa la barra lateral izquierda o las pestañas superiores para cambiar entre vistas. "
        "La vista actual se resalta en azul.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Acciones Comunes", heading2_style))

    actions = [
        ("💾 Guardar", "⌘S / Ctrl+S", "Guarda los cambios actuales"),
        ("↶ Deshacer", "⌘Z / Ctrl+Z", "Revierte el último cambio"),
        ("↷ Rehacer", "⌘⇧Z / Ctrl+⇧Z", "Reaaplica el cambio deshecho"),
        ("🗑️ Eliminar", "Del", "Elimina el elemento seleccionado"),
        ("📋 Duplicar", "⌘D / Ctrl+D", "Copia el elemento seleccionado"),
    ]

    for action, shortcut, desc in actions:
        story.append(Paragraph(f"<b>{action}</b> {shortcut}<br/>{desc}", bullet_style))
        story.append(Spacer(1, 0.1*inch))

    story.append(PageBreak())

    # ===== SECCIÓN 4: VISTA ORQUESTAR =====
    story.append(Paragraph("4. VISTA ORQUESTAR", heading1_style))
    story.append(Paragraph(
        "Esta vista te permite generar bloques de trabajo automáticamente usando Claude API. "
        "Es el punto de partida para crear nuevos flujos.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Cómo Generar Bloques:", heading2_style))

    steps = [
        "1. Escribe una descripción clara de lo que deseas lograr en el textarea",
        "2. Presiona 'Generar Bloques' o usa ⌘Enter",
        "3. Espera a que la IA genere los bloques (indicador de carga animado)",
        "4. Los bloques aparecerán en la vista Trabajos automáticamente",
    ]

    for step in steps:
        story.append(Paragraph(step, bullet_style))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(
        "<i>💡 Tip: Sé específico en tu descripción para obtener mejores resultados. "
        "Incluye detalles sobre el objetivo, restricciones y formato esperado.</i>",
        ParagraphStyle('tip', parent=styles['Normal'], fontSize=10, textColor=COLOR_WARNING, leftIndent=20)
    ))

    story.append(PageBreak())

    # ===== SECCIÓN 5: VISTA TRABAJOS =====
    story.append(Paragraph("5. VISTA TRABAJOS", heading1_style))
    story.append(Paragraph(
        "El pipeline Kanban donde gestionas la ejecución de tus bloques. Organiza el flujo de trabajo "
        "desde la concepción hasta la finalización.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Columnas del Pipeline:", heading2_style))

    columns = [
        ("📝 Pendiente", "Bloques creados pero no iniciados"),
        ("⏳ En Cola", "Listos para ejecutar"),
        ("▶️ Ejecutando", "Actualmente en proceso"),
        ("👁️ Revisión", "Esperando validación"),
        ("✅ Completado", "Finalizado exitosamente"),
        ("❌ Fallido", "Error durante ejecución"),
    ]

    for col, desc in columns:
        story.append(Paragraph(f"<b>{col}:</b> {desc}", bullet_style))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Acciones en Bloques:", heading2_style))

    block_actions = [
        "✏️ Editar: Modifica título e instrucciones",
        "📋 Copiar Prompt: Copia al clipboard para manual execution",
        "🔄 Cambiar Agente: Asigna a Rosario, Gemini, Claude o Tori",
        "👥 Ver Detalles: Expande para ver más información",
        "🗑️ Eliminar: Remueve el bloque (con confirmación)",
    ]

    for action in block_actions:
        story.append(Paragraph(action, bullet_style))

    story.append(PageBreak())

    # ===== SECCIÓN 6: VISTA DOCUMENTOS =====
    story.append(Paragraph("6. VISTA DOCUMENTOS", heading1_style))
    story.append(Paragraph(
        "Dashboard que muestra el progreso general del proyecto, estadísticas y documentación generada.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Secciones:", heading2_style))

    sections = [
        ("📊 Estadísticas", "Número de bloques totales, completados, en progreso y fallidos"),
        ("📈 Progreso", "Barra visual del avance general del proyecto"),
        ("📚 Documentación", "Lista de documentos generados (PRD, Arquitectura, etc.)"),
        ("📥 Export", "Descarga el proyecto completo como ZIP"),
    ]

    for section, desc in sections:
        story.append(Paragraph(f"<b>{section}:</b> {desc}", bullet_style))

    story.append(PageBreak())

    # ===== SECCIÓN 7: VISTA TEMAS =====
    story.append(Paragraph("7. VISTA TEMAS", heading1_style))
    story.append(Paragraph(
        "Editor visual de tokens de diseño. Personaliza completamente los colores, espacios, "
        "tipografía y otros elementos del sistema.",
        body_style
    ))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Características:", heading2_style))

    theme_features = [
        "🎨 Colores: Background, Surface, Text, Borders, Estados, Agentes",
        "📏 Espacios: XS a XXL para márgenes, paddings y gaps",
        "✏️ Tipografía: Tamaños, pesos, alturas de línea",
        "🔲 Bordes: Radio de esquinas personalizables",
        "💫 Sombras: Efectos de profundidad",
    ]

    for feature in theme_features:
        story.append(Paragraph(feature, bullet_style))

    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Presets Incluidos:", heading2_style))

    presets = [
        "Default: Tema original TORO Cockpit",
        "Dark: Oscuro profundo",
        "Cyberpunk: Neón y colores vibrantes",
        "Ocean: Azules y teales",
        "Personalizado: Tus propios cambios",
    ]

    for preset in presets:
        story.append(Paragraph(preset, bullet_style))

    story.append(PageBreak())

    # ===== SECCIÓN 8: ATAJOS DE TECLADO =====
    story.append(Paragraph("8. ATAJOS DE TECLADO", heading1_style))
    story.append(Paragraph(
        "Aumenta tu productividad usando estos atajos. Funcionan en Mac (⌘) y Windows/Linux (Ctrl).",
        body_style
    ))

    keyboard_data = [
        ["Acción", "Mac", "Windows/Linux"],
        ["Guardar", "⌘S", "Ctrl+S"],
        ["Deshacer", "⌘Z", "Ctrl+Z"],
        ["Rehacer", "⌘⇧Z", "Ctrl+⇧Z"],
        ["Eliminar", "Del", "Del"],
        ["Duplicar", "⌘D", "Ctrl+D"],
        ["Generar", "⌘⏎", "Ctrl+⏎"],
        ["Buscar", "⌘/", "Ctrl+/"],
        ["Cerrar", "Esc", "Esc"],
    ]

    table = Table(keyboard_data, colWidths=[2*inch, 1.5*inch, 1.5*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_PRIMARY),
        ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), COLOR_SURFACE),
        ('TEXTCOLOR', (0, 1), (-1, -1), HexColor('#ffffff')),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [COLOR_SURFACE, HexColor('#1a1a22')]),
        ('GRID', (0, 0), (-1, -1), 1, HexColor('#2a2a3a')),
    ]))
    story.append(table)

    story.append(PageBreak())

    # ===== SECCIÓN 9: PREGUNTAS FRECUENTES =====
    story.append(Paragraph("9. PREGUNTAS FRECUENTES", heading1_style))

    faqs = [
        ("¿Cómo genero bloques automáticamente?",
         "Usa la vista Orquestar. Escribe una descripción clara y presiona 'Generar Bloques' (⌘Enter)."),

        ("¿Puedo editar bloques después de crearlos?",
         "Sí. En la vista Trabajos, presiona el botón Editar en cualquier bloque."),

        ("¿Qué hago si un bloque falla?",
         "El bloque se mueve a la columna Fallido. Edita las instrucciones e intenta de nuevo."),

        ("¿Cómo cambio el tema?",
         "Ve a la vista Temas y selecciona un preset del dropdown. También puedes personalizar cualquier color."),

        ("¿Puedo exportar mi proyecto?",
         "Sí. En la vista Documentos, presiona 'Exportar' para descargar un ZIP con todo."),

        ("¿Mis cambios se guardan automáticamente?",
         "Sí. Todos los cambios se guardan en localStorage automáticamente y persisten entre sesiones."),

        ("¿Cómo deshago un cambio equivocado?",
         "Presiona ⌘Z (o Ctrl+Z en Windows). Puedes deshacer múltiples cambios sucesivamente."),

        ("¿Puedo trabajar sin conexión a internet?",
         "Sí, pero la generación de bloques requiere conexión para usar Claude API."),
    ]

    for q, a in faqs:
        story.append(Paragraph(f"<b>P: {q}</b>", heading2_style))
        story.append(Paragraph(f"<i>R: {a}</i>", bullet_style))
        story.append(Spacer(1, 0.15*inch))

    story.append(PageBreak())

    # ===== CONCLUSIÓN =====
    story.append(Spacer(1, 1*inch))
    story.append(Paragraph("¡Listo para Comenzar!", heading1_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        "Ahora tienes todo lo necesario para dominar TORO Cockpit. "
        "Comienza generando un bloque, explora el pipeline, personaliza tu tema y automatiza tus flujos de trabajo.<br/><br/>"
        "Para preguntas adicionales o reportar bugs, contáctanos en el equipo TORO."
        "<br/><br/><b>¡Que disfrutes orquestando tus agentes IA! 🚀</b>",
        body_style
    ))

    # Build PDF
    doc.build(story)
    print(f"✅ Manual generado exitosamente: {filename}")
    return filename

if __name__ == "__main__":
    create_manual_pdf()
