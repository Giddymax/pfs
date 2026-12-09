from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor

OUT = Path('output/pdf/Grainy-Palace-Farms-Sweet-Potato-D-Prize-Concept-Note.pdf')
LOGO = Path('tmp/quality-redesign/gpf-seal-crop.png')
GREEN = HexColor('#174A2A'); GREEN2 = HexColor('#176A35'); GOLD = HexColor('#C88A2B')
PALE = HexColor('#EEF5EB'); CREAM = HexColor('#FBF7EE'); GRID = HexColor('#C9D8C6')
INK = HexColor('#27332B'); MUTED = HexColor('#536258'); WHITE = colors.white
FONTS = Path(r'C:\Windows\Fonts')
pdfmetrics.registerFont(TTFont('FarmText', str(FONTS/'arial.ttf')))
pdfmetrics.registerFont(TTFont('FarmBold', str(FONTS/'arialbd.ttf')))

styles = getSampleStyleSheet()
def add_style(name, **kw): styles.add(ParagraphStyle(name, **kw))
add_style('TitleX', fontName='FarmBold', fontSize=22, leading=24, textColor=GREEN, spaceAfter=1)
add_style('SubX', fontName='FarmText', fontSize=9, leading=10.8, textColor=MUTED, spaceAfter=3)
add_style('BodyX', fontName='FarmText', fontSize=8.7, leading=10.4, textColor=INK, spaceAfter=2)
add_style('SmallX', fontName='FarmText', fontSize=7.8, leading=9.2, textColor=INK, spaceAfter=1)
add_style('TinyX', fontName='FarmText', fontSize=7.1, leading=8.4, textColor=MUTED)
add_style('H2X', fontName='FarmBold', fontSize=10.3, leading=11.8, textColor=GREEN, spaceBefore=3, spaceAfter=1.5, keepWithNext=True)
add_style('THX', fontName='FarmBold', fontSize=7.7, leading=8.8, textColor=WHITE)
add_style('TDX', fontName='FarmText', fontSize=7.2, leading=8.6, textColor=INK)
add_style('TDBX', fontName='FarmBold', fontSize=7.2, leading=8.6, textColor=GREEN)
add_style('CallX', fontName='FarmBold', fontSize=8.1, leading=9.7, textColor=GREEN)
add_style('MetaLabel', fontName='FarmBold', fontSize=6.8, leading=7.8, textColor=MUTED)
add_style('MetaVal', fontName='FarmBold', fontSize=7.8, leading=9, textColor=GREEN)
add_style('EvidenceX', fontName='FarmText', fontSize=7.8, leading=9.4, textColor=INK, spaceAfter=3)

def P(s, sty='BodyX'): return Paragraph(s, styles[sty])
def bullet(s): return P('•  ' + s, 'BodyX')
def numbered(n, s): return P(f'<b>{n}.</b> {s}', 'BodyX')
def section(title, items): return [P(title, 'H2X')] + items
def make_table(headers, rows, widths, font='TDX'):
    data = [[P(v,'THX') for v in headers]]
    for row in rows:
        data.append([P(str(v), 'TDBX' if i == 0 else font) for i,v in enumerate(row)])
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    st=[('BACKGROUND',(0,0),(-1,0),GREEN),('LINEBELOW',(0,0),(-1,0),1.2,GOLD),
        ('GRID',(0,0),(-1,-1),.35,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),
        ('TOPPADDING',(0,0),(-1,-1),2.3),('BOTTOMPADDING',(0,0),(-1,-1),2.3)]
    for i in range(1,len(data)): st.append(('BACKGROUND',(0,i),(-1,i),PALE if i%2==0 else WHITE))
    t.setStyle(TableStyle(st)); return t

class Note(BaseDocTemplate):
    def __init__(self,path,**kw):
        super().__init__(path,**kw)
        frame=Frame(14*mm,14*mm,A4[0]-28*mm,A4[1]-26*mm,id='body',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id='gpf',frames=frame,onPage=self.decorate)])
    def decorate(self,c,doc):
        w,h=A4;c.saveState();c.setFillColor(GREEN);c.rect(0,h-8*mm,w,8*mm,fill=1,stroke=0)
        c.setFillColor(GOLD);c.rect(0,h-8*mm,3*mm,8*mm,fill=1,stroke=0)
        c.setFillColor(WHITE);c.setFont('FarmBold',8.3);c.drawString(14*mm,h-5.5*mm,'GRAINY PALACE FARMS')
        c.setFont('FarmText',7.6);c.drawRightString(w-14*mm,h-5.5*mm,'D-PRIZE  |  CUSTOM AGRICULTURE')
        c.setStrokeColor(GRID);c.line(14*mm,10*mm,w-14*mm,10*mm)
        c.setFillColor(MUTED);c.setFont('FarmText',7.1);c.drawString(14*mm,6.5*mm,'Begoro, Eastern Region, Ghana  |  Sweet-potato post-harvest service')
        c.drawRightString(w-14*mm,6.5*mm,f'{doc.page} / 3');c.restoreState()

