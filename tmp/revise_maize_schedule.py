from docx import Document
from docx.shared import Pt
from pathlib import Path
from shutil import copy2
src=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-edit-copy.docx')
out=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx')
d=Document(src)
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
'Maize shall meet applicable food-safety requirements. Aflatoxin laboratory test and testing cost: to be entered before signing.',
'Clean, sound 50 kg bags',
'Rejection applies only when more than 5% of the representative sample fails the agreed specifications.'
]
for row,val in zip(t.rows,values):
    row.cells[1].text=val
# Align operative clauses with fixed values and the named delivery city.
replacements={
'Delivery Location: Delivery is proposed to the FFINT Enterprise receiving facility at Adjeikojo, Tema, subject to the Buyer confirming that the facility will receive maize. The delivery point and any transport cost adjustment must be agreed in writing before signing.':'Delivery Location: Deliver maize to FFINT Enterprise, Tema, Ghana.',
'Proposed Price Reference: Schedule A records a non-binding market reference only. The final price, unit and any transport adjustment must be agreed in writing by both Parties before delivery; no purchase price is fixed by the market reference alone.':'Price: GH¢3,760 per metric tonne, equivalent to GH¢188 per 50 kg bag.',
'Payment Window: The proposed payment period is 30 days after receipt of the delivery invoice and written quality acceptance. The Parties must confirm and record the payment period in Schedule A before signing.':'Payment Window: The Buyer shall pay within 30 days after delivery, invoice and written quality acceptance.'
}
for para in d.paragraphs:
    if para.text in replacements: para.text=replacements[para.text]
    if para.text.startswith('The Schedule A terms marked proposed'):
        para.clear()
        para.add_run('The quantity, crop year, delivery dates and testing costs are not specified in the available terms. Enter these figures and dates in the blank fields before signing.')
# Remove external reference hyperlinks and their trailing citation text by clearing any notes paragraph that contains the prior sources.
for para in d.paragraphs:
    if 'Market reference:' in para.text or 'Mansa Markets' in para.text or 'Ghana MoFA maize production guide' in para.text:
        para.clear()
# Remove hyperlink relationships that were only used for the deleted references.
for rid,rel in list(d.part.rels.items()):
    if rel.reltype.endswith('/hyperlink'):
        del d.part.rels[rid]
d.save(out)
print(out)
