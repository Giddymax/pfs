from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-clean-source.docx';d=Document(p)
for i,x in enumerate(d.paragraphs):
 if x.text.strip(): print(i,repr(x.text[:140]),'style',x.style.name,'size',[r.font.size.pt if r.font.size else None for r in x.runs[:4]])
