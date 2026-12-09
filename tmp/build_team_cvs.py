from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

OUT = Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Team-CVs-Draft.docx')
GREEN = '24563B'
GRAY = '666666'
PALE = 'F2F5F2'

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.62)
sec.bottom_margin = Inches(0.62)
sec.left_margin = Inches(0.78)
sec.right_margin = Inches(0.78)

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor(0,0,0)
normal.paragraph_format.space_after = Pt(3)
normal.paragraph_format.line_spacing = 1.0
for style_name in ['Title','Heading 1','Heading 2']:
    st = styles[style_name]
    st.font.name = 'Times New Roman'
    st.font.color.rgb = RGBColor.from_string(GREEN)
styles['Title'].font.size = Pt(18)
styles['Title'].font.bold = True
styles['Title'].paragraph_format.space_after = Pt(1)
styles['Heading 2'].font.size = Pt(11)
styles['Heading 2'].font.bold = True
styles['Heading 2'].paragraph_format.space_before = Pt(4)
styles['Heading 2'].paragraph_format.space_after = Pt(1)


def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tcPr.append(shd)

def add_label_text(label, value, paragraph=None):
    p = paragraph or doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(label)
    r.bold = True
    p.add_run(value)
    return p

def add_section(title, body=None, bullets=None):
    p = doc.add_paragraph(style='Heading 2')
    p.add_run(title.upper())
    if body:
        q = doc.add_paragraph(body)
        q.paragraph_format.keep_together = True
    for item in (bullets or []):
        q = doc.add_paragraph(style='List Bullet')
        q.paragraph_format.left_indent = Inches(0.18)
        q.paragraph_format.first_line_indent = Inches(-0.12)
        q.paragraph_format.space_after = Pt(1)
        q.paragraph_format.line_spacing = 1.0
        q.add_run(item)

def add_missing_note(text):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    cell = t.cell(0,0)
    set_cell_shading(cell, PALE)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor.from_string(GRAY)

def add_cv(name, role, contacts, profile, sections, commitment, missing=None):
    if len(doc.paragraphs) or len(doc.tables):
        doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(name.upper())
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(19)
    r.font.color.rgb = RGBColor.from_string(GREEN)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(role)
    r.bold = True
    r.font.size = Pt(11)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(contacts)
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor.from_string(GRAY)
    add_section('Professional profile', profile)
    for entry in sections:
        heading, body = entry[0], entry[1]
        bullets = entry[2] if len(entry) > 2 else None
        add_section(heading, body, bullets)
    add_section('Pilot commitment', commitment)
    if missing:
        add_missing_note(missing)

add_cv(
    'Gideon Adamali Kpodonu',
    'Founder and Chief Executive Officer | Data Analyst | Software Engineer',
    'Contact details: add verified phone and email',
    'Founder of Grainy Palace Farms with experience in data analysis, software engineering, community engagement and sustainability initiatives. He created the Grainy Palace Farms website and has completed agribusiness courses with GIZ.',
    [
        ('Relevant experience', None, [
            'Advocated for a fully mechanized borehole for the Zongo community of Kyebi in Ghana’s Eastern Region through the Australian High Commission Direct Aid Program. The project responded to difficulties accessing potable water after river contamination associated with illegal mining.',
            'Engaged community members on the health and environmental risks of illegal mining and discussed agriculture as a more sustainable livelihood option. Project evidence includes receipts, certificates and photographs.',
            'Built market connections and obtained offtake agreements for farmers producing sweet potato and cocoyam. These agreements relate to those crops; a maize buyer for the proposed pilot remains to be confirmed.',
            'Created the Grainy Palace Farms website and brings data analysis and software development skills to the organization.'
        ]),
        ('Training', 'Completed GIZ agribusiness courses; course titles and dates to be added from certificates.')
    ],
    'Full-time during the pilot, leading analysis and website development alongside the Founder/CEO responsibilities.',
    'Before submission, add verified contact details, formal education (if applicable), GIZ course titles and dates, and exact dates/role for the DAP borehole project.'
)

add_cv(
    'Gene Emmanuel Godson',
    'Food Safety Lab Technician | MPhil Crop Science',
    'Ghana | +233 242 825 520 / +233 203 552 002 | geneemmanuel1@gmail.com | linkedin.com/in/emmanuel-godson-gene-mphil-117a04123',
    'Crop scientist with an MPhil in Crop Science from the University of Ghana and research experience in postharvest science, stored-product pests, laboratory investigations and agricultural quality practices. His background includes laboratory research, field data collection, quality-control exposure and farmer training.',
    [
        ('Education', None, [
            'MPhil in Crop Science, University of Ghana, 2023–2025',
            'Certificate in Global Management, Utsunomiya University, 2024',
            'Bachelor of Education, University of Cape Coast, 2012–2015',
            'Diploma in Basic Education, St. Francis College of Education, 2007–2010'
        ]),
        ('Relevant experience', None, [
            'Research: prepared botanical samples and extracts, conducted insect bioassays, collected and analyzed experimental data, and documented findings on stored-product pest management.',
            'COCOBOD Cocoa Health and Extension Division intern, Hohoe, February–March 2024: gained exposure to cocoa storage, handling, quality control and farmer/stakeholder training.',
            'COCOBOD Monitoring, Evaluation, Learning and Communication intern, Accra, September–October 2024: supported reporting, agricultural input inspection activities and monitoring of farm programmes.'
        ]),
        ('Selected publication', '“Insecticidal Effect of Citrus Aurantifolia and Senna Spectabilis Leaf Powder and Methanol Extracts Against Two Major Storage Pests of Maize.” Global Research in Environment and Sustainability, 4(04), 2026. DOI: 10.63002/gres.404.1540.')
    ],
    'Pilot availability has not been confirmed. The immediate-start statement in the supplied World Vegetable Center job application refers to that job application and is not treated as a Grainy Palace Farms commitment.',
    None
)

# Keep paragraphs readable and prevent headings from being stranded.
for p in doc.paragraphs:
    if p.style.name == 'Heading 2':
        p.paragraph_format.keep_with_next = True

props = doc.core_properties
props.title = 'Grainy Palace Farms Team CVs'
props.subject = 'One-page team CV drafts for D-Prize application preparation'
props.author = 'Grainy Palace Farms'
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print(OUT)


