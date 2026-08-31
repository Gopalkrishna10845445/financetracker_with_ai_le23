import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether

def build_interview_pdf(filename="Personal_Finance_Tracker_Interview_Master_Guide.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#197a52'),
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#477561'),
        spaceAfter=12
    )

    h1_style = ParagraphStyle(
        'Heading1Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#0e5438'),
        spaceBefore=12,
        spaceAfter=6
    )

    h2_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#197a52'),
        spaceBefore=8,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#17201d'),
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#283630'),
        leftIndent=12,
        spaceAfter=4
    )

    q_style = ParagraphStyle(
        'QuestionCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#1e293b'),
        spaceBefore=6,
        spaceAfter=2
    )

    a_style = ParagraphStyle(
        'AnswerCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#334155'),
        leftIndent=10,
        spaceAfter=6
    )

    story = []

    # Title Banner
    story.append(Paragraph("🎯 Personal Finance Tracker — Interview Preparation Master Guide", title_style))
    story.append(Paragraph("A technical breakdown of your Python Full-Stack application: System Architecture, Edge Cases, Missing Setup, and Top Technical Interview Questions & Answers.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#197a52'), spaceAfter=10))

    # --- SECTION 1 ---
    story.append(Paragraph("1. What is this code actually doing? (Technical Breakdown)", h1_style))
    story.append(Paragraph("Your application is a full-stack financial management software built on a decoupled 3-tier architecture:", body_style))

    story.append(Paragraph("<b>A. Frontend Architecture (Single Page Application - SPA):</b>", bullet_style))
    story.append(Paragraph("• Uses HTML5, Vanilla JavaScript (<code>app.js</code>), and CSS Glassmorphism.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• Communicates asynchronously with the backend using the Fetch API (AJAX).", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• Renders interactive Chart.js Doughnut (Expense Breakdown) and Bar charts (Cash Flow).", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• Features client-side state management for currency conversion ($, €, £, ₹, ¥), theme accents, and 1-click CSV/JSON data export.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Paragraph("<b>B. Backend API Layer (FastAPI & Uvicorn):</b>", bullet_style))
    story.append(Paragraph("• High-performance ASGI web server running on Uvicorn.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• Exposes RESTful endpoints enforcing HTTP verbs (GET, POST, PUT, DELETE).", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• Uses Pydantic v2 schemas (<code>schemas.py</code>) for runtime request validation and response serialization.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• Auto-generates OpenAPI / Swagger interactive documentation at <code>/docs</code>.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Paragraph("<b>C. Relational Database Layer (SQLAlchemy ORM & MySQL / SQLite):</b>", bullet_style))
    story.append(Paragraph("• Manages 3 relational tables: <code>users</code>, <code>transactions</code>, and <code>budgets</code> with foreign key constraints and cascades.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))
    story.append(Paragraph("• <b>Dual Database Engine Resilience:</b> Tries to connect to MySQL Workbench (port 3306). If MySQL is offline or connection credentials fail, it gracefully falls back to local SQLite (<code>finance_tracker.db</code>).", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Paragraph("<b>D. Smart AI Financial Advisor Algorithm (<code>crud.py</code>):</b>", bullet_style))
    story.append(Paragraph("• Evaluates savings rate (Net Balance / Income), top category outflows, and budget over-runs to dynamically compute a <b>Financial Health Score (0-100)</b> and output real-time financial advice.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Spacer(1, 8))

    # --- SECTION 2 ---
    story.append(Paragraph("2. What could break here and why? (Edge Cases & Failure Points)", h1_style))
    
    table_data = [
        [Paragraph("<b>Failure Point</b>", h2_style), Paragraph("<b>Root Cause / Why it Happens</b>", h2_style), Paragraph("<b>Resolution / Architectural Fix</b>", h2_style)],
        [
            Paragraph("<b>Port 8000 Conflict</b><br/>(<code>Errno 10048</code>)", body_style),
            Paragraph("Another Uvicorn process or background task is already listening on port 8000.", body_style),
            Paragraph("Terminate existing process via PowerShell <code>Stop-Process</code> or change port.", body_style)
        ],
        [
            Paragraph("<b>MySQL Schema Out-of-Sync</b><br/>(<code>Error 1054 Unknown column</code>)", body_style),
            Paragraph("SQLAlchemy <code>create_all()</code> does not alter existing tables if schema changes.", body_style),
            Paragraph("Use database migration tools like <b>Alembic</b> or run <code>Base.metadata.drop_all()</code>.", body_style)
        ],
        [
            Paragraph("<b>Vercel Serverless Stateless DB Issue</b>", body_style),
            Paragraph("Vercel serverless functions are ephemeral. Local SQLite or localhost MySQL won't persist.", body_style),
            Paragraph("Use cloud MySQL / PostgreSQL host (e.g. Supabase, PlanetScale, Neon) via <code>DATABASE_URL</code>.", body_style)
        ],
        [
            Paragraph("<b>Passlib / Bcrypt Version Incompatibility</b>", body_style),
            Paragraph("Modern <code>bcrypt 5.0+</code> throws <code>ValueError: password length > 72</code> in <code>passlib</code> wrapper.", body_style),
            Paragraph("Use direct <code>bcrypt.hashpw()</code> and <code>bcrypt.checkpw()</code> methods.", body_style)
        ],
        [
            Paragraph("<b>Stale Browser Cache</b><br/>(<code>304 Not Modified</code>)", body_style),
            Paragraph("Browsers aggressively cache static JavaScript files (<code>app.js</code>).", body_style),
            Paragraph("Add cache-busting query strings like <code>app.js?v=3</code> or hard refresh (Ctrl+F5).", body_style)
        ]
    ]

    t = Table(table_data, colWidths=[130, 210, 180])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e6f3e9')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#197a52')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d0dfd5')),
    ]))
    story.append(t)

    story.append(Spacer(1, 8))

    # --- SECTION 3 ---
    story.append(Paragraph("3. What does this depend on that hasn't been set up yet?", h1_style))

    story.append(Paragraph("<b>1. Cloud Database for Production Deployment:</b>", bullet_style))
    story.append(Paragraph("Your local MySQL Workbench runs on <code>localhost:3306</code>. For Vercel or cloud deployment, you need a hosted cloud database URL (e.g. PlanetScale, Supabase, Neon, or Railway MySQL) added to Vercel Environment Variables.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Paragraph("<b>2. Full JWT Token Authentication & Route Guards:</b>", bullet_style))
    story.append(Paragraph("Currently, the app uses a default user context (<code>user_id=1</code>) for seamless demo evaluation. In a full production app, OAuth2 with JWT bearer tokens should extract the user ID from HTTP authorization headers.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Paragraph("<b>3. Database Migration Tool (Alembic):</b>", bullet_style))
    story.append(Paragraph("For zero-downtime production schema changes, integrate Alembic to handle versioned database migration scripts.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=24)))

    story.append(Spacer(1, 8))

    # --- SECTION 4 ---
    story.append(Paragraph("4. Top Technical Interview Questions & Model Answers", h1_style))
    story.append(Paragraph("Master these questions when presenting this project in software engineering interviews:", body_style))

    qa_list = [
        (
            "Q1: Why did you choose FastAPI over Flask or Django?",
            "<b>Answer:</b> FastAPI offers automatic OpenAPI/Swagger documentation generation, native asynchronous support (ASGI), and high performance rivaling Node.js and Go. Additionally, Pydantic integration provides automatic runtime data validation and serialization out of the box."
        ),
        (
            "Q2: How does your database fallback mechanism work?",
            "<b>Answer:</b> In <code>database.py</code>, the application attempts to initialize a SQLAlchemy engine using the MySQL connection URL with a 3-second timeout and <code>pool_pre_ping=True</code>. If connection fails (e.g., MySQL server offline or wrong credentials), an exception handler catches the error and instantiates a local SQLite engine (<code>finance_tracker.db</code>), ensuring zero downtime."
        ),
        (
            "Q3: How do you handle password security in your database?",
            "<b>Answer:</b> Passwords are never stored in plain text. I use <code>bcrypt</code> to generate salted, one-way cryptographic password hashes (<code>bcrypt.gensalt()</code>) before storing them in the database. During login, <code>bcrypt.checkpw()</code> compares the plain text input against the stored hash."
        ),
        (
            "Q4: What is the benefit of using an ORM like SQLAlchemy vs Raw SQL?",
            "<b>Answer:</b> SQLAlchemy ORM prevents SQL injection vulnerabilities by parametrizing queries automatically, provides database dialect abstraction (allowing seamless switching between MySQL and SQLite), and allows developers to interact with database records as Python objects."
        ),
        (
            "Q5: How does your Smart AI Advisor algorithm compute financial insights?",
            "<b>Answer:</b> The algorithm aggregates income, expense, and budget data in <code>crud.py</code>. It calculates the net savings rate (Net Surplus / Income * 100), checks category expense percentages, and evaluates budget utilization rates. It assigns a Health Score (0-100) and returns prioritized, actionable recommendations."
        )
    ]

    for q, a in qa_list:
        story.append(Paragraph(q, q_style))
        story.append(Paragraph(a, a_style))

    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#d0dfd5'), spaceAfter=8))
    story.append(Paragraph("Personal Finance Tracker — Technical Interview Preparation Guide for Gopal", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8.5, textColor=colors.HexColor('#85908a'), alignment=1)))

    doc.build(story)
    print(f"Master Interview PDF generated successfully at {filename}")

if __name__ == "__main__":
    build_interview_pdf()
