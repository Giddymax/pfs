import fitz
p=fitz.open(r'C:\Users\Grainy Palace\OneDrive\Documents\Grant Donors\D-PRIZE\GPF-Sweet-Potato-Quality-Standards.pdf')
for i,page in enumerate(p):
 print('page',i+1, 'images', page.get_images(full=True))
 for im in page.get_images(full=True):
  xref=im[0]; data=p.extract_image(xref); print('image',xref,data['ext'],data['width'],data['height'],len(data['image']))
  open(f'tmp/quality-redesign/logo-{xref}.{data["ext"]}','wb').write(data['image'])
  print('rects',page.get_image_rects(xref))
