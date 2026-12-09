from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from pathlib import Path

OUT=Path('output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf')
GREEN=HexColor('#174A2A'); GREEN2=HexColor('#176A35'); GOLD=HexColor('#C88A2B'); PALE=HexColor('#EEF5EB'); CREAM=HexColor('#FBF7EE'); GRID=HexColor('#C9D8C6'); INK=HexColor('#27332B'); MUTED=HexColor('#536258'); WHITE=colors.white
fonts=Path(r'C:\Windows\Fonts'); pdfmetrics.registerFont(TTFont('GPF',str(fonts/'arial.ttf'))); pdfmetrics.registerFont(TTFont('GPFB',str(fonts/'arialbd.ttf')))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle('TitleX',fontName='GPFB',fontSize=20,leading=23,textColor=GREEN,spaceAfter=2))
styles.add(ParagraphStyle('SubX',fontName='GPF',fontSize=8.4,leading=10.3,textColor=MUTED,spaceAfter=5))
styles.add(ParagraphStyle('BodyX',fontName='GPF',fontSize=8.25,leading=10.5,textColor=INK,spaceAfter=2.5))
styles.add(ParagraphStyle('SmallX',fontName='GPF',fontSize=7.15,leading=8.8,textColor=INK))
styles.add(ParagraphStyle('TinyX',fontName='GPF',fontSize=6.6,leading=8.1,textColor=MUTED))
styles.add(ParagraphStyle('H2X',fontName='GPFB',fontSize=10.3,leading=12.3,textColor=GREEN,spaceBefore=5.5,spaceAfter=2.5,keepWithNext=True))
styles.add(ParagraphStyle('THX',fontName='GPFB',fontSize=7.3,leading=8.5,textColor=WHITE))
styles.add(ParagraphStyle('TDX',fontName='GPF',fontSize=7.05,leading=8.7,textColor=INK))
styles.add(ParagraphStyle('TDBX',fontName='GPFB',fontSize=7.05,leading=8.7,textColor=GREEN))
styles.add(ParagraphStyle('CallX',fontName='GPFB',fontSize=8.0,leading=10.1,textColor=GREEN))
styles.add(ParagraphStyle('MetaLabel',fontName='GPFB',fontSize=6.7,leading=7.6,textColor=MUTED))
styles.add(ParagraphStyle('MetaVal',fontName='GPFB',fontSize=8.1,leading=9.4,textColor=GREEN))
def P(t,s='BodyX'): return Paragraph(t,styles[s])
def bullet(t): return P('•  '+t,'BodyX')
def numbered(n,t): return P(f'<b>{n}</b>  {t}','BodyX')
def sec(title,items): return [P(title,'H2X')]+items
def data_table(headers,rows,widths,body_style='TDX'):
 data=[[P(v,'THX') for v in headers]]
 for row in rows: data.append([P(str(v),'TDBX' if j==0 else body_style) for j,v in enumerate(row)])
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
 st=[('BACKGROUND',(0,0),(-1,0),GREEN),('LINEBELOW',(0,0),(-1,0),1.5,GOLD),('GRID',(0,0),(-1,-1),.4,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),3.4),('BOTTOMPADDING',(0,0),(-1,-1),3.4)]
 for i in range(1,len(data)): st.append(('BACKGROUND',(0,i),(-1,i),PALE if i%2==0 else WHITE))
 t.setStyle(TableStyle(st)); return t
