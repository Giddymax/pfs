from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor

OUT = Path('output/pdf/Grainy-Palace-Farms-D-Prize-Post-Harvest-Maize-Concept-Note-Updated.pdf')
LOGO = Path('tmp/quality-redesign/gpf-seal-crop.png')
GREEN=HexColor('#174A2A'); GREEN2=HexColor('#176A35'); GOLD=HexColor('#C88A2B')
PALE=HexColor('#EEF5EB'); CREAM=HexColor('#FBF7EE'); GRID=HexColor('#C9D8C6')
INK=HexColor('#27332B'); MUTED=HexColor('#536258'); WHITE=colors.white
FONTS=Path(r'C:\Windows\Fonts')
pdfmetrics.registerFont(TTFont('FarmText',str(FONTS/'arial.ttf')))
pdfmetrics.registerFont(TTFont('FarmBold',str(FONTS/'arialbd.ttf')))

styles=getSampleStyleSheet()
def add_style(n,**kw): styles.add(ParagraphStyle(n,**kw))
add_style('TitleX',fontName='FarmBold',fontSize=25,leading=27,textColor=GREEN,spaceAfter=1)
add_style('SubX',fontName='FarmText',fontSize=10.5,leading=12.2,textColor=MUTED,spaceAfter=2)
add_style('BodyX',fontName='FarmText',fontSize=9.5,leading=11.2,textColor=INK,spaceAfter=1.5)
add_style('SmallX',fontName='FarmText',fontSize=8.4,leading=9.7,textColor=INK,spaceAfter=.7)
add_style('TinyX',fontName='FarmText',fontSize=7.8,leading=9,textColor=MUTED)
add_style('H2X',fontName='FarmBold',fontSize=11.5,leading=12.8,textColor=GREEN,spaceBefore=2.5,spaceAfter=1,keepWithNext=True)
add_style('THX',fontName='FarmBold',fontSize=8.4,leading=9.6,textColor=WHITE)
add_style('TDX',fontName='FarmText',fontSize=8.1,leading=9.3,textColor=INK)
add_style('TDBX',fontName='FarmBold',fontSize=8.1,leading=9.3,textColor=GREEN)
add_style('CallX',fontName='FarmBold',fontSize=8.8,leading=10.2,textColor=GREEN)
add_style('MetaLabel',fontName='FarmBold',fontSize=7.5,leading=8.5,textColor=MUTED)
add_style('MetaVal',fontName='FarmBold',fontSize=8.3,leading=9.5,textColor=GREEN)
add_style('EvidenceX',fontName='FarmText',fontSize=8.2,leading=9.5,textColor=INK,spaceAfter=2)

def P(s,sty='BodyX'): return Paragraph(s,styles[sty])
def numbered(n,s): return P(f'<b>{n}.</b> {s}','BodyX')
def bullet(s): return P('•  '+s,'BodyX')
def section(t,items): return [P(t,'H2X')]+items
def make_table(headers,rows,widths,font='TDX'):
    data=[[P(v,'THX') for v in headers]]
    for row in rows: data.append([P(str(v),'TDBX' if i==0 else font) for i,v in enumerate(row)])
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    st=[('BACKGROUND',(0,0),(-1,0),GREEN),('LINEBELOW',(0,0),(-1,0),1.2,GOLD),('GRID',(0,0),(-1,-1),.35,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),2.3),('BOTTOMPADDING',(0,0),(-1,-1),2.3)]
    for i in range(1,len(data)): st.append(('BACKGROUND',(0,i),(-1,i),PALE if i%2==0 else WHITE))
    t.setStyle(TableStyle(st));return t

