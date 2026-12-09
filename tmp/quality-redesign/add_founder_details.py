from pathlib import Path
p=Path('tmp/quality-redesign/build_concept.py'); s=p.read_text(encoding='utf-8')
old="('Founding lead, Grainy Palace Farms<br/><i>Name and CV to attach</i>','Accountable for Begoro pilot, lender agreement, farmer recruitment, bag tracking and measurement.','Based in Begoro, Eastern Region. Founder’s relevant experience and current commitments to be completed before submission.')"
new="('Gideon Adamali Kpodonu<br/><b>Founder / venture lead</b>','Leads the Begoro pilot, lender MOU, farmer recruitment, bag tracking and measurement. Based in Begoro, Eastern Region.','Will commit full-time through one full harvest season if selected. Championed a fully mechanized borehole for Kyebi’s Zongo community through the Australian High Commission’s Direct Aid Program; led community education on illegal-mining water risks and sustainable agriculture; secured sweet-potato and cocoyam offtake agreements for farmers.')"
if old not in s: raise RuntimeError('Founder placeholder not found')
s=s.replace(old,new)
p.write_text(s,encoding='utf-8')
