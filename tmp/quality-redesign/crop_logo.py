from PIL import Image
im=Image.open('tmp/quality-redesign/source-1.png').convert('RGB')
# Logo is in the top-left masthead of the source document; retain the surrounding white field.
im.crop((72,68,216,204)).resize((432,408),Image.Resampling.LANCZOS).save('tmp/quality-redesign/gpf-seal-crop.png')
