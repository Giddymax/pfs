from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor

OUT = Path('output/pdf/Grainy-Palace-Farms-D-Prize-Concept-Note.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)
LOGO = Path('tmp/quality-redesign/gpf-seal-crop.png')
GREEN = HexColor('#174A2A'); GREEN2 = HexColor('#176A35'); GOLD = HexColor('#C88A2B')
PALE = HexColor('#EEF5EB'); CREAM = HexColor('#FBF7EE'); GRID = HexColor('#C9D8C6')
INK = HexColor('#27332B'); MUTED = HexColor('#536258'); WHITE = colors.white
FONTS = Path(r'C:\Windows\Fonts')
pdfmetrics.registerFont(TTFont('FarmText', str(FONTS/'arial.ttf')))
pdfmetrics.registerFont(TTFont('FarmBold', str(FONTS/'arialbd.ttf')))

styles = getSampleStyleSheet()
def style(name, **kw): styles.add(ParagraphStyle(name, **kw))
style('TitleX', fontName='FarmBold', fontSize=22, leading=24, textColor=GREEN, spaceAfter=1)
style('SubX', fontName='FarmText', fontSize=9.1, leading=11, textColor=MUTED, spaceAfter=4)
style('BodyX', fontName='FarmText', fontSize=8.8, leading=10.6, textColor=INK, spaceAfter=2.1)
style('SmallX', fontName='FarmText', fontSize=8, leading=9.4, textColor=INK, spaceAfter=1)
style('TinyX', fontName='FarmText', fontSize=7.2, leading=8.6, textColor=MUTED)
style('H2X', fontName='FarmBold', fontSize=10.5, leading=12.1, textColor=GREEN, spaceBefore=4, spaceAfter=2, keepWithNext=True)
style('THX', fontName='FarmBold', fontSize=8, leading=9.1, textColor=WHITE)
style('TDX', fontName='FarmText', fontSize=7.5, leading=9.1, textColor=INK)
style('TDBX', fontName='FarmBold', fontSize=7.5, leading=9.1, textColor=GREEN)
style('CallX', fontName='FarmBold', fontSize=8.4, leading=10, textColor=GREEN)
style('MetaLabel', fontName='FarmBold', fontSize=7, leading=8, textColor=MUTED)
style('MetaVal', fontName='FarmBold', fontSize=8.2, leading=9.4, textColor=GREEN)
style('EvidenceX', fontName='FarmText', fontSize=8, leading=9.7, textColor=INK, spaceAfter=3)

def P(text, sty='BodyX'): return Paragraph(text, styles[sty])
def sec(title, items): return [P(title, 'H2X')] + items
def bullet(text): return P('•  ' + text, 'BodyX')
def num(n, text): return P(f'<b>{n}.</b> {text}', 'BodyX')
def table(headers, rows, widths, font='TDX'):
    d = [[P(v, 'THX') for v in headers]]
    for row in rows:
        d.append([P(str(v), 'TDBX' if i == 0 else font) for i, v in enumerate(row)])
    t = Table(d, colWidths=widths, repeatRows=1, hAlign='LEFT')
    st = [('BACKGROUND',(0,0),(-1,0),GREEN),('LINEBELOW',(0,0),(-1,0),1.3,GOLD),
          ('GRID',(0,0),(-1,-1),.35,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),
          ('LEFTPADDING',(0,0),(-1,-1),4.2),('RIGHTPADDING',(0,0),(-1,-1),4.2),
          ('TOPPADDING',(0,0),(-1,-1),2.7),('BOTTOMPADDING',(0,0),(-1,-1),2.7)]
    for i in range(1, len(d)): st.append(('BACKGROUND',(0,i),(-1,i),PALE if i % 2 == 0 else WHITE))
    t.setStyle(TableStyle(st)); return t

class Note(BaseDocTemplate):
    def __init__(self, path, **kw):
        super().__init__(path, **kw)
        frame = Frame(14*mm, 14*mm, A4[0]-28*mm, A4[1]-26*mm,
                      id='body', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id='gpf', frames=frame, onPage=self.decorate)])
    def decorate(self, canvas, doc):
        w,h=A4; canvas.saveState()
        canvas.setFillColor(GREEN); canvas.rect(0,h-8*mm,w,8*mm,fill=1,stroke=0)
        canvas.setFillColor(GOLD); canvas.rect(0,h-8*mm,3*mm,8*mm,fill=1,stroke=0)
        canvas.setFillColor(WHITE); canvas.setFont('FarmBold',8.3)
        canvas.drawString(14*mm,h-5.5*mm,'GRAINY PALACE FARMS')
        canvas.setFont('FarmText',7.8); canvas.drawRightString(w-14*mm,h-5.5*mm,'D-PRIZE  |  CUSTOM AGRICULTURE')
        canvas.setStrokeColor(GRID); canvas.line(14*mm,10*mm,w-14*mm,10*mm)
        canvas.setFillColor(MUTED); canvas.setFont('FarmText',7.2)
        canvas.drawString(14*mm,6.5*mm,'Begoro, Eastern Region, Ghana  |  Root-crop post-harvest distribution')
        canvas.drawRightString(w-14*mm,6.5*mm,f'{doc.page} / 3')
        canvas.restoreState()

