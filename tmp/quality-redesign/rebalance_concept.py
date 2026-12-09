from pathlib import Path
p=Path('tmp/quality-redesign/build_concept.py'); s=p.read_text(encoding='utf-8')
start=s.index("story += sec('Expected marginal impact',[")
end=s.index("story += sec('Pilot budget request',[")
impact=s[start:end]
s=s[:start]+s[end:]
s=s.replace("story += [Spacer(1,2*mm),call,PageBreak()]\nstory += [Spacer(1,1*mm),P('Impact, economics and scale','TitleX')]", "story += [Spacer(1,2*mm),call,Spacer(1,1*mm)]\n"+impact+"story += [PageBreak(),Spacer(1,1*mm),P('Economics and scale','TitleX')]")
s=s.replace("At harvest, disclose cash-loan terms, check grain dryness, and record the weight and condition of two PICS bags per farmer.", "Before harvest, disclose loan charges and cap each cash advance at a conservative share of the harvest-time value of the dry maize in two PICS bags; then check dryness and record each bag.")
s=s.replace("record current storage, grain sales and household cash needs.", "record current storage, grain sales and household cash needs. Enroll a matched 50-farmer comparison cohort that receives no bundle during this pilot season.")
s=s.replace("The primary impact measure is additional net cash per kilogram sold after storage and credit costs, versus the farmer’s harvest-time sale value; GPF will also track physical loss, sale timing and loan repayment.", "The primary impact measure is additional net cash per kilogram sold after storage and credit costs, versus the farmer’s harvest-time sale value and a matched 50-farmer comparison cohort; GPF will also track physical loss, sale timing and loan repayment.")
p.write_text(s,encoding='utf-8')
