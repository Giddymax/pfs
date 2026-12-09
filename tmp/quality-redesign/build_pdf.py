from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from pathlib import Path

OUT=Path('output/pdf/GPF-Sweet-Potato-Quality-Standards-Redesigned.pdf')
LOGO='tmp/quality-redesign/gpf-seal-crop.png'
GREEN=HexColor('#176A35'); DARK=HexColor('#174A2A'); GOLD=HexColor('#C88A2B'); PALE=HexColor('#EEF5EB'); CREAM=HexColor('#FBF7EE'); GRID=HexColor('#B9CCB7'); INK=HexColor('#253128'); MUTED=HexColor('#536258')
fontdir=Path(r'C:\Windows\Fonts')
# Arial is common and matches the clean sans-serif source; fall back to bundled DejaVu if needed.
for name,file in [('GPF','arial.ttf'),('GPFB','arialbd.ttf')]:
 path=fontdir/file
 if path.exists(): pdfmetrics.registerFont(TTFont(name,str(path)))
if 'GPF' not in pdfmetrics.getRegisteredFontNames():
 pdfmetrics.registerFont(TTFont('GPF',r'C:\Users\Grainy Palace\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\Lib\site-packages\reportlab\fonts\Vera.ttf'))
 pdfmetrics.registerFont(TTFont('GPFB',r'C:\Users\Grainy Palace\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\Lib\site-packages\reportlab\fonts\VeraBd.ttf'))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle('BodyX',fontName='GPF',fontSize=9.25,leading=13.0,textColor=INK,spaceAfter=4))
styles.add(ParagraphStyle('SmallX',fontName='GPF',fontSize=8.35,leading=11,textColor=INK))
styles.add(ParagraphStyle('BulletX',parent=styles['BodyX'],leftIndent=12,firstLineIndent=-8,spaceAfter=3))
styles.add(ParagraphStyle('NumX',parent=styles['BodyX'],leftIndent=18,firstLineIndent=-15,spaceAfter=4))
styles.add(ParagraphStyle('H2X',fontName='GPFB',fontSize=13.2,leading=16,textColor=GREEN,spaceBefore=9,spaceAfter=4,keepWithNext=True))
styles.add(ParagraphStyle('TitleX',fontName='GPFB',fontSize=25,leading=29,textColor=DARK,spaceAfter=3))
styles.add(ParagraphStyle('SubX',fontName='GPF',fontSize=10.5,leading=14,textColor=MUTED,spaceAfter=9))
styles.add(ParagraphStyle('ThX',fontName='GPFB',fontSize=8.4,leading=10.2,textColor=colors.white))
styles.add(ParagraphStyle('TdX',fontName='GPF',fontSize=8.2,leading=10.4,textColor=INK))
styles.add(ParagraphStyle('TdBoldX',fontName='GPFB',fontSize=8.2,leading=10.4,textColor=DARK))
styles.add(ParagraphStyle('CallX',fontName='GPFB',fontSize=9.4,leading=13,textColor=DARK))

def P(text,style='BodyX'): return Paragraph(text,styles[style])
def bullet(t): return P('•  '+t,'BulletX')
def numbered(n,t): return P(f'<b>{n}</b>  {t}','NumX')
def section(title, items): return [P(title,'H2X')]+items

def make_table(headers, rows, widths):
 data=[[P(h,'ThX') for h in headers]]
 for row in rows:
  data.append([P(str(c),'TdBoldX' if j==0 else 'TdX') for j,c in enumerate(row)])
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
 commands=[('BACKGROUND',(0,0),(-1,0),GREEN),('GRID',(0,0),(-1,-1),0.45,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]
 for r in range(1,len(data)):
  if r%2==0: commands.append(('BACKGROUND',(0,r),(-1,r),PALE))
 t.setStyle(TableStyle(commands)); return t

class StandardsDoc(BaseDocTemplate):
 def __init__(self,path,**kw):
  super().__init__(path,**kw)
  frame=Frame(17*mm,19*mm,A4[0]-34*mm,A4[1]-42*mm,id='main',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
  self.addPageTemplates([PageTemplate(id='brand',frames=frame,onPage=self.decorate)])
 def decorate(self,canvas,doc):
  w,h=A4; canvas.saveState()
  if doc.page>1:
   canvas.setFillColor(GREEN); canvas.rect(0,h-9*mm,w,9*mm,fill=1,stroke=0)
   canvas.setFillColor(colors.white); canvas.setFont('GPFB',8.4); canvas.drawString(17*mm,h-6.2*mm,'GRAINY PALACE FARMS')
   canvas.setFont('GPF',8); canvas.drawRightString(w-17*mm,h-6.2*mm,'SWEET POTATO QUALITY STANDARDS')
  canvas.setStrokeColor(GRID); canvas.setLineWidth(.5); canvas.line(17*mm,14*mm,w-17*mm,14*mm)
  canvas.setFillColor(MUTED); canvas.setFont('GPF',7.7); canvas.drawString(17*mm,9.5*mm,'Grainy Palace Farms  |  Safe Food For All')
  canvas.drawRightString(w-17*mm,9.5*mm,f'Page {doc.page}')
  canvas.restoreState()

story=[]
logo=Image(LOGO,width=30*mm,height=28*mm,kind='proportional')
intro=[P('Sweet Potato Quality Standards','TitleX'),P('For all GPF outgrowers and suppliers','SubX')]
head=Table([[logo,intro]],colWidths=[34*mm, A4[0]-68*mm],hAlign='LEFT')
head.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story += [head,Spacer(1,2*mm)]
rule=Table([['']],colWidths=[A4[0]-34*mm],rowHeights=[1.2*mm]); rule.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),GREEN)])); story += [rule,Spacer(1,5*mm)]
story.append(P('GPF only buys sweet potatoes that are true to variety, firm, clean and free from cutlass wounds, deep bruises and pest holes. Roots that fail these standards are rejected or paid at a lower grade.','BodyX'))
story += section('1. Variety and appearance',[
 bullet('Supply one variety per bag or lot. Do not mix red-skin white-flesh roots with local red yellow-flesh roots.'),
 bullet('Skin must have the typical colour of the variety, with no green patches or large faded areas.'),
 bullet('Shape must be regular (round, oval or spindle). Badly forked, cracked or deformed roots go to a lower grade.'),
 bullet('Roots must be firm, dry and free from rot, mould, shrivelling or sprouting.')])
