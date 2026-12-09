from PIL import Image
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\output\assets\Grainy-Palace-Farms-CEO-Signature.png'
im=Image.open(p).convert('RGBA')
a=im.getchannel('A')
print(im.size,'alpha bounds=',a.getbbox(),'alpha extrema=',a.getextrema())
white=Image.new('RGBA',im.size,'white'); white.alpha_composite(im)
white.convert('RGB').save(r'C:\Users\Grainy Palace\OneDrive\Desktop\pfs\tmp\ceo_signature_preview.png')
