from docx import Document
src=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-buyer-location.docx'
out=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Adjeikojo.docx'
d=Document(src)
for para in d.paragraphs:
    if para.text.startswith('The Buyer:') and len(para.runs)>1:
        para.runs[1].text=' FFINT ENTERPRISE, located at Adjeikojo, Tema, Ghana (the “Buyer”).'
    if para.text.startswith('Delivery Location:'):
        para.text='Delivery Location: Deliver maize to FFINT Enterprise, Adjeikojo, Tema, Ghana.'
for row in d.tables[1].rows:
    if row.cells[0].text.strip()=='Delivery location':
        row.cells[1].text='FFINT Enterprise, Adjeikojo, Tema, Ghana'
d.save(out)
print(out)
