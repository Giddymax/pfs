import pdfplumber
p='output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf'
with pdfplumber.open(p) as d:
 assert len(d.pages)==2, len(d.pages)
 t='\n'.join(x.extract_text() or '' for x in d.pages)
 for q in ['Gideon Adamali Kpodonu','full-time through one full harvest season','Australian High Commission','Kyebi','sweet-potato and cocoyam','US$19,900','US$85 equivalent','100,000 smallholder farmers']:
  assert q.lower() in t.lower(),q
 print('Final check passed: two-page limit, founder profile, commitment, pilot model, budget and five-year vision present.')
