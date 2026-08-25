import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable

def build_pdf(filename="Personal_Finance_Tracker_Explained.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#197a52'),
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#477561'),
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'Heading1Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#0e5438'),
        spaceBefore=14,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#17201d'),
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#283630'),
        leftIndent=15,
        spaceAfter=4
    )

    callout_style = ParagraphStyle(
        'CalloutCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#197a52')
    )

    story = []

    # Title Banner
    story.append(Paragraph("💳 Personal Finance Tracker — Complete Friend's Guide", title_style))
    story.append(Paragraph("A straightforward, friendly breakdown of how your full-stack app works, potential points of failure, and missing setup steps.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#197a52'), spaceAfter=15))

    # --- SECTION 1 ---
    story.append(Paragraph("1. What is this code actually doing? (The Mechanics)", h1_style))
    story.append(Paragraph("Think of your application as a 3-tier building:", body_style))

    story.append(Paragraph("<b>A. The Frontend (The Dashboard UI):</b>", bullet_style))
    story.append(Paragraph("• Built with <b>index.html</b>, <b>styles.css</b>, and <b>app.js</b> using Chart.js.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))
    story.append(Paragraph("• When you open <code>http://127.0.0.1:8000</code>, your browser loads the dashboard, summary cards, cash flow bar charts, and category doughnut charts.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))
    story.append(Paragraph("• Features dynamic currency switching ($, €, £, ₹, ¥), accent themes, and 1-click CSV/JSON data export.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Paragraph("<b>B. The Backend API (FastAPI & Uvicorn):</b>", bullet_style))
    story.append(Paragraph("• <b>main.py</b> launches a Python server on port 8000.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))
    story.append(Paragraph("• Handles REST API endpoints like <code>/api/summary</code>, <code>/api/transactions</code>, <code>/api/budgets</code>, and <code>/api/users/profile</code>.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))
    story.append(Paragraph("• Serves auto-generated Swagger documentation at <code>http://127.0.0.1:8000/docs</code>.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Paragraph("<b>C. The Database (SQLAlchemy ORM & MySQL / SQLite):</b>", bullet_style))
    story.append(Paragraph("• Stores 3 main tables: <b>users</b>, <b>transactions</b>, and <b>budgets</b>.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))
    story.append(Paragraph("• <b>Smart Fallback Engine (database.py):</b> It tries to connect to MySQL 8.0 Workbench first. If MySQL is offline or password fails, it automatically falls back to a local SQLite database (<code>finance_tracker.db</code>) so your app never crashes!", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Paragraph("<b>D. The Smart AI Advisor (crud.py):</b>", bullet_style))
    story.append(Paragraph("• Evaluates savings rate (Net Surplus / Income * 100), top category outflows, and budget over-runs to output a <b>Financial Health Score (0-100)</b> and actionable recommendations on your dashboard.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Spacer(1, 10))

    # --- SECTION 2 ---
    story.append(Paragraph("2. What could break here and why? (Potential Breakpoints)", h1_style))
    story.append(Paragraph("Here are the top things that can cause errors or unexpected behavior:", body_style))

    # Table for Breakpoints
    table_data = [
        [Paragraph("<b>Breakpoint / Issue</b>", callout_style), Paragraph("<b>Why it happens</b>", callout_style), Paragraph("<b>How to Fix</b>", callout_style)],
        [
            Paragraph("<b>Port 8000 Conflict</b><br/>(<code>Errno 10048</code>)", body_style),
            Paragraph("Another server instance is already running on port 8000.", body_style),
            Paragraph("Close open command prompt windows or kill process on port 8000.", body_style)
        ],
        [
            Paragraph("<b>Browser Cache Holding Old Code</b>", body_style),
            Paragraph("Browser caches <code>app.js</code>, so button clicks don't execute new JavaScript functions.", body_style),
            Paragraph("Press <b>Ctrl + F5</b> to hard-refresh the page.", body_style)
        ],
        [
            Paragraph("<b>MySQL Access Denied</b><br/>(<code>Error 1045</code>)", body_style),
            Paragraph("The password in <code>.env</code> doesn't match your MySQL root password.", body_style),
            Paragraph("Update password in <code>.env</code> OR let app use automatic SQLite fallback.", body_style)
        ],
        [
            Paragraph("<b>Missing Dependency Error</b><br/>(<code>ImportError</code>)", body_style),
            Paragraph("Running python script without installing required packages.", body_style),
            Paragraph("Run <code>pip install -r requirements.txt</code> in CMD.", body_style)
        ],
        [
            Paragraph("<b>Form Submit Auto-Reload</b>", body_style),
            Paragraph("Buttons inside <code>&lt;form&gt;</code> default to <code>type='submit'</code> and trigger page reloads.", body_style),
            Paragraph("Set <code>type='button'</code> or use <code>e.preventDefault()</code> in JS.", body_style)
        ]
    ]

    t = Table(table_data, colWidths=[140, 210, 190])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e6f3e9')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#197a52')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d0dfd5')),
    ]))
    story.append(t)

    story.append(Spacer(1, 10))

    # --- SECTION 3 ---
    story.append(Paragraph("3. What does this depend on that you haven't set up yet?", h1_style))
    story.append(Paragraph("To make your project 100% complete for resume & recruiter presentation:", body_style))

    story.append(Paragraph("<b>1. MySQL Password Synchronization in <code>.env</code>:</b>", bullet_style))
    story.append(Paragraph("Currently your app uses SQLite fallback because MySQL root password in <code>.env</code> is set to default. If you want MySQL Workbench to store your data, update line 1 in <code>.env</code> with your actual MySQL password.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Paragraph("<b>2. GitHub Remote Repository Push:</b>", bullet_style))
    story.append(Paragraph("You initialized Git (`git init`), but haven't pushed the repo to GitHub yet. Create a repo on GitHub and run:<br/><code>git remote add origin https://github.com/yourusername/financetracker.git</code><br/><code>git push -u origin main</code>", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Paragraph("<b>3. Screenshots / Demo GIF for README:</b>", bullet_style))
    story.append(Paragraph("Take 1-2 screenshots of your dashboard in browser and add them to your <b>README.md</b> so recruiters see visual proof of your working project.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Paragraph("<b>4. Cloud Hosting / Live Demo Link (Optional):</b>", bullet_style))
    story.append(Paragraph("Deploy your FastAPI backend to Render or Railway and frontend to Vercel/Netlify so recruiters can test your live site with 1 click.", ParagraphStyle('SubBullet', parent=bullet_style, leftIndent=28)))

    story.append(Spacer(1, 12))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#d0dfd5'), spaceAfter=10))
    story.append(Paragraph("Generated automatically for Gopal's Personal Finance Tracker Portfolio Project.", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=9, textColor=colors.HexColor('#85908a'), alignment=1)))

    doc.build(story)
    print(f"PDF generated successfully at {filename}")

if __name__ == "__main__":
    build_pdf()
