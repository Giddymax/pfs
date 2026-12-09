from pathlib import Path
from docx import Document
from zipfile import ZipFile
import pdfplumber, hashlib
base=Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE')
docx=base/'FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx'; pdf=base/'GPF-Sweet-Potato-Quality-Standards.pdf'
out=Path('tmp/quality-redesign'); d=Document(docx)
print('DOCX paragraphs:')
for p in d.paragraphs:
 t=p.text.strip()
 if t: print(f'[{p.style.name}] {t}')
print('TABLES',len(d.tables))
for i,t in enumerate(d.tables):
 print('TABLE',i)
 for row in t.rows: print(' | '.join(c.text.replace('\n',' / ') for c in row.cells))
print('SECTIONS')
for s in d.sections: print(s.page_width,s.page_height,s.top_margin,s.bottom_margin,s.left_margin,s.right_margin)
with ZipFile(docx) as z:
 for n in z.namelist():
  if n.startswith('word/media/'):
   target=out/Path(n).name; target.write_bytes(z.read(n)); print('MEDIA',target,target.stat().st_size)
with pdfplumber.open(pdf) as p:
 print('PDF PAGES',len(p.pages))
 for i,page in enumerate(p.pages): print('PAGE',i+1,'size',page.width,page.height,'\n',page.extract_text(layout=False))
print('HASH',hashlib.sha256(docx.read_bytes()).hexdigest())