story=[]
logo=Image(str(LOGO),width=17*mm,height=17*mm)
head=Table([[logo,[P('ROOTS TO MARKET','TitleX'),P('A sweet-potato curing and storage service for smallholder farmers','SubX')]]],colWidths=[20*mm,A4[0]-28*mm-20*mm])
head.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story += [head]
meta=Table([[P('PILOT','MetaLabel'),P('DIRECT FARMERS','MetaLabel'),P('PERIOD','MetaLabel'),P('LOCATION','MetaLabel')],
            [P('Sweet-potato post-harvest','MetaVal'),P('100 growers','MetaVal'),P('3 months / harvest cycle','MetaVal'),P('Begoro area, Eastern Region','MetaVal')]],
           colWidths=[47*mm,33*mm,43*mm,A4[0]-28*mm-123*mm])
meta.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#F1F5EC')),('BOX',(0,0),(-1,-1),.5,GREEN2),('INNERGRID',(0,0),(-1,-1),.3,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),2.2),('BOTTOMPADDING',(0,0),(-1,-1),2.2)]))
story += [Spacer(1,1.5*mm),meta,Spacer(1,1.4*mm)]
story.append(P('I started Grainy Palace Farms to connect local farmers with buyers. We already have a sweet-potato offtake agreement. I now want to test a practical next step: whether careful harvesting, seven-day curing and ventilated clamp storage can help growers deliver more sound roots and earn more after costs. We plan to work with up to 100 growers in the Begoro area, subject to recruitment and buyer scheduling. Field agents will help groups use the method, and we will weigh and inspect each lot from harvest through sale.'))
story += section('Questions the pilot will answer',[
 make_table(['What we need to find out','How we will respond'],[
  ('How much damage occurs during harvest and handling?','Demonstrate careful lifting, sorting and shaded staging; record damage before and after the service.'),
  ('Do growers already have access to curing and protected, ventilated storage?','Ask about current practice before enrollment. Offer training and group storage only where growers want it and lack a comparable service.'),
  ('Can farmers afford to hold produce, and will buyers take it later?','Check cash needs and buyer timing with each farmer. Do not advise delayed sale without the farmer’s agreement and a confirmed buyer route.')],
 [52*mm,A4[0]-28*mm-52*mm])])
story += section('Delivery sequence',[
 numbered(1,'Recruit up to 100 smallholder sweet-potato growers. Before enrollment, ask about their current handling and storage, harvest quantities, buyer route, timing, costs, and any available rejection or sale records. We will not assume that every farmer faces the same problem.'),
 numbered(2,'If the pilot is funded, recruit and train two local field agents. They will coach farmers on careful lifting and sorting, support seven-day curing under monitored warm, humid, ventilated conditions, and help groups prepare and operate raised, ventilated clamp storage based on the Ghana study.'),
 numbered(3,'Store only sound, dry-surfaced roots intended for later sale. Keep damaged roots separate, protect stored produce from rain, direct sun, rodents and excessive heat, and inspect at scheduled intervals. Farmers may choose immediate sale; the service does not require storage.'),
 numbered(4,'Coordinate dispatch with buyers, weigh lots at intake and sale, and record storage duration, temperature and humidity where feasible, saleable weight, losses by cause, price, farmer costs and net proceeds. Where feasible, collect the same records from a comparison group using its usual practice.'),
 numbered(5,'Use results to decide whether to continue, change or stop the package. The pilot will not claim an income gain unless measured net proceeds support it; it will document adoption, safety, market acceptance, farmer economics and cost per saleable tonne.')])
