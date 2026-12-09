from docx import Document
from pathlib import Path
from zipfile import ZipFile
checks={
 'Grainy-Palace-Farms-Sweet-Potato-Offtake-Agreement.docx':['Date: 2/12/2026','2/12/2026 (2 December 2026)','more than 5%','Place signed:'],
 'Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx':['Date: 2/12/2026','2/12/2026 (2 December 2026)','Agricultural Development Bank','not more than 13%','more than 5%','Schedule A','Place signed:','GHS [amount]']}
for fn,terms in checks.items():
 p=Path('output/docx')/fn; d=Document(p)
 text='\n'.join(x.text for x in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
 missing=[x for x in terms if x not in text]
 print(fn,'bytes',p.stat().st_size,'paras',len(d.paragraphs),'tables',len(d.tables),'MISSING',missing)
 with ZipFile(p) as z:
  bad=z.testzip()
  placeholders=[]
  for n in z.namelist():
   if n.endswith('.xml'):
    s=z.read(n).decode('utf-8','ignore')
    for term in ['Cite your source here','[e.g., 5%]','The Seller']:
     if term in s: placeholders.append(term)
  print(' zip',bad,'old placeholders',sorted(set(placeholders)))
