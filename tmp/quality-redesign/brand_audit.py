from zipfile import ZipFile
from pathlib import Path
from lxml import etree
from docx import Document
p=Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx')
d=Document(p)
for i,sec in enumerate(d.sections):
 print('SECTION',i,'page',sec.page_width,sec.page_height,'margins',sec.top_margin,sec.bottom_margin,sec.left_margin,sec.right_margin)
 for label,part in [('header',sec.header),('footer',sec.footer)]:
  print(label, 'paragraphs',[(x.text,x.style.name,x.alignment) for x in part.paragraphs])
print('PARAGRAPH RUNS')
for i,p0 in enumerate(d.paragraphs):
 if p0.text.strip():
  print(i,repr(p0.text[:110]),'style',p0.style.name,[(r.text[:45],r.font.name,r.font.size.pt if r.font.size else None, r.font.bold, r.font.italic, r.font.color.rgb if r.font.color and r.font.color.rgb else None, r.font.highlight_color) for r in p0.runs if r.text.strip()])
with ZipFile(p) as z:
 for name in ['word/styles.xml','word/theme/theme1.xml','word/document.xml','word/header1.xml','word/footer1.xml']:
  if name in z.namelist():
   root=etree.fromstring(z.read(name)); ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
   print('\nXML',name)
   print('colors',sorted(set(root.xpath('.//@w:val[../local-name()="color"]',namespaces=ns))))
   print('accent hex',root.xpath('.//@lastClr|.//@val',namespaces={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'} )[:60])
   print('all hex',sorted(set(x for x in root.xpath('.//@*[contains(local-name(),"color") or contains(local-name(),"Color")]',namespaces=ns) if len(x)==6 and all(c in '0123456789ABCDEFabcdef' for c in x))))
