from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Team-CVs-Draft.docx'
d=Document(p); b=d._element.body
for i,e in enumerate(b):
    t=' '.join(x for x in e.itertext() if x.strip())[:100]
    br=len(e.xpath('.//w:br[@w:type="page"]'))
    print(i,e.tag.split('}')[-1],'PAGEBREAK' if br else '',t)
