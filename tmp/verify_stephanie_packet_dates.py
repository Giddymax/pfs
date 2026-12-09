from docx import Document
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Team-CVs-Gideon-Gene-Stephanie-Amekudzi-Updated.docx')
d=Document(p)
t='\n'.join(x.text for x in d.paragraphs)+'\n'+'\n'.join(c.text for table in d.tables for row in table.rows for c in row.cells)
print('packet_exists',p.exists(),'bytes',p.stat().st_size)
print('dates', {x:x in t for x in ['2020–2023','2024–2025','2023–2024']})
print('obsolete placeholder remains','Dates to be added' in t)
print('old Gene CV note remains','Confirm Gene’s pilot availability' in t)
print('old Stephanie Emefa remains','Stephanie Emefa' in t)
print('page breaks',sum(bool(x._p.xpath('.//w:br[@w:type="page"]')) for x in d.paragraphs))
