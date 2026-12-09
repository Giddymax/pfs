from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_maize_postharvest_concept.py')
s=p.read_text(encoding='utf-8-sig')
old=" ('Gene Emmanuel Godson','Food Safety Lab Technician; MPhil Crop Science, University of Ghana. Supports grain-quality and food-safety checks and lot records.','Begoro, Eastern Region, Ghana','Current role: Food Safety Lab Technician; pilot availability to be coordinated.'),\n ('Two local field agents, to recruit'"
new=" ('Gene Emmanuel Godson','Food Safety Lab Technician; MPhil Crop Science, University of Ghana. Supports grain-quality and food-safety checks and lot records.','Begoro, Eastern Region, Ghana','Current role: Food Safety Lab Technician; pilot availability to be coordinated.'),\n ('Stephanie Amekudzi','Proposed Communications and Community Engagement Officer. Coordinates farmer outreach, prepares clear participant information, gathers farmer feedback and documents community-facing results; Gene reviews crop guidance and the authorized lender reviews loan terms.','Begoro, Eastern Region, Ghana','Pilot availability to be confirmed; ongoing Youth Thinking and Behaviour Photography Project.'),\n ('Two local field agents, to recruit'"
if old not in s: raise RuntimeError('Maize team insertion point not found')
s=s.replace(old,new)
p.write_text(s,encoding='utf-8')

p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_application_intake_form.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("('Gene’s pilot availability','Needs confirmation','Time commitment and current work arrangements')], [1.75,1.4,3.25],9.2)","('Gene’s pilot availability','Needs confirmation','Time commitment and current work arrangements'),\n    ('Stephanie Amekudzi’s pilot availability','Needs confirmation','Confirm time commitment and schedule for ongoing photography project')], [1.75,1.4,3.25],9.2)")
s=s.replace('One-page CV for Gideon and Gene','One-page CV for Gideon, Gene and Stephanie Amekudzi')
p.write_text(s,encoding='utf-8')
print('Updated concept team role and application readiness form.')
