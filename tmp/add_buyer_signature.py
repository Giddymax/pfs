from PIL import Image
from docx import Document
from docx.shared import Inches,Pt
from pathlib import Path
src_img=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\Screenshot 2026-12-06 204016.png')
out_img=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\assets\FFINT-Enterprise-Buyer-Signature.png')
im=Image.open(src_img).convert('RGB')
gray=im.convert('L'); mask=gray.point(lambda v:255 if v<248 else 0); box=mask.getbbox()
if not box: raise SystemExit('No signature marks found in Buyer image')
pad=5; box=(max(0,box[0]-pad),max(0,box[1]-pad),min(im.width,box[2]+pad),min(im.height,box[3]+pad))
crop=im.crop(box).convert('RGBA'); px=crop.load()
for y in range(crop.height):
 for x in range(crop.width):
  r,g,b,a=px[x,y]; lum=(r*299+g*587+b*114)//1000; alpha=max(0,min(255,int((248-lum)*3.8))); px[x,y]=(12,12,12,alpha)
out_img.parent.mkdir(parents=True,exist_ok=True); crop.save(out_img)
source_doc=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-CEO-Signature-Inserted.docx')
work=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-buyer-signed-source.docx')
import shutil; shutil.copy2(source_doc,work)
d=Document(work); cell=d.tables[2].rows[3].cells[1]; p=cell.paragraphs[0]; p.clear()
p.paragraph_format.space_before=Pt(0); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
label=p.add_run('Signature:'); label.font.name='Arial'; label.font.size=Pt(10.5); p.add_run().add_break()
p.add_run().add_picture(str(out_img),width=Inches(1.8))
out_doc=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Both-Signatures-Inserted.docx')
d.save(out_doc)
print(f'image={out_img} size={crop.size} bounds={box}')
print(f'document={out_doc}')
