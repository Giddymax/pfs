from PIL import Image
for n in range(1,4):
 im=Image.open(f'tmp/quality-redesign/ffint-final2-{n}.png').convert('RGB')
 print(n,im.size,[im.getpixel((20,y)) for y in [0,2,10,30,40,45,50,60]])