class Note(BaseDocTemplate):
    def __init__(self,path,**kw):
        super().__init__(path,**kw)
        f=Frame(14*mm,14*mm,A4[0]-28*mm,A4[1]-26*mm,id='body',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id='gpf',frames=f,onPage=self.decorate)])
    def decorate(self,c,doc):
        w,h=A4;c.saveState();c.setFillColor(GREEN);c.rect(0,h-8*mm,w,8*mm,fill=1,stroke=0);c.setFillColor(GOLD);c.rect(0,h-8*mm,3*mm,8*mm,fill=1,stroke=0)
        c.setFillColor(WHITE);c.setFont('FarmBold',8.3);c.drawString(14*mm,h-5.5*mm,'GRAINY PALACE FARMS');c.setFont('FarmText',7.6);c.drawRightString(w-14*mm,h-5.5*mm,'D-PRIZE  |  POST-HARVEST SUPPORT')
        c.setStrokeColor(GRID);c.line(14*mm,10*mm,w-14*mm,10*mm);c.setFillColor(MUTED);c.setFont('FarmText',7.1);c.drawString(14*mm,6.5*mm,'Begoro area, Eastern Region, Ghana  |  Maize loans and hermetic storage');c.drawRightString(w-14*mm,6.5*mm,f'{doc.page} / 2');c.restoreState()

story=[]
logo=Image(str(LOGO),width=17*mm,height=17*mm)
head=Table([[logo,[P('HARVEST CASH, STORED MAIZE','TitleX'),P('A post-harvest loan and PICS storage service for maize growers','SubX')]]],colWidths=[20*mm,A4[0]-28*mm-20*mm])
head.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story += [head]
meta=Table([[P('PILOT','MetaLabel'),P('FARMERS','MetaLabel'),P('DURATION','MetaLabel'),P('LOCATION','MetaLabel')],[P('Cash loan + PICS bags','MetaVal'),P('Up to 100','MetaVal'),P('One full maize harvest season','MetaVal'),P('Begoro area, Eastern Region','MetaVal')]],colWidths=[43*mm,30*mm,42*mm,A4[0]-28*mm-115*mm])
meta.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#F1F5EC')),('BOX',(0,0),(-1,-1),.5,GREEN2),('INNERGRID',(0,0),(-1,-1),.3,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),2.2),('BOTTOMPADDING',(0,0),(-1,-1),2.2)]))
story += [Spacer(1,1.5*mm),meta,Spacer(1,1.2*mm)]
story.append(P('Grainy Palace Farms has a maize offtake agreement with FFINT Enterprise for 100 metric tonnes of Grade 1 Obatanpa white maize. The agreement covers production and aggregation from March 2027 to March 2029, delivery at Adjeikojo, Tema, and a price of GH¢3,760 per metric tonne. This gives the business a documented buyer route for maize. The proposed pilot would complement that agreement by offering growers harvest-time cash and two 50 kg PICS bags to protect 100 kg of dry grain. I will train participating farmers in Good Agricultural Practices (GAP). Financing, farmer enrollment and storage arrangements for the pilot remain to be confirmed.'))
story += section('How the service would work',[
 make_table(['Step','What Grainy Palace Farms and its partners will do'],[
  ('1. Recruit','Invite up to 100 maize growers through farmer groups in the Begoro area. Confirm crop, quantity, current storage practice, cash needs, and willingness to use a cash loan and store maize.'),
  ('2. Set terms','Agricultural Development Bank (ADB) is a prospective finance partner; its participation is not confirmed. Before enrollment or disbursement, Grainy Palace Farms will secure an authorized lender and written terms covering loan size, fees, repayment, default handling and complaints. The proposed loan term is no longer than six months after harvest. Each loan will be sized against the verified harvest-time value of 100 kg of maize and the lender’s affordability assessment; the lender must approve and disclose final terms.'),
  ('3. Protect grain','Provide each participating farmer two 50 kg PICS bags, subject to the final pilot budget. I will train participating farmers in Good Agricultural Practices (GAP), maize drying and cleaning, moisture checks below 13%, correct liner filling and tying, bag labelling, and keeping bags dry, elevated and shaded.'),
  ('4. Store and monitor','Keep the pledged bags in a secure, dry storage site selected before the pilot. Record each farmer’s lot and inspect seals and condition monthly. No grain will be stored until the site and custody arrangements are agreed in writing.'),
  ('5. Sell and repay','Grainy Palace Farms has an offtake agreement with FFINT Enterprise for 100 metric tonnes of Grade 1 Obatanpa maize at GH¢3,760 per metric tonne during the agreement period. The two-year buyer agreement is separate from this one-season pilot. This is the Grainy Palace Farms-to-FFINT contract price, not a confirmed farmer purchase price. Pilot maize can use this buyer route only where volume, quality and written farmer purchase terms are confirmed. Before lending, we will compare each farmer’s immediate harvest sale option with expected proceeds under those farmer terms, net of loan, bag and storage costs. We will not proceed if the farmer’s expected net return is not positive. Repayment will follow the authorized lender’s written terms.')],
 [34*mm,A4[0]-28*mm-34*mm])])
