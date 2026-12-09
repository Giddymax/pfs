from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx'
d=Document(p)
for i,x in enumerate(d.paragraphs):
 if any(k in x.text.lower() for k in ['producer','aggregator','schedule a']): print('P',i,repr(x.text))
for ti,t in enumerate(d.tables):
 print('TABLE',ti)
 for ri,row in enumerate(t.rows):
  s=' | '.join(c.text.replace('\n','/') for c in row.cells)
  if ti==0 or 'Quantity' in s or 'Date:' in s or 'Place signed' in s: print(ri,s[:400])
