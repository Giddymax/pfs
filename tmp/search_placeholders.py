from zipfile import ZipFile
for path in ['output/docx/Grainy-Palace-Farms-Sweet-Potato-Offtake-Agreement.docx','output/docx/Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx']:
 print(path)
 with ZipFile(path) as z:
  for n in z.namelist():
   if n.endswith('.xml'):
    txt=z.read(n).decode('utf-8','ignore')
    if 'Cite your source here' in txt or 'source here' in txt: print('PLACEHOLDER',n)
