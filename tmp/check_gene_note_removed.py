from docx import Document
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Team-CVs-Gideon-Gene.docx')
d=Document(p)
alltext='\n'.join(x.text for x in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
needle='Confirm Gene’s pilot availability and add the name of his current food-safety laboratory employer, if appropriate. CV details condensed from his supplied academic CV.'
print('output',p,'bytes',p.stat().st_size,'paragraphs',len(d.paragraphs),'tables',len(d.tables),'note_present',needle in alltext,'Gene_present','GENE EMMANUEL GODSON' in alltext)
