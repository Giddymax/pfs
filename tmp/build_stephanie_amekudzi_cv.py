from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,HRFlowable

root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
OUT=root/'output'/'docx'/'Stephanie-Amekudzi-CV.docx'
PDF=root/'output'/'pdf'/'Stephanie-Amekudzi-CV.pdf'
GREEN='24563B'; GRAY='595959'
name='STEPHANIE AMEKUDZI'
title='COMMUNICATIONS, CONTENT CREATION AND COMMUNITY ENGAGEMENT'
contact='+233 54 540 7634  |  amekudzistephanie@gmail.com  |  Accra, Ghana'
profile=('Communications and content professional with experience in writing, messaging, teaching and community engagement. Develops clear content and communication materials for organizational and social-impact work, and brings experience engaging with community safety and youth-focused issues.')
experiences=[
('Head of Communications / Content Creation','Global World Citizens','2020–2023',[
'Led communication and content-creation activities and developed written material to explain the organization’s work.',
'Worked on messaging and communication plans, public engagement and social-impact communication.'
]),
('Community Police / DOVVSU','Ghana Police Service','2024–2025',[
'Participates in community policing activities and engages with community members.',
'Gained experience around community safety, domestic violence and victim-support issues.'
]),
('Teacher','IKERICO Basic School','2023–2024',[
'Supported children’s learning and development, explained lessons and helped learners understand different subjects.'
]),
('Writing and Content Development','Freelance / Independent Projects','',[
'Developed website and digital content, supported startup messaging, and researched and communicated ideas in accessible language.'
])]
education=[
('O’Reilly Senior High School','Senior High School Certificate'),
('Creative Writing Academy','Creative Writing')]
skills='Communication and interpersonal skills, creative and professional writing, content creation, communication strategy and messaging, research, teaching and presentation, community engagement, storytelling and idea development.'
training='Creative Writing and Police Assistant'
project=('Youth Thinking and Behaviour Photography Project, ongoing. Participates in a photography project exploring young people’s thinking, behaviour and experiences.')

# Editable CV
D=Document(); sec=D.sections[0]; sec.page_width=Inches(8.5); sec.page_height=Inches(11)
sec.top_margin=Inches(.55); sec.bottom_margin=Inches(.55); sec.left_margin=Inches(.68); sec.right_margin=Inches(.68)
normal=D.styles['Normal']; normal.font.name='Times New Roman'; normal.font.size=Pt(11.1); normal.font.color.rgb=RGBColor(25,25,25)
normal.paragraph_format.space_after=Pt(2); normal.paragraph_format.line_spacing=1.0

def addrun(p,text,bold=False,size=10.2,color=None,italic=False):
    r=p.add_run(text);r.bold=bold;r.italic=italic;r.font.name='Times New Roman';r.font.size=Pt(size)
    if color:r.font.color.rgb=RGBColor.from_string(color)
    return r

def section_head(text):
    p=D.add_paragraph();p.paragraph_format.space_before=Pt(4);p.paragraph_format.space_after=Pt(1.5);p.paragraph_format.keep_with_next=True
    addrun(p,text.upper(),True,11,GREEN)

def bullet(text):
    p=D.add_paragraph(style='List Bullet');p.paragraph_format.left_indent=Inches(.19);p.paragraph_format.first_line_indent=Inches(-.12);p.paragraph_format.space_after=Pt(1);p.paragraph_format.line_spacing=1.0
    for r in p.runs: r.font.name='Times New Roman';r.font.size=Pt(11.1)
    p.add_run(text)
    return p

p=D.add_paragraph();p.paragraph_format.space_after=Pt(0);addrun(p,name,True,22,GREEN)
p=D.add_paragraph();p.paragraph_format.space_after=Pt(1);addrun(p,title,True,10.0,'333333')
p=D.add_paragraph();p.paragraph_format.space_after=Pt(3);addrun(p,contact,False,10.0,GRAY)
p=D.add_paragraph();p.paragraph_format.space_after=Pt(2)
pPr=p._p.get_or_add_pPr();borders=OxmlElement('w:pBdr');bottom=OxmlElement('w:bottom');bottom.set(qn('w:val'),'single');bottom.set(qn('w:sz'),'10');bottom.set(qn('w:space'),'1');bottom.set(qn('w:color'),GREEN);borders.append(bottom);pPr.append(borders)
section_head('Professional profile');p=D.add_paragraph(profile);p.paragraph_format.space_after=Pt(2)
section_head('Work experience')
for role,org,period,items in experiences:
    p=D.add_paragraph();p.paragraph_format.space_before=Pt(2);p.paragraph_format.space_after=Pt(0);p.paragraph_format.keep_with_next=True
    addrun(p,role,True,11.1)
    suffix=org+('  |  '+period if period else '')
    addrun(p,'  |  '+suffix,False,10.0,GRAY)
    for item in items: bullet(item)
