"""
Sahelhaly AI - Professional Investor Pitch Deck Generator
Creates a visually compelling, business-ready presentation
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from io import BytesIO
import os

# Professional B2B Color Palette - Trust, Innovation, Education
PRIMARY_BLUE = RGBColor(26, 115, 232)      # Trust & Intelligence
DEEP_NAVY = RGBColor(23, 43, 77)           # Authority & Professionalism
ACCENT_TEAL = RGBColor(0, 150, 136)        # Innovation & Growth
WARM_ORANGE = RGBColor(255, 111, 0)        # Energy & Engagement
LIGHT_GRAY = RGBColor(243, 246, 249)       # Clean Background
DARK_TEXT = RGBColor(33, 33, 33)           # Readable Text
WHITE = RGBColor(255, 255, 255)
SUCCESS_GREEN = RGBColor(52, 168, 83)      # Positive Metrics

# Slide dimensions
SLIDE_WIDTH = Inches(10)
SLIDE_HEIGHT = Inches(7.5)

def create_presentation():
    """Initialize presentation with custom dimensions"""
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    return prs

def add_background_shape(slide, color=LIGHT_GRAY):
    """Add subtle background design element"""
    # Add accent shape in top right
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(8.5), Inches(-1),
        Inches(3), Inches(3)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.rotation = 45

def set_text_properties(text_frame, font_size, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    """Apply consistent text styling"""
    for paragraph in text_frame.paragraphs:
        paragraph.alignment = align
        for run in paragraph.runs:
            run.font.size = Pt(font_size)
            run.font.bold = bold
            run.font.color.rgb = color
            run.font.name = 'Helvetica Neue'

def add_title_subtitle(slide, title_text, subtitle_text=None):
    """Add formatted title and subtitle"""
    # Title
    title_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(0.8), Inches(8.6), Inches(1)
    )
    title_frame = title_box.text_frame
    title_frame.text = title_text
    set_text_properties(title_frame, 44, bold=True, color=DEEP_NAVY, align=PP_ALIGN.LEFT)

    # Subtitle if provided
    if subtitle_text:
        subtitle_box = slide.shapes.add_textbox(
            Inches(0.7), Inches(1.8), Inches(8.6), Inches(0.5)
        )
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.text = subtitle_text
        set_text_properties(subtitle_frame, 18, color=PRIMARY_BLUE, align=PP_ALIGN.LEFT)

def add_bullet_content(slide, bullets, start_y=2.5, bullet_color=PRIMARY_BLUE):
    """Add bullet points with custom styling"""
    for i, bullet in enumerate(bullets):
        # Bullet point
        bullet_shape = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(0.9), Inches(start_y + i * 0.5), Inches(0.1), Inches(0.1)
        )
        bullet_shape.fill.solid()
        bullet_shape.fill.fore_color.rgb = bullet_color
        bullet_shape.line.fill.background()

        # Text
        text_box = slide.shapes.add_textbox(
            Inches(1.2), Inches(start_y + i * 0.5 - 0.08), Inches(8), Inches(0.4)
        )
        text_frame = text_box.text_frame
        text_frame.text = bullet
        text_frame.word_wrap = True
        set_text_properties(text_frame, 16, color=DARK_TEXT)

def create_market_chart():
    """Generate market potential visualization"""
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('white')

    # Data
    categories = ['TAM\n$875M', 'SAM\n16M Students', 'SOM\n600K Students']
    values = [875, 400, 120]
    colors = ['#1A73E8', '#009688', '#FF6F00']

    bars = ax.barh(categories, values, color=colors, alpha=0.9, height=0.6)

    # Styling
    ax.set_xlabel('Market Size (USD Millions)', fontsize=12, fontweight='bold')
    ax.set_title('Egypt EdTech Market Opportunity', fontsize=14, fontweight='bold', pad=20)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.grid(axis='x', alpha=0.3, linestyle='--')

    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, values)):
        if i == 0:
            label = f'${value}M'
        elif i == 1:
            label = f'${value}M | 11.77% CAGR'
        else:
            label = f'${value}M Initial Target'
        ax.text(value + 20, bar.get_y() + bar.get_height()/2, label,
                va='center', fontsize=11, fontweight='bold')

    plt.tight_layout()

    # Save to BytesIO
    img_stream = BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    img_stream.seek(0)
    plt.close()

    return img_stream

def create_revenue_chart():
    """Generate revenue model visualization"""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    fig.patch.set_facecolor('white')

    # Revenue streams
    streams = ['School\nContracts', 'Per-Student\nLicensing', 'Premium\nAnalytics', 'Training\nModules']
    percentages = [50, 30, 15, 5]
    colors = ['#1A73E8', '#009688', '#FF6F00', '#3498DB']

    wedges, texts, autotexts = ax.pie(percentages, labels=streams, autopct='%1.0f%%',
                                        colors=colors, startangle=90,
                                        textprops={'fontsize': 12, 'fontweight': 'bold'},
                                        pctdistance=0.85)

    # Styling
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(14)
        autotext.set_fontweight('bold')

    ax.set_title('Revenue Streams Distribution', fontsize=14, fontweight='bold', pad=20)

    plt.tight_layout()

    img_stream = BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    img_stream.seek(0)
    plt.close()

    return img_stream

def create_timeline_chart():
    """Generate product roadmap timeline"""
    fig, ax = plt.subplots(figsize=(8, 4))
    fig.patch.set_facecolor('white')

    quarters = ['Q1\n2025', 'Q2\n2025', 'Q3\n2025', 'Q4\n2025']
    progress = [25, 50, 75, 100]

    colors_gradient = ['#FF6F00', '#FF8F00', '#009688', '#34A853']
    bars = ax.bar(quarters, progress, color=colors_gradient, alpha=0.85, width=0.6)

    # Styling
    ax.set_ylabel('Completion (%)', fontsize=12, fontweight='bold')
    ax.set_title('Product Development Roadmap', fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim(0, 110)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    # Add milestone labels
    milestones = ['Tech Stack\nMigration', 'AI Avatar\nModule', 'School Pilot\nPrograms', 'National\nLaunch']
    for bar, milestone, prog in zip(bars, milestones, progress):
        ax.text(bar.get_x() + bar.get_width()/2, prog + 3, milestone,
                ha='center', va='bottom', fontsize=9, fontweight='bold')

    plt.tight_layout()

    img_stream = BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    img_stream.seek(0)
    plt.close()

    return img_stream

def slide_1_cover(prs):
    """Slide 1: Cover / Title Slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # Background design
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), SLIDE_WIDTH, SLIDE_HEIGHT
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = DEEP_NAVY
    bg_shape.line.fill.background()

    # Accent design element
    accent = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(7), Inches(-1), Inches(5), Inches(5)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = PRIMARY_BLUE
    accent.line.fill.background()
    accent.rotation = 30

    # Logo placeholder (Arabic text)
    logo_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(1.5), Inches(8.6), Inches(1)
    )
    logo_frame = logo_box.text_frame
    logo_frame.text = "سَهِّلْهَالِي"
    set_text_properties(logo_frame, 54, bold=True, color=ACCENT_TEAL, align=PP_ALIGN.LEFT)

    # Company name
    title_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(2.5), Inches(8.6), Inches(1.2)
    )
    title_frame = title_box.text_frame
    title_frame.text = "Sahelhaly AI"
    set_text_properties(title_frame, 60, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

    # Tagline
    subtitle_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(3.8), Inches(7), Inches(1)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Egypt's First Emotionally Intelligent\nAI Learning Platform"
    set_text_properties(subtitle_frame, 24, color=WHITE, align=PP_ALIGN.LEFT)

    # Focus area
    focus_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(5.2), Inches(7), Inches(0.5)
    )
    focus_frame = focus_box.text_frame
    focus_frame.text = "Starting with Grade 4 Primary Education"
    set_text_properties(focus_frame, 18, color=ACCENT_TEAL, align=PP_ALIGN.LEFT)

    # Footer
    footer_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(6.8), Inches(8.6), Inches(0.4)
    )
    footer_frame = footer_box.text_frame
    footer_frame.text = "Investor Presentation | 2025"
    set_text_properties(footer_frame, 12, color=LIGHT_GRAY, align=PP_ALIGN.LEFT)

