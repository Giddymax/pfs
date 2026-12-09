from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,HRFlowable
from pypdf import PdfReader,PdfWriter
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
out=root/'output'/'pdf'/'Gene-Emmanuel-Godson-CV.pdf'
GREEN='#24563B';GRAY='#595959'
name='GENE EMMANUEL GODSON'
role='FOOD SAFETY LAB TECHNICIAN  |  MPhil CROP SCIENCE'
contact='+233 242 825 520 / +233 203 552 002  |  geneemmanuel1@gmail.com  |  Ghana'
profile=('Crop scientist with an MPhil in Crop Science from the University of Ghana and research experience in postharvest science, stored-product pests and laboratory investigations. Brings exposure to agricultural quality control, field information, farm inspections and farmer training through COCOBOD internships.')
styles=getSampleStyleSheet()
name_s=ParagraphStyle('name',parent=styles['Normal'],fontName='Times-Bold',fontSize=23,leading=25,textColor=colors.HexColor(GREEN),spaceAfter=0)
role_s=ParagraphStyle('role',parent=styles['Normal'],fontName='Times-Bold',fontSize=9.8,leading=12,textColor=colors.HexColor('#333333'),spaceAfter=2)
contact_s=ParagraphStyle('contact',parent=styles['Normal'],fontName='Times-Roman',fontSize=9.4,leading=11.2,textColor=colors.HexColor(GRAY),spaceAfter=3)
body=ParagraphStyle('body',parent=styles['Normal'],fontName='Times-Roman',fontSize=10.2,leading=12.3,spaceAfter=2,textColor=colors.HexColor('#191919'))
heading=ParagraphStyle('heading',parent=styles['Normal'],fontName='Times-Bold',fontSize=10.2,leading=12,textColor=colors.HexColor(GREEN),spaceBefore=4,spaceAfter=1.5,keepWithNext=True)
entry=ParagraphStyle('entry',parent=body,fontName='Times-Bold',spaceBefore=2,spaceAfter=0,keepWithNext=True)
bullet=ParagraphStyle('bullet',parent=body,leftIndent=11,firstLineIndent=-8,spaceAfter=1)
story=[Paragraph(name,name_s),Paragraph(role,role_s),Paragraph(contact,contact_s),HRFlowable(width='100%',thickness=1.3,color=colors.HexColor(GREEN),spaceBefore=1,spaceAfter=2),Paragraph('PROFILE',heading),Paragraph(profile,body),Paragraph('EDUCATION',heading)]
for item in [
'<b>MPhil in Crop Science</b>, University of Ghana, 2023–2025.',
'<b>Certificate in Global Management</b>, Utsunomiya University, 2024.',
'<b>Bachelor of Education</b>, University of Cape Coast, 2012–2015.',
'<b>Diploma in Basic Education</b>, St. Francis College of Education, 2007–2010.'
]: story.append(Paragraph(item,body))
story.append(Paragraph('RESEARCH AND EXPERIENCE',heading))
story.append(Paragraph('MPhil Research, University of Ghana',entry))
story.append(Paragraph('Prepared botanical samples and extracts, conducted stored-product insect bioassays, collected and analyzed experimental data, and documented findings on pest management.',bullet,bulletText='•'))
story.append(Paragraph('Intern, Cocoa Health and Extension Division, COCOBOD, Hohoe, Feb–Mar 2024',entry))
story.append(Paragraph('Gained practical exposure to cocoa storage, handling, quality-control activities and farmer/stakeholder training.',bullet,bulletText='•'))
story.append(Paragraph('Intern, Monitoring, Evaluation, Learning and Communication, COCOBOD, Accra, Sep–Oct 2024',entry))
story.append(Paragraph('Supported reporting and observed agricultural input inspection and monitoring of farm programmes.',bullet,bulletText='•'))
story.append(Paragraph('SELECTED PUBLICATION',heading))
story.append(Paragraph('“Insecticidal Effect of Citrus Aurantifolia and Senna Spectabilis Leaf Powder and Methanol Extracts Against Two Major Storage Pests of Maize.” <i>Global Research in Environment and Sustainability</i>, 4(04), 2026. DOI: 10.63002/gres.404.1540.',body))
story.append(Paragraph('PILOT ROLE AND AVAILABILITY',heading))
story.append(Paragraph('Food safety and crop-quality checks, postharvest handling guidance and lot records. Pilot availability is to be confirmed.',body))
SimpleDocTemplate(str(out),pagesize=letter,leftMargin=.68*inch,rightMargin=.68*inch,topMargin=.48*inch,bottomMargin=.48*inch,title='Gene Emmanuel Godson CV',author='Gene Emmanuel Godson').build(story)
# Merge the three one-page CV PDFs in team order.
merged=root/'output'/'pdf'/'Grainy-Palace-Farms-Team-CVs-Combined.pdf'
writer=PdfWriter()
for f in [root/'output'/'pdf'/'Gideon-Adamali-Kpodonu-CV.pdf',out,root/'output'/'pdf'/'Stephanie-Amekudzi-CV.pdf']:
    reader=PdfReader(str(f))
    if len(reader.pages)!=1: raise RuntimeError(f'{f.name} must be one page; got {len(reader.pages)}')
    writer.append(str(f))
with merged.open('wb') as fp: writer.write(fp)
print(out);print(merged)
