from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx'
d=Document(p); t=d.tables[1]
for i,row in enumerate(t.rows): print(i,repr(row.cells[0].text),repr(row.cells[1].text))
