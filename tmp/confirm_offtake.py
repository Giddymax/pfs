from docx import Document
from pathlib import Path
for p in Path('output/docx').glob('*Offtake-Agreement*.docx'):
 d=Document(p);txt=' '.join(x.text for x in d.paragraphs)
 print(p.name,'date',txt.count('2/12/2026'),'seller',txt.count('Seller'),'buyer fields',[c.text for t in d.tables for row in t.rows for c in row.cells if 'Place signed:' in c.text])
