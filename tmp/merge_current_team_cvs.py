from copy import deepcopy
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
gideon=Document(root/'output'/'docx'/'Gideon-Adamali-Kpodonu-CV.docx')
old=Document(root/'output'/'docx'/'Grainy-Palace-Farms-Team-CVs-Draft.docx')
body=old._element.body
children=list(body)
start=next(i for i,e in enumerate(children) if 'GENE EMMANUEL GODSON' in ''.join(e.itertext()))
end=next(i for i,e in enumerate(children[start+1:],start+1) if e.tag.endswith('}p') and e.xpath('.//w:br[@w:type="page"]'))
# Reuse Gene's existing one-page CV content, omitting its page break before Jeffrey.
gideon.styles['Heading 2'].font.name='Times New Roman'
gideon.styles['Heading 2'].font.size=Pt(11)
gideon.styles['Heading 2'].font.bold=True
gideon.styles['Heading 2'].font.color.rgb=RGBColor.from_string('24563B')
gideon.styles['Heading 2'].paragraph_format.space_before=Pt(4)
gideon.styles['Heading 2'].paragraph_format.space_after=Pt(1)
gideon.add_page_break()
for element in children[start:end]:
    gideon._element.body.insert_element_before(deepcopy(element),'w:sectPr')
gideon.core_properties.title='Grainy Palace Farms Team CVs'
gideon.core_properties.subject='Current team CVs for Gideon Adamali Kpodonu and Gene Emmanuel Godson'
out=root/'output'/'docx'/'Grainy-Palace-Farms-Team-CVs-Draft.docx'
gideon.save(out)
print(out)
