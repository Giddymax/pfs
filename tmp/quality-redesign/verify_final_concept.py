import pdfplumber,re
from pathlib import Path
p=Path('output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf')
with pdfplumber.open(p) as d:
 assert len(d.pages)==2
 t=' '.join((x.extract_text() or '') for x in d.pages)
 t=re.sub(r'\s+',' ',t)
 for q in ['Gideon Adamali Kpodonu','full-time through one full harvest season','Australian High Commission','Direct Aid Program','Kyebi','sweet-potato and cocoyam','US$19,900','US$85 equivalent','100,000 smallholder farmers','50-farmer comparison cohort']:
  assert q.lower() in t.lower(),q
 assert p.stat().st_size < 4*1024*1024
 print('Verified two-page PDF, required content and size:',p.stat().st_size,'bytes')
