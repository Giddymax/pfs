from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx'
d=Document(p)
for ti,t in enumerate(d.tables):
    hits=[]
    for ri,row in enumerate(t.rows):
        s=' | '.join(c.text.replace('\n',' / ') for c in row.cells)
        if any(x.lower() in s.lower() for x in ['variety / type','production year','price / pricing','schedule a','intended use']): hits.append((ri,s[:500]))
    if hits:
        print('TABLE',ti,'ROWS',len(t.rows))
        for x in hits: print(x)
for i,p0 in enumerate(d.paragraphs):
    if any(x in p0.text.lower() for x in ['schedule a','production area','price and payment','delivery location']): print('PARA',i,repr(p0.text))
