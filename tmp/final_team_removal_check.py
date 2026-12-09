from pathlib import Path
from pypdf import PdfReader
from docx import Document
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
needles=['Jeffrey Nkansah Dampare','Jeffrey Nkansah','Stephanie Emefa']
for f in (root/'output'/'pdf').glob('*.pdf'):
    txt='\n'.join(pg.extract_text() or '' for pg in PdfReader(str(f)).pages)
    hits=[n for n in needles if n.lower() in txt.lower()]
    if hits: print('REMAINS in PDF',f.name,hits)
for f in [root/'tmp'/'team_cv_verify.docx',root/'tmp'/'form_verify.docx']:
    d=Document(f); txt='\n'.join(p.text for p in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
    print(f.stem,'old members present?',any(n.lower() in txt.lower() for n in needles),'contains Gideon?', 'gideon adamali kpodonu' in txt.lower(),'contains Gene?', 'gene emmanuel godson' in txt.lower(),'explicit page breaks',sum(bool(p._p.xpath('.//w:br[@w:type="page"]')) for p in d.paragraphs))
for f in (root/'tmp'/'quality-redesign').glob('*.py'):
    s=f.read_text(encoding='utf-8-sig')
    if any(n in s for n in needles): print('BUILDER still contains removed name',f.name)
for f in [root/'tmp'/'build_team_cvs.py']:
    s=f.read_text(encoding='utf-8-sig')
    if any(n in s for n in needles): print('BUILDER still contains removed name',f.name)
