from docx import Document
from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx')
d=Document(p)
# Table 1 is Schedule A.
t=d.tables[1]
for row in t.rows:
    label=row.cells[0].text.strip()
    if label=='Contracted quantity and unit': row.cells[1].text='100 metric tonnes'
    elif label=='Production year': row.cells[1].text='________'
# Add role designation across the agreement while preserving run formatting.
for para in d.paragraphs:
    for run in para.runs:
        if 'Producer' in run.text:
            run.text=run.text.replace('Producer','Producer and Aggregator')
        if 'producer' in run.text:
            run.text=run.text.replace('producer','producer and aggregator')
# Ensure the opening identification and core schedule clauses are explicit.
d.paragraphs[5].runs[0].text='The Producer and Aggregator:'
d.paragraphs[5].runs[1].text=' GRAINY PALACE FARMS, located at Begoro, Eastern Region, Ghana (the “Producer and Aggregator”).'
d.paragraphs[9].text='The Producer and Aggregator shall harvest and supply Obatanpa white maize for human consumption, in Ghana Grade 2, from Begoro, Eastern Region, Ghana. The crop year is to be entered in Schedule A.'
d.paragraphs[12].runs[1].text=' The Producer and Aggregator shall supply 100 metric tonnes of maize during the delivery period stated in Schedule A.'
d.paragraphs[14].text='Delivery Location: Deliver maize to FFINT Enterprise, Tema, Ghana.'
d.paragraphs[18].runs[1].text=' Ghana Grade 2, as stated in Schedule A. Grading shall comply with applicable Ghana requirements, including L.I. 2428.'
d.paragraphs[31].runs[1].text=' The fixed price is GH¢3,760 per metric tonne, equivalent to GH¢188 per 50 kg bag, as stated in Schedule A.'
d.paragraphs[32].text='Price: GH¢3,760 per metric tonne, equivalent to GH¢188 per 50 kg bag.'
d.paragraphs[34].text='Payment Window: The Buyer shall pay within 30 days after delivery, invoice and written quality acceptance.'
# Remove unresolved delivery-date placeholders from body; the date fields are in Schedule A.
for para in d.paragraphs:
    if para.text.startswith('Delivery Windows:'):
        para.text='Delivery Windows: Harvest and delivery shall occur during the delivery period stated in Schedule A.'
    if para.text.startswith('Quantity, crop year, delivery dates') or para.text.startswith('The quantity, crop year, delivery dates'):
        para.text='The crop year and delivery dates must be entered in the blank fields before signing.'
# Signature panel title and remove place-of-signing prompts from both parties.
for table in d.tables:
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                for run in para.runs:
                    if run.text=='PRODUCER': run.text='PRODUCER AND AGGREGATOR'
                    if 'Place signed:' in run.text:
                        run.text=run.text.split('Place signed:')[0].rstrip()
# Set fixed quantity explicitly in Schedule A and remove crop year assumptions.
d.save(p)
print(p)
