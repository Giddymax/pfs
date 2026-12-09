from pathlib import Path
p=Path('tmp/quality-redesign/build_ffint.py')
s=p.read_text(encoding='utf-8').replace('GPF officer','Grainy Palace Farms officer').replace('unless GPF asks','unless Grainy Palace Farms asks').replace('GPF records each delivery','Grainy Palace Farms records each delivery')
p.write_text(s,encoding='utf-8')
