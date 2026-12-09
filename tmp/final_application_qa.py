from pathlib import Path
from pypdf import PdfReader
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output')
cn=PdfReader(root/'pdf'/'Grainy-Palace-Farms-D-Prize-Post-Harvest-Maize-Concept-Note.pdf')
ct='\n'.join(p.extract_text() or '' for p in cn.pages)
team=PdfReader(root/'pdf'/'Grainy-Palace-Farms-Team-CVs-Combined.pdf')
tt='\n'.join(p.extract_text() or '' for p in team.pages)
steph=PdfReader(root/'pdf'/'Stephanie-Amekudzi-CV.pdf')
st='\n'.join(p.extract_text() or '' for p in steph.pages)
print('concept_pages',len(cn.pages),'role_present','Communications and Community Engagement Officer' in ct,'commitment_present','Committed to the pilot' in ct)
print('combined_cv_pages',len(team.pages),'names',[n in tt for n in ['GIDEON ADAMALI KPODONU','GENE EMMANUEL GODSON','STEPHANIE AMEKUDZI']])
print('stephanie_cv_pages',len(steph.pages),'dates',[x in st for x in ['2020–2023','2024–2025','2023–2024']],'pilot_role','Communications and Community Engagement Officer' in st)
