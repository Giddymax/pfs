from zipfile import ZipFile
for p in [r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx',r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Sweet-Potato-Offtake-Agreement.docx']:
 try:
  with ZipFile(p) as z: print(p,z.testzip(),len(z.namelist()))
 except Exception as e: print(type(e).__name__,e)
