from docx import Document
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx')
d=Document(p)
for para in d.paragraphs:
    if para.text.startswith('Pricing Mechanism:'):
        if len(para.runs)>1: para.runs[1].text=' The price listed in Schedule A applies to all deliveries.'
        else: para.text='Pricing Mechanism: The price listed in Schedule A applies to all deliveries.'
    if para.text.startswith('IN WITNESS WHEREOF'):
        para.paragraph_format.keep_with_next=True
        para.paragraph_format.keep_together=True
# Keep contract terms explicit without duplicated price references.
d.save(p)
print(p)
