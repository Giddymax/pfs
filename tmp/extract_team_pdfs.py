from pypdf import PdfReader
from pathlib import Path
ps = [Path(r'C:\Users\Grainy Palace\Downloads\Gene_Emmanuel_Godson_WorldVeg_CV_Revised_Minimal (1) - Copy.pdf'), Path(r'C:\Users\Grainy Palace\Downloads\Appli GENE.pdf')]
for p in ps:
    reader = PdfReader(str(p))
    print(f'--- {p.name} pages={len(reader.pages)} ---')
    for i, page in enumerate(reader.pages):
        print(f'[PAGE {i+1}]\n{page.extract_text() or ""}')
