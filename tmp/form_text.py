from docx import Document
p='output/docx/Grainy-Palace-Farms-D-Prize-Application-Information-Form.docx'
d=Document(p)
for x in d.paragraphs: print(x.text)
for t in d.tables:
 for r in t.rows: print(' | '.join(c.text.replace('\n',' / ') for c in r.cells))
