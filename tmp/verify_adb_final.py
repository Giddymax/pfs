from pypdf import PdfReader
p='output/pdf/Grainy-Palace-Farms-D-Prize-Post-Harvest-Maize-Concept-Note.pdf'
print('pagecount',len(PdfReader(p).pages))
t='\n'.join(x.extract_text() or '' for x in PdfReader(p).pages)
for term in ['Agricultural Development Bank (ADB)','No partner, maize buyer','ADB is our intended finance partner','No written agreement']:
 print(term,term in t)
