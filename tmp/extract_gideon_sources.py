from pathlib import Path
from pypdf import PdfReader
paths = [
Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\ATINGI\8679942087GK.pdf'),
Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\ATINGI\MASTER CERTIFICATE.pdf'),
Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\ATINGI\Creating an Investment-Ready Agribusiness.pdf'),
Path(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\ATINGI\Climate Smart Agribusiness Adaptation.pdf'),
Path(r'F:\OPC\DAP\CK\K.P\gideon adamali kpodonu.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\EXCEL\EVERYDAY EXCEL SPECIALIZATION.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\EXCEL\EVERYDAY EXCEL, PART 1.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\EXCEL\EVERYDAY EXCEL, PART 2.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\EXCEL\EVERYDAY EXCEL, PART 3(PROJECTS).pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\ASK QUESTIONS TO MAKE DATA-DRIVEN DECISIONS CERT.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\Coursera XQUPGE3JSBV2.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\DATA ANALYSIS WITH R PROGRAMMING.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\FOUNDATIONS(DATA DATA EVERYWHERE).pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\GOOGLE DATA ANALYTICS.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\GoogleDataAnalyticsCertificate_Badge20221229-30-xpyetz.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\PREPARE DATA FOR EXPLORATION CERT.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\PROCESS DATA FROM DIRTY TO CLEAN.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\SHARE DATA THROUGH THE ART OF VISUALIZATION.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\aacF81H_TsWnBfNR_x7FIg_36299b28fa0c4a5aba836111daad12f1_DAC8-Case-Study-1.pdf'),
Path(r'F:\OPC\TUTORIALS\CERTIFICATES\DATA ANALYTICS\ANALYZE DATA TO ANSWER QUESTIONS.pdf'),
]
for path in paths:
    print('\n###', path.name, 'exists=', path.exists())
    if not path.exists():
        continue
    try:
        reader=PdfReader(str(path))
        print('pages=',len(reader.pages))
        for i,page in enumerate(reader.pages):
            text=page.extract_text() or ''
            if i==0 or 'gideon' in text.lower() or 'issued' in text.lower():
                print(f'-- page {i+1} --\n{text[:2000]}')
    except Exception as e: print('ERROR',e)