class CNDoc(BaseDocTemplate):
 def __init__(self,path,**kw):
  super().__init__(path,**kw)
  frame=Frame(15*mm,15*mm,A4[0]-30*mm,A4[1]-28*mm,id='main',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
  self.addPageTemplates([PageTemplate(id='gpf',frames=frame,onPage=self.decorate)])
 def decorate(self,canvas,doc):
  w,h=A4; canvas.saveState()
  canvas.setFillColor(GREEN); canvas.rect(0,h-9*mm,w,9*mm,fill=1,stroke=0)
  canvas.setFillColor(GOLD); canvas.rect(0,h-9*mm,3*mm,9*mm,fill=1,stroke=0)
  canvas.setFillColor(WHITE); canvas.setFont('GPFB',8); canvas.drawString(15*mm,h-6*mm,'GRAINY PALACE FARMS')
  canvas.setFont('GPF',7.5); canvas.drawRightString(w-15*mm,h-6*mm,'D-PRIZE  |  ROUND 1 CONCEPT NOTE')
  canvas.setStrokeColor(GRID); canvas.line(15*mm,11*mm,w-15*mm,11*mm)
  canvas.setFillColor(MUTED); canvas.setFont('GPF',7); canvas.drawString(15*mm,7*mm,'Post-Harvest Support  •  Ghana')
  canvas.drawRightString(w-15*mm,7*mm,f'{doc.page} / 2'); canvas.restoreState()

story=[]
story += [Spacer(1,1*mm),P('HarvestFlex Ghana','TitleX'),P('A Grainy Palace Farms pilot for post-harvest maize loans and hermetic storage','SubX')]
meta=Table([[P('PILOT REGION','MetaLabel'),P('PILOT REACH','MetaLabel'),P('PILOT PERIOD','MetaLabel')],[P('Begoro and nearby communities, Eastern Region','MetaVal'),P('100 smallholder maize farmers','MetaVal'),P('One full harvest season','MetaVal')]],colWidths=[73*mm,59*mm,A4[0]-30*mm-132*mm])
meta.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#F1F5EC')),('BOX',(0,0),(-1,-1),.5,GREEN2),('INNERGRID',(0,0),(-1,-1),.35,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
story += [meta,Spacer(1,3*mm)]
story.append(P('<b>Distribution idea.</b> Grainy Palace Farms (GPF), based in Begoro, will distribute a proven post-harvest bundle to 100 maize farmers: a short-term cash loan at harvest and two triple-layer PICS bags per farmer. A contracted rural lender will underwrite, disburse and collect the loans; GPF will recruit farmers, provide bags and practical storage support, and verify tagged stocks. Farmers choose when and where to sell and repay the lender in cash from sale proceeds.','BodyX'))
story += sec('Why distribution is difficult in the pilot area',[
 data_table(['Barrier','How the model responds'],[
  ('Harvest-time cash pressure','Cash arrives when the farmer needs it, so the farmer can store part of the crop instead of selling all of it at the seasonal low.'),
  ('Storage cost and pest risk','GPF supplies PICS bags with harvest-time orientation on drying, sealing and safe storage; a field agent checks bag IDs and condition.'),
  ('Credit access and trust','A local lender handles loan terms and repayment; farmer groups support enrollment, transparent bag tagging and follow-up.')],[44*mm,A4[0]-30*mm-44*mm])])
story.append(P('A Ghana study covering East Akim, Kwahu East and Akuapim North reported limited farmer access to loans and reliance on traditional grain storage. GPF will validate these barriers with farmers before setting loan sizes. <link href="https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2022.725815/full" color="#176A35"><u>Study</u></link>.','TinyX'))
story += sec('What GPF will do',[
 numbered(1,'Before harvest, recruit 100 farmers through local groups and extension contacts; record current storage, grain sales and household cash needs. Enroll a matched 50-farmer comparison cohort that receives no bundle during this pilot season.'),
 numbered(2,'Secure a written agreement with one licensed rural lender before enrollment. Before harvest, disclose charges; size each cedi advance to a conservative share of the two bags’ harvest-time maize value (budgeted average: US$85 equivalent), then check grain dryness and record each bag.'),
 numbered(3,'The lender disburses the farmer’s loan in cash/mobile money. GPF gives each sealed bag a numbered tag and receipt; farmers store at home or in an agreed safe location, with monthly checks by consent.'),
 numbered(4,'Farmers decide when to sell. The lender receives cash repayment under the disclosed schedule; GPF tracks sale price, storage loss, net proceeds and repayment. No farmer must sell to GPF or repay in grain.')])
call=Table([[P('<b>Core pilot test:</b> Does harvest-time liquidity plus PICS storage increase each farmer’s net cash return on stored maize after bag cost, loan charges and losses—and can cash repayment recycle enough capital to serve the next cohort?','CallX')]],colWidths=[A4[0]-30*mm])
call.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),CREAM),('BOX',(0,0),(-1,-1),.7,GOLD),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [Spacer(1,2*mm),call,Spacer(1,1*mm)]
story += sec('Expected marginal impact',[
 P('Compared with selling maize immediately because cash is short or storing it with inadequate protection, participating households gain the option to borrow at harvest and hold a measured share of dry maize safely. The primary impact measure is additional net cash per kilogram sold after storage and credit costs, versus the farmer’s harvest-time sale value and a matched 50-farmer comparison cohort; GPF will also track physical loss, sale timing and loan repayment.','BodyX')])
