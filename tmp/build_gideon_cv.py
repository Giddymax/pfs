from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether

ROOT=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
DOCX=ROOT/'output'/'docx'/'Gideon-Adamali-Kpodonu-CV.docx'
PDF=ROOT/'output'/'pdf'/'Gideon-Adamali-Kpodonu-CV.pdf'
GREEN='24563B'; GREEN_HEX='#24563B'; GOLD='#B8892D'; GRAY='595959'

name='GIDEON ADAMALI KPODONU'
headline='AGRIBUSINESS FOUNDER, DATA ANALYST AND SOFTWARE ENGINEER'
contact='Kibi, Eastern Region, Ghana  |  +233 55 231 5639  |  gkpodonu@gmail.com'
profile=('Founder and CEO of Grainy Palace Farms with experience in data analysis, software development, administration and community-led development. Built the company website and completed the Google Data Analytics Professional Certificate, an Excel specialization and agribusiness training through the Agri-Business Facility for Africa.')
experience=[
('Founder and Chief Executive Officer, Grainy Palace Farms', 'Current', [
'Leads an early-stage Ghanaian agribusiness focused on connecting farmers with buyers.',
'Created the company website and leads data analysis and software development for the pilot.'
]),
('Volunteer Project Manager, Australian High Commission Direct Aid Program', 'Kibi, Eastern Region', [
'Championed a borehole and water-supply project for the Zongo community of Kyebi, where river sources had been affected by illegal mining. The completed project included drilling, pump installation, a raised tank platform and a 10,000-litre storage tank.',
'Coordinated hydrogeological analysis and drilling, arranged access for drilling machinery, procured a 10,000-litre tank and materials, and engaged masons, steel benders, carpenters and a plumber to build the raised platform and connect the water system. Engaged residents on water safety, the risks of illegal mining and agriculture as a sustainable livelihood option. The acquittal report confirms project completion and potable water access for community members and non-teaching staff at Isaac and Erica Preparatory School.'
]),
('Secretary, New Supreme Ventures', 'Dec 2022–Feb 2024', []),
('Administrator, IKERICO Basic School', 'Feb 2020–Jun 2022', [])
]
training=[
'Google Data Analytics Professional Certificate, Coursera, Dec 2022.',
'Everyday Excel Specialization, University of Colorado Boulder through Coursera, May 2023; includes three courses and a projects capstone.',
'Agribusiness Growth Challenge, Agri-Business Facility for Africa’s Agri-Business e-Academy, implemented by GIZ, Nov 2026: Business Model Canvas for Agribusiness; Climate Smart Agribusiness: Adaptation; Creating an Investment-Ready Agribusiness (AgriCanvas).',
'Additional Agribusiness e-Academy certificates: Climate Smart Agribusiness: Adaptation, Sep 2025; Creating an Investment-Ready Agribusiness, Sep 2025.'
]
skills='Excel and VBA, SQL, R, Power BI data visualization, data cleaning and analysis, website development, administration, community engagement and farmer-to-market coordination.'

# DOCX authoring
D=Document(); sec=D.sections[0]
sec.page_width=Inches(8.5); sec.page_height=Inches(11)
sec.top_margin=Inches(.52); sec.bottom_margin=Inches(.52); sec.left_margin=Inches(.62); sec.right_margin=Inches(.62)
normal=D.styles['Normal']; normal.font.name='Times New Roman'; normal.font.size=Pt(10.7); normal.font.color.rgb=RGBColor(25,25,25)
normal.paragraph_format.space_after=Pt(2.5); normal.paragraph_format.line_spacing=1.0
for sname in ['Title','Heading 1','Heading 2']:
    st=D.styles[sname]; st.font.name='Times New Roman'; st.font.color.rgb=RGBColor.from_string(GREEN)

def add_run(p,txt,bold=False,size=None,color=None,italic=False):
    r=p.add_run(txt); r.bold=bold; r.italic=italic; r.font.name='Times New Roman'
    if size: r.font.size=Pt(size)
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return r

def heading(txt):
    p=D.add_paragraph(); p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(1.5); p.paragraph_format.keep_with_next=True
    add_run(p,txt.upper(),True,10.2,GREEN)
    return p

p=D.add_paragraph(); p.paragraph_format.space_after=Pt(0); add_run(p,name,True,23,GREEN)
p=D.add_paragraph(); p.paragraph_format.space_after=Pt(1); add_run(p,headline,True,10.0,'333333')
p=D.add_paragraph(); p.paragraph_format.space_after=Pt(3); add_run(p,contact,False,9.8,GRAY)
p=D.add_paragraph(); p.paragraph_format.space_after=Pt(3)
pPr=p._p.get_or_add_pPr(); borders=OxmlElement('w:pBdr'); bottom=OxmlElement('w:bottom'); bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'10'); bottom.set(qn('w:space'),'1'); bottom.set(qn('w:color'),GREEN); borders.append(bottom); pPr.append(borders)
heading('Profile')
p=D.add_paragraph(profile); p.paragraph_format.space_after=Pt(2)
heading('Relevant experience and leadership')
for title,loc,bullets in experience:
    p=D.add_paragraph(); p.paragraph_format.space_before=Pt(1); p.paragraph_format.space_after=Pt(0); p.paragraph_format.keep_with_next=bool(bullets)
    add_run(p,title,True,10.4)
    add_run(p,'  |  '+loc,False,9.6,GRAY)
    for item in bullets:
        q=D.add_paragraph(style='List Bullet'); q.paragraph_format.left_indent=Inches(.18); q.paragraph_format.first_line_indent=Inches(-.12); q.paragraph_format.space_after=Pt(1); q.paragraph_format.line_spacing=1.0
        q.add_run(item)
