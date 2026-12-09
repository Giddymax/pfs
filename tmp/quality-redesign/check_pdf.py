import pdfplumber
p='output/pdf/GPF-Sweet-Potato-Quality-Standards-Redesigned.pdf'
with pdfplumber.open(p) as pdf:
 print('pages',len(pdf.pages))
 for i,x in enumerate(pdf.pages): print('PAGE',i+1, 'chars',len(x.extract_text() or ''), 'end',repr((x.extract_text() or '')[-130:]))
