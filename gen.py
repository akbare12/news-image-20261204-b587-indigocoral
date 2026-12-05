from PIL import Image, ImageDraw, ImageFont
import textwrap
W=H=1024; IND=(27,24,82); IND2=(38,34,110); COR=(255,99,82); CRM=(255,248,238); WHT=(255,255,255); INK=(24,22,48); MUT=(92,88,120); TEAL=(0,150,150); GOLD=(255,183,71)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FC='/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf'; FCR='/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf'
def f(p,s): return ImageFont.truetype(p,s)
def wrap(d,t,font,mw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        x=(cur+' '+w).strip()
        if d.textlength(x,font=font)<=mw: cur=x
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def txt(d,x,y,t,font,fill,mw,lh,maxl=99):
    for i,ln in enumerate(wrap(d,t,font,mw)[:maxl]): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(wrap(d,t,font,mw)),maxl)*lh
img=Image.new('RGB',(W,H),CRM); d=ImageDraw.Draw(img)
# MASTHEAD dark indigo band
d.rectangle([0,0,W,80],fill=IND); d.rectangle([0,76,W,80],fill=COR)
d.text((18,8),'THE WORLD TODAY',font=f(FB,40),fill=WHT); d.text((560,14),'FRIDAY 4 DECEMBER 2026',font=f(FB,24),fill=GOLD); d.text((562,46),'41 verified stories  ·  two sources each  ·  English edition',font=f(FR,14),fill=(205,200,255)); d.rectangle([18,58,300,62],fill=COR)
# HERO row light
heroes=[('1 · INDONESIA / PAPUA','64 DEAD IN UNREST SERIES','Police Fri: 62 dead in Papua + 2 in Kendari, 69 injured, 11,111 displaced; Wamena 39 dead. Unrest mainly Dec 1-2, not all Fri.','Reuters · AP','OFFICIAL'),('5 · IRAN / HORMUZ','3 TANKERS HIT MINES? CLAIM','IRGC claims Fri 3 tankers struck mines overnight and burned: 2 north of Khasab, 1 near Musandam. No names or casualties given. UNVERIFIED.','AP · Arab News','CLAIM · UNVERIFIED'),('7 · UNITED STATES / JOBS','PAYROLLS FALL 6,000','Nov nonfarm payrolls -6,000 vs Reuters forecast +90,000. Unemployment 4.1% to 4.0% as workforce shrank; Oct revised to +144,000.','Reuters · BLS','OFFICIAL')]
for i,(k,head,body,src,st) in enumerate(heroes):
    x=12+i*338; dark=(i==1); d.rounded_rectangle([x,90,x+326,272],14,fill=IND if dark else WHT,outline=COR if dark else (225,215,200),width=3 if dark else 2); d.rectangle([x,90,x+326,98],fill=COR if dark else IND2); d.text((x+14,106),k,font=f(FC,15),fill=GOLD if dark else IND2); txt(d,x+14,126,head,f(FB,23),WHT if dark else INK,300,26,2); txt(d,x+14,182,body,f(FR,14),WHT if dark else INK,300,18,4); d.text((x+14,248),src,font=f(FCR,13),fill=(205,200,255) if dark else MUT); tw=d.textlength(st,font=f(FC,13)); d.rounded_rectangle([x+312-tw-12,244,x+312,266],6,fill=COR if i==1 else IND); d.text((x+306-tw,247),st,font=f(FC,13),fill=WHT)
# MIDDLE dark band: world map left + date check / key numbers right
d.rectangle([0,282,W,522],fill=IND); d.text((16,290),'WORLD MAP · WHERE IT HAPPENED',font=f(FC,16),fill=GOLD)
mx,my,mw,mh=14,314,596,196
d.rounded_rectangle([mx,my,mx+mw,my+mh],10,fill=(18,42,92),outline=(90,90,170),width=2)
for gx in range(1,8): d.line([mx+gx*mw/8,my,mx+gx*mw/8,my+mh],fill=(35,62,120))
for gy in range(1,5): d.line([mx,my+gy*mh/5,mx+mw,my+gy*mh/5],fill=(35,62,120))
def P(pts): return [(mx+a*mw,my+b*mh) for a,b in pts]
land=(64,178,150)
d.polygon(P([(.02,.30),(.06,.18),(.14,.12),(.22,.10),(.28,.16),(.27,.26),(.23,.32),(.20,.38),(.17,.44),(.14,.40),(.10,.42),(.05,.38)]),fill=land)
d.polygon(P([(.19,.52),(.25,.50),(.28,.57),(.25,.72),(.21,.88),(.18,.72),(.16,.59)]),fill=land)
d.polygon(P([(.43,.30),(.45,.19),(.52,.14),(.63,.09),(.78,.08),(.89,.14),(.92,.24),(.87,.33),(.81,.31),(.79,.43),(.75,.52),(.72,.40),(.67,.49),(.64,.37),(.59,.32),(.54,.33),(.49,.35),(.45,.35)]),fill=land)
d.polygon(P([(.45,.40),(.52,.38),(.57,.44),(.55,.58),(.51,.75),(.47,.70),(.44,.52)]),fill=land)
d.polygon(P([(.80,.62),(.89,.58),(.93,.66),(.90,.78),(.82,.78),(.78,.70)]),fill=land)
for a,b in [(.74,.56),(.79,.58),(.84,.56)]: d.ellipse([mx+a*mw-14,my+b*mh-5,mx+a*mw+14,my+b*mh+5],fill=land)
pins=[(1,.90,.56),(2,.62,.18),(3,.545,.25),(4,.55,.37),(5,.625,.39),(6,.46,.24),(7,.15,.30),(8,.665,.43),(11,.86,.34),(12,.83,.25),(13,.58,.47)]
for n,a,b in pins:
    x,y=mx+a*mw,my+b*mh; d.ellipse([x-11,y-11,x+11,y+11],fill=COR,outline=WHT,width=2); s=str(n); d.text((x-d.textlength(s,font=f(FC,13))/2,y-7),s,font=f(FC,13),fill=WHT)
