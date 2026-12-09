from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from zipfile import ZipFile,ZIP_DEFLATED
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs'); out=root/'output'/'application'; internal=out/'03_Internal_Preparation'
# remove the unverified Word checklist; replace with a rendered PDF
word=internal/'Application Readiness Checklist.docx'
if word.exists(): word.unlink()
pdf=internal/'Application Readiness Checklist.pdf'
styles=getSampleStyleSheet(); styles.add(ParagraphStyle(name='GreenTitle',parent=styles['Title'],textColor=colors.HexColor('#1f5235'),fontName='Helvetica-Bold',fontSize=18,leading=22,spaceAfter=6,alignment=TA_LEFT)); styles.add(ParagraphStyle(name='HeadGreen',parent=styles['Heading2'],textColor=colors.HexColor('#1f5235'),fontName='Helvetica-Bold',fontSize=12,leading=15,spaceBefore=8,spaceAfter=4)); styles.add(ParagraphStyle(name='SmallBody',parent=styles['BodyText'],fontName='Helvetica',fontSize=9.4,leading=12,spaceAfter=4))
story=[Paragraph('D-Prize Round 1 | Application readiness',styles['GreenTitle']),Paragraph('Grainy Palace Farms | Maize post-harvest support',styles['Heading2']),Paragraph('Preparation checklist only. The submission folder contains only the concept note and team CVs. Do not upload this checklist or other unrequested records.',styles['SmallBody']),Paragraph('Prepared files',styles['HeadGreen'])]
story.append(ListFlowable([ListItem(Paragraph('Two-page concept note for the Agriculture Post-Harvest Support challenge.',styles['SmallBody'])),ListItem(Paragraph('Three team resumes, one page per person, in a combined PDF; individual one-page PDFs are also supplied as an alternative.',styles['SmallBody']))],bulletType='bullet',leftIndent=16))
story.append(Paragraph('Confirm before submission',styles['HeadGreen']))
items=[('Extension registration','The packet deadline is 6 December 2026 at 23:59 Pacific Time, and the extension is limited to people who registered. Confirm that Grainy Palace Farms registered and that the form remains open.'),('Existing-organization eligibility','Disclose the actual launch date, activities since launch, current budget/income, and outside funding in the online form. Confirm the venture meets D-Prize limits and its focus fits distribution of the proven intervention.'),('Team availability','Gideon: full-time if selected, including analysis and website development. Stephanie: committed; confirm weekly time allocation. Gene: confirm pilot availability and how it will be coordinated with his food-safety laboratory role.'),('Delivery partners and cohort','Secure or clearly explain how you will secure an authorized finance partner, maize buyer route, suitable storage site with written custody arrangements, and 100-farmer cohort.'),('Pilot economics','Validate lender fees, bag and storage quotations, local maize prices, loan size and collateral value, farmer net return, default/late-payment downside, and the US$19,800 budget. Clearly label estimates.'),('Submission rules','Submit through the online form in English. Use only requested materials. The application cannot be edited after submission. Keep the concept note at two pages and each CV at one page.')]
story.append(ListFlowable([ListItem(Paragraph(f'<b>{h}:</b> {d}',styles['SmallBody'])) for h,d in items],bulletType='1',leftIndent=20))
story.append(Paragraph('Important limits in the current concept note',styles['HeadGreen']))
story.append(ListFlowable([ListItem(Paragraph(t,styles['SmallBody'])) for t in ['Existing sweet-potato and cocoyam offtake relationships do not establish a maize buyer.','The proposed finance partner, store, buyer route and farmer cohort are not represented as secured.','The pilot budget and loan terms are planning assumptions and require local quotations and affordability checks.']],bulletType='bullet',leftIndent=16))
story.append(Paragraph('The application packet and official D-Prize FAQ govern submission requirements. The applicant must provide accurate organization disclosures and confirm all current facts before submitting.',styles['SmallBody']))
SimpleDocTemplate(str(pdf),pagesize=letter,rightMargin=.7*inch,leftMargin=.7*inch,topMargin=.6*inch,bottomMargin=.6*inch,title='D-Prize Application Readiness Checklist').build(story)
zip_path=root/'output'/'Grainy-Palace-Farms-D-Prize-Application-Files.zip'
with ZipFile(zip_path,'w',ZIP_DEFLATED) as z:
 for f in out.rglob('*'):
  if f.is_file(): z.write(f,f.relative_to(out.parent))
print(pdf,pdf.stat().st_size,zip_path.stat().st_size)
