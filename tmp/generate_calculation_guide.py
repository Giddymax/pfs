from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

ROOT = Path(r"C:\Users\Grainy Palace\OneDrive\Desktop\pfs")
DOCX_OUT = ROOT / "output" / "docx" / "app-calculation-and-overview-cards.docx"
PDF_OUT = ROOT / "output" / "pdf" / "app-calculation-and-overview-cards.pdf"
DOCX_OUT.parent.mkdir(parents=True, exist_ok=True)
PDF_OUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = "17365D"
TEAL = "138A8A"
PALE = "EAF3F5"
GRAY = "F4F6F8"
TEXT = "25313C"
MUTED = "5B6873"

product_sections = [
    ("Account balances", [
        ("Savings and Daily Susu", "Account balance = deposits - withdrawal amounts - commissions - direct fees."),
        ("Overview account totals", "Savings total = lifetime Savings deposits. Daily Susu total = lifetime Daily Susu deposits. These are gross totals, not current balances."),
        ("Withdrawal", "Client balance change = -(withdrawal amount + entered fee). Reversed transactions are excluded from Overview totals."),
    ]),
    ("Daily Susu", [
        ("31-day cycle", "Cycle total = sum of contributions. The day-31 contribution is retained as the company fee."),
        ("Claim", "Normal claim amount = cycle total - day-31 fee. Emergency or early-withdrawal penalties are additional deductions when applicable."),
        ("Susu fees", "Overview Susu Fees = day-31 fees + eligible withdrawal fees/penalties + paid emergency-claim penalties."),
    ]),
    ("Loans", [
        ("Flat-rate terms", "Total interest = principal x flat rate. Total repayable = principal + total interest. Monthly installment = total repayable / tenor months."),
        ("Example", "GHS 1,000 at 10% for 2 months: interest GHS 100; repayable GHS 1,100; installment GHS 550."),
        ("Payment split", "Interest collected to date = min(total interest, round(cumulative payments x total interest / total repayable, 2)). This payment's interest = new interest-to-date - prior interest-to-date. Principal paid = payment - interest."),
        ("Loan balance", "Loan outstanding = total repayable - total payments. Principal remaining = activated principal - principal paid; interest remaining = agreed interest - interest collected."),
        ("Repayment account", "Repayment withdrawal = amount from the client's active Savings account; fee = zero. The transaction and loan repayment are recorded together. Daily Susu is not used for scheduled repayments."),
        ("Processing fee", "One-time fee at activation is deducted from the oldest eligible active Savings or Daily Susu account with enough balance. No eligible balance means activation fails."),
        ("Schedule", "Monthly due = installment + carried arrears, capped at outstanding loan balance. The admin-triggered batch collects available Savings funds; unpaid shortfall becomes arrears."),
    ]),
    ("Fees and other revenue", [
        ("Withdrawal commission", "Entered withdrawal fee. Savings fees count as commission; Daily Susu fees are grouped under Susu Fees."),
        ("SMS fees", "SMS Fees = sum of recorded monthly SMS charges."),
        ("Card fees", "Card Fees = sum of registration fees; they do not reduce client account balances."),
        ("Loan interest revenue", "Loan Interest = sum of interest portions actually collected on repayments. It increases as payments are recorded."),
    ]),
]

overview_rows = [
    ("Total Clients", "Count of registered clients.", False),
    ("Total Savings", "Sum of lifetime Savings deposits.", True),
    ("Total Savings (Daily)", "Sum of lifetime Daily Susu deposits.", True),
    ("Total Revenue", "Enabled revenue items: commission + Susu fees + SMS fees + processing fees + card fees + collected loan interest.", False),
    ("Revenue Available", "Total Revenue - revenue already deposited into the PFS Consolidated Fund.", False),
    ("Card Fees", "Sum of registration card fees.", True),
    ("Loan Interest", "Sum of interest portions collected on repayments.", False),
    ("Withdrawal Commission", "Savings withdrawal fees grouped as commission.", True),
    ("Susu Fees", "Day-31 fees + eligible Susu withdrawal fees/penalties + paid emergency-claim penalties.", True),
    ("SMS Fees", "Sum of SMS charges recorded.", True),
    ("Processing Fees", "Processing fees on activated loans.", True),
    ("Combined Account Total", "Total Savings + Total Savings (Daily). Revenue is included when deposited into the fund account as a Savings deposit.", False),
    ("External Withdrawals and Fees", "External withdrawal principal + Revenue Withdrawals. Linked loan repayment withdrawals are excluded.", False),
    ("Transactional Withdrawals", "External withdrawal principal, excluding linked loan repayments and company fee sweeps.", False),
    ("Revenue Withdrawals", "Commission + Susu fees + SMS fees + processing fees.", False),
    ("Loans Disbursed", "Gross principal of activated loans (active, completed, or defaulted).", False),
    ("Principal Repaid", "Sum of principal portions collected from all loan repayments.", False),
    ("Principal Remaining", "Activated principal on active/defaulted loans - principal repaid on those loans; minimum GHS 0.", False),
    ("Account Balance", "Combined Account Total - External Withdrawals and Fees - Loans Disbursed + Principal Repaid. Loan interest is excluded.", False),
    ("Cash at Bank", "Recorded bank deposits - recorded bank withdrawals, limited to zero through Account Balance.", True),
    ("Cash at Hand", "Account Balance - Cash at Bank, minimum GHS 0.", True),
]

