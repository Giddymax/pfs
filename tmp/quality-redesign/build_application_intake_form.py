from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = Path('output/docx/Grainy-Palace-Farms-D-Prize-Application-Information-Form.docx')
GREEN = '174A2A'
PALE = 'EEF5EB'
MID = 'D9E6D5'
INK = '26352B'
MUTED = '536258'

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.65)
sec.bottom_margin = Inches(.65)
sec.left_margin = Inches(.72)
sec.right_margin = Inches(.72)

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor.from_string(INK)
normal.paragraph_format.space_after = Pt(4)
normal.paragraph_format.line_spacing = 1.05
for name, size in [('Title',22),('Heading 1',16),('Heading 2',12.5)]:
    s=styles[name]
    s.font.name='Times New Roman';s.font.size=Pt(size);s.font.bold=True;s.font.color.rgb=RGBColor.from_string(GREEN)
    s.paragraph_format.space_before=Pt(8 if name!='Title' else 0);s.paragraph_format.space_after=Pt(4)

def shade(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),fill); tcPr.append(shd)

def set_cell(cell, text, bold=False, color=INK, size=10.2):
    cell.text=''
    p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=1.0
    r=p.add_run(text);r.bold=bold;r.font.name='Times New Roman';r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(color)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER

def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); el=OxmlElement('w:tblHeader');el.set(qn('w:val'),'true');trPr.append(el)

def table(headers, rows, widths=None, font_size=9.8):
    t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.style='Table Grid'
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows: row.cells[i].width=Inches(w)
    for i,h in enumerate(headers):set_cell(t.rows[0].cells[i],h,True,'FFFFFF',9.5);shade(t.rows[0].cells[i],GREEN)
    set_repeat_table_header(t.rows[0])
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        if widths:
            for i,w in enumerate(widths):cells[i].width=Inches(w)
        for i,value in enumerate(row):
            set_cell(cells[i],value, i==0, INK, font_size)
            if ri%2==1:shade(cells[i],PALE)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)
    return t

def field(label, lines=1, hint=None):
    p=doc.add_paragraph();p.paragraph_format.space_after=Pt(1)
    r=p.add_run(label);r.bold=True;r.font.name='Times New Roman';r.font.size=Pt(10.7);r.font.color.rgb=RGBColor.from_string(GREEN)
    if hint:
        r=p.add_run('  '+hint);r.italic=True;r.font.size=Pt(9.3);r.font.color.rgb=RGBColor.from_string(MUTED)
    for _ in range(lines):
        p=doc.add_paragraph('________________________________________________________________________________')
        p.paragraph_format.space_after=Pt(1);p.paragraph_format.line_spacing=1.0
        for r in p.runs:r.font.name='Times New Roman';r.font.size=Pt(9);r.font.color.rgb=RGBColor.from_string('A7B0A8')

def check(text):
    p=doc.add_paragraph();p.paragraph_format.space_after=Pt(2)
    r=p.add_run('☐  '+text);r.font.name='Segoe UI Symbol';r.font.size=Pt(10.5)

def section_title(text, intro=None, level=1):
    doc.add_heading(text,level=level)
    if intro:
        p=doc.add_paragraph(intro);p.paragraph_format.space_after=Pt(5)
        for r in p.runs:r.font.size=Pt(10);r.font.color.rgb=RGBColor.from_string(MUTED)

def page_footer(section):
    p=section.footer.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run('GRAINY PALACE FARMS  |  D-PRIZE APPLICATION WORKSHEET');r.font.name='Times New Roman';r.font.size=Pt(8);r.font.color.rgb=RGBColor.from_string(MUTED)
    r=p.add_run('     Page ');r.font.size=Pt(8)
    fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');p._p.append(fld)
page_footer(sec)

# Page 1: How to use and status, financing
p=doc.add_paragraph();p.style='Title';p.add_run('D-Prize Maize Pilot\nApplication Information Form')
p=doc.add_paragraph('Use this worksheet to complete the concept note, team CVs and existing-organization disclosure. It is for preparation; do not upload this worksheet unless D-Prize asks for it.')
p.paragraph_format.space_after=Pt(5)
for r in p.runs:r.font.size=Pt(10.5);r.font.color.rgb=RGBColor.from_string(MUTED)
doc.add_paragraph('How to complete it',style='Heading 2')
for line in [
    'Mark each item Confirmed, In progress or Not yet. Give dates and amounts where available.',
    'Keep proposed terms separate from signed agreements. Attach letters, quotations, records or CVs that support confirmed details.',
    'If something is not arranged yet, write “Not yet” and, if known, the person and date responsible for arranging it. Do not guess.'
]:
    p=doc.add_paragraph(style='List Bullet');p.add_run(line)