section_head('Education')
for school,qualification in education:
    p=D.add_paragraph();p.paragraph_format.space_after=Pt(1);addrun(p,school,True,10.2);addrun(p,' — '+qualification)
section_head('Skills');p=D.add_paragraph(skills);p.paragraph_format.space_after=Pt(2)
section_head('Training and certificates');p=D.add_paragraph(training);p.paragraph_format.space_after=Pt(2)
section_head('Volunteer experience and projects');p=D.add_paragraph(project);p.paragraph_format.space_after=Pt(1)
section_head('Proposed Grainy Palace Farms pilot role');p=D.add_paragraph('Communications and Community Engagement Officer. Committed to the pilot; weekly time allocation to be confirmed.');p.paragraph_format.space_after=Pt(0)
D.core_properties.title='Stephanie Amekudzi Curriculum Vitae'
D.core_properties.author='Stephanie Amekudzi'
D.core_properties.subject='Communications and community engagement CV'
OUT.parent.mkdir(parents=True,exist_ok=True);D.save(OUT)

# Matching PDF for visual inspection
styles=getSampleStyleSheet()
name_s=ParagraphStyle('name',parent=styles['Normal'],fontName='Times-Bold',fontSize=23,leading=25,textColor=colors.HexColor('#'+GREEN),spaceAfter=0)
title_s=ParagraphStyle('title',parent=styles['Normal'],fontName='Times-Bold',fontSize=10,leading=12,textColor=colors.HexColor('#333333'),spaceAfter=2)
contact_s=ParagraphStyle('contact',parent=styles['Normal'],fontName='Times-Roman',fontSize=9.8,leading=11.5,textColor=colors.HexColor('#'+GRAY),spaceAfter=3)
body_s=ParagraphStyle('body',parent=styles['Normal'],fontName='Times-Roman',fontSize=11,leading=13.2,spaceAfter=2.5,textColor=colors.HexColor('#191919'))
head_s=ParagraphStyle('head',parent=styles['Normal'],fontName='Times-Bold',fontSize=10.8,leading=13,textColor=colors.HexColor('#'+GREEN),spaceBefore=4,spaceAfter=1.5,keepWithNext=True)
role_s=ParagraphStyle('role',parent=body_s,fontName='Times-Bold',fontSize=11,leading=13,spaceBefore=2.5,spaceAfter=1,keepWithNext=True)
bullet_s=ParagraphStyle('bullet',parent=body_s,leftIndent=11,firstLineIndent=-8,spaceAfter=1)
story=[Paragraph(name,name_s),Paragraph(title,title_s),Paragraph(contact,contact_s),HRFlowable(width='100%',thickness=1.3,color=colors.HexColor('#'+GREEN),spaceBefore=1,spaceAfter=2),Paragraph('PROFESSIONAL PROFILE',head_s),Paragraph(profile,body_s),Paragraph('WORK EXPERIENCE',head_s)]
for role,org,period,items in experiences:
    line=f'{role} <font name="Times-Roman" color="#{GRAY}">| {org}'+(f' | {period}' if period else '')+'</font>'
    story.append(Paragraph(line,role_s))
    for item in items: story.append(Paragraph(item,bullet_s,bulletText='•'))
story.append(Paragraph('EDUCATION',head_s))
for school,qualification in education: story.append(Paragraph(f'<b>{school}</b> — {qualification}',body_s))
story.extend([Paragraph('SKILLS',head_s),Paragraph(skills,body_s),Paragraph('TRAINING AND CERTIFICATES',head_s),Paragraph(training,body_s),Paragraph('VOLUNTEER EXPERIENCE AND PROJECTS',head_s),Paragraph(project,body_s),Paragraph('PROPOSED GRAINY PALACE FARMS PILOT ROLE',head_s),Paragraph('Communications and Community Engagement Officer. Committed to the pilot; weekly time allocation to be confirmed.',body_s)])
SimpleDocTemplate(str(PDF),pagesize=letter,leftMargin=.68*inch,rightMargin=.68*inch,topMargin=.48*inch,bottomMargin=.48*inch,title='Stephanie Amekudzi CV',author='Stephanie Amekudzi').build(story)
print(OUT);print(PDF)
