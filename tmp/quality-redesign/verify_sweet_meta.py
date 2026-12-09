import pdfplumber
p='output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf'
with pdfplumber.open(p) as d:
 t='\n'.join(x.extract_text() or '' for x in d.pages)
 print('pages',len(d.pages))
 for phrase in ['Buyer address','P.O. Box CO 2759','Adjeikojo','22 metric tonnes per month','GHS 5,000','Contract price','Contract size','offtake']:
  print(phrase, phrase.lower() in t.lower())
 assert 'FFINT Enterprise' in t and 'Oriental Sweet' in t and 'more than 5% total defects' in t
 assert not any(x.lower() in t.lower() for x in ['buyer address','p.o. box co 2759','adjeikojo','22 metric tonnes per month','ghs 5,000','contract price','offtake target','sweet potato offtake'])
