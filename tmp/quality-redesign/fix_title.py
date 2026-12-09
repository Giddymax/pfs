from pathlib import Path
p=Path('tmp/quality-redesign/build_ffint.py')
s=p.read_text(encoding='utf-8')
s=s.replace("styles.add(ParagraphStyle('TitleX',fontName='FFINTB',fontSize=23,leading=26,textColor=WHITE,spaceAfter=3))", "styles.add(ParagraphStyle('TitleX',fontName='FFINTB',fontSize=23,leading=26,textColor=WHITE,spaceAfter=3))\nstyles.add(ParagraphStyle('LogoX',fontName='FFINTB',fontSize=17,leading=19,textColor=WHITE))")
s=s.replace("P('FFINT<br/>ENTERPRISE','TitleX')", "P('FFINT<br/>ENTERPRISE','LogoX')")
p.write_text(s,encoding='utf-8')