story=[]
logo=Image(str(LOGO), width=17*mm, height=17*mm)
head=Table([[logo, [P('ROOTS TO MARKET','TitleX'), P('A crop-specific post-harvest service for sweet potato and cocoyam','SubX')]]],
           colWidths=[20*mm,A4[0]-28*mm-20*mm])
head.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),
                          ('RIGHTPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story += [head]
meta=Table([[P('PILOT','MetaLabel'),P('FARMERS','MetaLabel'),P('PERIOD','MetaLabel'),P('LOCATION','MetaLabel')],
            [P('Root-crop post-harvest handling','MetaVal'),P('100: 50 per crop','MetaVal'),P('3 months','MetaVal'),P('Begoro area, Eastern Region','MetaVal')]],
           colWidths=[48*mm,35*mm,31*mm,A4[0]-28*mm-114*mm])
meta.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#F1F5EC')),('BOX',(0,0),(-1,-1),.5,GREEN2),
                          ('INNERGRID',(0,0),(-1,-1),.3,GRID),('VALIGN',(0,0),(-1,-1),'TOP'),
                          ('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),
                          ('TOPPADDING',(0,0),(-1,-1),2.5),('BOTTOMPADDING',(0,0),(-1,-1),2.5)]))
story += [Spacer(1,2*mm),meta,Spacer(1,2*mm)]
story.append(P('<b>Distribution model.</b> Grainy Palace Farms will recruit 100 smallholder growers in Begoro, screen for unmet access to buyer-approved packaging and crop-specific handling support, and verify each grower’s route against its existing offtake channels. Two locally recruited field agents will distribute 50 kg polypropylene transport sacks for sweet potato and breathable jute packaging for cocoyam, coach farmers on harvest handling, and coordinate collection with buyer orders.'))
story += sec('Why access is limited, and how Grainy Palace Farms responds',[
 table(['Pilot barrier','Distribution response'],[
  ('Transport damage and inconsistent handling reduce saleable quality.','Distribute 50 kg sweet-potato transport sacks, use breathable jute for cocoyam, and coach farmers on careful harvest and shaded staging.'),
  ('Farmers may lack crop-specific coaching or suitable packaging.','Screen current access before enrollment; train two local agents to deliver crop protocols, inspect lots and record outcomes.'),
  ('Harvest timing and buyer requirements are not coordinated.','Schedule against confirmed buyer orders, weigh lots at collection and receipt, and apply one written 5% defect rule.')],
  [53*mm,A4[0]-28*mm-53*mm])])
story += sec('What happens from field to buyer',[
 num(1,'Screen and enroll 100 farmers (50 per crop) who lack comparable packaging or handling support; record current access, harvest timing, buyer route, and available baseline rejection or sale records.'),
 num(2,'Recruit two field agents through farmer-group and local extension referrals. Train them on the two crop protocols, sample-based use of the 5% defect rule, safe records and buyer coordination. Pay a fixed verified field-day rate plus a records-completion allowance, not a bonus for passing lots.'),
 num(3,'Train farmers before harvest: lift roots/corms carefully, avoid cuts and bruising, keep produce shaded and dry on the surface, separate damaged pieces, and use crop-specific packaging. Sweet-potato transport sacks are limited to 50 kg; cocoyam moves in breathable jute sacks.'),
 num(4,'Cure only sweet-potato lots intended for short-term storage, under suitable warm, humid and ventilated conditions (about 30–32°C, 85–90% relative humidity for 4–7 days). Deliver immediate-sale lots promptly. Hold cocoyam only in a cool, dry, ventilated area and dispatch to confirmed buyer windows.'),
 num(5,'At pickup and buyer receipt, record weights, elapsed time, defects, accepted/rejected quantity, sale price and farmer net proceeds. A lot passes at 5% visible defects or less; above 5% fails acceptance. Record the inspection sample and reasons, compare results with the intake baseline, and return feedback to the grower.')])
