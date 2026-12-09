from pathlib import Path
p=Path('tmp/quality-redesign/build_ffint.py')
s=p.read_text(encoding='utf-8')
s=s.replace("canvas.drawString(17*mm,9.5*mm,'FFINT Enterprise  |  Sweet potato offtake')", "canvas.drawString(17*mm,9.5*mm,'FFINT Enterprise  |  Sweet potato')")
s=s.replace("meta_data=[[meta('Buyer','FFINT Enterprise'),meta('Delivery point','Adjeikojo, Tema')],[meta('Buyer address','P.O. Box CO 2759, Tema'),meta('Contract product','Red sweet potato, Oriental Sweet')],[meta('Offtake target','22 metric tonnes per month'),meta('Contract price','GHS 5,000 per metric tonne')]]", "meta_data=[[meta('Buyer','FFINT Enterprise'),meta('Product','Red sweet potato, Oriental Sweet')]]")
s=s.replace("story += section('2. Contract size and grade'", "story += section('2. Size and grade'")
s=s.replace('The offtake variety is Oriental Sweet, red skin with white interior.', 'Variety: Oriental Sweet, red skin with white interior.')
s=s.replace('Accepted and paid at the full contract price', 'Accepted and paid at the full agreed price')
p.write_text(s,encoding='utf-8')
