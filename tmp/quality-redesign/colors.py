from zipfile import ZipFile
from pathlib import Path
from lxml import etree
from PIL import Image
p=Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx')
with ZipFile(p) as z:
 for n in z.namelist():
  if n in ['word/theme/theme1.xml','word/document.xml','word/styles.xml'] or n.startswith('word/header'):
   root=etree.fromstring(z.read(n)); print('\n',n)
   for el in root.iter():
    for k,v in el.attrib.items():
     if any(key in k.lower() for key in ['color','fill','val']) and (len(v)==6 or v.upper() in ['ACCENT1','ACCENT2','ACCENT3','ACCENT4','ACCENT5','ACCENT6','DK1','LT1']): print(etree.QName(el).localname,etree.QName(k).localname,v)
  if n.startswith('word/media/'):
   import io
   im=Image.open(io.BytesIO(z.read(n))).convert('RGBA')
   alpha=im.getchannel('A'); print('MEDIA',n,im.size,'alpha bounds',alpha.getbbox(),'colors',im.getcolors(100000)[:12] if im.getcolors(100000) else 'many')
