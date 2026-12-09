from docx import Document
for fn in ['output/docx/Grainy-Palace-Farms-Sweet-Potato-Offtake-Agreement.docx','output/docx/Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx']:
 d=Document(fn)
 print(fn)
 for i,p in enumerate(d.paragraphs):
  if 'Seller' in p.text or 'Buyer' in p.text and 'Buyers' in p.text: print(i,p.text)
