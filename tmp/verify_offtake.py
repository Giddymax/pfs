from docx import Document
from pathlib import Path
for p in Path('output/docx').glob('*Offtake-Agreement*.docx'):
 d=Document(p); print('\n',p.name,'paras',len(d.paragraphs),'tables',len(d.tables))
 for i,x in enumerate(d.paragraphs):
  if any(k in x.text for k in ['Schedule A','IN WITNESS','Date:','reject a lot','ADB']): print(i,repr(x.text))
 print('table content',[[c.text for c in row.cells] for t in d.tables for row in t.rows[-2:]])
