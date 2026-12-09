from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\build_stephanie_amekudzi_cv.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("('Head of Communications / Content Creation','Global World Citizens','Dates to be added'", "('Head of Communications / Content Creation','Global World Citizens','2020–2023'")
s=s.replace("('Community Police / DOVVSU','Ghana Police Service','2025–Present'", "('Community Police / DOVVSU','Ghana Police Service','2024–2025'")
s=s.replace("('Teacher','Organization not disclosed',''", "('Teacher','IKERICO Basic School','2023–2024'")
if any(x in s for x in ['Dates to be added','2025–Present','Organization not disclosed']): raise RuntimeError('Old CV values remain')
p.write_text(s,encoding='utf-8')
