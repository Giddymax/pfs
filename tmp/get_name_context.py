from pathlib import Path
for n in ['build_sweetpotato_concept.py','build_root_crop_concept.py','build_team_cvs.py']:
 p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp')/'quality-redesign'/n if 'concept.py' in n else Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp')/n
 s=p.read_text(encoding='utf-8-sig')
 for key in ['Jeffrey Nkansah Dampare','Stephanie Emefa']:
  i=s.find(key)
  if i>=0: print('\n',n,key,'\n',s[max(0,i-250):i+350])
