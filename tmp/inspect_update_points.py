from pathlib import Path
for f in [r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_maize_postharvest_concept.py',r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_application_intake_form.py']:
 s=Path(f).read_text(encoding='utf-8-sig')
 print('\n###',Path(f).name)
 for key in ['Two local field agents','Gene’s pilot availability','One-page CV for Gideon']:
  i=s.find(key)
  if i>=0: print(s[max(0,i-300):i+500])
