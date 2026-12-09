from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from pathlib import Path

OUT=Path('output/pdf/FFINT-Enterprise-White-Cocoyam-Quality-Standard.pdf')
NAVY=HexColor('#2C3644'); LIME=HexColor('#C3EA1F'); LIME_DARK=HexColor('#9DCB08'); TEAL=HexColor('#10A48E'); DEEP=HexColor('#044F44')
PALE=HexColor('#F4F8E6'); PALE_TEAL=HexColor('#E8F5F2'); GRID=HexColor('#D2D9C2'); INK=HexColor('#27313D'); MUTED=HexColor('#596675'); WHITE=colors.white
fonts=Path(r'C:\Windows\Fonts'); pdfmetrics.registerFont(TTFont('FFINT',str(fonts/'arial.ttf'))); pdfmetrics.registerFont(TTFont('FFINTB',str(fonts/'arialbd.ttf')))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle('BodyX',fontName='FFINT',fontSize=9.05,leading=12.2,textColor=INK,spaceAfter=3.0))
styles.add(ParagraphStyle('BulletX',parent=styles['BodyX'],leftIndent=11,firstLineIndent=-8,spaceAfter=2.3))
styles.add(ParagraphStyle('NumX',parent=styles['BodyX'],leftIndent=17,firstLineIndent=-14,spaceAfter=3.0))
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
styles.add(ParagraphStyle('MicroX',fontName='FFINT',fontSize=7.2,leading=9.3,textColor=MUTED))
styles.add(ParagraphStyle('SourceX',fontName='FFINT',fontSize=7.4,leading=9.6,textColor=INK,spaceAfter=2))
def P(t,s='BodyX'): return Paragraph(t,styles[s])
def bullet(t): return P('•  '+t,'BulletX')
def numbered(n,t): return P(f'<b>{n}</b>  {t}','NumX')
def section(title,items): return [P(title,'H2X')]+items

def table(headers,rows,widths):
 data=[[P(h,'ThX') for h in headers]]
 for row in rows: data.append([P(str(v),'TdBoldX' if j==0 else 'TdX') for j,v in enumerate(row)])
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
 ts=[('BACKGROUND',(0,0),(-1,0),NAVY),('LINEBELOW',(0,0),(-1,0),2,LIME),('GRID',(0,0),(-1,-1),.45,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4.5),('BOTTOMPADDING',(0,0),(-1,-1),4.5)]
 for r in range(1,len(data)): ts.append(('BACKGROUND',(0,r),(-1,r),PALE if r%2==0 else WHITE))
 t.setStyle(TableStyle(ts)); return t

