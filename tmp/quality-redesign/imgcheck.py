from PIL import Image
from pathlib import Path
for p in Path('tmp/quality-redesign').glob('image*'):
 im=Image.open(p); print(p,im.mode,im.size,im.getbbox(),im.getpixel((0,0)))
 if im.mode=='RGBA':
  bg=Image.new('RGB',im.size,'white'); bg.paste(im,mask=im.getchannel('A')); bg.save(p.with_name(p.stem+'_white.png'))
