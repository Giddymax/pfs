from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\build_gideon_cv.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("Africa's Agri-Business", "Africa’s Agri-Business")
p.write_text(s,encoding='utf-8')
