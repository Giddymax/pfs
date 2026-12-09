import pdfplumber,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
files=[Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\D-Prize_Agriculture_Post-Harvest_Support.pdf'),Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\Round 1 Application Packet.pdf')]
for p in files:
 print('\n'+'='*90+'\nFILE:',p.name)
 with pdfplumber.open(p) as pdf:
  print('PAGES:',len(pdf.pages))
  for i,page in enumerate(pdf.pages): print(f'\n--- PAGE {i+1} ---\n'+(page.extract_text(layout=False) or '[No extractable text]'))
