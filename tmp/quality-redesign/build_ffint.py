from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from pathlib import Path

OUT=Path('output/pdf/FFINT-Enterprise-Sweet-Potato-Quality-Standard.pdf')
# Palette sampled from the offtake agreement's embedded Office theme.
NAVY=HexColor('#2C3644'); LIME=HexColor('#C3EA1F'); LIME_DARK=HexColor('#9DCB08'); TEAL=HexColor('#10A48E'); DEEP=HexColor('#044F44')
PALE=HexColor('#F4F8E6'); PALE_TEAL=HexColor('#E8F5F2'); GRID=HexColor('#D2D9C2'); INK=HexColor('#27313D'); MUTED=HexColor('#596675'); WHITE=colors.white
fonts=Path(r'C:\Windows\Fonts')
pdfmetrics.registerFont(TTFont('FFINT',str(fonts/'arial.ttf')))
pdfmetrics.registerFont(TTFont('FFINTB',str(fonts/'arialbd.ttf')))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle('BodyX',fontName='FFINT',fontSize=9.1,leading=12.3,textColor=INK,spaceAfter=3.2))
styles.add(ParagraphStyle('BulletX',parent=styles['BodyX'],leftIndent=11,firstLineIndent=-8,spaceAfter=2.5))
styles.add(ParagraphStyle('NumX',parent=styles['BodyX'],leftIndent=17,firstLineIndent=-14,spaceAfter=3.2))
styles.add(ParagraphStyle('H2X',fontName='FFINTB',fontSize=12.2,leading=15,textColor=NAVY,spaceBefore=7,spaceAfter=3.5,keepWithNext=True))
styles.add(ParagraphStyle('TitleX',fontName='FFINTB',fontSize=23,leading=26,textColor=WHITE,spaceAfter=3))
styles.add(ParagraphStyle('LogoX',fontName='FFINTB',fontSize=17,leading=19,textColor=WHITE))
styles.add(ParagraphStyle('SubX',fontName='FFINT',fontSize=9.7,leading=12.5,textColor=HexColor('#E5E9EF')))
styles.add(ParagraphStyle('ThX',fontName='FFINTB',fontSize=8.1,leading=9.8,textColor=WHITE))
styles.add(ParagraphStyle('TdX',fontName='FFINT',fontSize=7.9,leading=10.0,textColor=INK))
styles.add(ParagraphStyle('TdBoldX',fontName='FFINTB',fontSize=7.9,leading=10.0,textColor=NAVY))
styles.add(ParagraphStyle('CallX',fontName='FFINTB',fontSize=8.6,leading=11.2,textColor=NAVY))
styles.add(ParagraphStyle('MetaLabel',fontName='FFINTB',fontSize=7.0,leading=8,textColor=MUTED))
styles.add(ParagraphStyle('MetaValue',fontName='FFINTB',fontSize=8.6,leading=10.5,textColor=NAVY))
styles.add(ParagraphStyle('MicroX',fontName='FFINT',fontSize=7.4,leading=9.4,textColor=MUTED))
def P(t,s='BodyX'): return Paragraph(t,styles[s])
def bullet(t): return P('•  '+t,'BulletX')
def numbered(n,t): return P(f'<b>{n}</b>  {t}','NumX')
def section(title,items): return [P(title,'H2X')]+items

def table(headers,rows,widths):
 data=[[P(h,'ThX') for h in headers]]
 for row in rows: data.append([P(str(v),'TdBoldX' if j==0 else 'TdX') for j,v in enumerate(row)])
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
 ts=[('BACKGROUND',(0,0),(-1,0),NAVY),('LINEBELOW',(0,0),(-1,0),2,LIME),('GRID',(0,0),(-1,-1),.45,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4.5),('BOTTOMPADDING',(0,0),(-1,-1),4.5)]
 for r in range(1,len(data)):
  ts.append(('BACKGROUND',(0,r),(-1,r),PALE if r%2==0 else WHITE))
 t.setStyle(TableStyle(ts)); return t

