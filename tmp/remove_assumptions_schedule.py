from docx import Document
from docx.shared import Pt
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Schedule-A-Completed.docx')
d=Document(p)
t=d.tables[1]
values=[
'Obatanpa white maize',
'2026',
'Human consumption',
'Ghana Grade 2',
'________ metric tonnes',
'________ to ________',
'FFINT Enterprise, Tema, Ghana',
'GH¢3,760 per metric tonne (GH¢188 per 50 kg bag)',
'30 days after delivery, invoice and written quality acceptance',
'Representative sample at delivery; moisture measured with a calibrated moisture meter. Moisture limit: 13% maximum.',
'Maize shall meet applicable food-safety requirements. Aflatoxin laboratory test and testing cost: not specified.',
'Clean, sound 50 kg bags',
'Rejection applies only when more than 5% of the representative sample fails the agreed specifications.'
]
for row,val in zip(t.rows,values):
    row.cells[1].text=val
# Make body clauses consistent with the fixed schedule terms.
replacements={
'Delivery Location: Delivery is proposed to the FFINT Enterprise receiving facility at Adjeikojo, Tema, subject to the Buyer confirming that the facility will receive maize. The delivery point and any transport cost adjustment must be agreed in writing before signing.':'Delivery Location: Deliver maize to FFINT Enterprise, Tema, Ghana.',
'Proposed Price Reference: Schedule A records a non-binding market reference only. The final price, unit and any transport adjustment must be agreed in writing by both Parties before delivery; no purchase price is fixed by the market reference alone.':'Price: GH¢3,760 per metric tonne, equivalent to GH¢188 per 50 kg bag.',
'Payment Window: The proposed payment period is 30 days after receipt of the delivery invoice and written quality acceptance. The Parties must confirm and record the payment period in Schedule A before signing.':'Payment Window: The Buyer shall pay within 30 days after delivery, invoice and written quality acceptance.'
}
for para in d.paragraphs:
    if para.text in replacements: para.text=replacements[para.text]
    if para.text.startswith('The Schedule A terms marked proposed'):
        para.clear()
        para.add_run('Schedule A contains the fixed terms stated in this Agreement. Blank quantity, crop-year, delivery-date or testing-cost fields must be completed by the Parties before signing.')
# Remove any hyperlink relationships remaining after removing the source-note paragraph.
rels=d.part.rels
for rid,rel in list(rels.items()):
    if rel.reltype.endswith('/hyperlink'):
        del rels[rid]
d.save(p)
print(p)