def slide_2_problem(prs):
    """Slide 2: Problem / Customer Needs"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "The Education Crisis in Egypt",
                      "Four Critical Challenges Holding Students Back")

    # Problem boxes
    problems = [
        ("1. One-Size-Fits-All Teaching",
         "40-60 students per class\nNo personalized pace or style\nTeachers can't adapt to individual needs"),
        ("2. Low Student Engagement",
         "High boredom and confusion rates\nNo emotional state detection\nLearning feels disconnected"),
        ("3. Overwhelming Teacher Workload",
         "60-70% time spent on content creation\nRepetitive quiz & slide generation\nLimited time for actual teaching"),
        ("4. Zero Visibility for Stakeholders",
         "Parents lack real-time insights\nSchools can't track emotional trends\nNo actionable performance data")
    ]

    start_y = 2.7
    for i, (title, desc) in enumerate(problems):
        row = i // 2
        col = i % 2
        x_pos = 0.7 + col * 4.8
        y_pos = start_y + row * 2

        # Box background
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(y_pos), Inches(4.2), Inches(1.5)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.line.color.rgb = PRIMARY_BLUE
        box.line.width = Pt(2)

        # Title
        title_box = slide.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(y_pos + 0.15), Inches(3.8), Inches(0.4)
        )
        title_frame = title_box.text_frame
        title_frame.text = title
        set_text_properties(title_frame, 14, bold=True, color=PRIMARY_BLUE)

        # Description
        desc_box = slide.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(y_pos + 0.6), Inches(3.8), Inches(0.8)
        )
        desc_frame = desc_box.text_frame
        desc_frame.text = desc
        desc_frame.word_wrap = True
        set_text_properties(desc_frame, 11, color=DARK_TEXT)

    # Impact statement
    impact_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(6.5), Inches(8.6), Inches(0.6)
    )
    impact_frame = impact_box.text_frame
    impact_frame.text = "Result: Egyptian students are falling behind, teachers are burned out, and parents are left in the dark."
    set_text_properties(impact_frame, 14, bold=True, color=WARM_ORANGE, align=PP_ALIGN.CENTER)

def slide_3_why_now(prs):
    """Slide 3: Why Now"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Why Now?",
                      "Perfect Storm of Opportunity in Egyptian EdTech")

    reasons = [
        "📈 AI Revolution in Education: Global EdTech AI market growing at 38.7% CAGR through 2030",
        "🇪🇬 Egypt Vision 2030: Government prioritizing digital transformation in education",
        "💰 Market Growth: Egyptian EdTech market at $875M (2024), growing 11.77% annually",
        "👨‍👩‍👧‍👦 Demographic Advantage: 16M primary & preparatory students ready for digital learning",
        "🎯 Market Gap: Zero emotionally-aware adaptive learning platforms for Egyptian curriculum",
        "🏫 School Readiness: Private schools actively seeking AI-powered teaching assistants",
        "📱 Infrastructure: Widespread internet access and device adoption in target schools",
        "🔬 Technology Maturity: LLMs and emotion AI are production-ready and affordable"
    ]

    add_bullet_content(slide, reasons, start_y=2.8, bullet_color=ACCENT_TEAL)

    # Call-out box
    callout = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1.5), Inches(6.8), Inches(7), Inches(0.5)
    )
    callout.fill.solid()
    callout.fill.fore_color.rgb = SUCCESS_GREEN
    callout.line.fill.background()

    callout_text = slide.shapes.add_textbox(
        Inches(1.5), Inches(6.8), Inches(7), Inches(0.5)
    )
    callout_frame = callout_text.text_frame
    callout_frame.text = "The timing is perfect: Technology is ready, market is hungry, and Egypt is investing."
    callout_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    set_text_properties(callout_frame, 14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

def slide_4_solution(prs):
    """Slide 4: Solution"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Meet Sahelhaly AI",
                      "A Personal AI Mentor for Every Egyptian Student")

    # Solution overview box
    overview_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.7), Inches(2.5), Inches(8.6), Inches(0.8)
    )
    overview_box.fill.solid()
    overview_box.fill.fore_color.rgb = PRIMARY_BLUE
    overview_box.line.fill.background()

    overview_text = slide.shapes.add_textbox(
        Inches(0.8), Inches(2.6), Inches(8.4), Inches(0.6)
    )
    overview_frame = overview_text.text_frame
    overview_frame.text = "An emotionally intelligent AI platform that adapts lessons in real-time based on each student's pace, mood, and comprehension level — while automating teacher workflows and providing actionable insights to parents and schools."
    overview_frame.word_wrap = True
    set_text_properties(overview_frame, 14, color=WHITE, align=PP_ALIGN.CENTER)

    # Feature columns
    features = [
        ("For Students", [
            "Real-time adaptive explanations",
            "Emotion & mood detection",
            "Story-based re-teaching",
            "Gamified motivation",
            "24/7 AI tutoring"
        ]),
        ("For Teachers", [
            "Auto-generate slides & quizzes",
            "Upload TXT/PDF/Video → Instant lessons",
            "Live student analytics",
            "Performance tracking",
            "60% time savings"
        ]),
        ("For Parents", [
            "Real-time progress dashboards",
            "Emotional trend monitoring",
            "Weekly AI summaries",
            "Strength & weakness reports",
            "Direct teacher communication"
        ]),
        ("For Schools", [
            "Branded institutional platform",
            "School-wide analytics",
            "Admin management tools",
            "Curriculum alignment",
            "Technical support included"
        ])
    ]

    start_x = 0.7
    for i, (role, items) in enumerate(features):
        x_pos = start_x + i * 2.2

        # Role header
        header_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(3.5), Inches(2), Inches(0.4)
        )
        header_box.fill.solid()
        header_box.fill.fore_color.rgb = ACCENT_TEAL
        header_box.line.fill.background()

        header_text = slide.shapes.add_textbox(
            Inches(x_pos), Inches(3.5), Inches(2), Inches(0.4)
        )
        header_frame = header_text.text_frame
        header_frame.text = role
        header_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        set_text_properties(header_frame, 13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        # Features list
        for j, item in enumerate(items):
            bullet = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(x_pos + 0.1), Inches(4.05 + j * 0.35), Inches(0.06), Inches(0.06)
            )
            bullet.fill.solid()
            bullet.fill.fore_color.rgb = PRIMARY_BLUE
            bullet.line.fill.background()

            item_text = slide.shapes.add_textbox(
                Inches(x_pos + 0.25), Inches(4.0 + j * 0.35), Inches(1.7), Inches(0.3)
            )
            item_frame = item_text.text_frame
            item_frame.text = item
            item_frame.word_wrap = True
            set_text_properties(item_frame, 9, color=DARK_TEXT)

def slide_5_prototype(prs):
    """Slide 5: Prototype/Demo"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Current Prototype & Technology",
                      "Working MVP with Production-Ready Roadmap")

    # Current status
    status_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.7), Inches(2.5), Inches(4.2), Inches(2.8)
    )
    status_box.fill.solid()
    status_box.fill.fore_color.rgb = WHITE
    status_box.line.color.rgb = SUCCESS_GREEN
    status_box.line.width = Pt(3)

    status_title = slide.shapes.add_textbox(
        Inches(0.9), Inches(2.7), Inches(3.8), Inches(0.4)
    )
    status_title_frame = status_title.text_frame
    status_title_frame.text = "✓ Working MVP (Streamlit)"
    set_text_properties(status_title_frame, 16, bold=True, color=SUCCESS_GREEN)

    mvp_features = [
        "Multi-agent AI system (7 agents)",
        "Lesson auto-generation from files",
        "Emotion detection pipeline",
        "Student & teacher workflows",
        "Analytics dashboards",
        "Database integration ready"
    ]

    for i, feature in enumerate(mvp_features):
        feature_text = slide.shapes.add_textbox(
            Inches(1.1), Inches(3.2 + i * 0.35), Inches(3.6), Inches(0.3)
        )
        feature_frame = feature_text.text_frame
        feature_frame.text = f"• {feature}"
        set_text_properties(feature_frame, 12, color=DARK_TEXT)

    # Next phase
    next_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(5.1), Inches(2.5), Inches(4.2), Inches(2.8)
    )
    next_box.fill.solid()
    next_box.fill.fore_color.rgb = WHITE
    next_box.line.color.rgb = PRIMARY_BLUE
    next_box.line.width = Pt(3)

    next_title = slide.shapes.add_textbox(
        Inches(5.3), Inches(2.7), Inches(3.8), Inches(0.4)
    )
    next_title_frame = next_title.text_frame
    next_title_frame.text = "→ Production Upgrade"
    set_text_properties(next_title_frame, 16, bold=True, color=PRIMARY_BLUE)

    next_features = [
        "React.js + FastAPI migration",
        "AI avatar & video generation",
        "LangGraph multi-agent coordination",
        "Real-time WebSocket integration",
        "Advanced emotion AI (camera/voice)",
        "Scalable cloud infrastructure"
    ]

    for i, feature in enumerate(next_features):
        feature_text = slide.shapes.add_textbox(
            Inches(5.5), Inches(3.2 + i * 0.35), Inches(3.6), Inches(0.3)
        )
        feature_frame = feature_text.text_frame
        feature_frame.text = f"• {feature}"
        set_text_properties(feature_frame, 12, color=DARK_TEXT)

    # Tech stack
    tech_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(5.5), Inches(8.6), Inches(1.5)
    )
    tech_frame = tech_box.text_frame
    tech_frame.text = "Technology Stack\n\nAI/ML: GPT-4, Hugging Face Transformers, Whisper STT, Stable Diffusion | Backend: Python, FastAPI, PostgreSQL, MongoDB, Redis | Frontend: React.js, WebSockets | Infrastructure: AWS/Azure, Docker, Celery"
    tech_frame.word_wrap = True
    set_text_properties(tech_frame, 11, color=DARK_TEXT)

    # Make title bold
    tech_frame.paragraphs[0].runs[0].font.bold = True
    tech_frame.paragraphs[0].runs[0].font.size = Pt(13)
    tech_frame.paragraphs[0].runs[0].font.color.rgb = DEEP_NAVY

