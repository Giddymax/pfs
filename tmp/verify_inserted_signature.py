from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-CEO-Signature-Inserted.docx';d=Document(p)
print('signature cell:',d.tables[2].rows[3].cells[0].text)
print('FFINT cell:',d.tables[2].rows[3].cells[1].text)
