from PIL import Image
from pathlib import Path
src=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\Screenshot 2026-12-06 203115.png')
out=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\assets\Grainy-Palace-Farms-CEO-Signature.png')
im=Image.open(src).convert('RGB')
gray=im.convert('L')
# Preserve the complete handwritten mark and cross-stroke while removing the white page background.
mask=gray.point(lambda x: 255 if x < 248 else 0)
bbox=mask.getbbox()
if not bbox: raise SystemExit('No signature marks found')
pad=8
bbox=(max(0,bbox[0]-pad),max(0,bbox[1]-pad),min(im.width,bbox[2]+pad),min(im.height,bbox[3]+pad))
crop=im.crop(bbox).convert('RGBA')
px=crop.load()
for y in range(crop.height):
    for x in range(crop.width):
        r,g,b,a=px[x,y]
        lum=(r*299+g*587+b*114)//1000
        alpha=max(0,min(255,int((248-lum)*3.8)))
        px[x,y]=(12,12,12,alpha)
out.parent.mkdir(parents=True,exist_ok=True)
crop.save(out)
print(f'input={im.size} crop={crop.size} bounds={bbox} output={out}')
