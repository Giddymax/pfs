p='tmp/build_offtake_agreements.py'
s=open(p,encoding='utf-8').read()
old="    setp(ps[57],one('IN WITNESS WHEREOF, the Parties have executed this Agreement on the date written above.',True,12))\n    clean_signature(doc)"
new="    # Standardize party terms and fix possessives in the inherited legal clauses.\n    for i in [49,50,51,52]:\n        ps[i].text=ps[i].text.replace('Seller','Producer').replace('Agricultural Products','produce')\n    ps[55].text=ps[55].text.replace('indemnifying Partys','indemnifying Party’s')\n    ps[56].text=ps[56].text.replace('The Buyers total','The Buyer’s total')\n    setp(ps[57],one('IN WITNESS WHEREOF, the Parties have executed this Agreement on the date written above.',True,12))\n    clean_signature(doc)"
if old not in s: raise SystemExit('common insertion target missing')
s=s.replace(old,new)
old2="        cell_text(t.cell(4,j),'Date: 2/12/2026     Place signed: __________________')\n    # borders and consistent padding"
new2="        cell_text(t.cell(4,j),'Date: 2/12/2026     Place signed: __________________')\n    # Keep each signature row intact if Word paginates the document.\n    for row in t.rows:\n        trPr=row._tr.get_or_add_trPr();cant=OxmlElement('w:cantSplit');trPr.append(cant)\n    # borders and consistent padding"
if old2 not in s: raise SystemExit('signature insertion target missing')
s=s.replace(old2,new2)
open(p,'w',encoding='utf-8').write(s)
