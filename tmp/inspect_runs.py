from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx'
d=Document(p)
for i in [5,9,12,14,18,31,34,57]:
 x=d.paragraphs[i]; print('P',i,[(r.text,r.bold) for r in x.runs])
for t in d.tables:
 for row in t.rows:
  if any('Place signed' in c.text for c in row.cells): print('SIG',[(r.text,r.bold) for c in row.cells for p in c.paragraphs for r in p.runs])