call=Table([[P('<b>Core pilot test:</b> Does distributing seven-day curing plus ventilated clamp storage preserve more marketable sweet potato and improve farmer net proceeds, relative to usual handling, at a cost that can be sustained and scaled?','CallX')]],colWidths=[A4[0]-28*mm])
call.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),CREAM),('BOX',(0,0),(-1,-1),.6,GOLD),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [Spacer(1,1.2*mm),call]
story += section('Team',[
 make_table(['Name','Role and pilot contribution','Location during pilot','Other commitments'],[
  ('Gideon Adamali Kpodonu','Founder / CEO. Leads distribution, partnerships, farmer and buyer relations, analysis and reporting. Data analyst and software engineer; built the Grainy Palace Farms website. Completed GIZ agribusiness courses and championed the Kyebi Zongo mechanized borehole through the Australian High Commission Direct Aid Program. Supporting receipts, certificates and photos are available.','Begoro, Eastern Region, Ghana','Will commit full-time to the pilot, including analysis and website development.'),
  ('Gene Emmanuel Godson','Food Safety Lab Technician; MPhil Crop Science, University of Ghana. Leads crop-quality and food-safety checks, protocol review and lot-quality records.','Begoro, Eastern Region, Ghana','Current role: Food Safety Lab Technician; pilot availability to be coordinated.'),
  ('Two local field agents, to recruit','Farmer-group coaching, condition checks, weigh-ins and lot tracking.','Begoro, Eastern Region, Ghana','Three-month pilot appointments; recruited locally after award.')],
 [32*mm,77*mm,34*mm,A4[0]-28*mm-143*mm])])

story += [PageBreak(),P('Pilot measures and budget','TitleX'),P('I want to know whether this method works for growers here and whether the cost makes sense. We will report what we measure, including results that do not support the approach.','SubX')]
story += section('Measures and reach',[
 make_table(['Measure','How it will be assessed'],[
  ('Marketable quantity','Saleable kilograms at intake, at each check and at sale; weight lost or rejected, with cause.'),
  ('Farmer economics','Sale revenue less handling, storage, transport and service costs; compare with growers using usual practice if a suitable comparison group can be recruited.'),
  ('Adoption and quality','Curing duration and conditions; storage condition; farmer uptake; buyer acceptance and any food-safety concerns.'),
  ('Cost-effectiveness','Program cost per grower and per additional saleable kilogram; repeat participation and buyer reorder evidence.')],
 [45*mm,A4[0]-28*mm-45*mm]),
 make_table(['Period','Proposed reach target','Directly served'],[
 ('First 3 months','100 growers in one harvest cycle','100'),('1 year','500 growers through trained field-agent clusters','500'),('2 years','2,500 growers through buyer and farmer-group routes','2,500')],
 [43*mm,91*mm,A4[0]-28*mm-134*mm]),
 P('These are proposed targets, not confirmed enrollments or forecasts. <b>Long-term goal:</b> if the pilot shows that farmers benefit and buyers continue to participate, Grainy Palace Farms aims to expand through trained field agents and farmer groups, with an ambition of reaching 100,000 smallholders by year five. No scale-up financing is secured.','SmallX')])
story += section('Pilot request',[
 P('<b>Proposed request: US$19,800</b> for a three-month launch and harvest-cycle pilot. These are planning figures and must be checked against local quotations before submission. The budget covers farmer support and measurement; it does not include land purchase, a permanent warehouse or heavy equipment.'),
 make_table(['Major expense','US$'],[
  ('Local field agents and farmer-group demonstrations','4,800'),('Curing and clamp materials, monitoring tools and protection','4,000'),('Farmer screening, baseline and enrollment','1,500'),('Harvest collection, transport and buyer coordination','3,800'),('Lot weighing, records and outcome measurement','2,200'),('Pilot coordination, travel and operating costs','3,500'),('Total','19,800')],
 [A4[0]-28*mm-28*mm,28*mm]),
 P('<b>Revenue path to test:</b> an agreed, transparent per-tonne service margin with buyer participation, or a farmer fee only if the pilot demonstrates positive net benefit after fees. Reinvestment and future working capital will depend on measured buyer demand and profitable unit economics. No advance, loan facility or scale-up financing is represented as secured.','SmallX'),
 P('<b>Organization:</b> Grainy Palace Farms is registered and has a sweet-potato offtake agreement. The application webform requires the organization’s activities since launch and current budget/income information. Buyer volume, terms and historical activity should be reported accurately.','TinyX')])