d.text((mx+8,my+mh-20),'Pins = story numbers · Hormuz pin is a CLAIM, unverified',font=f(FCR,12),fill=(200,210,255))
rx=626; d.rounded_rectangle([rx,290,1010,430],10,fill=(255,205,170)); d.text((rx+12,296),'DATE CHECK · NOT FRIDAY NEWS',font=f(FC,17),fill=(190,40,30)); d.text((rx+12,318),'Quarantined Thu 3 Dec items:',font=f(FB,13),fill=INK)
dc=['Gonzalez back in Venezuela · Carney: Canada to miss 2030 target','Kyiv mall strike, 4 dead · Nepal 3,915 missing declared dead','WMO strongest El Nino since 1950 · Kim Jong Un home from China','1-tanker Hormuz claim (3 Dec; 3-tanker claim also 1 Dec)','Houthi debris injured 4 in Riyadh · Gaza 22,500 tents figure']
for i,t in enumerate(dc): txt(d,rx+12,338+i*17,'- '+t,f(FCR,13),INK,366,15,1)
d.rounded_rectangle([rx,438,1010,514],10,fill=COR); d.text((rx+12,444),'KEY NUMBERS',font=f(FC,16),fill=WHT)
kn=[('64','Papua series dead'),('-6,000','US Nov payrolls'),('6.00%','India repo rate'),('$51.1k','Bitcoin Fri test'),('23 yrs','Yoon sentence')]
for i,(a,b) in enumerate(kn):
    x=rx+12+i*74; d.text((x,466),a,font=f(FB,16),fill=WHT); txt(d,x,490,b,f(FCR,11),WHT,70,12,2)
