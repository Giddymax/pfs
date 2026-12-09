from pypdf import PdfReader
p=r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\GrainyPalaceFarms_Reg.pdf'
r=PdfReader(p)
print('pages',len(r.pages))
for i,x in enumerate(r.pages[:4]): print(i+1,repr((x.extract_text() or '')[:3000]))
