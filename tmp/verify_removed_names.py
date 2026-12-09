from pathlib import Path
from pypdf import PdfReader
from docx import Document
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output')
needles=['Jeffrey Nkansah Dampare','Jeffrey Nkansah','Stephanie Emefa']
for f in root.rglob('*'):
    if f.suffix.lower()=='.pdf':
        txt='\n'.join(pg.extract_text() or '' for pg in PdfReader(str(f)).pages)
    elif f.suffix.lower()=='.docx':
        d=Document(f); txt='\n'.join(p.text for p in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
    else: continue
    hits=[n for n in needles if n.lower() in txt.lower()]
    if hits: print('REMAINS',f.name,hits)
for f in root.rglob('*.pdf'):
    if 'D-Prize' in f.name and 'Concept-Note' in f.name:
        print('PDF',f.name,'pages',len(PdfReader(str(f)).pages))
d=Document(root/'docx'/'Grainy-Palace-Farms-Team-CVs-Draft.docx')
text='\n'.join(p.text for p in d.paragraphs)
print('Team packet names:',{n:any(n.upper() in p.text.upper() for p in d.paragraphs) for n in ['Gideon Adamali Kpodonu','Gene Emmanuel Godson']})
print('Team packet page breaks',sum(1 for p in d.paragraphs if p._p.xpath('.//w:br[@w:type="page"]')))
