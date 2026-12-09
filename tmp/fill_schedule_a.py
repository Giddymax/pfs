from docx import Document
from docx.shared import Pt
from pathlib import Path
src=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx')
out=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Schedule-A-Completed.docx')
d=Document(src)
t=d.tables[1]
values=[
'Obatanpa (white dent maize; Ghana-released open-pollinated variety, suitable across Ghana’s agro-ecologies)',
'2026 harvest, subject to confirmation of the actual crop year and harvest lot',
'Food-grade white maize for human consumption; confirm any additional buyer processing requirements before delivery',
'Ghana Grade 2, proposed; buyer to confirm grade and applicable acceptance limits before signing',
'To be agreed by the Parties and entered in metric tonnes before signing',
'To be agreed in writing by the Parties before signing, including delivery dates or a delivery window',
'FFINT Enterprise receiving facility at Adjeikojo, Tema, proposed for maize; Buyer to confirm receiving-site acceptance and delivery arrangements before signing',
'Proposed reference: GH¢3,760 per metric tonne (GH¢188 per 50 kg bag), based on white maize Grade 2 quoted at Wa on 2 December 2026. This is a market reference only, not an agreed farmgate or Tema delivered price. Final price, transport adjustment and pricing unit must be agreed in writing before delivery.',
'Proposed: within 30 days after delivery, invoice and written quality acceptance. Confirm and agree before signing.',
'Representative sampling at delivery; moisture measured with a calibrated moisture meter. Any additional laboratory tests, sampling protocol and cost allocation to be agreed in writing before delivery.',
'Comply with applicable Ghana food-safety requirements, including L.I. 2428. Any required aflatoxin test shall use an approved laboratory; test threshold, sampling protocol and payment responsibility to be confirmed before delivery.',
'Clean, sound 50 kg bags, free from contamination and suitable for food-grade maize; packaging and marking to comply with applicable Ghana requirements, including L.I. 2428.',
'Clause 3 rejection rule applies: rejection only where more than 5% of the representative inspection sample fails the agreed specifications. No additional penalty or remedy applies unless stated here and signed by both Parties.'
]
for row,val in zip(t.rows,values):
    row.cells[1].text=val
    for p in row.cells[1].paragraphs:
        for r in p.runs: r.font.size=Pt(9)
# Resolve main agreement placeholders where applicable and align terms to the completed schedule.
replacements={
'The Producer agrees to harvest and supply maize grain (Zea mays) grown in [production area / farm locations]. Variety, production year, intended use, grade and any other crop details shall be recorded in Schedule A.':'The Producer agrees to harvest and supply food-grade maize grain (Zea mays) from the Producer’s production area in Ghana. The variety, crop year, intended use and grade are proposed in Schedule A and must be confirmed by both Parties before signing.',
'Delivery Location: All maize shall be delivered to [agreed delivery location], unless the Parties agree otherwise in writing.':'Delivery Location: Delivery is proposed to the FFINT Enterprise receiving facility at Adjeikojo, Tema, subject to the Buyer confirming that the facility will receive maize. The delivery point and any transport cost adjustment must be agreed in writing before signing.',
'Agreed Price: GHS [amount] per [metric tonne / 50 kg bag]. The unit, price and any adjustments must be agreed in writing before delivery; no price is fixed until completed in Schedule A.':'Proposed Price Reference: Schedule A records a non-binding market reference only. The final price, unit and any transport adjustment must be agreed in writing by both Parties before delivery; no purchase price is fixed by the market reference alone.',
'Payment Window: The Buyer shall pay within [number] days after receiving the delivery invoice and written quality acceptance, subject to any testing arrangement in Schedule A.':'Payment Window: The proposed payment period is 30 days after receipt of the delivery invoice and written quality acceptance. The Parties must confirm and record the payment period in Schedule A before signing.'
}
for p in d.paragraphs:
    if p.text in replacements:
        p.text=replacements[p.text]
# Replace Schedule A instruction line with a note clarifying which points remain subject to agreement.
for p in d.paragraphs:
    if p.text=='The Parties should complete Schedule A and resolve all bracketed terms before signing.':
        p.text='The Schedule A terms marked proposed or to be agreed require written confirmation by both Parties before signing or delivery.'
# Add source note after schedule table using the existing following paragraph if it exists.
for p in d.paragraphs:
    if p.text.startswith('The Schedule A terms marked proposed'):
        p.add_run('\nMarket reference: Ghana white maize Grade 2, Wa, GH¢3,760/MT on 2 December 2026; reference only. Variety information: Ghana Ministry of Food and Agriculture maize production guide (Obatanpa).')
        for r in p.runs: r.font.size=Pt(8)
d.save(out)
print(out)
