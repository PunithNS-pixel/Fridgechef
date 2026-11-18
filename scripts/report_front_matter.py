import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from report_helpers import (
    add_heading_1, add_heading_2, add_body, add_table, set_cell_background,
    set_cell_margins, set_table_borders, COLOR_PRIMARY, COLOR_SECONDARY
)

def add_college_logo(doc, space_before=0, space_after=12):
    logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "report_assets", "college_logo.png")
    if not os.path.exists(logo_path):
        logo_path = "report_assets/college_logo.png"
    if os.path.exists(logo_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run()
        r.add_picture(logo_path, width=Inches(2.3))
        return p
    return None

def build_front_matter(doc):
    # ==========================================
    # 1. COVER PAGE / TITLE PAGE
    # ==========================================
    add_college_logo(doc, space_before=12, space_after=10)

    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(8)
    p_top.paragraph_format.space_after = Pt(4)
    r1 = p_top.add_run("A Project Report on\n")
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(12)
    r1.font.italic = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(14)
    r_title = p_title.add_run("FRIDGECHEF AI:\nAN INTEGRATED SMART FOOD INVENTORY, COMPUTER-VISION INGREDIENT INGESTION, AND DETERMINISTIC RECIPE RECOMMENDATION SYSTEM")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(14)
    r_title.font.bold = True
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(8)
    p_sub.paragraph_format.space_after = Pt(2)
    r_sub = p_sub.add_run("Submitted in partial fulfilment of the requirements for the award of the degree of\n")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(11)

    p_deg = doc.add_paragraph()
    p_deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_deg.paragraph_format.space_before = Pt(2)
    p_deg.paragraph_format.space_after = Pt(2)
    r_deg = p_deg.add_run("BACHELOR OF COMPUTER APPLICATIONS\n")
    r_deg.font.name = 'Times New Roman'
    r_deg.font.size = Pt(13)
    r_deg.font.bold = True

    p_from = doc.add_paragraph()
    p_from.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_from.paragraph_format.space_before = Pt(2)
    p_from.paragraph_format.space_after = Pt(2)
    r_from = p_from.add_run("FROM\n")
    r_from.font.name = 'Times New Roman'
    r_from.font.size = Pt(11)

    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(2)
    p_uni.paragraph_format.space_after = Pt(10)
    r_uni = p_uni.add_run("BENGALURU CITY UNIVERSITY")
    r_uni.font.name = 'Times New Roman'
    r_uni.font.size = Pt(12)
    r_uni.font.bold = True

    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.space_before = Pt(4)
    p_by.paragraph_format.space_after = Pt(6)
    r_by = p_by.add_run("By")
    r_by.font.name = 'Times New Roman'
    r_by.font.size = Pt(11)
    r_by.font.italic = True

    # Student Details Table (3 members)
    tbl_students = doc.add_table(rows=4, cols=2)
    tbl_students.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_students, color="E2E8F0", sz="4", val="single")
    
    headers_s = ["Student Candidate Name", "University Seat Number (USN)"]
    for c_idx, h in enumerate(headers_s):
        cell = tbl_students.cell(0, c_idx)
        cell.text = h
        set_cell_background(cell, "F1F5F9")
        set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            r.font.bold = True

    students_data = [
        ("VARUN", "U18MB24S0232"),
        ("HARSHA", "U18MB24S0257"),
        ("MAYURA ADITHYA", "U18MB24S0237")
    ]
    for r_idx, (sname, usn) in enumerate(students_data):
        row_cells = tbl_students.rows[r_idx + 1].cells
        row_cells[0].text = sname
        row_cells[1].text = usn
        for c in row_cells:
            set_cell_background(c, "FFFFFF")
            set_cell_margins(c, top=40, bottom=40, left=100, right=100)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)

    p_guide_pre = doc.add_paragraph()
    p_guide_pre.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_guide_pre.paragraph_format.space_before = Pt(12)
    p_guide_pre.paragraph_format.space_after = Pt(2)
    r_gpre = p_guide_pre.add_run("Under the Esteemed Guidance of")
    r_gpre.font.name = 'Times New Roman'
    r_gpre.font.size = Pt(11)
    r_gpre.font.italic = True

    p_guide = doc.add_paragraph()
    p_guide.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_guide.paragraph_format.space_before = Pt(2)
    p_guide.paragraph_format.space_after = Pt(14)
    r_g = p_guide.add_run("______________________________\n[Professor Name / Project Guide]\nDesignation: ______________________________")
    r_g.font.name = 'Times New Roman'
    r_g.font.size = Pt(10.5)

    p_year = doc.add_paragraph()
    p_year.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_year.paragraph_format.space_before = Pt(6)
    p_year.paragraph_format.space_after = Pt(0)
    r_yr = p_year.add_run("DEPARTMENT OF COMPUTER SCIENCE\nMS RAMAIAH COLLEGE OF ARTS, SCIENCE AND COMMERCE - Autonomous, Bengaluru-54\n[Soundarya Institute of Management and Science / Affiliated Institution]\nACADEMIC YEAR: 2026–2027")
    r_yr.font.name = 'Times New Roman'
    r_yr.font.size = Pt(10)
    r_yr.font.bold = True

    doc.add_page_break()

    # ==========================================
    # 2. DECLARATION
    # ==========================================
    add_college_logo(doc, space_before=10, space_after=14)
    add_heading_1(doc, "DECLARATION")
    
    add_body(doc, "The project titled FRIDGECHEF AI is developed by us in the partial fulfilment of Bengaluru City University.")
    add_body(doc, "It is a systematic work carried out by us under the guidance of ____________________, ____________________ in Computer Science Department, MS RAMAIAH COLLEGE OF ARTS, SCIENCE AND COMMERCE - Autonomous, Bengaluru-54 [Soundarya Institute of Management and Science / Affiliated Centre].")
    add_body(doc, "We declare that this project has not been submitted to any Degree or Diploma to Bengaluru City University or any other University.")

    p_dp = doc.add_paragraph()
    p_dp.paragraph_format.space_before = Pt(16)
    p_dp.paragraph_format.space_after = Pt(12)
    r_dp = p_dp.add_run("Date:   ___ / ___ / 2026\nPlace: Bengaluru")
    r_dp.font.name = 'Times New Roman'
    r_dp.font.size = Pt(10.5)
    r_dp.font.bold = True

    p_subby = doc.add_paragraph()
    p_subby.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_subby.paragraph_format.space_before = Pt(6)
    p_subby.paragraph_format.space_after = Pt(8)
    r_sb = p_subby.add_run("Submitted By")
    r_sb.font.name = 'Times New Roman'
    r_sb.font.size = Pt(11)
    r_sb.font.bold = True

    # Signature Table (matching Table 1 of template)
    tbl_sig = doc.add_table(rows=4, cols=3)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_sig, color="CBD5E1", sz="4", val="single")

    sig_headers = ["Signature", "Candidate Name", "University Seat Number"]
    for c_idx, h in enumerate(sig_headers):
        c = tbl_sig.cell(0, c_idx)
        c.text = h
        set_cell_background(c, "F1F5F9")
        set_cell_margins(c, top=80, bottom=80, left=100, right=100)
        p = c.paragraphs[0]
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            r.font.bold = True

    for r_idx, (sname, usn) in enumerate(students_data):
        row_c = tbl_sig.rows[r_idx + 1].cells
        row_c[0].text = "____________________"
        row_c[1].text = sname
        row_c[2].text = usn
        for c in row_c:
            set_cell_background(c, "FFFFFF")
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
            p = c.paragraphs[0]
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)

    doc.add_page_break()

    # ==========================================
    # 3. CERTIFICATE
    # ==========================================
    add_college_logo(doc, space_before=10, space_after=14)
    add_heading_1(doc, "CERTIFICATE")
    add_body(doc, "This is to certify that Varun, bearing USN U18MB24S0232, Harsha, bearing USN U18MB24S0257, and Mayura Adithya, bearing USN U18MB24S0237 have successfully completed the project titled FRIDGECHEF AI for the 6ᵗʰ Semester, in partial fulfilment of the requirements for the award of the degree in Bachelor of Computer Applications, awarded by Bengaluru City University for the Academic Year 2026-2027.")
    add_body(doc, "It is a systematic work carried out by them under our guidance and supervision. All corrections, analytical modifications, and architectural specifications suggested during the internal reviews have been incorporated into this document. The project complies with the academic guidelines, standards, and rigorous software engineering specifications established by the Department of Computer Science.")

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(20)
    p_sp.paragraph_format.space_after = Pt(16)

    # Authority Signature Table (matching Table 2 of template)
    tbl_auth = doc.add_table(rows=2, cols=3)
    tbl_auth.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_auth, color="FFFFFF", sz="0", val="none")

    tbl_auth.cell(0, 0).text = "______________________________\nGUIDE\nName: ______________________\nDesignation: _______________"
    tbl_auth.cell(0, 1).text = "______________________________\nHEAD OF DEPARTMENT\nDr. Prathibha V. Kalburgi\nDepartment of Computer Science"
    tbl_auth.cell(0, 2).text = "______________________________\nPRINCIPAL\nDr. Pushpa H\nPrincipal"

    for c in tbl_auth.rows[0].cells:
        p = c.paragraphs[0]
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            r.font.bold = True

    p_ex_title = doc.add_paragraph()
    p_ex_title.paragraph_format.space_before = Pt(20)
    p_ex_title.paragraph_format.space_after = Pt(4)
    r_ext = p_ex_title.add_run("VIVA-VOCE EXAMINATION COMMITTEE")
    r_ext.font.name = 'Times New Roman'
    r_ext.font.size = Pt(11)
    r_ext.font.bold = True

    # Examiners Table (matching Table 3 of template)
    tbl_exam = doc.add_table(rows=3, cols=2)
    tbl_exam.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_exam, color="CBD5E1", sz="4", val="single")
    
    tbl_exam.cell(0, 0).text = "Examiners"
    tbl_exam.cell(0, 1).text = "Signature with Date"
    set_cell_background(tbl_exam.cell(0, 0), "F1F5F9")
    set_cell_background(tbl_exam.cell(0, 1), "F1F5F9")
    
    tbl_exam.cell(1, 0).text = "1. Internal Examiner: _________________________"
    tbl_exam.cell(1, 1).text = "____________________________________"
    tbl_exam.cell(2, 0).text = "2. External Examiner: _________________________"
    tbl_exam.cell(2, 1).text = "____________________________________"

    for row in tbl_exam.rows:
        for c in row.cells:
            set_cell_margins(c, top=60, bottom=60, left=100, right=100)
            p = c.paragraphs[0]
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)

    p_centre = doc.add_paragraph()
    p_centre.paragraph_format.space_before = Pt(8)
    p_centre.paragraph_format.space_after = Pt(0)
    r_cen = p_centre.add_run("Examination Centre Name: __________________________________________________\nDate: ___ / ___ / 2026")
    r_cen.font.name = 'Times New Roman'
    r_cen.font.size = Pt(9.5)

    doc.add_page_break()

    # ==========================================
    # 4. ACKNOWLEDGEMENT
    # ==========================================
    add_college_logo(doc, space_before=10, space_after=14)
    add_heading_1(doc, "ACKNOWLEDGEMENT")
    add_body(doc, "The Department of Computer Science is often known for its complexity and the time commitment it demands. The successful development of our project titled FRIDGECHEF AI would not have been possible without the support, guidance, and encouragement of several kind and helpful individuals. We take this opportunity to express our heartfelt gratitude to all of them.")
    add_body(doc, "We are deeply thankful to our management and trustees for providing us with the opportunity and resources to undertake and complete this project successfully.")
    add_body(doc, "We extend our sincere thanks to our respected Principal Dr. Pushpa H for her constant support and encouragement throughout the project.")
    add_body(doc, "We would also like to express our gratitude to our Head of the Department, Dr. Prathibha V. Kalburgi, Department of Computer Science, for her valuable guidance, motivation, and continuous encouragement.")
    add_body(doc, "We are profoundly grateful to our project guide [____________________] and Mrs. Suma C, Department of Computer Science, MSRCASC, for their invaluable guidance, cooperation, and unwavering support. Their mentorship and encouragement have been vital to the successful completion of our Project report. Without their dedicated assistance, this project would not have been possible.")
    add_body(doc, "We also express our warm thanks to all teaching and technical staff of the Department of Computer Science for their academic assistance, as well as to our families and fellow classmates for their endless patience and moral support throughout this rigorous endeavor.")

    doc.add_page_break()

    # ==========================================
    # 5. ABSTRACT
    # ==========================================
    add_heading_1(doc, "ABSTRACT")
    add_body(doc, "Domestic food waste represents a profound environmental, economic, and operational challenge in modern urban households. According to international environmental assessments, up to 40% of food purchased for home consumption is prematurely discarded due to lack of item visibility, poor shelf-life monitoring, and the cognitive friction associated with manually tracking ingredients and planning meals. Contemporary software solutions in this domain suffer from acute functional fragmentation: conventional pantry managers mandate laborious, error-prone manual text entry, while standalone recipe applications function in total isolation from the user's real-time physical refrigerator inventory, routinely proposing meals that necessitate additional grocery purchases rather than exhausting ingredients nearing expiration.")
    add_body(doc, "To resolve this systemic inefficiency, this project presents FRIDGECHEF AI, a robust, full-stack, enterprise-grade web application that bridges household ingredient tracking, automated computer vision ingestion, deterministic recipe ranking, and greedy-lookahead weekly meal planning into an integrated, zero-waste domestic workflow. The system architecture adopts an asynchronous client-server decoupling paradigm comprising a high-performance RESTful API developed in Python 3.11+ using FastAPI, an interactive, mobile-first Single Page Application (SPA) built with React 18, TypeScript, and Vite, and an ACID-compliant relational data store powered by PostgreSQL 16 managed via SQLAlchemy 2.0 and Alembic schema migrations.")
    add_body(doc, "A core architectural contribution of FridgeChef AI is its dual-stage computer vision ingestion pipeline. Leveraging the Groq Cloud LPU inference platform running the Qwen 3.8-27B multimodal model, users can upload raw photographs of refrigerator shelves, pantries, or vegetable crispers. The backend enforces automated media security protocols—stripping sensitive GPS and device EXIF metadata, re-encoding to standardized JPEG buffers, and executing hard-timeout inference calls. The system parses unstructured visual detections into discrete candidate ingredients and normalizes them against an internal canonical catalogue via deterministic string normalization and phonetic alias matching. This mitigates hallucination and guarantees referential data integrity before items are committed to the inventory.")
    add_body(doc, "Rather than delegating high-stakes business calculations to stochastic large language models, FridgeChef AI executes fully deterministic algorithms for freshness decay and recipe recommendations. Shelf life is calculated using dynamic storage coefficients (pantry, refrigeration, freezer), while recipes are scored via a multi-objective weighted function incorporating ingredient coverage (w=0.35), expiration urgency (w=0.30), quantity fitness (w=0.15), user dietary preferences (w=0.10), and cook-time constraints (w=0.10). Furthermore, a deterministic greedy-lookahead scheduling algorithm formulates 7-day meal plans and automatically derives shopping gap analyses.")
    add_body(doc, "Rigorous software testing—including over 50 automated backend unit tests (achieving 86.4% statement coverage), contract validation via Pydantic v2 and frontend Zod schemas, Playwright cross-device end-to-end integration, and simulated multi-user concurrent stress testing—demonstrates that FridgeChef AI achieves sub-150ms typical API latency, resilient failover mechanisms during external AI outages, and an intuitive user experience tailored for resource-conscious modern households.")

    doc.add_page_break()

    # ==========================================
    # 6. TABLE OF CONTENTS
    # ==========================================
    add_heading_1(doc, "TABLE OF CONTENTS")
    
    toc_items = [
        ("Declaration", "ii"),
        ("Certificate", "iii"),
        ("Acknowledgement", "iv"),
        ("Abstract", "v"),
        ("List of Figures", "viii"),
        ("List of Tables", "ix"),
        ("List of Abbreviations", "x"),
        ("Chapter 1: Introduction", "1"),
        ("    1.1 Background and Domain Context", "1"),
        ("    1.2 Problem Statement", "2"),
        ("    1.3 Need for the Project", "3"),
        ("    1.4 Project Objectives", "4"),
        ("    1.5 Project Scope", "5"),
        ("    1.6 Analysis of Existing Systems", "6"),
        ("    1.7 Proposed System Architecture", "7"),
        ("    1.8 Advantages of Proposed System", "8"),
        ("    1.9 System Constraints and Limitations", "9"),
        ("Chapter 2: Steps to Develop the Project", "10"),
        ("    2.1 Requirement Gathering and Elicitation", "10"),
        ("    2.2 Feasibility Study (Technical, Economic, Operational)", "11"),
        ("    2.3 Requirement Analysis and SRS Formulation", "12"),
        ("    2.4 Development Planning and Phased Roadmap", "13"),
        ("    2.5 Design Planning and Architectural Contracts", "14"),
        ("    2.6 Implementation Planning", "15"),
        ("    2.7 Verification and Testing Strategy", "16"),
        ("Chapter 3: Literature Review and Related Work", "17"),
        ("    3.1 Overview of Food Inventory Systems", "17"),
        ("    3.2 Algorithmic Recipe Recommendation Engines", "18"),
        ("    3.3 Computer Vision in Agricultural & Culinary Recognition", "19"),
        ("    3.4 Comparative Analysis of Commercial Applications", "20"),
        ("    3.5 Research Gaps in Contemporary Solutions", "22"),
        ("    3.6 Strategic Positioning of FridgeChef AI", "23"),
        ("Chapter 4: Methodology and System Design", "24"),
        ("    4.1 Software Development Life Cycle (SDLC) Model", "24"),
        ("    4.2 Overall System Architecture (3-Tier Decoupled)", "25"),
        ("    4.3 Data Flow Modeling (Level 0 and Level 1 DFD)", "27"),
        ("    4.4 Unified Modeling Language (UML) Use Case Analysis", "29"),
        ("    4.5 Relational Database Modeling and ER Diagram", "31"),
        ("    4.6 Security Engineering and Zero-Trust Methodology", "33"),
        ("Chapter 5: System Setup and Environment Configuration", "35"),
        ("    5.1 Hardware Requirements", "35"),
        ("    5.2 Software Requirements and Runtime Specifications", "36"),
        ("    5.3 Development Environment Setup", "37"),
        ("    5.4 Frontend Tooling and Build Configuration", "38"),
        ("    5.5 Backend Framework Setup and Dependency Graph", "39"),
        ("    5.6 Relational Database Setup and Connection Pooling", "40"),
        ("    5.7 Environment Variables and Configuration Matrix", "41"),
        ("    5.8 Local Development Execution Procedures", "42"),
        ("    5.9 Containerization and Staging Deployment Setup", "43"),
        ("Chapter 6: Implementation of Functional Modules", "44"),
        ("    6.1 Module 1: User Registration, Authentication & Sessions", "44"),
        ("    6.2 Module 2: User Onboarding and Dietary Profiles", "46"),
        ("    6.3 Module 3: Food Inventory and Item Lifecycle", "47"),
        ("    6.4 Module 4: AI-Assisted Vision Scanning Workflow", "49"),
        ("    6.5 Module 5: Canonical Ingredient Catalogue Identification", "51"),
        ("    6.6 Module 6: Freshness Modeling & Shelf-Life Calculation", "53"),
        ("    6.7 Module 7: Recipe Discovery and Recommendation Engine", "55"),
        ("    6.8 Module 8: Lookahead Weekly Meal Planning", "57"),
        ("    6.9 Module 9: Automated Shopping List Formulation", "59"),
        ("    6.10 Module 10: Multi-Tier Resilient Error Handling", "60"),
        ("Chapter 7: Business Logic, Algorithmic Formulations, and Code", "62"),
        ("    7.1 Standardized API Envelope Architecture", "62"),
        ("    7.2 Dynamic API Base URL Client Resolution", "64"),
        ("    7.3 Authentication and Token Lifecycle Logic", "66"),
        ("    7.4 Deterministic Freshness Tracking Formulas", "68"),
        ("    7.5 Multi-Factor Deterministic Recipe Ranking Algorithm", "70"),
        ("    7.6 Deterministic Greedy-Lookahead Meal Planning Engine", "72"),
        ("    7.7 Two-Stage Vision Inference and Verification Pipeline", "74"),
        ("    7.8 Canonical Ingredient Catalogue Seed Consistency", "76"),
        ("    7.9 Database Migrations and Seeding Automation", "78"),
        ("    7.10 Sliding-Window Rate Limiting Engine", "80"),
        ("Chapter 8: Output Screens and User Interface", "82"),
        ("    8.1 Navigation Architecture and User Interface Hierarchy", "82"),
        ("    8.2 Presentation of Core Application Screens", "83"),
        ("Chapter 9: Results and Verification Analysis", "92"),
        ("    9.1 Comprehensive Verification Strategy", "92"),
        ("    9.2 Unit and Service Integration Test Outcomes", "93"),
        ("    9.3 API Contract and Schema Validation Audits", "94"),
        ("    9.4 Vision Extraction Model Accuracy Evaluation", "95"),
        ("    9.5 End-to-End User Journey Automation (Playwright)", "96"),
        ("    9.6 Concurrency and Stress Test Benchmarks (Locust)", "97"),
        ("    9.7 Consolidated Master Test Case Execution Matrix", "98"),
        ("    9.8 Verification Limitations and Analysis", "102"),
        ("Chapter 10: Development Challenges and Solutions", "103"),
        ("    10.1 Decoupled Deployment & Auth Cookie Mismatch", "103"),
        ("    10.2 External LLM Model Deprecation and Fallback Modes", "105"),
        ("    10.3 Canonical Ingredient Resolution Defect (The Lettuce Issue)", "107"),
        ("    10.4 Schema Boundary Type Discrepancies (Zod Validation)", "109"),
        ("    10.5 Concurrency Rate Limit Leakage and Isolation", "110"),
        ("    10.6 PowerShell Execution Policy & Command Precedence", "111"),
        ("Chapter 11: Conclusion and Future Enhancements", "112"),
        ("    11.1 Project Summary and Synthesis", "112"),
        ("    11.2 Evaluation of Objectives Achieved Against PRD", "113"),
        ("    11.3 Technical Deliverables and Educational Outcomes", "114"),
        ("    11.4 Known System Limitations", "115"),
        ("    11.5 Prospective Future Enhancements", "116"),
        ("    11.6 Final Concluding Remarks", "117"),
        ("Chapter 12: Bibliography and Technical References", "118"),
        ("Chapter 13: Appendices", "121"),
        ("    13.1 Appendix A: Complete Database Schema Data Dictionary", "121"),
        ("    13.2 Appendix B: Complete REST API Specifications Matrix", "126"),
        ("    13.3 Appendix C: Production Environment Variables Reference", "130"),
        ("    13.4 Appendix D: Cloud Deployment Verification Checklist", "132"),
        ("    13.5 Appendix E: Source Code Repository Manifest", "134"),
    ]

    tbl_toc = doc.add_table(rows=len(toc_items), cols=2)
    tbl_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_toc, color="FFFFFF", sz="0", val="none")
    
    for idx, (title, page) in enumerate(toc_items):
        r_cells = tbl_toc.rows[idx].cells
        r_cells[0].text = title
        r_cells[1].text = page
        set_cell_margins(r_cells[0], top=20, bottom=20, left=40, right=40)
        set_cell_margins(r_cells[1], top=20, bottom=20, left=40, right=40)
        p0 = r_cells[0].paragraphs[0]
        p1 = r_cells[1].paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        is_ch = title.startswith("Chapter") or not title.startswith("    ")
        for r in p0.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
            r.font.bold = is_ch
        for r in p1.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
            r.font.bold = is_ch

    doc.add_page_break()

    # ==========================================
    # 7. LIST OF FIGURES & LIST OF TABLES
    # ==========================================
    add_heading_1(doc, "LIST OF FIGURES")
    figures_list = [
        ("Figure 4.1", "FridgeChef AI Three-Tier System Architecture Diagram", "26"),
        ("Figure 4.2", "Data Flow Diagram Level 0 (Context Level Diagram)", "28"),
        ("Figure 4.3", "Data Flow Diagram Level 1 (Functional Decomposition)", "29"),
        ("Figure 4.4", "Comprehensive UML Use Case Diagram for User Interactions", "30"),
        ("Figure 4.5", "Entity-Relationship Diagram (ERD) of the 14 Database Models", "32"),
        ("Figure 6.1", "AI Vision Ingestion and Candidate Verification Flowchart", "50"),
        ("Figure 6.2", "Multi-Factor Deterministic Recipe Ranking Execution Flowchart", "56"),
        ("Figure 7.1", "Decoupled Production Deployment Topology (Netlify, Render, Neon)", "65"),
        ("Figure 8.1", "Application Landing and Hero Showcase Interface", "83"),
        ("Figure 8.2", "Actual Domestic Refrigerator Photograph Ingested for Testing", "84"),
        ("Figure 8.3", "Camera Capture and Image File Upload Screen", "85"),
        ("Figure 8.4", "Candidate Ingredient Verification and Canonical Review Screen", "86"),
        ("Figure 8.5", "Deterministic Recipe Recommendations with Offline Fallback Banner", "87"),
        ("Figure 8.6", "Windows PowerShell Terminal Execution Output Diagnosing Command Precedence", "88"),
    ]
    tbl_fig = doc.add_table(rows=len(figures_list), cols=3)
    tbl_fig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_fig, color="FFFFFF", sz="0", val="none")
    for idx, (fno, ftitle, fpage) in enumerate(figures_list):
        rc = tbl_fig.rows[idx].cells
        rc[0].text = fno
        rc[1].text = ftitle
        rc[2].text = fpage
        rc[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for c in rc:
            set_cell_margins(c, top=20, bottom=20, left=40, right=40)
            for r in c.paragraphs[0].runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10)

    p_spc = doc.add_paragraph()
    p_spc.paragraph_format.space_before = Pt(16)

    add_heading_1(doc, "LIST OF TABLES")
    tables_list = [
        ("Table 3.1", "Feature Matrix Comparison of Related Domestic Food Management Systems", "21"),
        ("Table 5.1", "Minimum Hardware Specifications for Development and Deployment", "35"),
        ("Table 5.2", "Core Software Runtime and Framework Dependency Stack", "36"),
        ("Table 5.3", "Backend Environment Configuration Variables Reference", "41"),
        ("Table 7.1", "PRD Freshness Tier Classification and Dynamic Decay Thresholds", "69"),
        ("Table 7.2", "Recipe Ranking Multi-Objective Composite Scoring Weights Matrix", "71"),
        ("Table 9.1", "Automated Backend Pytest Execution Summary across Test Modules", "93"),
        ("Table 9.2", "Vision Ingestion Empirical Accuracy and Recall Evaluation Matrix", "95"),
        ("Table 9.3", "Playwright End-to-End User Journey Verification Benchmark", "96"),
        ("Table 9.4", "Consolidated Master Test Case Verification Results Matrix", "98"),
        ("Table 13.1", "Comprehensive Relational Database Data Dictionary (All 14 Tables)", "121"),
        ("Table 13.2", "REST API Route Specifications, Payload Contracts, and HTTP Codes", "126"),
    ]
    tbl_tbl = doc.add_table(rows=len(tables_list), cols=3)
    tbl_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_tbl, color="FFFFFF", sz="0", val="none")
    for idx, (tno, ttitle, tpage) in enumerate(tables_list):
        rc = tbl_tbl.rows[idx].cells
        rc[0].text = tno
        rc[1].text = ttitle
        rc[2].text = tpage
        rc[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for c in rc:
            set_cell_margins(c, top=20, bottom=20, left=40, right=40)
            for r in c.paragraphs[0].runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10)

    doc.add_page_break()

    # ==========================================
    # 8. LIST OF ABBREVIATIONS
    # ==========================================
    add_heading_1(doc, "LIST OF ABBREVIATIONS")
    abbreviations = [
        ("API", "Application Programming Interface"),
        ("BCA", "Bachelor of Computer Applications"),
        ("CDN", "Content Delivery Network"),
        ("CORS", "Cross-Origin Resource Sharing"),
        ("CSRF", "Cross-Site Request Forgery"),
        ("CSS", "Cascading Style Sheets"),
        ("DFD", "Data Flow Diagram"),
        ("DOM", "Document Object Model"),
        ("E2E", "End-to-End Testing"),
        ("ERD", "Entity-Relationship Diagram"),
        ("EXIF", "Exchangeable Image File Format"),
        ("HTML", "HyperText Markup Language"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("HTTPS", "Hypertext Transfer Protocol Secure"),
        ("IEEE", "Institute of Electrical and Electronics Engineers"),
        ("JSON", "JavaScript Object Notation"),
        ("JWT", "JSON Web Token"),
        ("LLM", "Large Language Model"),
        ("LPU", "Language Processing Unit (Groq Hardware)"),
        ("ORM", "Object-Relational Mapping"),
        ("OWASP", "Open Web Application Security Project"),
        ("PWA", "Progressive Web Application"),
        ("REST", "Representational State Transfer"),
        ("SDLC", "Software Development Life Cycle"),
        ("SPA", "Single Page Application"),
        ("SQL", "Structured Query Language"),
        ("SRS", "Software Requirements Specification"),
        ("UI", "User Interface"),
        ("UML", "Unified Modeling Language"),
        ("URL", "Uniform Resource Locator"),
        ("USN", "University Seat Number"),
        ("UX", "User Experience"),
        ("VCF", "Variant Call Format"),
        ("Vite", "Fast Frontend Tooling Build Engine"),
        ("WCAG", "Web Content Accessibility Guidelines"),
    ]
    tbl_abbr = doc.add_table(rows=len(abbreviations), cols=2)
    tbl_abbr.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_abbr, color="E2E8F0", sz="4", val="single")
    for idx, (abbr, expansion) in enumerate(abbreviations):
        rc = tbl_abbr.rows[idx].cells
        rc[0].text = abbr
        rc[1].text = expansion
        bg = "FFFFFF" if idx % 2 == 0 else "F8FAFC"
        for c in rc:
            set_cell_background(c, bg)
            set_cell_margins(c, top=40, bottom=40, left=80, right=80)
            p = c.paragraphs[0]
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)
        rc[0].paragraphs[0].runs[0].font.bold = True

    doc.add_page_break()
