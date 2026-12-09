from pathlib import Path
from pypdf import PdfReader
from docx import Document
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output')
needles=['Jeffrey Nkansah Dampare','Jeffrey Nkansah','Stephanie Emefa']
for f in root.rglob('*.pdf'):
    txt='\n'.join(pg.extract_text() or '' for pg in PdfReader(str(f)).pages)
    hits=[n for n in needles if n.lower() in txt.lower()]
    if hits: print('REMAINS',f.name,hits)
for label,path in [('team','C:\\Users\\Grainy Palace\\OneDrive\\Desktop\\pfs\\tmp\\team_cv_verify.docx'),('form','C:\\Users\\Grainy Palace\\OneDrive\\Desktop\\pfs\\tmp\\form_verify.docx')]:
    d=Document(path); txt='\n'.join(p.text for p in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
    print(label,'Jeff/Steph present',any(n.lower() in txt.lower() for n in needles),'Gideon', 'Gideon Adamali Kpodonu' in txt,'Gene','Gene Emmanuel Godson' in txt,'breaks',sum(bool(p._p.xpath('.//w:br[@w:type="page"]')) for p in d.paragraphs))
for f in root.rglob('*.pdf'):
    if 'D-Prize' in f.name and 'Concept-Note' in f.name:
        print('PDF',f.name,'pages',len(PdfReader(str(f)).pages))