section_title('Readiness at a glance','The current concept note describes the items below as not yet confirmed. Update the status if anything has changed.')
table(['Item','Current status','Evidence or next step'],[
    ('Authorized lender / loan capital','Not yet confirmed','Name, authorization, capital source and written terms'),
    ('Maize buyer or sale route','Not yet confirmed','Buyer, location, volume, quality and written terms'),
    ('Secure maize storage site','Not yet confirmed','Site, capacity, custody and cost'),
    ('Farmer group and 100 participants','Not yet confirmed','Group name, interested farmers and supporting record'),
    ('Gene’s pilot availability','Needs confirmation','Time commitment and current work arrangements'),
    ('Stephanie Amekudzi’s pilot commitment','Committed; hours to confirm','Confirm weekly time allocation and schedule for ongoing photography project')], [1.75,1.4,3.25],9.2)

section_title('1. Finance partner and loan terms','The concept currently proposes a US$3,500 revolving loan pool, loans secured by up to 100 kg of dry maize, and a proposed term of up to six months. These are draft design parameters, not an existing offer.')
table(['Information needed','Your response'],[
    ('Provider’s legal name and type',''),
    ('Bank of Ghana authorization / licence category and how verified',''),
    ('Who supplies and holds the US$3,500 principal pool?',''),
    ('Who assesses borrowers, disburses cash, holds loan records and collects repayment?',''),
    ('Proposed loan amount and how it is linked to maize collateral',''),
    ('Interest, all fees, term, due date and cash-repayment method',''),
    ('Default, late-payment, complaints and collateral-loss procedures',''),
    ('Status of a written agreement or term sheet; date expected if pending','')], [3.25,3.15],9.1)

doc.add_page_break()
# Page 2: market route and store
section_title('2. Maize buyer and sale route','The existing sweet-potato and cocoyam offtake agreements do not cover maize. Provide the actual maize buyer route, or mark it pending.')
table(['Information needed','Your response'],[
    ('Buyer / aggregator / market name and location',''),
    ('Buyer contact person and role',''),
    ('Written agreement, letter of interest or other evidence',''),
    ('Maize type, grade, moisture and quality requirements',''),
    ('Expected amount bought per week or harvest and delivery dates',''),
    ('Price-setting method and recent harvest / later-season prices',''),
    ('Payment timing, transport responsibility and rejection rules',''),
    ('Status of discussions and next step if no agreement is signed','')], [3.25,3.15],9.2)

section_title('3. Storage site and custody','The draft pilot assumes 100 farmers may store 100 kg each, or 10 tonnes total. Confirm whether a suitable existing site is available and document permission before calling it secured.')
table(['Information needed','Your response'],[
    ('Site name, address / community and owner or operator',''),
    ('Usable capacity for this pilot and current occupancy',''),
    ('Dryness, ventilation, security, raised pallets and rodent protection',''),
    ('Storage fee, handling fee and who pays',''),
    ('Who has custody of pledged maize and who can authorize release?',''),
    ('Inspection frequency, inventory records and loss / damage process',''),
    ('Written permission, agreement or facility quotation attached?','')], [3.25,3.15],9.2)

doc.add_page_break()
# Page 3: farmer group and economics
section_title('4. Farmers and local need','Confirm who is interested and what they currently use. Do not assume that the Ashanti-region PICS evidence describes Begoro.')
table(['Information needed','Your response'],[
    ('Farmer group / association name and leader',''),
    ('Communities and number of maize farmers in each',''),
    ('Number who have expressed interest in a harvest loan plus PICS',''),
    ('Expected harvest period and typical quantity available to store',''),
    ('Current bags / storage practice and who provides them',''),
    ('Current access to PICS and current price paid, if any',''),
    ('How farmers meet expenses immediately after harvest',''),
    ('Evidence of interest: meeting notes, signed list, letter or survey','')], [3.25,3.15],9.2)

