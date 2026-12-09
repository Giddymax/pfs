from docx import Document
from docx.oxml import OxmlElement
from docx.shared import Pt
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx'
d=Document(p)
for row in d.tables[1].rows:
    if row.cells[0].text.strip()=='Production year': row.cells[1].text='________'
for para in d.paragraphs:
    if para.text.startswith('SCHEDULE A'):
        para.paragraph_format.page_break_before=True
    if para.text.startswith('The quantity, crop year, delivery dates'):
        para.text='Quantity, crop year, delivery dates and testing costs are not specified. Complete these fields before signing.'
d.save(p)
print(p)
