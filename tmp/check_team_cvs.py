from docx import Document
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Team-CVs-Draft.docx')
d=Document(p)
texts=[x.text for x in d.paragraphs]
full='\n'.join(texts)
required=['GIDEON ADAMALI KPODONU','GENE EMMANUEL GODSON','JEFFREY NKANSAH DAMPARE','STEPHANIE EMEFA']
print('size',p.stat().st_size,'paragraphs',len(texts),'tables',len(d.tables))
print('all_names_present',all(any(n in t for t in texts) for n in required))
print('explicit_page_breaks',sum(1 for x in d.paragraphs if 'w:type="page"' in x._p.xml))
for n in required:
    print(n, any(n in t for t in texts))