call=Table([[P('<b>Pilot question:</b> Can local distribution of crop-specific handling practices and packaging, coordinated with scheduled offtake, reduce avoidable quality loss and improve farmer net proceeds at a sustainable cost per delivered tonne?','CallX')]],colWidths=[A4[0]-28*mm])
call.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),CREAM),('BOX',(0,0),(-1,-1),.6,GOLD),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [Spacer(1,1.5*mm),call]
story += sec('Team',[table(['Name','Title and responsibilities','Location during pilot','Other commitments'],[
 ('Gideon Adamali Kpodonu','Founder / CEO. Leads strategy, partnerships, farmer and buyer relations, and pilot reporting. Built the Grainy Palace Farms website. Completed GIZ agribusiness courses; championed the Kyebi Zongo mechanized borehole through the Australian High Commission Direct Aid Program and community education on illegal mining and sustainable agriculture. Evidence is available.','Begoro, Eastern Region, Ghana','Currently works as a data analyst and software engineer. If selected, will transition to full-time pilot leadership through one full harvest season, including data analysis and website development.'),
 ('Gene Emmanuel Godson','Food Safety Lab Technician. MPhil Crop Science, University of Ghana. Supports food-safety and crop-quality checks, handling protocol review and lot-quality records.','Begoro, Eastern Region, Ghana','Food Safety Lab Technician; pilot time allocation to be coordinated.'),
 ('Two local field agents<br/><i>To recruit</i>','Farmer screening, crop demonstrations, sample inspections, lot records and buyer pickup coordination.','Begoro, Eastern Region, Ghana','Three-month pilot appointments; recruited locally after award.')],
 [35*mm,76*mm,33*mm,A4[0]-28*mm-144*mm])])

story += [PageBreak(), Spacer(1,1*mm), P('Impact, delivery plan and economics','TitleX'),
          P('Pilot delivery will test access, adoption and unit economics. It will not assume that either crop can be stored for a fixed period or that prices will rise.','SubX')]
story += sec('Expected impact and measures',[
 P('Compared with each grower’s intake baseline, the service aims to reduce rejected weight and increase saleable produce through careful handling and crop-specific packaging. The pilot will measure accepted weight and farmer net proceeds after handling and transport costs, lot by lot; it will not assume a higher price.'),
 table(['Measure','Pilot measurement'],[
  ('Quality / rejection','Rejected weight and reason per lot, using the 5% defect rule.'),
  ('Saleable output','Weight collected and accepted, sale price and farmer net proceeds.'),
  ('Practice adoption','Harvest checklist, shade and crop-specific packaging, sweet potato curing where storage is intended, dispatch time.'),
  ('Unit economics','Cost per farmer and accepted tonne; repeat participation and buyer reorder rate.')],
  [46*mm,A4[0]-28*mm-46*mm])])
story += sec('Proposed reach',[
 table(['Period','Farmer service packages','Farmers directly served'],[
  ('First 3 months','100 crop-specific handling packages','100'),('1 year','500 packages','500'),('2 years','2,500 packages','2,500')],
  [48*mm,70*mm,A4[0]-28*mm-118*mm]),
 P('One package combines farmer coaching, crop-appropriate packaging and a scheduled buyer route. <b>Scale path:</b> expand from 100 to 500 farmers in year one and 2,500 in year two through trained agent clusters and buyer collection points, then use partner-led distribution across regions to reach 100,000 by year five. <b>Finance:</b> test a transparent per-tonne service margin; reinvest earnings and seek buyer advances or working capital from Ghanaian agricultural finance partners only after documented demand and positive unit economics. No expansion capital is represented as secured.','SmallX')])
story += sec('Pilot budget request',[
 P('<b>Request: US$19,800</b> for a three-month launch pilot. The estimate funds direct farmer distribution and measurement; it does not include construction of a storage facility or purchase of heavy machinery.'),
 table(['Major expense','US$'],[
  ('50 kg polypropylene sacks, jute packaging and handling materials','4,000'),
  ('Field agents, demonstrations and farmer coaching','4,500'),
  ('Harvest aggregation, transport and buyer delivery','5,000'),
  ('Scales, lot records and outcome measurement','1,800'),
  ('Farmer mobilization and baseline records','1,500'),
  ('Pilot coordination, travel and operating costs','3,000'),
  ('Total','19,800')],[A4[0]-28*mm-28*mm,28*mm])])
story.append(P('<b>Organization disclosure:</b> Grainy Palace Farms is registered. The application asks existing organizations to report activities since launch and current budget/income information.','TinyX'))

