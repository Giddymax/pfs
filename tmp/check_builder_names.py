from pathlib import Path
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs')
keys=['Jeffrey Nkansah Dampare','Jeffrey Nkansah','Stephanie Emefa']
for p in [*root.glob('tmp/quality-redesign/*.py'),root/'tmp'/'build_team_cvs.py']:
    if p.exists():
        s=p.read_text(encoding='utf-8-sig')
        hits=[(k,s.count(k)) for k in keys if k in s]
        if hits: print(p.name,hits)
