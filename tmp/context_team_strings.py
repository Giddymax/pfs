from pathlib import Path
for p in [Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_maize_postharvest_concept.py'),Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_sweetpotato_concept.py'),Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\quality-redesign\build_application_intake_form.py')]:
    print('\n###',p.name)
    s=p.read_text(encoding='utf-8-sig')
    for key in ['Jeffrey Nkansah Dampare','Jeffrey Nkansah','Stephanie Emefa','Gideon']:
        i=s.find(key)
        if i>=0: print(s[max(0,i-300):min(len(s),i+500)])