story += [PageBreak(), Spacer(1,1*mm), P('Evidence for the custom agriculture intervention','TitleX'),
          P('The proposed service distributes established handling and storage practices. Published Ghana research supports the crop-specific practices below; the commercial package and Begoro delivery economics remain to be tested in this pilot.','SubX')]
story += sec('Evidence relevant to sweet potato',[
 P('<b>Sugri et al. (2020), “Assessment of Low-cost Postharvest Techniques to Reduce Storage Losses in Sweet Potato,” Sustainable Agriculture Research 9(4), 17–27.</b> Ghana research conducted at CSIR-SARI evaluated harvest and storage practices. The authors report that careful harvesting reduces injury pathways for decay and that curing/sorting/storage choices affect decay. Root-tip coppicing reduced tip rot across varieties over eight weeks in their trial. This proposal prioritizes low-risk distribution of careful harvest, shade, clean sorting and supervised curing; it does not introduce coppicing or chemical treatment without buyer/extension validation. <link href="https://doi.org/10.5539/sar.v9n4p17" color="#176A35"><u>doi.org/10.5539/sar.v9n4p17</u></link>.','EvidenceX'),
 P('<b>Alhassan et al. (2018), “Packaging containers for long-distance transport of sweetpotato storage roots in Ghana,” Open Agriculture 3:596–608.</b> A Ghana field comparison included the Afram Plains–Accra route. Fifty-kilogram polypropylene sacks and wooden crates reduced transport damage relative to existing larger sacks; the 50 kg sack was profitable for aggregators on that route. The authors found no clear market-value premium for less-bruised roots, so this supports the transport package and quality measure, not a guaranteed farmer price increase. <link href="https://doi.org/10.1515/opag-2018-0063" color="#176A35"><u>doi.org/10.1515/opag-2018-0063</u></link>.','EvidenceX'),
 P('<b>FAO, Small-Scale Postharvest Handling Practices, Chapter 2.</b> Recommends sweet-potato curing at 30–32°C and 85–90% relative humidity for 4–7 days when storage is intended, to heal harvest wounds. The method is crop-specific and should be used only where conditions can be maintained and the buyer schedule permits. <link href="https://www.fao.org/4/ae075e/ae075e05.htm" color="#176A35"><u>fao.org/4/ae075e/ae075e05.htm</u></link>.','EvidenceX')])
story += sec('Evidence relevant to cocoyam',[
 P('<b>Danyo & Odamtten (2010), “The effect of packaging material and storage method on shelf life and post harvest loses of cocoyam cormels,” Journal of the Ghana Science Association 11(2).</b> A Ghana study compared jute and woven polypropylene packaging and two storage methods. Jute and storage on moistened wawa sawdust performed better in the study; open-air platform storage in woven polypropylene was less suitable. The pilot uses breathable jute for movement and short-term handling; it will not scale moist sawdust until food-safety and local conditions are validated. <link href="https://doi.org/10.4314/jgsa.v11i2.50929" color="#176A35"><u>doi.org/10.4314/jgsa.v11i2.50929</u></link>.','EvidenceX'),
 P('<b>FAO, Handling and Storage Methods for Fresh Roots and Tubers, Chapter 4.</b> Describes cocoyam as best kept in a cool, dry, well-ventilated environment and notes that ambient storage conditions limit holding time. This supports prompt, ventilated handling and buyer-timed dispatch rather than an unverified long-storage promise. <link href="https://www.fao.org/4/x5415e/x5415e04.htm" color="#176A35"><u>fao.org/4/x5415e/x5415e04.htm</u></link>.','EvidenceX')])
story += sec('Evidence-to-pilot logic',[
 bullet('Published Ghana evidence supports the crop-specific handling and packaging components. The pilot will test adoption and farmer net proceeds on the Begoro buyer route; no income gain is assumed.'),
 bullet('Before enrollment, Grainy Palace Farms will document which growers already receive comparable packaging or post-harvest services and target those not served; the cited studies do not establish current Begoro coverage.'),
 bullet('The service distributes existing practices and packaging; the pilot tests reach, correct use, buyer acceptance, physical rejection, farmer net proceeds and cost per accepted tonne.'),
 bullet('The existing offtake agreements and Ghana registration support local execution; they are not evidence of impact and do not replace disclosure of buyer volumes, terms or organizational finances.')])

doc=Note(str(OUT),pagesize=A4,title='Roots to Market - Grainy Palace Farms D-Prize Concept Note',
         author='Grainy Palace Farms',leftMargin=14*mm,rightMargin=14*mm,topMargin=11*mm,bottomMargin=14*mm)
doc.build(story)
print(OUT.resolve(), OUT.stat().st_size)
