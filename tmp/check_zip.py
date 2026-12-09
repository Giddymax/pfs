from pathlib import Path
from zipfile import ZipFile
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx')
print(p.exists(),p.stat().st_size)
try:
 with ZipFile(p) as z: print(z.testzip(),len(z.namelist()))
except Exception as e: print(type(e).__name__,e)
