p='tmp/build_offtake_agreements.py'
s=open(p,encoding='utf-8').read()
old="note=m.add_paragraph('The Parties should complete Schedule A and resolve all bracketed terms before signing.');note.paragraph_format.space_before=Pt(6)\nfor r in note.runs:r.italic=True;r.font.name='Arial';r.font.size=Pt(9)\nmp=out/'Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx';m.save(mp)"
new="note=m.add_paragraph('The Parties should complete Schedule A and resolve all bracketed terms before signing.');note.paragraph_format.space_before=Pt(6)\nfor r in note.runs:r.italic=True;r.font.name='Arial';r.font.size=Pt(9)\n# Place the commercial schedule before the execution block.\nwitness=p[57]._p\nfor element in (q._p,t._tbl,note._p): witness.addprevious(element)\nmp=out/'Grainy-Palace-Farms-Maize-Offtake-Agreement-Draft.docx';m.save(mp)"
if old not in s: raise SystemExit('target not found')
open(p,'w',encoding='utf-8').write(s.replace(old,new))
