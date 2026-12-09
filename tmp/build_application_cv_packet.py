from copy import deepcopy
from pathlib import Path
from docx import Document
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
base=Document(root/'tmp'/'team_cv_base.docx')
cv=Document(root/'tmp'/'stephanie_cv_copy.docx')
base.add_page_break()
for el in list(cv._element.body):
    if el.tag.endswith('}sectPr'): continue
    base._element.body.insert_element_before(deepcopy(el),'w:sectPr')
base.core_properties.title='Grainy Palace Farms Application Team CVs'
base.core_properties.subject='Three one-page CVs for Gideon Adamali Kpodonu, Gene Emmanuel Godson and Stephanie Amekudzi'
out=root/'output'/'docx'/'Grainy-Palace-Farms-Application-Team-CVs.docx'
base.save(out)
d=Document(out); txt='\n'.join(p.text for p in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
for term in ['GIDEON ADAMALI KPODONU','GENE EMMANUEL GODSON','STEPHANIE AMEKUDZI','2020–2023','2024–2025','2023–2024','Communications and Community Engagement Officer','Committed to the pilot']:
    assert term in txt,term
for term in ['JEFFREY NKANSAH DAMPARE','STEPHANIE EMEFA','Confirm Gene’s pilot availability']:
    assert term not in txt,term
print(out,'paragraphs',len(d.paragraphs),'tables',len(d.tables),'manual page breaks',sum(bool(p._p.xpath('.//w:br[@w:type="page"]')) for p in d.paragraphs))
