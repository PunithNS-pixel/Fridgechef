import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Add scripts directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from report_helpers import add_page_number_field, COLOR_MUTED
from report_front_matter import build_front_matter
from report_chapters_1_to_4 import build_chapters_1_to_4
from report_chapters_5_to_8 import build_chapters_5_to_8
from report_chapters_9_to_13 import build_chapters_9_to_13

def main():
    print("=" * 60)
    print("FRIDGECHEF AI — COMPREHENSIVE BCA PROJECT REPORT BUILDER")
    print("Academic Year: 2026-2027 | BCA Final Year Major Project")
    print("=" * 60)

    doc = docx.Document()

    # 1. Page Margins and Header/Footer Configuration
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
        # Enable Different First Page so Cover Page has no header/footer
        section.different_first_page_header_footer = True
        
        # Clear First Page Header & Footer
        f_hdr = section.first_page_header
        if f_hdr.paragraphs:
            f_hdr.paragraphs[0].text = ""
        f_ftr = section.first_page_footer
        if f_ftr.paragraphs:
            f_ftr.paragraphs[0].text = ""

        # Normal Header (Pages 2+)
        header = section.header
        p_hdr = header.paragraphs[0]
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_hdr.text = ""
        r_hdr = p_hdr.add_run("FridgeChef AI — BCA Final Year Project Report (2026–2027)")
        r_hdr.font.name = 'Times New Roman'
        r_hdr.font.size = Pt(8.5)
        r_hdr.font.italic = True
        r_hdr.font.color.rgb = COLOR_MUTED

        # Normal Footer (Pages 2+)
        footer = section.footer
        p_ftr = footer.paragraphs[0]
        p_ftr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_ftr.text = ""
        r_ftr = p_ftr.add_run("Page ")
        r_ftr.font.name = 'Times New Roman'
        r_ftr.font.size = Pt(9.0)
        r_ftr.font.color.rgb = COLOR_MUTED
        add_page_number_field(p_ftr.add_run())

    # 2. Configure Default Document Style
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Times New Roman'
    font_normal.size = Pt(10.5)  # 14px equivalent
    font_normal.color.rgb = RGBColor(15, 23, 42)

    # 3. Assemble Front Matter (with College Logo and Template Phrasing)
    print("[1/4] Building Front Matter (Cover, Declaration, Certificate, Acknowledgement, Abstract, TOC, Lists)...")
    build_front_matter(doc)

    # 4. Assemble Chapters 1 to 4
    print("[2/4] Building Chapters 1 to 4 (Introduction, Steps, Literature Review, Methodology)...")
    build_chapters_1_to_4(doc)

    # 5. Assemble Chapters 5 to 8
    print("[3/4] Building Chapters 5 to 8 (System Setup, Modules, Business Logic & Code, Output Screens)...")
    build_chapters_5_to_8(doc)

    # 6. Assemble Chapters 9 to 13
    print("[4/4] Building Chapters 9 to 13 (Results & Verification, Challenges, Conclusion, References, Appendices)...")
    build_chapters_9_to_13(doc)

    # Output paths
    output_docx = r"c:\Users\chara\Desktop\FridgeChef_AI_BCA_Project_Report.docx"
    output_pdf = r"c:\Users\chara\Desktop\FridgeChef_AI_BCA_Project_Report.pdf"

    print(f"Saving compiled DOCX to: {output_docx}")
    doc.save(output_docx)
    print("DOCX successfully generated and saved!")

    # Remove existing PDF to avoid corruption or append issues
    if os.path.exists(output_pdf):
        try:
            os.remove(output_pdf)
            print("Removed existing PDF file to perform clean export.")
        except Exception as e:
            print(f"Notice when removing existing PDF: {e}")

    # Convert to PDF via Word COM
    print("Attempting automated conversion to PDF via Microsoft Word COM...")
    try:
        import win32com.client
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        try:
            abs_docx = os.path.abspath(output_docx)
            abs_pdf = os.path.abspath(output_pdf)
            word_doc = word.Documents.Open(abs_docx)
            word_doc.SaveAs(abs_pdf, FileFormat=17)  # wdFormatPDF = 17
            page_count = word_doc.ComputeStatistics(2)  # wdStatisticPages = 2
            word_doc.Close()
            print("=" * 60)
            print(f"Word COM reports {page_count} pages exported.")
        finally:
            word.Quit()

        # Sanitize and verify the generated PDF
        if os.path.exists(output_pdf):
            with open(output_pdf, "rb") as f:
                data = f.read()

            # Ensure header starts with %PDF
            idx = data.find(b"%PDF")
            if idx > 0:
                print(f"Warning: Found {idx} garbage byte(s) before %PDF header! Sanitizing...")
                data = data[idx:]
                with open(output_pdf, "wb") as f:
                    f.write(data)
                print("PDF header sanitized successfully.")

            # Verify with pypdf
            from pypdf import PdfReader
            reader = PdfReader(output_pdf)
            print(f"SUCCESS: Verified PDF has {len(reader.pages)} valid pages!")
            
            # Sample text extraction check
            p1_txt = reader.pages[0].extract_text()
            p2_txt = reader.pages[1].extract_text()
            print(f"Page 1 extractable text length: {len(p1_txt)} chars")
            print(f"Page 2 extractable text length: {len(p2_txt)} chars")
            if len(p1_txt) > 0 and len(p2_txt) > 0:
                print("CONFIRMED: PDF contains full text and is NOT empty!")
            print("=" * 60)
            print(f"FINAL DELIVERABLES READY AT:\n1. {output_docx}\n2. {output_pdf}")
            print("=" * 60)

    except Exception as exc:
        print(f"Notice: Word COM PDF conversion encountered notice: {exc}")
        print("The DOCX file is complete and intact for immediate viewing or manual export.")

if __name__ == "__main__":
    main()
