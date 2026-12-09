from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

src=Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\FINAL DRAFT OFFTAKE AGREEMENT SWEET POTATO 2g.docx')
out=Path('output/docx');out.mkdir(parents=True,exist_ok=True)

def setp(p, segments, size=12):
    for r in list(p.runs): p._p.remove(r._r)
    for text,bold,italic in segments:
        r=p.add_run(text);r.font.name='Arial';r.font.size=Pt(size);r.bold=bold;r.italic=italic

def one(text,bold=False,size=12): return [(text,bold,False)]
def set_label(p,label,rest): setp(p,[(label,True,False),(rest,False,False)])

def shade(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd');shd.set(qn('w:fill'),fill);tcPr.append(shd)
def cell_text(cell,text,bold=False,white=False):
    cell.text='';p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2)
    r=p.add_run(text);r.font.name='Arial';r.font.size=Pt(10);r.bold=bold
    if white:r.font.color.rgb=RGBColor(255,255,255)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER

def clean_signature(doc):
    ps=doc.paragraphs
    # Clear old two-column inline signature/date lines and trailing blank lines.
    for i in [59,60,61,62]:
        if i < len(ps): ps[i]._element.getparent().remove(ps[i]._element)
    t=doc.add_table(rows=5,cols=2);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
    for c in t.columns:c.width=Inches(3.15)
    heads=['PRODUCER','BUYER']
    ident=['For: GRAINY PALACE FARMS','For: FFINT ENTERPRISE']
    for j in range(2):
        cell_text(t.cell(0,j),heads[j],True,True);shade(t.cell(0,j),'174A2A')
        cell_text(t.cell(1,j),ident[j],True)
        cell_text(t.cell(2,j),'Name / Title: __________________________')
        cell_text(t.cell(3,j),'Signature: ____________________________')
        cell_text(t.cell(4,j),'Date: 2/12/2026     Place signed: __________________')
    # Keep each signature row intact if Word paginates the document.
    for row in t.rows:
        trPr=row._tr.get_or_add_trPr();cant=OxmlElement('w:cantSplit');trPr.append(cant)
    # borders and consistent padding
    for row in t.rows:
        for cell in row.cells:
            tcPr=cell._tc.get_or_add_tcPr(); borders=OxmlElement('w:tcBorders')
            for edge in ('top','left','bottom','right','insideH','insideV'):
                el=OxmlElement('w:'+edge);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'5');el.set(qn('w:color'),'AAB7AA');borders.append(el)
            tcPr.append(borders)

def common(doc,title):
    ps=doc.paragraphs
    setp(ps[0],one('Date: 2/12/2026',False,11))
    setp(ps[2],one(title,True,15))
    setp(ps[4],[("THIS AGREEMENT",True,False),(" is entered into on 2/12/2026 (2 December 2026) by and between:",False,False)])
    setp(ps[5],[("The Producer:",True,False),(" GRAINY PALACE FARMS, located at Begoro, Eastern Region, Ghana (the ‘Producer’).",False,False)])
    setp(ps[6],[("The Buyer:",True,False),(" FFINT ENTERPRISE, located at Tema, P.O. Box CO 2759, Tema, Ghana (the ‘Buyer’).",False,False)])
    setp(ps[13],[("Delivery Windows:",True,False),(" Harvest and delivery shall occur between [Start Date] and [End Date], as agreed in writing by the Parties.",False,False)])
    setp(ps[14],[("Delivery Location:",True,False),(" All produce shall be delivered to the Buyer’s facility at Adjeikojo, Tema, unless the Parties agree otherwise in writing.",False,False)])
    set_label(ps[28],'Rejection:',' The Buyer may reject a lot only if more than 5% of the produce in a representative inspection sample fails the specifications above. The Parties shall record the inspection results and reasons for rejection. Rejected produce remains the Producer’s property.')
    # Standardize party terms and fix possessives in the inherited legal clauses.
    for i in [49,50,51,52]:
        ps[i].text=ps[i].text.replace('Seller','Producer').replace('Agricultural Products','produce')
    ps[55].text=ps[55].text.replace('indemnifying Partys','indemnifying Party’s')
    ps[56].text=ps[56].text.replace('The Buyers total','The Buyer’s total').replace('total Purchase Price paid to the Seller','total purchase price paid to the Producer')
    setp(ps[57],one('IN WITNESS WHEREOF, the Parties have executed this Agreement on the date written above.',True,12))
    clean_signature(doc)
    doc.core_properties.title=title
    doc.core_properties.subject='Draft offtake agreement for review and completion by both Parties'
    return doc

# Sweet potato revision: retain its commercial and agronomic terms but apply dates and signature locations.
s=common(Document(src),'Sweet Potato Production Offtake Agreement')
sp=out/'Grainy-Palace-Farms-Sweet-Potato-Offtake-Agreement.docx';s.save(sp)