story += sec('Distribution targets',[
 data_table(['Period','Bundles distributed','Farmers directly helped'],[
  ('First 3 months (pilot)','100 loan + storage bundles','100'),
  ('1 year','500 bundles','500'),
  ('2 years','2,500 bundles','2,500')],[53*mm,69*mm,A4[0]-30*mm-122*mm]),
 P('One bundle is one cash loan plus two PICS bags for one farmer. Expansion is conditional on positive farmer net returns and acceptable repayment.','TinyX')])
story += [PageBreak(),Spacer(1,1*mm),P('Economics and scale','TitleX')]
story += sec('Pilot budget request',[
 P('<b>Request: US$19,900</b> for one harvest season. The revolving loan pool is the largest cost; recovered principal will be reused for the next cohort.','BodyX'),
 data_table(['Major expense','US$'],[
  ('Revolving farmer-loan capital','8,500'),
  ('PICS bags, tags and grain-moisture checks','3,500'),
  ('Farmer recruitment, training and local field agents','3,400'),
  ('Lender onboarding, disbursement and servicing','2,500'),
  ('Transport, price tracking and outcome measurement','2,000'),
  ('Total','19,900')],[A4[0]-30*mm-28*mm,28*mm])])
story += sec('Sustainability and scale',[
 P('The pilot will build a monthly cash-flow and downside model, including flat or falling maize prices and delayed/defaulted repayments. GPF will not expand unless participating farmers still net more after all costs and the lender can recycle capital on cash repayments. At scale, a lender supplies and services the growing loan portfolio while GPF earns a transparent distribution/servicing margin and a modest margin on storage products.','BodyX'),
 P('<b>Five-year vision:</b> Build a lender-and-agent distribution network that reaches at least 100,000 smallholder farmers across Ghana with harvest-timed credit and safe grain storage.','BodyX')])
story += sec('Team',[
 data_table(['Person / role','Pilot responsibilities and location','Commitment / experience'],[
  ('Gideon Adamali Kpodonu<br/><b>Founder / venture lead</b>','Leads the Begoro pilot, lender MOU, farmer recruitment, bag tracking and measurement. Based in Begoro, Eastern Region.','Will lead full-time from Begoro through one full harvest season if selected. Completed GIZ agribusiness courses (certificates available). Championed a fully mechanized borehole for Kyebi’s Zongo community through the Australian High Commission’s Direct Aid Program; receipts, honour certificates and photos document the project. Led community education on illegal-mining water risks and sustainable agriculture, and secured sweet-potato and cocoyam offtake agreements for farmers.'),
  ('Local field agents<br/><i>To recruit</i>','Farmer orientation, moisture checks, tagging and monthly storage follow-up in pilot communities.','Seasonal pilot roles; recruited locally after award.')],[40*mm,76*mm,A4[0]-30*mm-116*mm])])

doc=CNDoc(str(OUT),pagesize=A4,title='Grainy Palace Farms - D-Prize Concept Note',author='Grainy Palace Farms',leftMargin=15*mm,rightMargin=15*mm,topMargin=13*mm,bottomMargin=15*mm)
doc.build(story)
print(OUT.resolve(),OUT.stat().st_size)
