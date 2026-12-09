from pathlib import Path
import re
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
for filename in ['build_maize_postharvest_concept.py','build_sweetpotato_concept.py']:
    p=root/'tmp'/'quality-redesign'/filename
    s=p.read_text(encoding='utf-8-sig')
    orig=s
    for name in ['Jeffrey Nkansah Dampare','Stephanie Emefa']:
        s,n=re.subn(r"^\s*\('"+re.escape(name)+r"'.*?\),\s*\n",'',s,flags=re.M)
        if n!=1: raise RuntimeError(f'{filename}: expected one {name} row, removed {n}')
    if filename=='build_maize_postharvest_concept.py':
        s=s.replace('Founder / CEO. Leads farmer recruitment, finance and buyer partnerships, data analysis and reporting. Currently works as a data analyst and software engineer; built the Grainy Palace Farms website. Completed GIZ agribusiness courses.','Founder / CEO. Data analyst and software engineer; built the Grainy Palace Farms website. Leads finance and buyer partnerships, data analysis and reporting, with a full-time pilot commitment if selected.')
        s=s.replace('Will transition to full-time pilot leadership if selected, including analysis and website development.','Full-time during the pilot if selected, including analysis and website development.')
    p.write_text(s,encoding='utf-8')

p=root/'tmp'/'quality-redesign'/'build_application_intake_form.py'
s=p.read_text(encoding='utf-8-sig')
s=s.replace('One-page CV for Gideon, Gene, Jeffrey and Stephanie','One-page CV for Gideon and Gene')
start=s.index('doc.add_page_break()\n# Page 5: Jeff and Stephanie resumes')
end=s.index('# Page 6: organization disclosure and attachment checklist',start)
# Keep a single page break before the organization-disclosure page, now page 5.
s=s[:start]+'doc.add_page_break()\n# Page 5: organization disclosure and attachment checklist\n'+s[end+len('# Page 6: organization disclosure and attachment checklist\n'):]
p.write_text(s,encoding='utf-8')
print('Updated maize and sweet-potato concept builders and intake-form builder.')
