from pathlib import Path
p=Path('tmp/quality-redesign/build_concept.py')
s=p.read_text(encoding='utf-8').replace("[44*mm,A4[0]-30*mm-44*mm]))", "[44*mm,A4[0]-30*mm-44*mm])])")
p.write_text(s,encoding='utf-8')
