from pypdf import PdfReader
p=r'F:\OPC\DAP\G.D\AUSTRALIAN DAP PROJECTS\BOREHOLE PROJECT\AQUITTAL REPORT\AQUITTAL REPORT.pdf'
r=PdfReader(p)
print('pages',len(r.pages))
for i,page in enumerate(r.pages):
    t=page.extract_text() or ''
    print(f'\n--- PAGE {i+1} ---\n{t[:6000]}')
