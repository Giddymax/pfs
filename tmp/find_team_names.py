from pathlib import Path
from pypdf import PdfReader
from docx import Document
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output')
for f in root.rglob('*'):
    if f.suffix.lower()=='.pdf':
        try:
            txt='\n'.join(p.extract_text() or '' for p in PdfReader(str(f)).pages)
        except Exception: continue
        if 'Jeffrey' in txt or 'Stephanie' in txt:
            print('\nPDF',f.name)
            for line in txt.splitlines():
                if any(n in line for n in ['Jeffrey','Stephanie','Nkansah','Emefa']): print(line)
    elif f.suffix.lower()=='.docx':
        try:
            d=Document(f); txt='\n'.join(p.text for p in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
        except Exception: continue
        if 'Jeffrey' in txt or 'Stephanie' in txt:
            print('\nDOCX',f.name)
            for line in txt.splitlines():
                if any(n in line for n in ['Jeffrey','Stephanie','Nkansah','Emefa']): print(line)
