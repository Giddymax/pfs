from copy import deepcopy
from pathlib import Path
from docx import Document
from docx.shared import Pt,RGBColor
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
base=Document(root/'tmp'/'team_cv_base.docx')
newcv=Document(root/'tmp'/'stephanie_cv_copy.docx')
base.add_page_break()
for el in list(newcv._element.body):
    if el.tag.endswith('}sectPr'): continue
    base._element.body.insert_element_before(deepcopy(el),'w:sectPr')
base.core_properties.title='Grainy Palace Farms Team CVs'
base.core_properties.subject='Team CVs for Gideon Adamali Kpodonu, Gene Emmanuel Godson and Stephanie Amekudzi'
out=root/'output'/'docx'/'Grainy-Palace-Farms-Team-CVs-Gideon-Gene-Stephanie-Amekudzi.docx'
base.save(out)
check=Document(out)
text='\n'.join(p.text for p in check.paragraphs)+'\n'+'\n'.join(c.text for t in check.tables for row in t.rows for c in row.cells)
for n in ['GIDEON ADAMALI KPODONU','GENE EMMANUEL GODSON','STEPHANIE AMEKUDZI']:
    assert n in text,n
for n in ['JEFFREY NKANSAH DAMPARE','STEPHANIE EMEFA']:
    assert n not in text,n
print(out,'pages_expected=3','paragraphs',len(check.paragraphs),'tables',len(check.tables),'explicit_breaks',sum(bool(p._p.xpath('.//w:br[@w:type="page"]')) for p in check.paragraphs))