def meta(label,value): return [P(label.upper(),'MetaLabel'),P(value,'MetaValue')]
class FFINTDoc(BaseDocTemplate):
 def __init__(self,path,**kw):
  super().__init__(path,**kw)
  frame=Frame(17*mm,19*mm,A4[0]-34*mm,A4[1]-40*mm,id='main',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
  self.addPageTemplates([PageTemplate(id='brand',frames=frame,onPage=self.decorate)])
 def decorate(self,canvas,doc):
  w,h=A4; canvas.saveState(); canvas.setFillColor(NAVY); canvas.rect(0,h-9*mm,w,9*mm,fill=1,stroke=0); canvas.setFillColor(LIME); canvas.rect(0,h-9*mm,3*mm,9*mm,fill=1,stroke=0)
  canvas.setFillColor(WHITE); canvas.setFont('FFINTB',8.1); canvas.drawString(17*mm,h-6.1*mm,'FFINT ENTERPRISE'); canvas.setFont('FFINT',7.6); canvas.drawRightString(w-17*mm,h-6.1*mm,'SUPPLIER QUALITY STANDARD')
  canvas.setStrokeColor(GRID); canvas.setLineWidth(.5); canvas.line(17*mm,14*mm,w-17*mm,14*mm); canvas.setFillColor(MUTED); canvas.setFont('FFINT',7.4); canvas.drawString(17*mm,9.5*mm,'FFINT Enterprise  |  White cocoyam'); canvas.drawRightString(w-17*mm,9.5*mm,f'Page {doc.page}'); canvas.restoreState()

story=[]
brand=Table([[P('FFINT<br/>ENTERPRISE','LogoX'),P('BUYER QUALITY REQUIREMENTS<br/><font size="10">White Cocoyam Quality Standard</font>','SubX')]],colWidths=[47*mm,A4[0]-81*mm],rowHeights=[25*mm],hAlign='LEFT')
brand.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('LINEBEFORE',(0,0),(0,-1),4,LIME),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [Spacer(1,2*mm),brand,Spacer(1,4*mm)]
meta_data=[[meta('Buyer','FFINT Enterprise'),meta('Product','White cocoyam corms and cormels')]]
mt=Table(meta_data,colWidths=[(A4[0]-34*mm)/2]*2); mt.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE_TEAL),('BOX',(0,0),(-1,-1),.5,TEAL),('INNERGRID',(0,0),(-1,-1),.35,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [mt,Spacer(1,3*mm)]
story.append(P('This standard sets receiving, handling and field-practice requirements for sound, mature white cocoyam supplied to FFINT Enterprise.','BodyX'))
story += section('1. Receiving quality',[
 bullet('Corms and cormels must be mature, firm, reasonably uniform, dry on the surface and true to the declared white-fleshed type.'),
 bullet('Keep corms and cormels, and noticeably different size classes, in separate lots. Agree size bands with FFINT before delivery; no universal size range is set here.'),
 bullet('Roots must be free of active rot, mould, wet or sour areas, deep cuts, soft bruises, live insects, serious pest damage and foreign matter.'),
 bullet('Light dry skin scuffs may be accepted if the edible flesh is not exposed and the unit remains sound. All defects count toward the 5% lot limit.'),
 bullet('Do not mix diseased, damaged, sprouting or immature corms into the main grade.')])
story += section('2. Defects and tolerances',[
 table(['Defect','Inspection standard','Lot action'],[
  ('Dry surface scuffs','Minor only; no exposed flesh or active decay','Count as defective toward 5% total'),
  ('Cuts or bruising','No deep cuts, broken corms or soft/sunken bruises','Count affected units as defective'),
  ('Rot or mould','No soft, wet, mouldy, discoloured or foul-smelling corms','Whole lot rejected if found'),
  ('Pest damage','No live insects, larvae, tunnels or serious feeding damage','Whole lot rejected if live pests; otherwise count damaged units'),
  ('Soil and foreign matter','No stones, vines, trash or heavy wet soil','Remove loose soil; reject contaminated units'),
  ('Chemical or fuel contamination','No chemical/fuel smell or residue','Whole lot rejected')],[33*mm,75*mm,A4[0]-34*mm-108*mm]),
 P('Rejection rule: a lot is rejected and returned to the farmer when more than 5% of corms/cormels by count are defective. Rot, live pests or chemical/fuel contamination may cause whole-lot rejection regardless of percentage.','CallX')])
story += [PageBreak()]

story += section('3. Good field practices',[
 bullet('Use clean, healthy planting corms or cormels from a reliable, true-to-type source. Do not plant visibly diseased or damaged material.'),
 bullet('Choose fertile, well-drained soil. Avoid waterlogged fields; form ridges or mounds where needed to improve drainage.'),
 bullet('Keep soil moisture adequate during establishment and early growth, while preventing standing water.'),
 bullet('Control weeds early, especially during the first six months, and maintain field sanitation.'),
 bullet('Rotate with non-cocoyam crops and remove diseased plants and crop residues to reduce pest and disease carryover.'),
 bullet('Use compost or fertilizer according to soil condition and local extension advice. Use only registered crop-protection products, follow label directions and observe pre-harvest intervals.')])
story += section('4. Maturity and harvesting',[
 bullet('Harvest when the crop is mature. Yellowing, wilting and drying leaves are useful maturity signs; timing varies by variety and growing conditions.'),
 bullet('Harvest when soil is moderately moist so corms lift cleanly without excessive abrasion.'),
 bullet('Loosen soil carefully with a digging fork or hoe away from the corm; lift by hand. Avoid cutting, spearing, throwing or dropping corms.'),
 bullet('Keep harvested corms out of direct sun and move them to shade promptly. Avoid prolonged sun exposure.'),
 bullet('Sort at the field: separate sound market corms from damaged, diseased, immature or off-type material.')])
story += section('5. Field-to-pack handling',[
 bullet('Handle gently and minimize transfers. Keep harvested product shaded and protected from rain, mud and animals.'),
 bullet('Brush off loose soil. If washing is required by the buyer, use clean potable water and allow surfaces to dry before packing.'),
 bullet('Use clean, dry, ventilated crates or baskets. Do not use containers that held fertiliser, pesticides, fuel or chemicals.'),
 bullet('Keep corms and cormels in separate, consistent lots. Label each lot with farmer ID, field, crop type/cultivar and harvest date.')])
story += [PageBreak()]

story += section('6. Packing, transport and short-term storage',[
 bullet('Pack without overfilling or compressing. Protect corms from impact and abrasion during loading and transport.'),
 bullet('Keep produce shaded, dry and ventilated. Do not seal wet corms in airtight bags or load them with chemicals, fuel, livestock or strong-smelling goods.'),
 bullet('Dispatch promptly after harvest where possible. Cocoyam is perishable; storage life varies with species, cultivar, maturity and handling.'),
 bullet('For any holding period, use a cool, dry, ventilated place, protect from sun and rain, inspect regularly and remove any decaying or sprouting corms.')])
story += section('7. Delivery records and inspection',[
 bullet('Each delivery should show farmer registration number, field location, crop type/cultivar, lot or size class and harvest date.'),
 bullet('Inspect representative corms from across the lot. Record the number checked, defects found, grade decision and reason for any rejection.'),
 bullet('Tell the farmer the grade and reason for rejection at the point of purchase. Keep rejected produce separate from accepted lots.')])
story += section('8. Inspection outcome',[
 table(['Result','Action'],[
  ('Meets all standards','Accept at the agreed cocoyam price'),
  ('Minor defects; total defective units at or below 5%','May be accepted after sorting or at a lower grade if agreed'),
  ('More than 5% defective units','Reject and return lot to farmer'),
  ('Rot, live pests or chemical/fuel contamination','Whole lot may be rejected'),
  ('Repeated quality failures','Explain the cause and provide corrective guidance before the next delivery')],[67*mm,A4[0]-34*mm-67*mm])])

doc=FFINTDoc(str(OUT),pagesize=A4,title='FFINT Enterprise White Cocoyam Quality Standard',author='FFINT Enterprise',leftMargin=17*mm,rightMargin=17*mm,topMargin=15*mm,bottomMargin=19*mm)
doc.build(story)
print(OUT.resolve(),OUT.stat().st_size)
