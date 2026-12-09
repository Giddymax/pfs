from pathlib import Path
p=Path('tmp/quality-redesign/build_ffint.py')
s=p.read_text(encoding='utf-8').replace("OUT=Path('output/pdf/GPF-Sweet-Potato-Quality-Standards-Redesigned.pdf')", "OUT=Path('output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf')")
p.write_text(s,encoding='utf-8')
