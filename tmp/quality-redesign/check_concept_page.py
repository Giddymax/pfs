import pdfplumber
p='output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf'
with pdfplumber.open(p) as pdf:
 print('pages',len(pdf.pages))
 for i,page in enumerate(pdf.pages):
  words=page.extract_words()
  print(i+1,'size',page.width,page.height,'last y',max((float(w['bottom']) for w in words),default=0),'text',len(page.extract_text() or ''))
  print((page.extract_text() or '')[-300:])