# Maize agreement: copy the template layout, retaining known party/contact and general legal structure.
m=common(Document(src),'Maize Grain Offtake Agreement')
p=m.paragraphs
setp(p[9],[("The Producer agrees to harvest and supply maize grain (Zea mays) grown in ",False,False),("[production area / farm locations]",True,False),(". Variety, production year, intended use, grade and any other crop details shall be recorded in Schedule A.",False,False)])
set_label(p[12],'Minimum Target Volume:',' The Producer agrees to supply [quantity] metric tonnes of maize per [week/month/season] during the delivery period stated in Schedule A.')
set_label(p[13],'Delivery Windows:',' Harvest and delivery shall occur between [Start Date] and [End Date], as agreed in writing by the Parties.')
set_label(p[14],'Delivery Location:',' All maize shall be delivered to [agreed delivery location], unless the Parties agree otherwise in writing.')
setp(p[17],one('The Buyer is only obligated to purchase maize grain that meets the following criteria and the grade recorded in Schedule A:',False))
set_label(p[18],'Grade:',' The Parties shall specify the required Ghana maize grade (Grade 1 to Grade 5) in Schedule A. Grading shall comply with applicable Ghana requirements, including L.I. 2428.')
set_label(p[19],'Moisture:',' Not more than 13% by weight, measured on a representative sample using a calibrated moisture meter.')
set_label(p[20],'Condition:',' Mature, sound, clean and dry; free from visible mould, live insect infestation, abnormal odour, and contamination that makes it unsafe or unfit for the agreed use.')
set_label(p[21],'Defects and foreign matter:',' Within the limits for the agreed grade under applicable Ghana requirements, including L.I. 2428. The selected grade and applicable limits shall be stated in Schedule A.')
set_label(p[22],'Food safety:',' Maize shall comply with applicable Ghana food and feed safety requirements, including aflatoxin requirements under L.I. 2428. Where testing is required by law or agreed in Schedule A, testing shall be by an approved laboratory; the Parties shall specify who pays for testing.')
set_label(p[23],'Sampling and inspection:',' The Parties or their representatives may attend sampling and inspection. Moisture shall be tested using a calibrated instrument. Any additional quality test, method, sampling procedure and cost shall be agreed in Schedule A before delivery.')
set_label(p[24],'Packaging and tagging:',' Bagged maize shall be in clean, sound bags with intact integrity and shall be tagged and marked as required by L.I. 2428. Recycled polypropylene or plastic bags shall not be used.')
set_label(p[25],'Lot identification:',' Each lot shall be identified by variety, production year, origin, grade, net weight, moisture content and any treatment information required by applicable law.')
set_label(p[28],'Rejection:',' The Buyer may reject a lot only if more than 5% of the maize in a representative inspection sample fails the specifications above or the grade recorded in Schedule A. The Parties shall record the sample, test results and reasons for rejection. Rejected maize remains the Producer’s property.')
set_label(p[31],'Pricing Mechanism:',' The Parties shall record the price and pricing basis in Schedule A before each delivery.')
setp(p[32],[("Agreed Price:",True,False),(" GHS [amount] per [metric tonne / 50 kg bag]. The unit, price and any adjustments must be agreed in writing before delivery; no price is fixed until completed in Schedule A.",False,False)])
setp(p[34],[("Payment Window:",True,False),(" The Buyer shall pay within [number] days after receiving the delivery invoice and written quality acceptance, subject to any testing arrangement in Schedule A.",False,False)])
setp(p[37],one('The Producer agrees to offer the Buyer the right of first refusal for the contracted maize quantity stated in Schedule A. The agreement does not cover maize outside that quantity unless the Parties add it in writing.',False))
setp(p[38],one('Side-selling the contracted quantity to a third party without the Buyer’s written consent is a material breach. Any agreed remedies or penalties must be stated in Schedule A before signature; no unstated penalty applies.',False))
# Replace seller terminology with the defined Producer throughout termination and indemnity text.
for i in [49,50,51,52]:
    p[i].text=p[i].text.replace('Seller','Producer').replace('Agricultural Products','maize')
# Give maize contract a dedicated terms schedule to complete before signing.
q=m.add_paragraph();q.paragraph_format.page_break_before=True
r=q.add_run('SCHEDULE A — MAIZE DELIVERY AND COMMERCIAL TERMS');r.bold=True;r.font.name='Arial';r.font.size=Pt(13)
t=m.add_table(rows=0,cols=2);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False;t.columns[0].width=Inches(2.2);t.columns[1].width=Inches(4.1)
terms=[('Variety / type','_______________________________'),('Production year','_______________________________'),('Intended use (food/feed/other)','_______________________________'),('Required Ghana grade (1–5)','_______________________________'),('Contracted quantity and unit','_______________________________'),('Delivery period / dates','_______________________________'),('Delivery location','_______________________________'),('Price and pricing unit','_______________________________'),('Payment period','_______________________________'),('Sampling / testing method and cost','_______________________________'),('Aflatoxin / laboratory requirements','_______________________________'),('Packaging / bag size','_______________________________'),('Any agreed remedies (if applicable)','_______________________________')]
for a,b in terms:
    row=t.add_row();cell_text(row.cells[0],a,True);cell_text(row.cells[1],b)
    for c in row.cells:
        tcPr=c._tc.get_or_add_tcPr();borders=OxmlElement('w:tcBorders')
        for edge in ('top','left','bottom','right'):
            el=OxmlElement('w:'+edge);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'5');el.set(qn('w:color'),'AAB7AA');borders.append(el)
        tcPr.append(borders)
    shade(row.cells[0],'EEF5EB')
note=m.add_paragraph('The Parties should complete Schedule A and resolve all bracketed terms before signing.');note.paragraph_format.space_before=Pt(6)
for r in note.runs:r.italic=True;r.font.name='Arial';r.font.size=Pt(9)
# Place the commercial schedule before the execution block.
witness=p[57]._p
for element in (q._p,t._tbl,note._p): witness.addprevious(element)
mp=out/'Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx';m.save(mp)
print('Created',sp,mp)

