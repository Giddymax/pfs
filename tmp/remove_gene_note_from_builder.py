from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\build_team_cvs.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("'Confirm Gene’s pilot availability and add the name of his current food-safety laboratory employer, if appropriate. CV details condensed from his supplied academic CV.'",'None')
if 'Confirm Gene’s pilot availability and add the name of his current food-safety laboratory employer, if appropriate. CV details condensed from his supplied academic CV.' in s:
    raise RuntimeError('Builder note not removed')
p.write_text(s,encoding='utf-8')
