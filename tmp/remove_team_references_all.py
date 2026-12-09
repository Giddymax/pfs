from pathlib import Path
import re
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
# Remove the former team members from the older sweet-potato concept narrative too.
p=root/'tmp'/'quality-redesign'/'build_sweetpotato_concept.py'
s=p.read_text(encoding='utf-8-sig')
s=s.replace('Gene Emmanuel Godson will lead crop-quality and food-safety checks. Jeffrey Nkansah Dampare and Stephanie Emefa will lead field operations and finance. If funded, we plan to recruit two field agents locally.','Gene Emmanuel Godson will lead crop-quality and food-safety checks. Grainy Palace Farms will manage pilot finance with the authorized finance partner. If funded, we plan to recruit two field agents locally for farmer support and field inspections.')
if 'Jeffrey Nkansah Dampare' in s or 'Stephanie Emefa' in s: raise RuntimeError('Names remain in sweet-potato builder')
p.write_text(s,encoding='utf-8')
# Remove those team rows from the root-crop builder as well.
p=root/'tmp'/'quality-redesign'/'build_root_crop_concept.py'
s=p.read_text(encoding='utf-8-sig')
for name in ['Jeffrey Nkansah Dampare','Stephanie Emefa']:
    s,n=re.subn(r"^\s*\('"+re.escape(name)+r"'.*?\),\s*\n",'',s,flags=re.M)
    if n!=1: raise RuntimeError(f'root-crop expected 1 {name} row, got {n}')
p.write_text(s,encoding='utf-8')
# Ensure the team-CV builder no longer generates their pages.
p=root/'tmp'/'build_team_cvs.py'
s=p.read_text(encoding='utf-8-sig')
s,n1=re.subn(r"\nadd_cv\(\n    'Jeffrey Nkansah Dampare',.*?(?=\nadd_cv\(\n    'Stephanie Emefa')",'',s,flags=re.S)
s,n2=re.subn(r"\nadd_cv\(\n    'Stephanie Emefa',.*?(?=\n# Keep paragraphs readable)", '',s,flags=re.S)
if (n1,n2)!=(1,1): raise RuntimeError(f'team CV builder remove calls: {n1},{n2}')
p.write_text(s,encoding='utf-8')
print('Updated all current concept and CV builders to exclude the two names.')