story += section('The team',[
 P('I will lead the pilot full-time if selected. I work as a data analyst and software engineer and built the Grainy Palace Farms website. I have completed GIZ agribusiness courses. In Kyebi Zongo, I championed a mechanized borehole through the Australian High Commission’s Direct Aid Program after illegal mining contaminated local water sources and residents struggled to find safe drinking water. I also spoke with residents about the health risks and the value of sustainable alternatives, including agriculture. I can provide receipts, certificates and photographs from that project. Gene Emmanuel Godson will lead crop-quality and food-safety checks. Grainy Palace Farms will manage pilot finance with the authorized finance partner. If funded, we plan to recruit two field agents locally for farmer support and field inspections.','BodyX')])

story += [PageBreak(),P('Evidence behind the idea','TitleX'),P('The Ghana study below is the closest evidence for this proposal. It gives us a reason to test the method, not a guarantee that it will work for farmers in Begoro or increase their income.','SubX')]
story += section('Ghana-specific evidence',[
 P('<b>Tortoe et al. (2008), “Effectiveness of three different storage structures and curing process for the storage of sweet potato in Ghana,” Ghana Journal of Agricultural Science 41:227–236.</b> Researchers at Ghana’s CSIR-Food Research Institute assessed white sweet-potato roots after seven or fourteen days of curing and stored them in local, pit or clamp structures for 84 days. With seven-day curing, 20% of roots remained wholesome in the clamp at day 84, compared with 16.3% in the pit and 0% in the local structure. The paper also reports substantial fungal infection and other deterioration. This supports testing the seven-day cured clamp method, while showing that long storage remains risky. The study was conducted at research facilities and was not a farmer-income evaluation. <link href="https://cspace.csirgh.com/items/show/1485" color="#176A35"><u>CSIRSpace study record and full paper</u></link>.','EvidenceX'),
 P('<b>Interpretation for this proposal.</b> The study does not justify claiming that the method prevents most loss: only one in five roots in the seven-day clamp treatment remained wholesome after 84 days. The service will therefore track storage by interval, dispatch when buyer orders permit, and let farmers choose immediate sale. The primary question is whether the method improves saleable output and net proceeds over the farmer’s actual alternative, not whether it can hold roots for 84 days.','EvidenceX')])
story += section('Practice guidance and broader evidence',[
 P('<b>FAO, Small-Scale Postharvest Handling Practices, Chapter 2.</b> Recommends curing sweet potato at approximately 28–32°C and 85–90% relative humidity for 4–7 days when storage is intended. The pilot will monitor conditions and follow local extension and food-safety advice; it will not claim the target conditions can be achieved without measurement. <link href="https://www.fao.org/4/ae075e/ae075e05.htm" color="#176A35"><u>FAO handling guidance</u></link>.','EvidenceX'),
 P('<b>Postharvest Education Foundation, Reducing Postharvest Losses in Sub-Saharan Africa.</b> Summarizes reported sweet-potato evidence in which cured roots had lower weight loss than uncured roots over long storage. This supports curing as a recognized postharvest practice, but the cited result is older and not specific to current Begoro farmers; the Ghana study above is the more locally relevant source. <link href="https://postharvest.org/wp-content/uploads/2024/01/PEF_2023_Manual_1_RPL_SSA.pdf" color="#176A35"><u>PEF postharvest manual</u></link>.','EvidenceX'),
 P('<b>What remains unproven locally.</b> Existing access to curing support in Begoro; farmer willingness to store; storage-clamp costs and repeatability; whether buyers will accept the quality and timing; effects on net farmer proceeds; and service-level unit economics. Enrollment will target growers who lack comparable support, and the pilot will record these gaps rather than assume them.','EvidenceX')])
story += section('What we still need to learn',[
 bullet('We do not yet have verified data on how many Begoro growers lack this service, how many want to store their crop, or what buyers will accept after storage. We will check these points before enrolling farmers.'),
 bullet('We will compare measured saleable output and net proceeds with growers’ usual practice. We will not claim an income gain unless the records show one.'),
 bullet('Grainy Palace Farms is registered and has a sweet-potato offtake agreement. We will report the company’s actual activities, finances and agreement terms in the application and confirm that it meets D-Prize eligibility rules for existing organizations.')])

doc=Note(str(OUT),pagesize=A4,title='Sweet Potato Curing and Storage - Grainy Palace Farms D-Prize Concept Note',author='Grainy Palace Farms',leftMargin=14*mm,rightMargin=14*mm,topMargin=11*mm,bottomMargin=14*mm)
doc.build(story)
print(OUT.resolve(),OUT.stat().st_size)
