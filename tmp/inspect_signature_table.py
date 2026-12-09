from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Clean.docx';d=Document(p)
for ti,t in enumerate(d.tables):
 print('TABLE',ti)
 for ri,row in enumerate(t.rows): print(ri,[c.text for c in row.cells])