def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)

def set_cell_margins(cell, top=65, start=85, bottom=65, end=85):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")

def font_run(run, size=9.5, color=TEXT, bold=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.58)
sec.bottom_margin = Inches(0.58)
sec.left_margin = Inches(0.72)
sec.right_margin = Inches(0.72)
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.font.size = Pt(9.5)
normal.font.color.rgb = RGBColor.from_string(TEXT)
normal.paragraph_format.space_after = Pt(3)
normal.paragraph_format.line_spacing = 1.0
for style_name, size in (("Heading 1", 13), ("Heading 2", 10.5)):
    st = doc.styles[style_name]
    st.font.name = "Times New Roman"
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(NAVY)
    st.paragraph_format.space_before = Pt(6)
    st.paragraph_format.space_after = Pt(3)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
font_run(p.add_run("APP CALCULATIONS AND OVERVIEW CARDS"), 17, NAVY, True)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(8)
font_run(p.add_run("Short arithmetic reference, current app rules, 9 December 2026"), 9, MUTED)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(6)
font_run(p.add_run("Account and product calculations"), 13, NAVY, True)

for heading, items in product_sections:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    font_run(p.add_run(heading), 10.5, TEAL, True)
    for label, formula in items:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.12)
        p.paragraph_format.first_line_indent = Inches(-0.12)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.keep_together = True
        font_run(p.add_run(label + ": "), 9.3, TEXT, True)
        font_run(p.add_run(formula), 9.3, TEXT)

p = doc.add_paragraph()
p.paragraph_format.page_break_before = True
p.paragraph_format.space_before = Pt(5)
p.paragraph_format.space_after = Pt(3)
font_run(p.add_run("Overview cards"), 13, NAVY, True)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(5)
font_run(p.add_run("Cards marked “Hidden by default” can be enabled in Overview settings. Revenue components can also be switched on or off."), 9, MUTED)

table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
table.columns[0].width = Inches(1.55)
table.columns[1].width = Inches(5.25)
table.columns[2].width = Inches(0.8)
headers = ["Overview card", "Calculation", "Default"]
for i, h in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = ""
    shade_cell(cell, NAVY)
    set_cell_margins(cell, 75, 90, 75, 90)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    font_run(p.add_run(h), 9, "FFFFFF", True)
for idx, (name, formula, hidden) in enumerate(overview_rows):
    cells = table.add_row().cells
    values = [name, formula, "Hidden" if hidden else "Shown"]
    for i, value in enumerate(values):
        cell = cells[i]
        cell.text = ""
        cell.width = [Inches(1.55), Inches(5.25), Inches(0.8)][i]
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_margins(cell)
        if idx % 2:
            shade_cell(cell, GRAY)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 0.98
        font_run(p.add_run(value), 8.4, NAVY if i == 0 else TEXT, i == 0)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
p.paragraph_format.space_after = Pt(0)
font_run(p.add_run("Loan repayment rule for Overview: only principal repaid is added to Account Balance. Collected interest is revenue, but is not added to Account Balance."), 8.8, MUTED, True)

doc.core_properties.title = "App Calculations and Overview Cards"
doc.core_properties.subject = "Brief arithmetic reference to product and Overview calculations"
doc.core_properties.author = "Prime Financial Service"
doc.save(DOCX_OUT)

