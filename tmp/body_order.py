from docx import Document
from docx.oxml.ns import qn
p=r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx'
d=Document(p)
for i,x in enumerate(d._body._element):
 tag=x.tag.split('}')[-1]
 text=''.join(x.itertext())[:100]
 print(i,tag,repr(text))
