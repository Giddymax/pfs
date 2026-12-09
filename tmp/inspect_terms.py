from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-Fixed-Schedule.docx';d=Document(p)
for i in range(30,36):
 x=d.paragraphs[i];print(i,repr(x.text),[(r.text,r.bold) for r in x.runs])
