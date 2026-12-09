import pdfplumber
p='output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf'
with pdfplumber.open(p) as d:
 assert len(d.pages)==3
 alltext='\n'.join(x.extract_text() or '' for x in d.pages)
 for q in ['FFINT ENTERPRISE','Adjeikojo, Tema','4 to 5 cm','8 to 12 cm','more than 10% total defects','[e.g., 5%]','Rejected produce remains']:
  assert q in alltext,q
 print('Verified 3 pages; FFINT buyer, delivery, size, defect threshold and draft alignment note present.')
