from pypdf import PdfReader
files=[r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\Round 1 Application Packet.pdf',r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\D-Prize_Agriculture_Post-Harvest_Support.pdf',r'output\pdf\Grainy-Palace-Farms-D-Prize-Post-Harvest-Maize-Concept-Note.pdf',r'output\pdf\Grainy-Palace-Farms-Team-CVs-Combined.pdf']
for f in files:
 print('\n###',f)
 r=PdfReader(f); print('PAGES',len(r.pages))
 for i,p in enumerate(r.pages): print(f'--PAGE {i+1}--\n'+(p.extract_text() or ''))
