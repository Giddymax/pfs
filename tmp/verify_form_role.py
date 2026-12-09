from docx import Document
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\form_verify.docx';d=Document(p);t='\n'.join(x.text for x in d.paragraphs)+'\n'+'\n'.join(c.text for tb in d.tables for row in tb.rows for c in row.cells)
print('worksheet role item', 'Stephanie Amekudzi’s pilot commitment' in t, 'CV checklist','One-page CV for Gideon, Gene and Stephanie Amekudzi' in t,'confirmed status','Committed; hours to confirm' in t)
