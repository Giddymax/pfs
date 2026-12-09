from pathlib import Path
from pypdf import PdfReader
base=Path(r'F:\OPC\TUTORIALS\CERTIFICATES')
paths=sorted(list((base/'EXCEL').glob('*.pdf'))+list((base/'DATA ANALYTICS').glob('*.pdf')))
for path in paths:
    if 'DAC8-Case' in path.name: continue
    reader=PdfReader(str(path)); txt='\n'.join(p.extract_text() or '' for p in reader.pages)
    print('\n###',path.name,'\n',txt[:1400])
