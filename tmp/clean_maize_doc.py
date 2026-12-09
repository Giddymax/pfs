from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import re
src=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-clean-source.docx'
out=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Clean.docx'
d=Document(src)
# Remove the standalone DRAFT label.
for p in list(d.paragraphs):
    if p.text.strip().upper()=='DRAFT':
        p._element.getparent().remove(p._element)
# Establish a consistent document font and body size.
for style_name in ('Normal','Date'):
    try:
        style=d.styles[style_name]
        style.font.name='Arial'; style.font.size=Pt(11)
        rpr=style.element.get_or_add_rPr()
        rfonts=rpr.rFonts
        if rfonts is None:
            rfonts=__import__('docx').oxml.OxmlElement('w:rFonts'); rpr.insert(0,rfonts)
        for attr in ('ascii','hAnsi','eastAsia','cs'): rfonts.set(qn('w:'+attr),'Arial')
    except KeyError: pass

def set_run(run,size,bold=None):
    run.font.name='Arial'; run.font.size=Pt(size)
    rpr=run._element.get_or_add_rPr()
    rfonts=rpr.rFonts
    if rfonts is None:
        rfonts=__import__('docx').oxml.OxmlElement('w:rFonts'); rpr.insert(0,rfonts)
    for attr in ('ascii','hAnsi','eastAsia','cs'): rfonts.set(qn('w:'+attr),'Arial')
    if bold is not None: run.bold=bold

# Body paragraphs, titles and section headings.
for p in d.paragraphs:
    txt=p.text.strip()
    if not txt: continue
    if txt=='Maize Grain Offtake Agreement':
        p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before=Pt(0); p.paragraph_format.space_after=Pt(10)
        for r in p.runs: set_run(r,18,True)
    elif txt.startswith('SCHEDULE A'):
        p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(8)
        p.paragraph_format.keep_with_next=True
        for r in p.runs: set_run(r,15,True)
    elif re.match(r'^[1-9]\.\s',txt):
        p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(4)
        p.paragraph_format.keep_with_next=True
        for r in p.runs: set_run(r,13,True)
    elif txt.startswith('IN WITNESS WHEREOF'):
        p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(6)
        p.paragraph_format.keep_with_next=True
        for r in p.runs: set_run(r,12,True)
    elif txt.startswith('Date: 2/12/2026'):
        p.paragraph_format.space_after=Pt(0)
        for r in p.runs: set_run(r,11)
    else:
        p.paragraph_format.line_spacing=1.05
        p.paragraph_format.space_after=Pt(4)
        for r in p.runs: set_run(r,11)
# Standardize all tables while retaining the existing green label/header fills and bold labels.
for ti,table in enumerate(d.tables):
    for ri,row in enumerate(table.rows):
        for ci,cell in enumerate(row.cells):
            for p in cell.paragraphs:
                p.paragraph_format.space_before=Pt(0); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.05
                for r in p.runs:
                    is_bold=(r.bold is True) or (ti==1 and ci==0) or (ti==2 and ri==0)
                    set_run(r,10.5,is_bold)
# Set page headers/footers consistently as well.
for sec in d.sections:
    for part in (sec.header,sec.footer):
        for p in part.paragraphs:
            for r in p.runs: set_run(r,9.5)
d.save(out)
print(out)
