import pdfplumber
for p in ['output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf','output/pdf/FFINT-Enterprise-White-Cocoyam-Quality-Standard.pdf']:
 with pdfplumber.open(p) as d:
  t='\n'.join(x.extract_text() or '' for x in d.pages)
  print(p, 'pages',len(d.pages),'GPF acronym?', 'GPF' in t, 'full name?', 'Grainy Palace Farms' in t)
  if 'GPF' in t: raise AssertionError('GPF not expanded')
