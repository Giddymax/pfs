import pdfplumber
p='output/pdf/FFINT-Enterprise-White-Cocoyam-Quality-Standard.pdf'
with pdfplumber.open(p) as d:
 print('pages',len(d.pages))
 for i,x in enumerate(d.pages):
  t=x.extract_text() or ''; print(i+1,len(t),repr(t[:80]),repr(t[-140:]))
 alltext='\n'.join(x.extract_text() or '' for x in d.pages)
 for q in ['5%','9–12 months','two hours','FFINT ENTERPRISE','Xanthosoma','Colocasia','potable water']:
  assert q in alltext,q
