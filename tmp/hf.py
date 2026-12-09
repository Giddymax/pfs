from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx'
d=Document(p)
for s in d.sections:
 print('H',[(x.text) for x in s.header.paragraphs])
 print('F',[(x.text) for x in s.footer.paragraphs])
 for t in s.header.tables+s.footer.tables:
  print([[c.text for c in row.cells] for row in t.rows])
