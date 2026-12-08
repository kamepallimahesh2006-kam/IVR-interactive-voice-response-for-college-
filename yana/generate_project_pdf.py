import sys
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute total page numbers
    and add header/footer on every page.
    """
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 750, "IVR College Information System PWA — Technical Architecture & Detailed Working")
            self.setStrokeColor(colors.HexColor("#E2E8F0"))
            self.setLineWidth(0.75)
            self.line(54, 742, 612 - 54, 742)
            
        # Footer (all pages)
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.75)
        self.line(54, 45, 612 - 54, 45)
        
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 54, 30, page_text)
        self.drawString(54, 30, "CONFIDENTIAL & PROPRIETARY — METROPOLITAN INSTITUTE OF TECHNOLOGY")
        self.restoreState()


def build_pdf(filename="IVR_College_System_Detailed_Working_and_Technologies.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Color Palette
    PRIMARY = colors.HexColor("#0F172A")       # Deep Slate
    ACCENT = colors.HexColor("#1E40AF")        # Royal Blue
    ACCENT_LIGHT = colors.HexColor("#3B82F6")  # Bright Blue
    BG_LIGHT = colors.HexColor("#F8FAFC")      # Soft Light Grey
    TEXT_DARK = colors.HexColor("#1E293B")     # Dark Slate Text
    TEXT_MUTED = colors.HexColor("#475569")    # Slate Muted Text
    BORDER_COLOR = colors.HexColor("#CBD5E1")  # Light Border

    # Custom Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=PRIMARY,
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=ACCENT,
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=PRIMARY,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=ACCENT,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=TEXT_DARK,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'BulletText',
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=4
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.white
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=TEXT_DARK
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=PRIMARY
    )

    story = []

    # Title & Header Banner
    story.append(Paragraph("IVR College Information System & Voice PWA", title_style))
    story.append(Paragraph("Detailed Working Principles, System Architecture & Technology Stack Specification", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=ACCENT, spaceBefore=0, spaceAfter=12))

    # Metadata Card Table
    meta_data = [
        [
            Paragraph("<b>Project Name:</b> IVR College Information System PWA", table_cell_style),
            Paragraph("<b>Target Domain:</b> Academic / Institutional Management", table_cell_style)
        ],
        [
            Paragraph("<b>Version:</b> 1.0.0 (Enterprise Release)", table_cell_style),
            Paragraph("<b>Supported Platforms:</b> PWA (Web, Desktop, Mobile Android/iOS)", table_cell_style)
        ],
        [
            Paragraph("<b>Primary Architecture:</b> React 18 + Vite + Tailwind CSS + Web Speech API", table_cell_style),
            Paragraph("<b>Document Date:</b> September 2026", table_cell_style)
        ]
    ]
    meta_table = Table(meta_data, colWidths=[250, 254])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#F1F5F9")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))

    # Executive Summary
    story.append(Paragraph("1. Executive Summary & Project Vision", h1_style))
    story.append(Paragraph(
        "The <b>IVR College Information System PWA</b> is a next-generation Progressive Web Application (PWA) "
        "engineered to revolutionize how students, parents, faculty, and institutional administrators interact with academic data. "
        "By fusing traditional digital portals with an intuitive <b>Interactive Voice Response (IVR) telephony simulator</b> and a "
        "<b>multilingual natural language voice query processing engine</b>, the platform eliminates access barriers for users of varying technical literacy.",
        body_style
    ))
    story.append(Paragraph(
        "The platform operates seamlessly across desktop browsers and mobile devices. It offers role-based access for <b>Students/Parents</b> "
        "(attendance tracking, GPA & marksheets, fee status, timetables, circulars, voice assistant) and an <b>Enterprise Institutional Administration Suite</b> "
        "(faculty management, student directories, IVR telephony trunk control, CSV bulk ingestion, real-time visual analytics, and RBAC security schema).",
        body_style
    ))

    # Key Architectural Objectives
    story.append(Paragraph("Core System Objectives:", h2_style))
    story.append(Paragraph("• <b>Voice-First Accessibility:</b> Web Speech API integration supporting Text-to-Speech (TTS) narration and Speech-to-Text (STT) voice queries in English, Telugu, and Hindi.", bullet_style))
    story.append(Paragraph("• <b>Dual-Interface Operation:</b> Seamless switching between graphical web dashboards and telephonic DTMF keypad IVR simulations.", bullet_style))
    story.append(Paragraph("• <b>Client-Side Document Exporting:</b> On-demand generation of official PDF marksheets, attendance cards, fee receipts, and CSV analytical reports without backend dependency.", bullet_style))
    story.append(Paragraph("• <b>Role-Guarded Enterprise Security:</b> Multi-tiered route authorization separating student/parent views from sensitive admin controls.", bullet_style))

    story.append(Spacer(1, 10))

    # Detailed Working & Module Architecture
    story.append(Paragraph("2. Detailed Working Principles & Functional Modules", h1_style))
    
    # 2.1 Voice & IVR Telephony Engine
    story.append(Paragraph("2.1 Voice & Interactive Voice Response (IVR) Engine", h2_style))
    story.append(Paragraph(
        "The voice engine acts as the centerpiece of the application, composed of three tightly coupled services:",
        body_style
    ))
    story.append(Paragraph(
        "1. <b>Telephonic IVR Simulator (<code>IvrVoiceAssistantScreen.jsx</code> & <code>DialPad.jsx</code>):</b> "
        "Simulates a full-featured institutional IVR phone call. Users interact using a visual DTMF dial pad (1 for Attendance, 2 for Results, 3 for Fees, 4 for Timetable, 0 for Operator). "
        "Each keypress triggers automated speech narration and updates the call state dynamically.",
        body_style
    ))
    story.append(Paragraph(
        "2. <b>AI Natural Language Query Processor (<code>aiService.js</code>):</b> "
        "An intelligent pattern-matching query resolution engine modeling GPT-4o capabilities. When a user asks natural questions like <i>'What is my physics attendance?'</i> or <i>'Do I have any fee dues?'</i>, "
        "the engine parses intent, queries live localized storage (falling back to structured mock stores), and constructs dynamic responses formatted in English, Telugu, and Hindi.",
        body_style
    ))
    story.append(Paragraph(
        "3. <b>Web Speech TTS Service (<code>ttsService.js</code>) & STT Recognition (<code>speechRecognition.js</code>):</b> "
        "Uses browser-native <code>window.speechSynthesis</code> and <code>window.SpeechRecognition</code>. Cleaned text string payloads are spoken aloud with adjustable pitch/speed, "
        "while active speech synthesis is monitored visually in real time by the <code>VoiceVisualizer</code> waveform bar.",
        body_style
    ))

    # 2.2 Student & Parent Portal
    story.append(Paragraph("2.2 Student & Parent Mobile Portal", h2_style))
    story.append(Paragraph(
        "Designed with a mobile-first responsive layout, providing quick access to critical student information:",
        body_style
    ))
    story.append(Paragraph("• <b>Authentication & PIN Security (<code>LoginScreen.jsx</code>, <code>FirstTimeSetupScreen.jsx</code>):</b> Student Roll Number / Mobile verification with PIN-based login, initial setup, and security reset workflows.", bullet_style))
    story.append(Paragraph("• <b>Student Dashboard (<code>StudentDashboard.jsx</code>):</b> Central hub displaying quick attendance gauge metrics, current CGPA summary, ongoing timetable card, latest announcement circulars, and instant voice search bar.", bullet_style))
    story.append(Paragraph("• <b>Attendance Tracking (<code>AttendanceScreen.jsx</code>):</b> Subject-by-subject breakdown of total vs. attended classes, percentage calculations, status badges (Safe, Warning, Critical), and PDF report export.", bullet_style))
    story.append(Paragraph("• <b>Academic Results (<code>ResultsScreen.jsx</code>):</b> Semester-wise SGPA & overall CGPA history, grade point details per course, and marksheet download functionality.", bullet_style))
    story.append(Paragraph("• <b>Fee Status & Receipts (<code>FeeStatusScreen.jsx</code>):</b> Itemized tuition fee, hostel fee, and exam fee breakdown, payment history log, and formal PDF receipt generator.", bullet_style))
    story.append(Paragraph("• <b>Timetables & Circulars (<code>TimetableScreen.jsx</code>, <code>AnnouncementsScreen.jsx</code>):</b> Day-wise schedule grid with current period highlights and filterable institutional notices.", bullet_style))

    # 2.3 Institutional Enterprise Admin Suite
    story.append(Paragraph("2.3 Enterprise Institutional Admin Management Suite", h2_style))
    story.append(Paragraph(
        "A robust administrative portal (<code>/admin/*</code>) designed for institutional heads, registry staff, and system administrators:",
        body_style
    ))
    story.append(Paragraph("• <b>Admin Overview Dashboard (<code>AdminDashboard.jsx</code>):</b> High-level KPI metrics showing overall student enrollment, active faculty count, average attendance stats, call volume logs, and fee collection totals.", bullet_style))
    story.append(Paragraph("• <b>Faculty & Department Management (<code>AdminTeachers.jsx</code>, <code>AdminDepartments.jsx</code>, <code>AdminHODs.jsx</code>):</b> Full CRUD operations for department profiles, head assignments, faculty credentials, designated subjects, and contact records.", bullet_style))
    story.append(Paragraph("• <b>Student Directory Control (<code>AdminStudents.jsx</code>):</b> Comprehensive student record directory supporting section filtering, academic status updates, performance tracking, and roll-number search.", bullet_style))
    story.append(Paragraph("• <b>IVR Telephony Trunk Analytics (<code>AdminIVRIntegration.jsx</code>):</b> Live view of active telephony trunks, call log history, response route configurations, missed call tracking, and voice engine toggles.", bullet_style))
    story.append(Paragraph("• <b>Reports & Data Analytics (<code>AdminReportsAnalytics.jsx</code>):</b> Interactive visual analytics built with Recharts (attendance distribution, fee trends, IVR query frequencies) and PapaParse CSV report export.", bullet_style))
    story.append(Paragraph("• <b>Bulk Data Ingestion (<code>AdminDataUpload.jsx</code>):</b> Fast CSV parser enabling drag-and-drop batch upload of student master data, exam marks, and daily attendance logs.", bullet_style))
    story.append(Paragraph("• <b>Security Schema & RBAC (<code>AdminUserControl.jsx</code>, <code>AdminSecuritySchema.jsx</code>):</b> User role privileges, audit trail logs, session control, and access policy management.", bullet_style))

    story.append(Spacer(1, 10))

    # Technology Stack Table
    story.append(Paragraph("3. Technology Stack Specification", h1_style))
    story.append(Paragraph(
        "The project incorporates modern web engineering technologies carefully selected for optimal performance, offline readiness, and visual excellence:",
        body_style
    ))

    tech_table_data = [
        [
            Paragraph("Category", table_header_style),
            Paragraph("Technology / Library", table_header_style),
            Paragraph("Version", table_header_style),
            Paragraph("Role & Functional Purpose", table_header_style)
        ],
        [
            Paragraph("Core Framework", table_cell_bold),
            Paragraph("React", table_cell_style),
            Paragraph("^18.2.0", table_cell_style),
            Paragraph("UI component rendering, state hooks (useState, useEffect, useContext, useMemo).", table_cell_style)
        ],
        [
            Paragraph("Build Tool", table_cell_bold),
            Paragraph("Vite", table_cell_style),
            Paragraph("^5.1.6", table_cell_style),
            Paragraph("Ultra-fast ES module bundling, instant HMR development server, optimized production build.", table_cell_style)
        ],
        [
            Paragraph("Routing Engine", table_cell_bold),
            Paragraph("React Router DOM", table_cell_style),
            Paragraph("^6.22.3", table_cell_style),
            Paragraph("HashRouter navigation, client-side routing, protected route guards for Admin vs. Student roles.", table_cell_style)
        ],
        [
            Paragraph("Styling System", table_cell_bold),
            Paragraph("Tailwind CSS", table_cell_style),
            Paragraph("^3.4.1", table_cell_style),
            Paragraph("Utility-first styling, dark mode configuration (#0B0F19 background), glassmorphism, responsive grids.", table_cell_style)
        ],
        [
            Paragraph("Class Utilities", table_cell_bold),
            Paragraph("clsx & tailwind-merge", table_cell_style),
            Paragraph("^2.1.0 / ^2.2.1", table_cell_style),
            Paragraph("Dynamic conditional CSS class merging and conflict resolution.", table_cell_style)
        ],
        [
            Paragraph("Voice Speech API", table_cell_bold),
            Paragraph("Web Speech API", table_cell_style),
            Paragraph("Native Browser", table_cell_style),
            Paragraph("SpeechSynthesis (TTS narration across English/Telugu/Hindi) and SpeechRecognition (STT input).", table_cell_style)
        ],
        [
            Paragraph("Data Visualization", table_cell_bold),
            Paragraph("Recharts", table_cell_style),
            Paragraph("^2.12.2", table_cell_style),
            Paragraph("Interactive chart rendering for admin analytics (Bar, Line, Area, and Pie charts).", table_cell_style)
        ],
        [
            Paragraph("PDF Generation", table_cell_bold),
            Paragraph("jsPDF & html2canvas", table_cell_style),
            Paragraph("^2.5.1 / ^1.4.1", table_cell_style),
            Paragraph("Client-side PDF rendering and snapshot capture for marksheets, receipts, and reports.", table_cell_style)
        ],
        [
            Paragraph("Data Processing", table_cell_bold),
            Paragraph("PapaParse", table_cell_style),
            Paragraph("^5.4.1", table_cell_style),
            Paragraph("CSV file parsing for administrative bulk upload and export of analytics data.", table_cell_style)
        ],
        [
            Paragraph("Iconography", table_cell_bold),
            Paragraph("Lucide React", table_cell_style),
            Paragraph("^0.344.0", table_cell_style),
            Paragraph("Modern vector icon library for intuitive UI controls, navigation tabs, and system metrics.", table_cell_style)
        ],
        [
            Paragraph("State Persistence", table_cell_bold),
            Paragraph("HTML5 Web Storage", table_cell_style),
            Paragraph("Native Browser", table_cell_style),
            Paragraph("localStorage persistence for user session, active student records, announcements, and theme state.", table_cell_style)
        ]
    ]

    tech_table = Table(tech_table_data, colWidths=[90, 110, 64, 240])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), ACCENT),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT])
    ]))

    story.append(tech_table)
    story.append(Spacer(1, 10))

    # System Data Flow & Key Innovations
    story.append(Paragraph("4. System Data Flow & Key Technical Innovations", h1_style))
    story.append(Paragraph(
        "<b>Data Processing Workflow:</b>", h2_style
    ))
    story.append(Paragraph(
        "1. <b>User Action / Voice Trigger:</b> User submits a voice query via microphone or enters a DTMF key sequence on the IVR keypad.<br/>"
        "2. <b>Intent Recognition & State Resolution:</b> The request passes to <code>VoiceContext</code> and <code>aiService.js</code>, which evaluates current student credentials and retrieves data from <code>AppContext</code> or <code>localStorage</code>.<br/>"
        "3. <b>Multilingual Text Generation:</b> The service returns structured response objects containing localized text (English, Telugu, Hindi) and relevant application routing links.<br/>"
        "4. <b>Speech Narration & UI Visuals:</b> <code>TTSService</code> synthesizes natural audio output, while <code>VoiceVisualizer</code> activates audio wave animations atop the screen.<br/>"
        "5. <b>Document Export:</b> If requested, <code>pdfService.js</code> renders styled HTML nodes or structured document definitions directly into downloadable PDF files.",
        body_style
    ))

    story.append(Paragraph("Key Technical Innovations:", h2_style))
    story.append(Paragraph("• <b>Dual Multilingual Capability:</b> Simultaneous rendering and TTS vocalization in English, Telugu, and Hindi for inclusive accessibility.", bullet_style))
    story.append(Paragraph("• <b>Zero-Backend Offline Demo Capability:</b> Built with intelligent fallback mock stores enabling complete platform demonstration without requiring active server connections.", bullet_style))
    story.append(Paragraph("• <b>PWA Mobile Experience:</b> Responsive, touch-optimized mobile view featuring native-like bottom navigation tabs, pull-up academic sheets, and responsive cards.", bullet_style))
    story.append(Paragraph("• <b>Seamless Admin Control:</b> Comprehensive administrative capabilities matching enterprise ERP software standards.", bullet_style))

    story.append(Spacer(1, 14))
    story.append(HRFlowable(width="100%", thickness=1, color=BORDER_COLOR, spaceBefore=4, spaceAfter=10))

    # Conclusion & Sign-off
    story.append(Paragraph("5. Summary & Conclusion", h1_style))
    story.append(Paragraph(
        "The IVR College Information System PWA successfully bridges conventional academic management systems with cutting-edge voice interfaces. "
        "Through its robust technology stack (React 18, Vite, Tailwind CSS, Web Speech API, jsPDF, Recharts), the application delivers an ultra-fast, accessible, "
        "and visually stunning experience for all stakeholders across higher education institutions.",
        body_style
    ))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully generated: {filename}")

if __name__ == "__main__":
    out_file = "IVR_College_System_Detailed_Working_and_Technologies.pdf"
    if len(sys.argv) > 1:
        out_file = sys.argv[1]
    build_pdf(out_file)
