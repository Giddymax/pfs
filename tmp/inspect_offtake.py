from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx'
d=Document(p)
for i,para in enumerate(d.paragraphs):
 print(f'P{i}: {para.text}')
for ti,t in enumerate(d.tables):
 print('TABLE',ti)
 for row in t.rows: print(' | '.join(c.text.replace('\n',' / ') for c in row.cells))