def slide_6_market_potential(prs):
    """Slide 6: Market Potential"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Market Opportunity",
                      "Massive, Growing, and Ready for Disruption")

    # Add market chart
    chart_stream = create_market_chart()
    slide.shapes.add_picture(chart_stream, Inches(0.7), Inches(2.5),
                            width=Inches(8.6))

    # Key metrics boxes
    metrics = [
        ("$875M", "Egyptian EdTech Market (2024)"),
        ("11.77%", "Annual Growth Rate (CAGR)"),
        ("16M", "Primary & Prep Students"),
        ("600K", "First 3-Year Target")
    ]

    start_x = 1.2
    for i, (value, label) in enumerate(metrics):
        x_pos = start_x + i * 2

        # Metric box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(6.3), Inches(1.6), Inches(0.8)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = PRIMARY_BLUE if i % 2 == 0 else ACCENT_TEAL
        box.line.fill.background()

        # Value
        value_text = slide.shapes.add_textbox(
            Inches(x_pos), Inches(6.4), Inches(1.6), Inches(0.35)
        )
        value_frame = value_text.text_frame
        value_frame.text = value
        value_frame.vertical_anchor = MSO_ANCHOR.TOP
        set_text_properties(value_frame, 22, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        # Label
        label_text = slide.shapes.add_textbox(
            Inches(x_pos), Inches(6.75), Inches(1.6), Inches(0.3)
        )
        label_frame = label_text.text_frame
        label_frame.text = label
        label_frame.word_wrap = True
        label_frame.vertical_anchor = MSO_ANCHOR.TOP
        set_text_properties(label_frame, 9, color=WHITE, align=PP_ALIGN.CENTER)

def slide_7_competitors(prs):
    """Slide 7: Competitor Analysis"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Competitive Landscape",
                      "First Mover Advantage in Adaptive Emotional AI")

    # Competitors table
    competitors = [
        ("Nafham", "Video-based lessons", "❌ Not adaptive\n❌ No emotion AI\n❌ No school integration"),
        ("OTO/Orcas", "Human tutoring", "❌ Expensive\n❌ Hard to scale\n❌ Limited availability"),
        ("Madrasty", "Curriculum content", "❌ Static content\n❌ No personalization\n❌ No teacher tools"),
        ("Khan/Duolingo", "Global platforms", "❌ Not localized\n❌ No Egyptian curriculum\n❌ No school dashboards")
    ]

    start_y = 2.7
    for i, (name, category, limitations) in enumerate(competitors):
        row = i // 2
        col = i % 2
        x_pos = 0.7 + col * 4.8
        y_pos = start_y + row * 2

        # Box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(y_pos), Inches(4.2), Inches(1.6)
        )
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.line.color.rgb = DARK_TEXT
        box.line.width = Pt(1)

        # Competitor name
        name_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(y_pos + 0.1), Inches(3.8), Inches(0.3)
        )
        name_frame = name_text.text_frame
        name_frame.text = f"{name} ({category})"
        set_text_properties(name_frame, 13, bold=True, color=DEEP_NAVY)

        # Limitations
        limit_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(y_pos + 0.5), Inches(3.8), Inches(1)
        )
        limit_frame = limit_text.text_frame
        limit_frame.text = limitations
        limit_frame.word_wrap = True
        set_text_properties(limit_frame, 10, color=DARK_TEXT)

    # Sahelhaly advantage box
    advantage_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1), Inches(6.6), Inches(8), Inches(0.7)
    )
    advantage_box.fill.solid()
    advantage_box.fill.fore_color.rgb = SUCCESS_GREEN
    advantage_box.line.fill.background()

    advantage_text = slide.shapes.add_textbox(
        Inches(1.2), Inches(6.7), Inches(7.6), Inches(0.5)
    )
    advantage_frame = advantage_text.text_frame
    advantage_frame.text = "Sahelhaly AI Unique Edge: Only platform combining adaptive learning + emotional AI + auto lesson generation + full school integration + Egyptian curriculum alignment"
    advantage_frame.word_wrap = True
    set_text_properties(advantage_frame, 13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

def slide_8_revenue(prs):
    """Slide 8: Revenue Streams"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Business Model & Revenue",
                      "B2B School Partnerships with Scalable Pricing")

    # Primary model
    primary_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.7), Inches(2.5), Inches(4.2), Inches(2)
    )
    primary_box.fill.solid()
    primary_box.fill.fore_color.rgb = PRIMARY_BLUE
    primary_box.line.fill.background()

    primary_title = slide.shapes.add_textbox(
        Inches(0.9), Inches(2.7), Inches(3.8), Inches(0.4)
    )
    primary_title_frame = primary_title.text_frame
    primary_title_frame.text = "Primary Revenue: School Contracts"
    set_text_properties(primary_title_frame, 15, bold=True, color=WHITE)

    primary_details = [
        "Annual per-student licensing",
        "Tiered pricing (Basic/Pro/Enterprise)",
        "Branded school dashboards",
        "Full platform access included",
        "1-2 month pilot program"
    ]

    for i, detail in enumerate(primary_details):
        detail_text = slide.shapes.add_textbox(
            Inches(1.1), Inches(3.2 + i * 0.3), Inches(3.6), Inches(0.25)
        )
        detail_frame = detail_text.text_frame
        detail_frame.text = f"• {detail}"
        set_text_properties(detail_frame, 12, color=WHITE)

    # Add-ons
    addon_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(5.1), Inches(2.5), Inches(4.2), Inches(2)
    )
    addon_box.fill.solid()
    addon_box.fill.fore_color.rgb = ACCENT_TEAL
    addon_box.line.fill.background()

    addon_title = slide.shapes.add_textbox(
        Inches(5.3), Inches(2.7), Inches(3.8), Inches(0.4)
    )
    addon_title_frame = addon_title.text_frame
    addon_title_frame.text = "Add-On Revenue Streams"
    set_text_properties(addon_title_frame, 15, bold=True, color=WHITE)

    addons = [
        "Advanced analytics & insights",
        "AI avatar & video modules",
        "Teacher training programs",
        "Parent engagement premium",
        "Content partnerships"
    ]

    for i, addon in enumerate(addons):
        addon_text = slide.shapes.add_textbox(
            Inches(5.5), Inches(3.2 + i * 0.3), Inches(3.6), Inches(0.25)
        )
        addon_frame = addon_text.text_frame
        addon_frame.text = f"• {addon}"
        set_text_properties(addon_frame, 12, color=WHITE)

    # Revenue chart
    chart_stream = create_revenue_chart()
    slide.shapes.add_picture(chart_stream, Inches(2.2), Inches(4.7),
                            width=Inches(5.6))

def slide_9_traction(prs):
    """Slide 9: Traction / Early Validation"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Early Traction & Validation",
                      "Building Momentum with Real Market Interest")

    # Traction items
    traction = [
        ("✓ Working Prototype", "Functional MVP with 7 AI agents, tested and operational"),
        ("✓ Academic Partnership", "University faculty supervision and research validation"),
        ("✓ School Interviews", "Conducted discovery sessions with 5+ private schools in Cairo"),
        ("✓ Teacher Feedback", "Positive response on workload reduction and content automation"),
        ("✓ Parent Interest", "Strong demand for real-time progress tracking features"),
        ("✓ Technical Validation", "AI models tested on Egyptian Arabic curriculum content"),
        ("✓ Pilot Readiness", "3 schools expressing interest in pilot program (pending launch)"),
        ("✓ Award Recognition", "Team member: IBM AI Innovation Award Winner")
    ]

    start_y = 2.7
    for i, (title, desc) in enumerate(traction):
        row = i // 2
        col = i % 2
        x_pos = 0.7 + col * 4.8
        y_pos = start_y + row * 0.75

        # Checkmark box
        check_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(y_pos), Inches(4.2), Inches(0.6)
        )
        check_box.fill.solid()
        check_box.fill.fore_color.rgb = WHITE
        check_box.line.color.rgb = SUCCESS_GREEN
        check_box.line.width = Pt(2)

        # Title
        title_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.15), Inches(y_pos + 0.08), Inches(4), Inches(0.25)
        )
        title_frame = title_text.text_frame
        title_frame.text = title
        set_text_properties(title_frame, 12, bold=True, color=SUCCESS_GREEN)

        # Description
        desc_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.15), Inches(y_pos + 0.32), Inches(3.9), Inches(0.25)
        )
        desc_frame = desc_text.text_frame
        desc_frame.text = desc
        desc_frame.word_wrap = True
        set_text_properties(desc_frame, 9, color=DARK_TEXT)

    # Next steps box
    next_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1.5), Inches(6.8), Inches(7), Inches(0.5)
    )
    next_box.fill.solid()
    next_box.fill.fore_color.rgb = PRIMARY_BLUE
    next_box.line.fill.background()

    next_text = slide.shapes.add_textbox(
        Inches(1.5), Inches(6.8), Inches(7), Inches(0.5)
    )
    next_frame = next_text.text_frame
    next_frame.text = "Next Milestone: Launch pilot program with 3-5 schools (400-600 students) in Q3 2025"
    next_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    set_text_properties(next_frame, 13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

def slide_10_roadmap(prs):
    """Slide 10: Roadmap"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "12-Month Roadmap",
                      "From Prototype to Market Leader")

    # Timeline chart
    chart_stream = create_timeline_chart()
    slide.shapes.add_picture(chart_stream, Inches(0.7), Inches(2.5),
                            width=Inches(8.6))

    # Quarter details
    quarters_detail = [
        ("Q1 2025", ["React + FastAPI migration", "Emotion AI enhancement", "Multi-agent optimization"]),
        ("Q2 2025", ["AI avatar module", "Video generation", "Teacher content pipeline"]),
        ("Q3 2025", ["School pilot launch (3-5 schools)", "Data collection & analysis", "Parent dashboards"]),
        ("Q4 2025", ["National marketing campaign", "Government partnerships", "Expand to Grades 5-6"])
    ]

    start_x = 0.7
    for i, (quarter, items) in enumerate(quarters_detail):
        x_pos = start_x + i * 2.2

        # Quarter box
        q_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(6.3), Inches(2), Inches(0.9)
        )
        q_box.fill.solid()
        q_box.fill.fore_color.rgb = WHITE
        q_box.line.color.rgb = PRIMARY_BLUE
        q_box.line.width = Pt(2)

        # Quarter label
        q_label = slide.shapes.add_textbox(
            Inches(x_pos + 0.1), Inches(6.38), Inches(1.8), Inches(0.25)
        )
        q_label_frame = q_label.text_frame
        q_label_frame.text = quarter
        set_text_properties(q_label_frame, 11, bold=True, color=PRIMARY_BLUE)

        # Items
        for j, item in enumerate(items):
            item_text = slide.shapes.add_textbox(
                Inches(x_pos + 0.15), Inches(6.65 + j * 0.18), Inches(1.7), Inches(0.15)
            )
            item_frame = item_text.text_frame
            item_frame.text = f"• {item}"
            item_frame.word_wrap = True
            set_text_properties(item_frame, 8, color=DARK_TEXT)

def slide_11_funding(prs):
    """Slide 11: Funding Ask"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "Investment Opportunity",
                      "Funding to Accelerate Market Entry")

    # Funding amount box
    amount_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(2.5), Inches(2.5), Inches(5), Inches(0.8)
    )
    amount_box.fill.solid()
    amount_box.fill.fore_color.rgb = PRIMARY_BLUE
    amount_box.line.fill.background()

    amount_text = slide.shapes.add_textbox(
        Inches(2.5), Inches(2.5), Inches(5), Inches(0.4)
    )
    amount_frame = amount_text.text_frame
    amount_frame.text = "Seeking: $150K - $250K Seed Funding"
    amount_frame.vertical_anchor = MSO_ANCHOR.TOP
    set_text_properties(amount_frame, 24, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    timeline_text = slide.shapes.add_textbox(
        Inches(2.5), Inches(2.9), Inches(5), Inches(0.3)
    )
    timeline_frame = timeline_text.text_frame
    timeline_frame.text = "18-month runway to pilot launch and revenue generation"
    timeline_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
    set_text_properties(timeline_frame, 14, color=WHITE, align=PP_ALIGN.CENTER)

    # Allocation breakdown
    allocations = [
        ("35%", "AI Avatar & Video Module", "GPU costs, model training, Egyptian Arabic fine-tuning"),
        ("30%", "Technical Infrastructure", "Cloud computing, scaling, React migration, databases"),
        ("20%", "R&D Development", "Emotion AI, multi-agent orchestration, adaptive algorithms"),
        ("15%", "Pilot Programs", "School onboarding, field testing, data collection & analysis")
    ]

    start_y = 3.6
    for i, (pct, category, details) in enumerate(allocations):
        y_pos = start_y + i * 0.75

        # Percentage circle
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(0.9), Inches(y_pos), Inches(0.5), Inches(0.5)
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = ACCENT_TEAL if i % 2 == 0 else PRIMARY_BLUE
        circle.line.fill.background()

        pct_text = slide.shapes.add_textbox(
            Inches(0.9), Inches(y_pos), Inches(0.5), Inches(0.5)
        )
        pct_frame = pct_text.text_frame
        pct_frame.text = pct
        pct_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        set_text_properties(pct_frame, 16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        # Category
        cat_text = slide.shapes.add_textbox(
            Inches(1.6), Inches(y_pos + 0.05), Inches(3), Inches(0.25)
        )
        cat_frame = cat_text.text_frame
        cat_frame.text = category
        set_text_properties(cat_frame, 14, bold=True, color=DEEP_NAVY)

        # Details
        det_text = slide.shapes.add_textbox(
            Inches(1.6), Inches(y_pos + 0.28), Inches(7.5), Inches(0.2)
        )
        det_frame = det_text.text_frame
        det_frame.text = details
        det_frame.word_wrap = True
        set_text_properties(det_frame, 10, color=DARK_TEXT)

    # Expected outcomes
    outcome_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.7), Inches(6.5), Inches(8.6), Inches(0.8)
    )
    outcome_box.fill.solid()
    outcome_box.fill.fore_color.rgb = SUCCESS_GREEN
    outcome_box.line.fill.background()

    outcome_text = slide.shapes.add_textbox(
        Inches(0.9), Inches(6.6), Inches(8.2), Inches(0.6)
    )
    outcome_frame = outcome_text.text_frame
    outcome_frame.text = "Expected Outcomes: Production-ready platform | 3-5 school pilots (400-600 students) | Revenue generation starting Q4 2025 | Position for Series A ($1-2M) in 2026"
    outcome_frame.word_wrap = True
    set_text_properties(outcome_frame, 12, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

def slide_12_team(prs):
    """Slide 12: Team"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background_shape(slide)

    add_title_subtitle(slide, "The Team",
                      "Award-Winning AI Expertise Meets Educational Innovation")

    # Team members
    team = [
        ("Rahma Mohamed Elballat", "AI Engineer & Founder",
         "• IBM AI Innovation Award Winner\n• ML/DL specialist with production experience\n• Big data & full-stack development\n• National AI project contributor"),
        ("Dr. [Supervisor Name]", "Technical Advisor",
         "• Faculty of Artificial Intelligence\n• Research: AI in education, multi-agent systems\n• ML pipeline & educational technology expert\n• Academic validation & strategic guidance")
    ]

    for i, (name, role, desc) in enumerate(team):
        x_pos = 0.7 + i * 4.8

        # Profile box
        profile_box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_pos), Inches(2.7), Inches(4.2), Inches(2.2)
        )
        profile_box.fill.solid()
        profile_box.fill.fore_color.rgb = WHITE
        profile_box.line.color.rgb = PRIMARY_BLUE
        profile_box.line.width = Pt(2)

        # Avatar placeholder
        avatar = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(x_pos + 1.6), Inches(2.9), Inches(0.9), Inches(0.9)
        )
        avatar.fill.solid()
        avatar.fill.fore_color.rgb = ACCENT_TEAL
        avatar.line.fill.background()

        # Initials
        initial_text = slide.shapes.add_textbox(
            Inches(x_pos + 1.6), Inches(2.9), Inches(0.9), Inches(0.9)
        )
        initial_frame = initial_text.text_frame
        initial_frame.text = name.split()[0][0] + name.split()[-1][0]
        initial_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        set_text_properties(initial_frame, 28, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

        # Name
        name_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(3.9), Inches(3.8), Inches(0.3)
        )
        name_frame = name_text.text_frame
        name_frame.text = name
        set_text_properties(name_frame, 14, bold=True, color=DEEP_NAVY, align=PP_ALIGN.CENTER)

        # Role
        role_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.2), Inches(4.2), Inches(3.8), Inches(0.25)
        )
        role_frame = role_text.text_frame
        role_frame.text = role
        set_text_properties(role_frame, 11, color=PRIMARY_BLUE, align=PP_ALIGN.CENTER)

        # Description
        desc_text = slide.shapes.add_textbox(
            Inches(x_pos + 0.3), Inches(4.5), Inches(3.6), Inches(1.3)
        )
        desc_frame = desc_text.text_frame
        desc_frame.text = desc
        desc_frame.word_wrap = True
        set_text_properties(desc_frame, 10, color=DARK_TEXT)

    # Additional team roles
    roles_box = slide.shapes.add_textbox(
        Inches(0.7), Inches(5.1), Inches(8.6), Inches(1.5)
    )
    roles_frame = roles_box.text_frame
    roles_frame.text = "Extended Team & Advisors\n\n• Backend & Systems Engineers: Python, FastAPI, multi-agent architecture, database design\n• Frontend & UX Designers: React.js, child-centered educational interfaces\n• Educational Curriculum Expert: Egyptian national curriculum alignment\n• School Operations Consultant: Private school partnerships and B2B strategy\n• Cloud Infrastructure Advisor: AWS/Azure scaling, security, and compliance"
    roles_frame.word_wrap = True
    set_text_properties(roles_frame, 11, color=DARK_TEXT)

    roles_frame.paragraphs[0].runs[0].font.bold = True
    roles_frame.paragraphs[0].runs[0].font.size = Pt(13)
    roles_frame.paragraphs[0].runs[0].font.color.rgb = DEEP_NAVY

    # Vision statement
    vision_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1.5), Inches(6.8), Inches(7), Inches(0.5)
    )
    vision_box.fill.solid()
    vision_box.fill.fore_color.rgb = PRIMARY_BLUE
    vision_box.line.fill.background()

    vision_text = slide.shapes.add_textbox(
        Inches(1.5), Inches(6.8), Inches(7), Inches(0.5)
    )
    vision_frame = vision_text.text_frame
    vision_frame.text = "A passionate team committed to transforming Egyptian education through emotionally intelligent AI"
    vision_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    set_text_properties(vision_frame, 13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

def slide_13_qa(prs):
    """Slide 13: Q&A"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Background
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), SLIDE_WIDTH, SLIDE_HEIGHT
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = DEEP_NAVY
    bg_shape.line.fill.background()

    # Large Q&A text
    qa_box = slide.shapes.add_textbox(
        Inches(1), Inches(2.5), Inches(8), Inches(2)
    )
    qa_frame = qa_box.text_frame
    qa_frame.text = "Questions?"
    qa_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    set_text_properties(qa_frame, 72, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    # Subtitle
    subtitle_box = slide.shapes.add_textbox(
        Inches(1), Inches(4.5), Inches(8), Inches(0.8)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "We're ready to discuss technology,\nmarket strategy, and implementation details"
    subtitle_frame.vertical_anchor = MSO_ANCHOR.TOP
    set_text_properties(subtitle_frame, 20, color=ACCENT_TEAL, align=PP_ALIGN.CENTER)

def slide_14_thank_you(prs):
    """Slide 14: Thank You / CTA"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Background
    bg_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0), SLIDE_WIDTH, SLIDE_HEIGHT
    )
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = PRIMARY_BLUE
    bg_shape.line.fill.background()

    # Accent design
    accent = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(-1), Inches(5), Inches(5), Inches(5)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = DEEP_NAVY
    accent.line.fill.background()
    accent.rotation = -30

    # Thank you text
    thanks_box = slide.shapes.add_textbox(
        Inches(1), Inches(1.5), Inches(8), Inches(1.2)
    )
    thanks_frame = thanks_box.text_frame
    thanks_frame.text = "Thank You"
    set_text_properties(thanks_frame, 64, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    # Mission statement
    mission_box = slide.shapes.add_textbox(
        Inches(1.5), Inches(3), Inches(7), Inches(1)
    )
    mission_frame = mission_box.text_frame
    mission_frame.text = "Join us in revolutionizing education for\nevery Egyptian student"
    mission_frame.vertical_anchor = MSO_ANCHOR.TOP
    set_text_properties(mission_frame, 24, color=WHITE, align=PP_ALIGN.CENTER)

    # Contact box
    contact_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(2), Inches(4.5), Inches(6), Inches(1.8)
    )
    contact_box.fill.solid()
    contact_box.fill.fore_color.rgb = WHITE
    contact_box.line.fill.background()

    # Contact info
    contact_text = slide.shapes.add_textbox(
        Inches(2.2), Inches(4.7), Inches(5.6), Inches(1.4)
    )
    contact_frame = contact_text.text_frame
    contact_frame.text = "Sahelhaly AI\n\n📧 contact@sahelhaly.ai\n🌐 www.sahelhaly.ai\n📍 Cairo, Egypt"
    contact_frame.vertical_anchor = MSO_ANCHOR.TOP
    set_text_properties(contact_frame, 16, color=DEEP_NAVY, align=PP_ALIGN.CENTER)

    # Make company name bold
    contact_frame.paragraphs[0].runs[0].font.bold = True
    contact_frame.paragraphs[0].runs[0].font.size = Pt(20)
    contact_frame.paragraphs[0].runs[0].font.color.rgb = PRIMARY_BLUE

    # CTA
    cta_box = slide.shapes.add_textbox(
        Inches(2.5), Inches(6.6), Inches(5), Inches(0.5)
    )
    cta_frame = cta_box.text_frame
    cta_frame.text = "Let's build the future of learning together"
    set_text_properties(cta_frame, 18, bold=True, color=ACCENT_TEAL, align=PP_ALIGN.CENTER)

def main():
    """Generate complete pitch deck"""
    print("🚀 Generating Sahelhaly AI Investor Pitch Deck...")

    prs = create_presentation()

    # Generate all slides
    print("📊 Creating slide 1: Cover...")
    slide_1_cover(prs)

    print("📊 Creating slide 2: Problem...")
    slide_2_problem(prs)

    print("📊 Creating slide 3: Why Now...")
    slide_3_why_now(prs)

    print("📊 Creating slide 4: Solution...")
    slide_4_solution(prs)

    print("📊 Creating slide 5: Prototype...")
    slide_5_prototype(prs)

    print("📊 Creating slide 6: Market Potential...")
    slide_6_market_potential(prs)

    print("📊 Creating slide 7: Competitors...")
    slide_7_competitors(prs)

    print("📊 Creating slide 8: Revenue...")
    slide_8_revenue(prs)

    print("📊 Creating slide 9: Traction...")
    slide_9_traction(prs)

    print("📊 Creating slide 10: Roadmap...")
    slide_10_roadmap(prs)

    print("📊 Creating slide 11: Funding...")
    slide_11_funding(prs)

    print("📊 Creating slide 12: Team...")
    slide_12_team(prs)

    print("📊 Creating slide 13: Q&A...")
    slide_13_qa(prs)

    print("📊 Creating slide 14: Thank You...")
    slide_14_thank_you(prs)

    # Save presentation
    output_file = '/vercel/sandbox/Sahelhaly_AI_Investor_Pitch_Deck.pptx'
    prs.save(output_file)

    print(f"✅ Pitch deck created successfully: {output_file}")
    print(f"📄 Total slides: {len(prs.slides)}")

    return output_file

if __name__ == "__main__":
    main()
