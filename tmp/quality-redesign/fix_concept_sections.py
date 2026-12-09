from pathlib import Path
p=Path('tmp/quality-redesign/build_concept.py'); s=p.read_text(encoding='utf-8')
old="story += [Spacer(1,2*mm),call,PageBreak()]\n\nstory += [Spacer(1,1*mm),P('Impact, economics and scale','TitleX')]"
new="""story += [Spacer(1,2*mm),call,Spacer(1,1*mm)]
story += sec('Expected marginal impact',[
 P('Compared with selling maize immediately because cash is short or storing it with inadequate protection, participating households gain the option to borrow at harvest and hold a measured share of dry maize safely. The primary impact measure is additional net cash per kilogram sold after storage and credit costs, versus the farmer’s harvest-time sale value and a matched 50-farmer comparison cohort; GPF will also track physical loss, sale timing and loan repayment.','BodyX')])
story += sec('Distribution targets',[
 data_table(['Period','Bundles distributed','Farmers directly helped'],[
  ('First 3 months (pilot)','100 loan + storage bundles','100'),
  ('1 year','500 bundles','500'),
  ('2 years','2,500 bundles','2,500')],[53*mm,69*mm,A4[0]-30*mm-122*mm]),
 P('One bundle is one cash loan plus two PICS bags for one farmer. Expansion is conditional on positive farmer net returns and acceptable repayment.','TinyX')])
story += [PageBreak(),Spacer(1,1*mm),P('Economics and scale','TitleX')]"""
if old not in s: raise RuntimeError('Expected insertion point not found')
s=s.replace(old,new)
p.write_text(s,encoding='utf-8')
