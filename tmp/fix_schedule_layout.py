from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Schedule-A-Completed.docx'
d=Document(p)
# Let Schedule A flow directly after the agreement clauses, avoiding a mostly blank page.
for para in d.paragraphs:
    if para.text.startswith('SCHEDULE A'):
        para.paragraph_format.page_break_before=False
# Keep each schedule row intact across a page break.
t=d.tables[1]
for row in t.rows:
    trPr=row._tr.get_or_add_trPr()
    cant=OxmlElement('w:cantSplit')
    trPr.append(cant)
# Replace the notes paragraph with concise, source-linked references.
for para in d.paragraphs:
    if para.text.startswith('The Schedule A terms marked proposed'):
        para.clear()
        para.add_run('The Schedule A terms marked proposed or to be agreed require written confirmation by both Parties before signing or delivery.\nMarket reference: Ghana white maize Grade 2, Wa, GH¢3,760/MT on 2 December 2026; reference only. Variety: ')
        def link(label,url):
            rid=para.part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
            h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid)
            r=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
            color=OxmlElement('w:color'); color.set(qn('w:val'),'0563C1'); rp.append(color)
            under=OxmlElement('w:u'); under.set(qn('w:val'),'single'); rp.append(under)
            r.append(rp); txt=OxmlElement('w:t'); txt.text=label; r.append(txt); h.append(r); para._p.append(h)
        link('Ghana MoFA maize production guide (Obatanpa)','https://mofa.gov.gh/site/images/pdf/production_guides/GUIDE_TO_MAIZE_PRODUCTION.pdf#page=11')
        para.add_run('. Price reference: ')
        link('Mansa Markets Ghana maize prices','https://www.mansamarkets.com/commodities/maize/'); para.add_run('.')
        for run in para.runs: run.font.size=Pt(8)
d.save(p)
print('saved',p)
