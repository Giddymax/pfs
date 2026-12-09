from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-buyer-location.docx';d=Document(p)
for i,x in enumerate(d.paragraphs[:12]):
 if 'Buyer:' in x.text or 'Delivery Location:' in x.text: print(i,repr(x.text),[(r.text,r.bold) for r in x.runs])
