from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-2027-edit.docx'
d=Document(p)
for row in d.tables[1].rows:
    if row.cells[0].text.strip()=='Production year': row.cells[1].text='2027 - Aggregation & Production Year'
for para in d.paragraphs:
    if para.text.startswith('The Producer and Aggregator shall harvest and supply Obatanpa'):
        para.text='The Producer and Aggregator shall harvest and supply Obatanpa white maize for human consumption, in Ghana Grade 2, from Begoro, Eastern Region, Ghana, for the 2027 aggregation and production year.'
    if para.text.startswith('The crop year and delivery dates'):
        para.text='The delivery dates must be entered in the blank field before signing.'
out=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-2027.docx'
d.save(out)
print(out)