story += section('2. Size',[
 P('The reference sample measured 13.5 cm and was accepted as good. Every root in a lot should be close in size to it.')])
story.append(make_table(['Item','Standard'],[
 ('Accepted size','About the reference sample (13.5 cm); roots in one bag should be of similar size'),
 ('Too small','Thin or small roots go to a separate bag, not mixed with the main grade'),
 ('Too large','Roots much bigger than the sample go to a separate bag')],[38*mm,A4[0]-72*mm]))
story += section('3. Defects and tolerances',[])
story.append(make_table(['Defect','What it looks like','Limit per lot'],[
 ('Cutlass or hoe wounds','Cuts, slices or gouges through the skin','Not more than 5% of roots; no deep cuts'),
 ('Bruises','Dark, soft or sunken spots from dropping or rough handling','Not more than 5% of roots; no soft bruises'),
 ('Pest holes','Tunnels or small holes from weevils, larvae or other insects','No live insects or larvae; not more than 2% of roots with old holes'),
 ('Rot, mould, wet or sour smell','Soft, wet, discoloured or smelly roots','None allowed'),
 ('Soil and trash','Heavy mud, stones, vines','Remove loose soil; no stones or trash in the bag'),
 ('Chemical or fuel contamination','Smell or residue from fertiliser, fuel or pesticide','None allowed')],[39*mm,72*mm,A4[0]-34*mm-111*mm]))
call=Table([[P('A lot with more than 10% total defects is rejected and returned to the farmer.','CallX')]],colWidths=[A4[0]-34*mm]); call.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),CREAM),('BOX',(0,0),(-1,-1),.8,GOLD),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)])); story += [Spacer(1,3*mm),call,PageBreak()]

story += section('4. Harvesting practice',[
 numbered(1,'Harvest at maturity, normally 3 to 4 months after planting, when the leaves begin to yellow.'),
 numbered(2,'Harvest in dry weather, early morning or late afternoon.'),
 numbered(3,'Do not use a cutlass to dig. Use a hoe, fork or digging stick, and start digging well away from the ridge so you do not cut the roots.'),
 numbered(4,'Lift roots by hand. Never pull them by the vine.'),
 numbered(5,'Do not throw, drop or step on roots. Place them gently in containers.'),
 numbered(6,'Keep harvested roots in the shade. Direct sun burns the skin and spoils them.'),
 numbered(7,'Sort in the field: remove cut, bruised, rotten and pest-damaged roots before bagging.')])
story += section('5. Pest and field management',[
 bullet('Rotate the field. Do not plant sweet potatoes after a previous sweet potato crop.'),
 bullet('Earth up the ridges and close soil cracks so weevils cannot reach the roots.'),
 bullet('Remove old vines and infested roots from the field after harvest.'),
 bullet('Do not harvest from a field with heavy weevil damage. Tell the GPF officer so it can be inspected.'),
 bullet('Follow label instructions on any pesticide. Observe the waiting period before harvest, and never use banned chemicals.')])
story += section('6. Handling, packing and transport',[
 bullet('Use clean, dry, strong bags, crates or baskets. Do not use bags that held fertiliser, chemicals or fuel.'),
 bullet('Do not overfill or stack bags so high that roots at the bottom are crushed.'),
 bullet('Do not wash the roots unless GPF asks. Brush off loose soil only.'),
 bullet('Deliver within 24 hours of harvest, or keep roots in a cool, dry, shaded, ventilated place.'),
 bullet('Do not load roots with chemicals, fuel, livestock or strong-smelling goods.')])
story += section('7. Records and traceability',[
 bullet("Each delivery must carry the farmer's registration number, field location, variety and harvest date."),
 bullet('GPF records each delivery on the Produce Purchase Slip and the Quality and Food Safety Checklist.'),
 bullet('Farmers are told the grade and the reason for any rejection at the point of purchase.')])
story += section('8. How GPF enforces the standards',[])
story.append(make_table(['Result at inspection','Action'],[
 ('Meets all standards','Accepted and paid at the full price'),
 ('Minor defects, within the limit','Accepted at a lower grade or price'),
 ('Over the limit','Sorted by the farmer on the spot; only good roots are bought'),
 ('Rot, live pests or chemical contamination','Whole lot rejected'),
 ('Repeated failures','Farmer receives training before the next purchase')],[61*mm,A4[0]-34*mm-61*mm]))

doc=StandardsDoc(str(OUT),pagesize=A4,title='Sweet Potato Quality Standards',author='Grainy Palace Farms',leftMargin=17*mm,rightMargin=17*mm,topMargin=16*mm,bottomMargin=19*mm)
doc.build(story)
print(OUT.resolve(),OUT.stat().st_size)
