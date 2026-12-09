from docx import Document
from pathlib import Path
for p in Path('output/docx').glob('*Offtake-Agreement*.docx'):
 d=Document(p);text='\n'.join(x.text for x in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
 print(p.name, 'Date header', 'Date: 2/12/2026' in text,'5%', 'more than 5%' in text,'place fields',text.count('Place signed: '),'seller refs',text.count('Seller'),'tables',len(d.tables))
 print([x.text for x in d.paragraphs if '13%' in x.text or 'Moisture:' in x.text])