heading('Education')
p=D.add_paragraph(); p.paragraph_format.space_after=Pt(1); add_run(p,'West African Senior School Certificate Examination (WASSCE), General Science',True); add_run(p,', Presbyterian Boys Senior High School, Legon, Accra, 2007–2011.')
heading('Professional training and certificates')
for item in training:
    q=D.add_paragraph(style='List Bullet'); q.paragraph_format.left_indent=Inches(.18); q.paragraph_format.first_line_indent=Inches(-.12); q.paragraph_format.space_after=Pt(1); q.paragraph_format.line_spacing=1.0; q.add_run(item)
heading('Skills')
p=D.add_paragraph(skills); p.paragraph_format.space_after=Pt(2)
heading('Pilot commitment')
p=D.add_paragraph('Available full-time during the pilot, with responsibility for data analysis and website development.'); p.paragraph_format.space_after=Pt(0)
D.core_properties.title='Gideon Adamali Kpodonu CV'
D.core_properties.subject='One-page founder CV for Grainy Palace Farms'
D.core_properties.author='Gideon Adamali Kpodonu'
DOCX.parent.mkdir(parents=True,exist_ok=True); D.save(DOCX)

# Matching PDF, built for visual quality control and convenient sharing
styles=getSampleStyleSheet()
name_style=ParagraphStyle('cvName',parent=styles['Normal'],fontName='Times-Bold',fontSize=23,leading=25,textColor=colors.HexColor(GREEN_HEX),spaceAfter=0)
head_style=ParagraphStyle('cvHead',parent=styles['Normal'],fontName='Times-Bold',fontSize=9.4,leading=11,textColor=colors.HexColor('#333333'),spaceAfter=2)
contact_style=ParagraphStyle('cvContact',parent=styles['Normal'],fontName='Times-Roman',fontSize=10,leading=11.6,textColor=colors.HexColor('#595959'),spaceAfter=3)
body_style=ParagraphStyle('cvBody',parent=styles['Normal'],fontName='Times-Roman',fontSize=10.6,leading=12.8,spaceAfter=2.5,textColor=colors.HexColor('#191919'))
sec_style=ParagraphStyle('cvSection',parent=styles['Normal'],fontName='Times-Bold',fontSize=10.5,leading=12.3,textColor=colors.HexColor(GREEN_HEX),spaceBefore=5,spaceAfter=2.5,keepWithNext=True)
role_style=ParagraphStyle('cvRole',parent=body_style,fontName='Times-Bold',fontSize=10.7,leading=12.5,spaceBefore=3,spaceAfter=1,keepWithNext=True)
bullet_style=ParagraphStyle('cvBullet',parent=body_style,leftIndent=10,firstLineIndent=-7,bulletIndent=1,spaceAfter=1)
story=[Paragraph(name,name_style),Paragraph(headline,head_style),Paragraph(contact,contact_style),HRFlowable(width='100%',thickness=1.4,color=colors.HexColor(GREEN_HEX),spaceBefore=1,spaceAfter=2),Paragraph('PROFILE',sec_style),Paragraph(profile,body_style),Paragraph('RELEVANT EXPERIENCE AND LEADERSHIP',sec_style)]
for title,loc,bullets in experience:
    story.append(Paragraph(f'{title} <font name="Times-Roman" color="#595959">| {loc}</font>',role_style))
    for item in bullets: story.append(Paragraph(item,bullet_style,bulletText='•'))
story.extend([Paragraph('EDUCATION',sec_style),Paragraph('<b>West African Senior School Certificate Examination (WASSCE), General Science</b>, Presbyterian Boys Senior High School, Legon, Accra, 2007–2011.',body_style),Paragraph('PROFESSIONAL TRAINING AND CERTIFICATES',sec_style)])
for item in training: story.append(Paragraph(item,bullet_style,bulletText='•'))
story.extend([Paragraph('SKILLS',sec_style),Paragraph(skills,body_style),Paragraph('PILOT COMMITMENT',sec_style),Paragraph('Available full-time during the pilot, with responsibility for data analysis and website development.',body_style)])
pdf=SimpleDocTemplate(str(PDF),pagesize=letter,rightMargin=.62*inch,leftMargin=.62*inch,topMargin=.48*inch,bottomMargin=.48*inch,title='Gideon Adamali Kpodonu CV',author='Gideon Adamali Kpodonu')
pdf.build(story)
print(DOCX)
print(PDF)


