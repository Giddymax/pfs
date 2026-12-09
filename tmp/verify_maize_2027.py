from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-2027.docx';d=Document(p)
print('Schedule year:',[(r.cells[0].text,r.cells[1].text) for r in d.tables[1].rows if r.cells[0].text.strip()=='Production year'])
print('Quantity:',[(r.cells[0].text,r.cells[1].text) for r in d.tables[1].rows if r.cells[0].text.strip()=='Contracted quantity and unit'])
