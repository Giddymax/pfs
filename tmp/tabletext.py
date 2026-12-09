from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx'
d=Document(p)
for t in d.tables:
 for i,row in enumerate(t.rows):
  print(i,[c.text for c in row.cells])