call=Table([[P('<b>Go/no-go test:</b> Before disbursement, document the farmer’s purchase and repayment terms, then compare expected net proceeds with the farmer’s immediate harvest sale option after storage, bag and loan costs. Proceed only if the farmer’s expected net return is positive and lender, buyer and storage terms are documented.','CallX')]],colWidths=[A4[0]-28*mm])
call.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),CREAM),('BOX',(0,0),(-1,-1),.6,GOLD),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [Spacer(1,1.2*mm),call]
story += section('Expected household benefit and pilot test',[
 P('The one-season pilot will offer up to 100 maize growers harvest-time cash and two 50 kg PICS bags to protect 100 kg of grain. We will test whether the package reaches farmers in time, protects grain, enables a later sale and leaves a positive net return after loan, bag and storage costs. Results will be compared with farmers’ usual harvest-time sale option.','BodyX'),
 P('The proposed revolving cash pool is capped at US$3,500, with 200 PICS bags budgeted for the pilot. The exact Ghana cedi loan amount, fees and maturity will be disclosed by the authorized lender before enrollment and sized using verified harvest-time prices, stored-maize value and affordability. The pool cap is a proposed budget, not a financing commitment.','BodyX'),
 P('We will record the amount borrowed, maize quantity and moisture at storage, bag and storage costs, monthly prices, storage losses, sale date and price, repayment, and the farmer’s net proceeds. We will compare these results with farmers’ usual practice where comparable records can be collected. We will report non-repayment and cases where storage did not improve a farmer’s return, not just successful sales.','BodyX')])
story += section('Team',[
 make_table(['Name','Pilot role','Location during pilot','Other commitments'],[
 ('Gideon Adamali Kpodonu','Founder / CEO. Data analyst and software engineer; built the Grainy Palace Farms website. Leads finance and buyer partnerships, data analysis and reporting, and farmer training in GAP, with a full-time pilot commitment if selected.','Begoro, Eastern Region, Ghana','Full-time during the pilot if selected, including analysis, website development and farmer GAP training.'),
 ('Gene Emmanuel Godson','Food Safety Lab Technician; MPhil Crop Science, University of Ghana. Supports grain-quality and food-safety checks and lot records.','Begoro, Eastern Region, Ghana','Current role: Food Safety Lab Technician; pilot availability to be coordinated.'),
 ('Stephanie Amekudzi','Proposed Communications and Community Engagement Officer. Coordinates farmer outreach, prepares clear participant information, gathers farmer feedback and documents community-facing results; Gene reviews crop guidance and the authorized lender reviews loan terms.','Begoro, Eastern Region, Ghana','Committed to the pilot; weekly time allocation to be confirmed. Ongoing Youth Thinking and Behaviour Photography Project.'),
 ('Two local field agents, to recruit','Farmer support, moisture checks, bag records and monthly storage inspections.','Begoro, Eastern Region, Ghana','Recruit for the one-season pilot, subject to funding.')],
 [34*mm,73*mm,34*mm,A4[0]-28*mm-141*mm])])

