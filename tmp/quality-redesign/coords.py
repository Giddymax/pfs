import pdfplumber
with pdfplumber.open('output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf') as d:
 for i,p in enumerate(d.pages):
  print('PAGE',i+1)
  for w in sorted(p.extract_words(),key=lambda x:float(x['bottom']))[-16:]:print(round(w['top'],1),round(w['bottom'],1),w['text'])
