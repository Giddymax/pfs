from pathlib import Path
p=Path('tmp/quality-redesign/build_concept.py'); s=p.read_text(encoding='utf-8')
s=s.replace('Before harvest, disclose loan charges and cap each cash advance at a conservative share of the harvest-time value of the dry maize in two PICS bags; then check dryness and record each bag.', 'Before harvest, disclose charges; size each cedi advance to a conservative share of the two bags’ harvest-time maize value (budgeted average: US$85 equivalent), then check grain dryness and record each bag.')
p.write_text(s,encoding='utf-8')
