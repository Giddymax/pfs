from docx import Document
from docx.shared import Inches,Pt
src=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Clean.docx'
sig=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\assets\Grainy-Palace-Farms-CEO-Signature.png'
out=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-CEO-Signature-Inserted.docx'
d=Document(src)
cell=d.tables[2].rows[3].cells[0]
p=cell.paragraphs[0]
p.clear()
p.paragraph_format.space_before=Pt(0); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
label=p.add_run('Signature:'); label.font.name='Arial'; label.font.size=Pt(10.5)
p.add_run().add_break()
p.add_run().add_picture(sig,width=Inches(1.8))
d.save(out)
print(out)
