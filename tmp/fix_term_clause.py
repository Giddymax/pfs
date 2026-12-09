from docx import Document
src=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\maize-grade1-final.docx'
out=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\docx\Grainy-Palace-Farms-Maize-Offtake-Agreement-2027-2029-Final.docx'
d=Document(src)
for para in d.paragraphs:
    if para.text.startswith('8.1 This Agreement shall commence'):
        para.text='8.1 This Agreement shall run for a two-year term from March 2027 to March 2029.'
d.save(out)
print(out)