# Matching PDF, with the same formula inventory and Overview card table.
pdf = SimpleDocTemplate(str(PDF_OUT), pagesize=letter, rightMargin=0.58*inch, leftMargin=0.58*inch, topMargin=0.48*inch, bottomMargin=0.48*inch, title="App Calculations and Overview Cards", author="Prime Financial Service")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="GuideTitle", parent=styles["Title"], fontName="Times-Bold", fontSize=16, leading=19, textColor=colors.HexColor("#"+NAVY), alignment=TA_CENTER, spaceAfter=2))
styles.add(ParagraphStyle(name="GuideSub", parent=styles["Normal"], fontName="Times-Roman", fontSize=8.7, leading=11, textColor=colors.HexColor("#"+MUTED), alignment=TA_CENTER, spaceAfter=9))
styles.add(ParagraphStyle(name="GuideH1", parent=styles["Heading1"], fontName="Times-Bold", fontSize=12.5, leading=15, textColor=colors.HexColor("#"+NAVY), spaceBefore=4, spaceAfter=4))
styles.add(ParagraphStyle(name="GuideH2", parent=styles["Heading2"], fontName="Times-Bold", fontSize=9.6, leading=11, textColor=colors.HexColor("#"+TEAL), spaceBefore=3, spaceAfter=2))
styles.add(ParagraphStyle(name="GuideBody", parent=styles["BodyText"], fontName="Times-Roman", fontSize=8.65, leading=10.5, textColor=colors.HexColor("#"+TEXT), leftIndent=8, firstLineIndent=-8, spaceAfter=2.1))
styles.add(ParagraphStyle(name="Cell", parent=styles["BodyText"], fontName="Times-Roman", fontSize=7.7, leading=9, textColor=colors.HexColor("#"+TEXT), spaceAfter=0))
styles.add(ParagraphStyle(name="CellStrong", parent=styles["Cell"], fontName="Times-Bold", textColor=colors.HexColor("#"+NAVY)))
styles.add(ParagraphStyle(name="CellHeader", parent=styles["Cell"], fontName="Times-Bold", fontSize=8.1, leading=9, textColor=colors.white))
styles.add(ParagraphStyle(name="GuideNote", parent=styles["Normal"], fontName="Times-Bold", fontSize=8, leading=9.5, textColor=colors.HexColor("#"+MUTED), spaceBefore=4))

story = [Paragraph("APP CALCULATIONS AND OVERVIEW CARDS", styles["GuideTitle"]), Paragraph("Short arithmetic reference, current app rules, 9 December 2026", styles["GuideSub"]), Paragraph("Account and product calculations", styles["GuideH1"])]
for heading, items in product_sections:
    group = [Paragraph(heading, styles["GuideH2"])]
    for label, formula in items:
        group.append(Paragraph(f"<b>{label}:</b> {formula}", styles["GuideBody"]))
    story.append(KeepTogether(group))
story.append(PageBreak())
story.append(Paragraph("Overview cards", styles["GuideH1"]))
story.append(Paragraph("Cards marked Hidden can be enabled in Overview settings. Revenue components can also be switched on or off.", styles["GuideBody"]))
pdf_data = [[Paragraph("Overview card", styles["CellHeader"]), Paragraph("Calculation", styles["CellHeader"]), Paragraph("Default", styles["CellHeader"])]]
for name, formula, hidden in overview_rows:
    pdf_data.append([Paragraph(name, styles["CellStrong"]), Paragraph(formula, styles["Cell"]), Paragraph("Hidden" if hidden else "Shown", styles["Cell"])])
pdf_table = Table(pdf_data, colWidths=[1.42*inch, 5.25*inch, 0.72*inch], repeatRows=1, hAlign="LEFT")
pdf_table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#"+NAVY)),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#"+GRAY)]),
    ("GRID", (0,0), (-1,-1), 0.3, colors.HexColor("#D6DEE5")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
    ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3),
]))
story.append(pdf_table)
story.append(Paragraph("Loan repayment rule for Overview: only principal repaid is added to Account Balance. Collected interest is revenue, but is not added to Account Balance.", styles["GuideNote"]))

def page_footer(canvas, document):
    canvas.saveState()
    canvas.setFont("Times-Roman", 8)
    canvas.setFillColor(colors.HexColor("#"+MUTED))
    canvas.drawString(0.58*inch, 0.28*inch, "Source: current app logic, including loan migrations 0089-0091")
    canvas.drawRightString(letter[0]-0.58*inch, 0.28*inch, f"Page {document.page}")
    canvas.restoreState()

pdf.build(story, onFirstPage=page_footer, onLaterPages=page_footer)
print(DOCX_OUT)
print(PDF_OUT)
