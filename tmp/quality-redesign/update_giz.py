from pathlib import Path
p=Path('tmp/quality-redesign/build_concept.py'); s=p.read_text(encoding='utf-8')
old="Will commit full-time through one full harvest season if selected. Championed a fully mechanized borehole for Kyebi’s Zongo community through the Australian High Commission’s Direct Aid Program; led community education on illegal-mining water risks and sustainable agriculture; secured sweet-potato and cocoyam offtake agreements for farmers."
new="Will lead full-time from Begoro through one full harvest season if selected. Completed GIZ agribusiness courses (certificates available). Championed a fully mechanized borehole for Kyebi’s Zongo community through the Australian High Commission’s Direct Aid Program; receipts, honour certificates and photos document the project. Led community education on illegal-mining water risks and sustainable agriculture, and secured sweet-potato and cocoyam offtake agreements for farmers."
if old not in s: raise RuntimeError('Founder biography text not found')
s=s.replace(old,new)
p.write_text(s,encoding='utf-8')