# SCENE grid light: remaining 10 main stories, 5 x 2
d.rectangle([0,522,W,744],fill=(255,228,205))
scenes=[('2 RUSSIA·NUCLEAR','5 dead at Sarov','Thu night 3 Dec, disclosed Fri. Powder charge blew up at conventional site; radiation normal.','Reuters·AP OFFICIAL'),('3 UKRAINE·WAR','Explosives plant hit','Ukraine: struck Sverdlov plant overnight to Fri + 53rd GRAU Arsenal; 2 sites drone-damaged.','Reuters·UA Staff REPORTED'),('4 GAZA·AID','Camps disaster zones','Cmte Fri: camps disaster zones, move higher. 22,500 tents hit (Thu); boy 5 drowned Wed.','Anadolu·ANTARA REPORTED'),('6 RUSSIA·UK/FRANCE','Transcript row grows','UK envoy Casey Fri: Burnham-Macron transcript fake. France summons Russian official.','Reuters·AP CONFIRMED'),('8 INDIA·RATES','RBI hikes to 6.00%','Repo +50bp Fri, vote 5-1. Oct inflation 6.09%, above 6% cap; calibrated tightening.','RBI·Reuters OFFICIAL'),('9 MARKETS·CRYPTO','Bitcoin tests $50k','Fri ~$51,100, lowest since Aug 2024; US spot ETFs -$715.6m Thu. Snapshot, not close.','CoinDesk·Reuters TODAY'),('10 TECH·OPENAI','Revenue flat ~$50bn','WSJ Fri: to end-Nov ~$50bn, flat 2 months, ~20% under Q4 target; Nvidia -4% early.','WSJ·Investopedia REPORTED'),('11 S.KOREA·COURTS','Yoon: 30 to 23 years','Seoul court Fri cuts Yoon term, drone case; Kim 23 yrs, Yeo 10 yrs.','Reuters·Yonhap CONFIRMED'),('12 N.KOREA·SUB','8,700t nuclear sub','Intel Fri: hull in final build; reactor fitted unclear, service date unknown.','Reuters·Yonhap REPORTED'),('13 SAUDI·HOUTHI','Missile intercepted','Saudi Fri intercepts Houthi missile to Riyadh, 2nd night. 4 hurt by debris was Thu.','Al Jazeera·SPA REPORTED')]
for i,(k,head,body,src) in enumerate(scenes):
    x=12+(i%5)*202; y=532+(i//5)*104; dk=(i%2==1); d.rounded_rectangle([x,y,x+194,y+96],10,fill=IND if dk else WHT,outline=COR if dk else (228,218,202),width=2); d.rectangle([x,y,x+194,y+6],fill=GOLD if dk else COR); d.text((x+8,y+10),k,font=f(FC,13),fill=GOLD if dk else IND2); txt(d,x+8,y+27,head,f(FC,18),WHT if dk else INK,180,18,1); txt(d,x+8,y+48,body,f(FCR,12),WHT if dk else INK,180,12,3); d.text((x+8,y+84),src,font=f(FCR,10),fill=(205,200,255) if dk else MUT)
# ALSO strip: 28 one-line stories, 2 columns
d.rectangle([0,744,512,972],fill=(188,178,235)); d.rectangle([512,744,W,972],fill=(255,240,220)); d.rectangle([0,744,W,768],fill=IND2); d.text((16,748),'ALSO TODAY · 28 MORE FRIDAY STORIES',font=f(FC,17),fill=WHT); d.text((700,750),'source after each line',font=f(FCR,13),fill=GOLD)
also=['14 OECD lifts global growth to 3.2% in 2026, 3.3% 2027-28, published Fri — OECD·Reuters','15 EU anti-subsidy duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs Fri — Reuters·MLex','16 Mercosur leaders meet Montevideo Fri amid Milei-Lula tension, trade debate — Reuters·CNA','17 Abby Choi ex-husband + 2 ex-in-laws guilty Fri in Hong Kong, life sentences — AP·BBC','18 Ethiopia parliament Fri: amended constitution effective 8 Dec; main change Thu 3 Dec — Abay/Fana·EBC','19 France+UK lead Paris talks Fri, ~40 nations, Russian shadow fleet sanctions — Reuters·Le Monde','20 Estonia FM Tsahkna Fri interview: would close Baltic to Russia if EU/NATO attacked — RND·DW','21 Kyiv mayor Fri day of mourning; city sometimes 700MW of 1,600MW needed — Reuters·SRN','22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, officially training accident — SANA·MEE','23 Trump Fri: Putin not expected at Florida G20 14-15 Dec, Russia sends senior official — AP·NYP','24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m; outcome unconfirmed — Reuters·AP','25 Japan weighs 5-yr defence budget ~¥70tn ($439bn) vs ¥43tn plan; not final — Reuters·Traders Union','26 France Fri to back EU authorisation of Tesla assisted driving; vote 15 Dec — Reuters·CryptoBriefing','27 Six EU public banks plan defence infrastructure funds, at least €500m, two funds 2027 — Reuters·Euronext','28 Tesla starts assisted-driving upgrade to some China models Fri; ready 2-6 weeks after — Reuters·CarNewsChina','29 Kioxia files draft US listing, buyback up to 25% for ¥2.2tn Fri — Reuters·Morningstar','30 AirAsia Fri: mandatory carbon surcharge RM2-RM15 intl passengers from 15 Jan — Reuters·AFP','31 Sensex closes Fri +429.57 (0.52%) at 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BL·TradeBrains','32 Europe shares open lower Fri, STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 gains — Reuters·Sharecast','33 Brent ~$93, gold ~$3,735/oz Fri snapshot amid US-Iran tension, haven demand — Moneycontrol·Hindu BL','34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC·F1i','35 Real Madrid Fri extends captain Fede Valverde contract to 30 June 2031 — Real Madrid·Reuters','36 Andhra chase 204/5 beat Punjab 203/8 by 5 wkts Fri, first Syed Mushtaq Ali final — IANS·UniqueScores','37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13-27 Dec — Reuters·ESPNcricinfo','38 Capt Amarinder Singh quits BJP, returns to Congress Fri after 5 years — Hindu BL·Devdiscourse','39 Esther Wanja Muthoni, ex-100 lashes sentence in Saudi, back in Kenya Fri with baby — People Daily·PS SingOei','40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km — USGS·Earth Alerts','41 Baroda beat Vidarbha by 7 wkts Fri, 167/3 chasing 162; face Andhra in Sunday final — Hollywoodbets·TechWord']
for i,t in enumerate(also):
    x=14+(i//14)*506; y=774+(i%14)*14; d.ellipse([x,y+3,x+7,y+10],fill=COR); sz=12
    while sz>10 and d.textlength(t,font=f(FCR,sz))>482: sz-=1
    d.text((x+12,y),t,font=f(FCR,sz),fill=INK)
d.rectangle([0,958,512,1024],fill=IND); d.rectangle([512,958,W,1024],fill=COR); d.text((16,966),'TICKER · Papua 64 dead series · Hormuz 3-tanker CLAIM unverified · US payrolls -6,000 · RBI 6.00% · BTC ~$51,100',font=f(FC,16),fill=WHT); d.text((16,990),'All 41 stories dated Friday 4 December 2026 unless a different date is printed. 3 Dec items quarantined in DATE CHECK above.',font=f(FC,13),fill=WHT)
d.rectangle([0,0,10,H],fill=COR); d.rectangle([1014,0,W,H],fill=IND)
img.save('entry.png'); print('saved',img.size)

