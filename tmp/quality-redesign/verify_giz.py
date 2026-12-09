import pdfplumber,re
p='output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf'
with pdfplumber.open(p) as d:
 assert len(d.pages)==2
 t=re.sub(r'\s+',' ',' '.join(x.extract_text() or '' for x in d.pages)).lower()
 for q in ['giz agribusiness courses','certificates available','receipts','honour certificates','photos document the project','100 farmers','us$19,900']:
  assert q in t,q
 print('Verified two-page concept note with founder training and project evidence.')
