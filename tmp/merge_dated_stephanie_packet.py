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
base.core_properties.title='Grainy Palace Farms Team CVs'
base.core_properties.subject='Team CVs for Gideon Adamali Kpodonu, Gene Emmanuel Godson and Stephanie Amekudzi'
tmp=root/'tmp'/'team_cv_merged_new.docx'
base.save(tmp)
d=Document(tmp); text='\n'.join(p.text for p in d.paragraphs)
for term in ['STEPHANIE AMEKUDZI','2020–2023','2024–2025','2023–2024']:
    assert term in text,term
assert 'Confirm Gene’s pilot availability' not in text
for term in ['JEFFREY NKANSAH DAMPARE','STEPHANIE EMEFA']:
    assert term not in text,term
print('verified merged packet:',len(d.paragraphs),'paragraphs,',sum(bool(p._p.xpath('.//w:br[@w:type="page"]')) for p in d.paragraphs),'page breaks')
