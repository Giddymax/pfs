from docx import Document
src=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-grade1-period.docx'
out=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-2027-2029.docx'
d=Document(src)
for row in d.tables[1].rows:
    label=row.cells[0].text.strip()
    if label=='Required Ghana grade (1–5)': row.cells[1].text='Ghana Grade 1'
    if label=='Delivery period / dates': row.cells[1].text='March 2027 to March 2029'
for para in d.paragraphs:
    if para.text.startswith('The Producer and Aggregator shall harvest and supply Obatanpa'):
        para.text='The Producer and Aggregator shall harvest and supply Obatanpa white maize for human consumption, in Ghana Grade 1, from Begoro, Eastern Region, Ghana, for the 2027 aggregation and production year.'
    if para.text.startswith('Delivery Windows:'):
        para.text='Delivery Windows: Harvest and delivery shall occur from March 2027 to March 2029.'
    if para.text.startswith('This Agreement shall commence on the Effective Date'):
        para.text='8.1 This Agreement shall run for a two-year term from March 2027 to March 2029.'
    if para.text.startswith('Grade: Ghana Grade 2'):
        para.text=para.text.replace('Ghana Grade 2','Ghana Grade 1')
    if para.text.startswith('The delivery dates must be entered'):
        para.text='The agreed delivery period is March 2027 to March 2029.'
d.save(out)
print(out)