def meta(label,value): return [P(label.upper(),'MetaLabel'),P(value,'MetaValue')]
class FFINTDoc(BaseDocTemplate):
 def __init__(self,path,**kw):
  super().__init__(path,**kw)
  frame=Frame(17*mm,19*mm,A4[0]-34*mm,A4[1]-40*mm,id='main',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
  self.addPageTemplates([PageTemplate(id='brand',frames=frame,onPage=self.decorate)])
 def decorate(self,canvas,doc):
  w,h=A4; canvas.saveState()
  canvas.setFillColor(NAVY); canvas.rect(0,h-9*mm,w,9*mm,fill=1,stroke=0)
  canvas.setFillColor(LIME); canvas.rect(0,h-9*mm,3*mm,9*mm,fill=1,stroke=0)
  canvas.setFillColor(WHITE); canvas.setFont('FFINTB',8.1); canvas.drawString(17*mm,h-6.1*mm,'FFINT ENTERPRISE')
  canvas.setFont('FFINT',7.6); canvas.drawRightString(w-17*mm,h-6.1*mm,'SUPPLIER QUALITY STANDARD')
  canvas.setStrokeColor(GRID); canvas.setLineWidth(.5); canvas.line(17*mm,14*mm,w-17*mm,14*mm)
  canvas.setFillColor(MUTED); canvas.setFont('FFINT',7.4); canvas.drawString(17*mm,9.5*mm,'FFINT Enterprise  |  Sweet potato')
  canvas.drawRightString(w-17*mm,9.5*mm,f'Page {doc.page}')
  canvas.restoreState()

story=[]
# Cover masthead using FFINT colors and text identity from the agreement.
brand=Table([[P('FFINT<br/>ENTERPRISE','LogoX'),P('BUYER QUALITY REQUIREMENTS<br/><font size="10">Sweet Potato Quality Standard</font>','SubX')]],colWidths=[47*mm,A4[0]-81*mm],rowHeights=[25*mm],hAlign='LEFT')
brand.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('LINEBEFORE',(0,0),(0,-1),4,LIME),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [Spacer(1,2*mm),brand,Spacer(1,4*mm)]
meta_data=[[meta('Buyer','FFINT Enterprise'),meta('Product','Red sweet potato, Oriental Sweet')]]
meta_table=Table(meta_data,colWidths=[(A4[0]-34*mm)/2]*2)
meta_table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE_TEAL),('BOX',(0,0),(-1,-1),.5,TEAL),('INNERGRID',(0,0),(-1,-1),.35,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [meta_table,Spacer(1,3*mm)]
story.append(P('FFINT Enterprise purchases roots that are true to variety, firm, clean and free from serious damage, rot, live pests and contamination.','BodyX'))
story += section('1. Variety and appearance',[
 bullet('Supply one variety per bag or lot. Do not mix red-skin white-flesh roots with local red yellow-flesh roots.'),
 bullet('Skin must have the typical colour of the variety, with no green patches or large faded areas.'),
 bullet('Shape must be regular (round, oval or spindle). Badly forked, cracked or deformed roots are lower grade.'),
 bullet('Roots must be firm, dry and free from rot, mould, shrivelling or sprouting.'),
 bullet('Variety: Oriental Sweet, red skin with white interior.')])
story += section('2. Size and grade',[
 P('Grade: US No. 1 (or equivalent local agribusiness grading). Each root should meet both size ranges below.'),
 table(['Measure','FFINT requirement','Sorting guidance'],[
  ('Diameter','4 to 5 cm','Separate roots outside the stated range; do not mix them with the main grade.'),
  ('Length','8 to 12 cm','Separate roots outside the stated range; do not mix them with the main grade.')],[31*mm,42*mm,A4[0]-34*mm-73*mm]),
])
story += section('3. General condition',[
 bullet('Roots must be firm and smooth, with no rot, severe insect damage, mechanical cuts, bruises or excessive soil.'),
 bullet('Remove loose soil. Bags must contain no stones, vines or other trash.'),
 bullet('No chemical or fuel smell or residue is allowed.')])
story += [PageBreak()]

story += section('4. Defects and tolerances',[
 table(['Defect','What it looks like','Limit per lot'],[
  ('Cutlass or hoe wounds','Cuts, slices or gouges through the skin','Not more than 5% of roots; no deep cuts'),
  ('Bruises','Dark, soft or sunken spots from dropping or rough handling','Not more than 5% of roots; no soft bruises'),
  ('Pest holes','Tunnels or small holes from weevils, larvae or other insects','No live insects or larvae; not more than 2% of roots with old holes'),
  ('Rot, mould, wet or sour smell','Soft, wet, discoloured or smelly roots','None allowed'),
  ('Soil and trash','Heavy mud, stones, vines','Remove loose soil; no stones or trash in the bag'),
  ('Chemical or fuel contamination','Smell or residue from fertiliser, fuel or pesticide','None allowed')],[38*mm,69*mm,A4[0]-34*mm-107*mm]),
 P('A lot with more than 5% total defects is rejected and returned to the farmer.','CallX')])
story += section('5. Harvesting practice',[
 numbered(1,'Harvest at maturity, normally 3 to 4 months after planting, when the leaves begin to yellow.'),
 numbered(2,'Harvest in dry weather, early morning or late afternoon.'),
 numbered(3,'Do not use a cutlass to dig. Use a hoe, fork or digging stick, and start well away from the ridge so roots are not cut.'),
 numbered(4,'Lift roots by hand. Never pull them by the vine.'),
 numbered(5,'Do not throw, drop or step on roots. Place them gently in containers.'),
 numbered(6,'Keep harvested roots in the shade. Direct sun burns the skin and spoils them.'),
 numbered(7,'Sort in the field: remove cut, bruised, rotten and pest-damaged roots before bagging.')])
story += section('6. Pest and field management',[
 bullet('Rotate the field. Do not plant sweet potatoes after a previous sweet potato crop.'),
 bullet('Earth up the ridges and close soil cracks so weevils cannot reach the roots.'),
 bullet('Remove old vines and infested roots from the field after harvest.'),
 bullet('Do not harvest from a field with heavy weevil damage. Tell the Grainy Palace Farms officer so it can be inspected.'),
 bullet('Follow pesticide label directions and waiting periods; never use banned chemicals.')])
story += [PageBreak()]

story += section('7. Handling, packing and transport',[
 bullet('Use clean, dry, strong bags, crates or baskets. Do not use bags that held fertiliser, chemicals or fuel.'),
 bullet('Do not overfill or stack bags so high that roots at the bottom are crushed.'),
 bullet('Do not wash roots unless Grainy Palace Farms asks. Brush off loose soil only.'),
 bullet('Deliver within 24 hours of harvest, or keep roots in a cool, dry, shaded, ventilated place.'),
 bullet('Do not load roots with chemicals, fuel, livestock or strong-smelling goods.')])
story += section('8. Records and traceability',[
 bullet("Each delivery must carry the farmer's registration number, field location, variety and harvest date."),
 bullet('Grainy Palace Farms records each delivery on the Produce Purchase Slip and the Quality and Food Safety Checklist.'),
 bullet('Farmers are told the grade and the reason for any rejection at the point of purchase.')])
story += section('9. Inspection outcome',[
 table(['Result at inspection','Action'],[
  ('Meets all standards','Accepted and paid at the full agreed price'),
  ('Minor defects, within limit','May be accepted at a lower grade or price'),
  ('Over the defect limit','Farmer sorts the lot on the spot; only conforming roots are bought'),
  ('Rot, live pests or chemical contamination','Whole lot rejected'),
  ('Repeated failures','Farmer receives training before the next purchase')],[58*mm,A4[0]-34*mm-58*mm]),
 P('Rejected produce remains the producer’s property. The buyer may reject lots that fail these specifications.','BodyX')])
# The user confirmed the 5% total-defect rejection threshold.
notice=Table([[P('<b>Rejection rule:</b> Any lot with more than 5% total defects is rejected and returned to the farmer.','CallX')]],colWidths=[A4[0]-34*mm])
notice.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#FFF8E2')),('BOX',(0,0),(-1,-1),.8,LIME_DARK),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
story += [Spacer(1,4*mm),notice]

doc=FFINTDoc(str(OUT),pagesize=A4,title='FFINT Enterprise Sweet Potato Quality Standard',author='FFINT Enterprise',leftMargin=17*mm,rightMargin=17*mm,topMargin=15*mm,bottomMargin=19*mm)
doc.build(story)
print(OUT.resolve(),OUT.stat().st_size)
