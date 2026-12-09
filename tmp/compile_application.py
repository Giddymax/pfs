from pathlib import Path
from shutil import copy2
from zipfile import ZipFile, ZIP_DEFLATED
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
out=root/'output'/'application'
submission=out/'01_Submission'
individual=out/'02_Individual_CVs_Optional'
internal=out/'03_Internal_Preparation'
for d in (submission,individual,internal): d.mkdir(parents=True,exist_ok=True)
pdf=root/'output'/'pdf'
files={
 'Concept Note - Maize Post-Harvest Support.pdf':pdf/'Grainy-Palace-Farms-D-Prize-Post-Harvest-Maize-Concept-Note.pdf',
 'Team CVs - Combined.pdf':pdf/'Grainy-Palace-Farms-Team-CVs-Combined.pdf',
}
for name,src in files.items(): copy2(src,submission/name)
for name in ['Gideon-Adamali-Kpodonu-CV.pdf','Gene-Emmanuel-Godson-CV.pdf','Stephanie-Amekudzi-CV.pdf']:
 copy2(pdf/name,individual/name)
# Internal readiness checklist
D=Document(); sec=D.sections[0]; sec.top_margin=Inches(.65);sec.bottom_margin=Inches(.65);sec.left_margin=Inches(.8);sec.right_margin=Inches(.8)
styles=D.styles
styles['Normal'].font.name='Aptos';styles['Normal'].font.size=Pt(10)
styles['Title'].font.name='Aptos Display';styles['Title'].font.size=Pt(19);styles['Title'].font.color.rgb=RGBColor(31,82,53)
for sn in ['Heading 1','Heading 2']:
 styles[sn].font.name='Aptos Display';styles[sn].font.color.rgb=RGBColor(31,82,53)
p=D.add_paragraph(style='Title');p.add_run('D-Prize Round 1 | Application readiness')
p=D.add_paragraph('Grainy Palace Farms | Maize post-harvest support')
p.runs[0].bold=True
D.add_paragraph('This checklist is for preparation only. The submission folder contains only the concept note and team CVs. Do not upload this checklist or other unrequested records.')
D.add_heading('Prepared files',level=1)
for x in ['Two-page concept note for the Agriculture Post-Harvest Support challenge.','Three team resumes, one page per person, in a combined PDF; individual one-page PDFs are also supplied as an alternative.']:
 D.add_paragraph(x,style='List Bullet')
D.add_heading('Confirm before submission',level=1)
checks=[
('Extension registration','The packet deadline is 6 December 2026 at 23:59 Pacific Time, and the extension is limited to people who registered. Confirm that Grainy Palace Farms is registered for the extension and that the form remains open.'),
('Existing-organization eligibility','Disclose Grainy Palace Farms’ actual launch date, activities since launch, current budget/income, and outside funding in the online form. Confirm the venture meets the competition’s limits and its focus fits distribution of the proven intervention.'),
('Team availability','Gideon: full-time if selected, including analysis and website development. Stephanie: committed; confirm weekly time allocation. Gene: confirm pilot availability and how it will be coordinated with his food-safety laboratory role.'),
('Delivery partners and cohort','Secure or clearly explain how you will secure an authorized finance partner, maize buyer route, suitable storage site with written custody arrangements, and 100-farmer cohort.'),
('Pilot economics','Validate lender fees, bag and storage quotations, local maize prices, loan size and collateral value, farmer net return, default/late-payment downside, and the US$19,800 budget. Keep estimates clearly identified as estimates.'),
('Submission rules','Submit through the online form in English. Use only requested materials. The application cannot be edited after submission. Keep the concept note at two pages and each CV at one page.')]
for title,desc in checks:
 p=D.add_paragraph(style='List Number');r=p.add_run(title+': ');r.bold=True;p.add_run(desc)
D.add_heading('Important limits in the current concept note',level=1)
for x in ['The existing sweet-potato and cocoyam offtake relationships do not establish a maize buyer.','The proposed finance partner, store, buyer route and farmer cohort are not represented as secured.','The pilot budget and loan terms are planning assumptions and require local quotations and affordability checks.']:
 D.add_paragraph(x,style='List Bullet')
D.add_paragraph('The application packet and official D-Prize FAQ govern submission requirements. The applicant must provide accurate organization disclosures and confirm all current facts before submitting.')
check=internal/'Application Readiness Checklist.docx';D.save(check)
readme=out/'README - file guide.txt'
readme.write_text('D-PRIZE ROUND 1 APPLICATION FILE GUIDE\n\n01_Submission contains the two requested Round 1 materials: the two-page maize concept note and the combined three-page team CV PDF (one page per person).\n\n02_Individual_CVs_Optional contains the same resumes separately in case the application form provides separate CV upload slots. Upload the combined set OR the individual files as the form allows; do not upload duplicate copies.\n\n03_Internal_Preparation contains a readiness checklist. Do not upload it as an extra application document.\n\nThe official application is submitted through D-Prize’s online form. Complete the required existing-organization disclosures in the form. Confirm the extended-deadline registration requirement and outstanding team/partner details before submitting.\n',encoding='utf-8')
zip_path=root/'output'/'Grainy-Palace-Farms-D-Prize-Application-Files.zip'
with ZipFile(zip_path,'w',ZIP_DEFLATED) as z:
 for f in out.rglob('*'):
  if f.is_file(): z.write(f,f.relative_to(out.parent))
print('ZIP',zip_path,zip_path.stat().st_size)
for f in out.rglob('*'):
 if f.is_file(): print(f, f.stat().st_size)
