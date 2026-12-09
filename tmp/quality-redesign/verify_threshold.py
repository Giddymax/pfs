import pdfplumber
p='output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf'
with pdfplumber.open(p) as d:
 text='\n'.join(page.extract_text() or '' for page in d.pages)
 assert len(d.pages)==3
 assert 'more than 5% total defects is rejected and returned to the farmer' in text
 assert 'more than 10% total defects' not in text
 assert '[e.g., 5%]' not in text
 print('Verified 3 pages and the 5% rule; old threshold and placeholder absent.')
