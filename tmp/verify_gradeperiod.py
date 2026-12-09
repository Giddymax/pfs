from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-2027-2029.docx';d=Document(p)
texts=[x.text for x in d.paragraphs]
for t in d.tables:
 for row in t.rows: texts.extend(c.text for c in row.cells)
print('Grade 2 occurrences:',sum(x.count('Grade 2') for x in texts))
print('Grade 1 occurrences:',sum(x.count('Grade 1') for x in texts))
print('Period occurrences:',[(i,x) for i,x in enumerate(texts) if 'March 2027' in x])
