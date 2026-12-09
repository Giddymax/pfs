from zipfile import ZipFile
from pathlib import Path
from pypdf import PdfReader
zpath=Path('output/Grainy-Palace-Farms-D-Prize-Application-Files.zip')
with ZipFile(zpath) as z:
 print('ZIP TEST',z.testzip())
 for n in z.namelist():
  print(n)
  if n.lower().endswith('.pdf'):
   data=z.read(n); import io
   r=PdfReader(io.BytesIO(data)); print('  pages',len(r.pages),'bytes',len(data))
