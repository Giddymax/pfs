import pdfplumber
for p in ['output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf','output/pdf/FFINT-Enterprise-White-Cocoyam-Quality-Standard.pdf']:
 with pdfplumber.open(p) as d:
  text='\n'.join(x.extract_text() or '' for x in d.pages)
  print('\nFILE',p,'PAGES',len(d.pages))
  print('ASSUMPTION/REFERENCE FLAGS',[(x, text.lower().find(x)) for x in ['assumes','assumption','practice references','source guide','FAO','Prairie View','according to','offtake agreement','reference sample'] if x.lower() in text.lower()])
  print('tail',repr(text[-220:]))