story += [PageBreak(),P('Impact, operations and budget','TitleX'),P('The pilot will serve up to 100 farmers through one full maize harvest season. The separate FFINT Enterprise offtake agreement runs from March 2027 to March 2029.','SubX')]
story += section('Targets and measures',[
 make_table(['Period','Intervention packages','Farmers helped'],[
  ('Before harvest','Confirm authorized lender, written loan terms, storage site, supplier prices and eligible farmer group','Up to 100 recruited'),
  ('At harvest','Enroll eligible farmers, deliver GAP and PICS training, disburse agreed loans and distribute 200 PICS bags','Up to 100 served'),
  ('Through loan maturity','Inspect storage monthly, record sale and repayment, compare net returns with usual harvest sale','Up to 100 followed')],
 [38*mm,94*mm,A4[0]-28*mm-132*mm]),
 P('We will report loan uptake, maize stored, storage losses, sale prices, cash repayment, farmer net return, and program cost per farmer and tonne. Revolving principal will be reported separately from delivery costs. FFINT Enterprise’s offtake agreement covers 100 metric tonnes; farmer recruitment, finance and storage arrangements remain to be confirmed.','SmallX'),
 P('<b>Five-year ambition:</b> build a distribution model capable of reaching 100,000 smallholder farmers through finance partners, farmer groups and trained local agents. Scaling would depend on positive farmer returns, repayment, repeat demand and additional working capital; none has been proven by this pre-operational startup.','SmallX')])
story += section('Draft pilot budget',[
 P('<b>Proposed request: US$19,800 for a one-season pilot.</b> These are planning estimates, not supplier or lender quotations. Confirm bag prices, lender fees, storage charges and loan terms before launch. The proposed US$3,500 revolving pool would be administered by the authorized finance partner and recycled as borrowers repay.'),
 make_table(['Major expense','US$'],[
  ('Revolving loan principal, administered through finance partner','3,500'),
  ('PICS bags, moisture meters, drying and storage materials','3,800'),
  ('Farmer recruitment, field agents and training','4,700'),
  ('Secure store, handling and transport','2,600'),
  ('Finance partner setup, monitoring and pilot coordination','5,200'),
  ('Total','19,800')],[A4[0]-28*mm-28*mm,28*mm]),
 P('<b>How the model could continue:</b> cash repayments return principal to the revolving pool. Any interest or fees will be set and collected by the authorized finance partner under agreed terms. Grainy Palace Farms would need to earn a transparent distribution or service margin from bag supply and farmer support. The pilot will calculate whether that margin can cover delivery costs. The FFINT Enterprise maize offtake agreement is in place for 100 metric tonnes; finance beyond the requested pilot pool and any future working-capital facility are not yet secured.','SmallX')])
story += section('Distribution plan and readiness',[
 P('Grainy Palace Farms is a registered Ghanaian agribusiness startup that has not begun operations. It has an offtake agreement with FFINT Enterprise for 100 metric tonnes of Grade 1 Obatanpa white maize at GH¢3,760 per metric tonne, delivered to Adjeikojo, Tema, during the March 2027-March 2029 agreement period. This pre-launch buyer agreement is separate from the one-season pilot and does not guarantee that each participant’s crop will be accepted. ADB is a prospective finance partner, not a confirmed partner. The farmer cohort, authorized lender, written loan terms, supplier prices and secure storage site must be confirmed before the pilot launches.','BodyX')])

story += section('Evidence and safeguards',[
 P('A six-month Ghana storage study found mean weight loss below 5% in PICS bags, compared with 21% in untreated polypropylene bags. The study supports the storage technology, but did not test this loan-and-distribution model or measure farmer income. A separate 2024 study in Ashanti found 52% of surveyed farmers had encountered PICS, while 24% had adopted it; that result does not establish access levels in Begoro. <link href="https://doi.org/10.18697/ajfand.111.22055" color="#176A35"><u>Ghana PICS storage study</u></link>; <link href="https://doi.org/10.1002/fes3.70011" color="#176A35"><u>Ghana adoption study</u></link>.','EvidenceX'),
 P('PICS guidance calls for maize to be dried below 13% moisture, with liners tied separately and bags kept sealed, shaded, elevated and inspected monthly. These will be part of farmer training. <link href="https://www.extension.entm.purdue.edu/publications/E-265.pdf" color="#176A35"><u>Purdue use guide</u></link>.','EvidenceX'),
])

doc=Note(str(OUT),pagesize=A4,title='Harvest Cash Stored Maize - Grainy Palace Farms D-Prize Post-Harvest Concept Note',author='Grainy Palace Farms',leftMargin=14*mm,rightMargin=14*mm,topMargin=11*mm,bottomMargin=14*mm)
doc.build(story)
print(OUT.resolve(),OUT.stat().st_size)
