from pathlib import Path
p=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\build_gideon_cv.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace('normal.font.size=Pt(11.5)','normal.font.size=Pt(10.7)')
s=s.replace('normal.paragraph_format.space_after=Pt(3.0)','normal.paragraph_format.space_after=Pt(2.5)')
s=s.replace('normal.paragraph_format.line_spacing=1.04','normal.paragraph_format.line_spacing=1.0')
p.write_text(s,encoding='utf-8')
