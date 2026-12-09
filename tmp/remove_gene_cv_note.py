from docx import Document
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\team_cv_edit.docx')
d=Document(p)
needle='Confirm Gene’s pilot availability and add the name of his current food-safety laboratory employer, if appropriate. CV details condensed from his supplied academic CV.'
found=[]
for t in d.tables:
    text=' '.join(c.text for row in t.rows for c in row.cells)
    if needle in text:
        found.append(t)
if len(found)!=1: raise RuntimeError(f'Expected one note table; found {len(found)}')
t=found[0]
t._element.getparent().remove(t._element)
d.save(p)
print('removed note table; remaining tables',len(d.tables))
