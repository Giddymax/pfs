from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Schedule-A-Completed.docx'
d=Document(p)
for i,x in enumerate(d.paragraphs):
 if 48<=i<=62: print(i,repr(x.text),'breakbefore',x.paragraph_format.page_break_before,'xmlbreak',x._p.xml.count('w:type="page"'))
