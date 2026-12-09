import pdfplumber
p='output/pdf/GPF-Sweet-Potato-Quality-Standards-Redesigned.pdf'
with pdfplumber.open(p) as d:
 print('pages',len(d.pages))
 for i,x in enumerate(d.pages):
  text=x.extract_text() or ''
  print('PAGE',i+1,'chars',len(text),'start',repr(text[:95]),'end',repr(text[-180:]))