section_title('5. Local prices, loan value and pilot economics','The draft pool is US$3,500 for up to 100 loans. The amount per farmer must be set from local prices, lender affordability rules and the value of maize actually pledged.')
table(['Cost or price','Amount, unit and date','Quote / source attached?'],[
    ('Harvest-time maize price for 50 kg',''),
    ('Expected later-season maize price for 50 kg',''),
    ('PICS bag price, size and supplier',''),
    ('Store charge per 50 kg bag per month',''),
    ('Transport / handling charge per farmer',''),
    ('Lender interest and all fees',''),
    ('Other farmer-paid costs','')], [2.35,2.5,1.55],9.0)
field('What is the proposed cash loan for one farmer, and how many kg of maize secure it?',1)
field('After all costs and loan fees, what net amount does the farmer expect in the base case?',1)
field('What happens to farmer return if prices fall by 49%, repayment is late, or a borrower defaults?',2)
field('How will you measure results against farmers’ usual practice?',1)

doc.add_page_break()
# Page 4: resumes, founder and Gene
section_title('6. One-page CV information','The application packet requires a one-page resume for every team member. Attach existing CVs if available; otherwise fill in the prompts below. Use correct dates and titles.')
section_title('Gideon Adamali Kpodonu',level=2)
p=doc.add_paragraph('Known details to verify: Founder/CEO; data analyst and software engineer; built Grainy Palace Farms’ website; completed GIZ agribusiness courses; championed the Kyebi Zongo mechanized borehole through the Australian High Commission Direct Aid Program. Supporting receipts, certificates and photographs are available.')
p.paragraph_format.space_after=Pt(3)
field('Education, institutions and dates',1)
field('Employment and leadership roles with dates',2)
field('Borehole project dates, role and measurable result, if documented',1)
field('GIZ courses and certificate dates',1)
field('Email / phone to list on CV',1)

section_title('Gene Emmanuel Godson',level=2)
p=doc.add_paragraph('Known details to verify: MPhil Crop Science, University of Ghana; Food Safety Lab Technician; proposed role in maize quality and food-safety checks.')
p.paragraph_format.space_after=Pt(3)
field('MPhil completion year and any other education',1)
field('Current employer and employment dates; prior relevant roles',1)
field('Relevant accomplishments, lab skills and certifications',2)
field('Pilot commitment: hours/days per week, period, and how current work will be managed',1)
field('Email / phone to list on CV',1)

doc.add_page_break()
# Page 5: organization disclosure and attachment checklist
section_title('7. Grainy Palace Farms organization disclosure','The packet asks existing organizations to report activities since launch and current budget / income information in the application form. Use actual figures and the reporting period shown in your records.')
table(['Information needed','Your response'],[
    ('Company registration date and registration number',''),
    ('Date Grainy Palace Farms began operations',''),
    ('Activities completed since launch, with dates and locations',''),
    ('Current reporting period for the financial information',''),
    ('Revenue / income for that period',''),
    ('Operating expenses for that period',''),
    ('Cash balance and other assets / liabilities, if requested',''),
    ('Outside funding received to date, amount, source and date',''),
    ('Current team size and full-time operating period','')], [3.25,3.15],9.2)

section_title('8. Supporting records to gather',level=1)
for item in [
    'Written lender commitment or term sheet, with authorization verified',
    'Maize buyer letter, offer or agreement and quality / payment terms',
    'Storage-site permission and cost quotation',
    'Farmer-group letter, interest list or meeting record',
    'PICS supplier quotation and price records for maize in the pilot markets',
    'One-page CV for Gideon, Gene and Stephanie Amekudzi',
    'Company registration certificate and current activity summary',
    'Current budget / income statement or other records needed for the D-Prize form'
]: check(item)

p=doc.add_paragraph('Important: This worksheet helps prepare accurate application answers. It is not a D-Prize submission document. A proposed plan, estimate or verbal discussion should not be described as a signed agreement or confirmed commitment.')
p.paragraph_format.space_before=Pt(5)
for r in p.runs:r.bold=True;r.font.size=Pt(9.5);r.font.color.rgb=RGBColor.from_string(GREEN)

doc.core_properties.title='Grainy Palace Farms D-Prize Application Information Form'
doc.core_properties.subject='Information needed to finalize the maize post-harvest concept note, team CVs and organization disclosure'
doc.core_properties.author='Grainy Palace Farms'
OUT.parent.mkdir(parents=True,exist_ok=True)
doc.save(OUT)
print(OUT.resolve(),OUT.stat().st_size)
