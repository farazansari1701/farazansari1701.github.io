"""Text-free, original editorial illustrations for approved personal essays.
Only public article metadata is used. All images are deterministic and local.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import json, math, random
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'blog/assets'
VERSION='literary-editorial-v3-2026-12-12'
W,H=1600,900
S=2
SCENES={
 'whose-life-are-we-really-building':('wales','243d42','d9c7a5','627e73'),
 'i-think-i-question-therefore-i-am':('mirror','182b37','698a91','c7aa83'),
 'what-was-ever-mine':('window','23383a','c9b08d','d8bd91'),
 'why-is-life':('dawn','142331','d5a985','b8c0b0'),
 'the-strange-certainty-of-forever':('chairs','243136','d5b998','d6aa78'),
 'the-years-that-count':('hourglass','463a32','d6be94','b7b195'),
 'what-someone-trusts-you-with':('cups','26383a','a7ada0','d4b98e'),
 'the-freedom-to-remain-unfinished':('arch','324d4c','e2d0a9','b8a084'),
 'the-cost-of-having-a-conscience':('scale','232e30','9f927a','c8a876'),
 'who-owns-the-words-we-speak':('ink','777e73','e6d7ba','a16b57'),
 'someone-will-be-disappointed':('tracks','303b42','b2b8a9','c1a481'),
 'the-answer-that-isnt-on-my-cv':('door','293337','bcae95','dabd87'),
 'the-life-im-building-doesnt-fit-a-simple-timeline-2026-10-25':('river','283e49','cbb69b','b4a486'),
 'more-questions-than-answers-2026-10-24':('notebook','1a303f','536e79','d6b990'),
}

def rgb(v): return tuple(bytes.fromhex(v.lstrip('#')))
def mix(a,b,t):
    if isinstance(a,str): a=rgb(a)
    if isinstance(b,str): b=rgb(b)
    return tuple(round(x*(1-t)+y*t) for x,y in zip(a,b))
def pt(p): return tuple(round(n*S) for n in p)
def color(v): return rgb(v) if isinstance(v,str) else v
class Art:
    def __init__(self,top,bottom,seed):
        self.im=ImageOps.colorize(Image.linear_gradient('L').resize((W,H)), '#'+top,'#'+bottom).convert('RGB')
        self.d=ImageDraw.Draw(self.im); self.r=random.Random(seed)
    def poly(self,p,c): self.d.polygon([pt(x) for x in p],fill=color(c))
    def rect(self,b,c): self.d.rectangle(pt(b),fill=color(c))
    def oval(self,b,c): self.d.ellipse(pt(b),fill=color(c))
    def line(self,p,c,w=1): self.d.line([pt(x) for x in p],fill=color(c),width=max(1,round(w*S)),joint='curve')
    def arc(self,b,a,z,c,w=1): self.d.arc(pt(b),a,z,fill=color(c),width=max(1,round(w*S)))
    def glow(self,x,y,r,c,opacity=135):
        layer=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(layer); d.ellipse(pt((x-r,y-r,x+r,y+r)),fill=(*rgb(c),opacity))
        self.im=Image.alpha_composite(self.im.convert('RGBA'),layer.filter(ImageFilter.GaussianBlur(r*S*.55))).convert('RGB'); self.d=ImageDraw.Draw(self.im)
    def shadow(self,b,c='172328',opacity=120,blur=12):
        layer=Image.new('RGBA',(W,H));ImageDraw.Draw(layer).ellipse(pt(b),fill=(*rgb(c),opacity))
        self.im=Image.alpha_composite(self.im.convert('RGBA'),layer.filter(ImageFilter.GaussianBlur(blur*S))).convert('RGB');self.d=ImageDraw.Draw(self.im)
    def ridge(self,y,amp,c,phase=0):
        p=[(x,y+amp*(.60*math.sin(x/120+phase)+.40*math.sin(x/53+phase))) for x in range(-10,821,8)]
        self.poly(p+[(810,450),(-10,450)],c)
    def flecks(self,b,c,n=70):
        x,y,X,Y=b
        for _ in range(n):
            xx=self.r.uniform(x,X); yy=self.r.uniform(y,Y);l=self.r.uniform(1,7)
            self.line([(xx,yy),(xx+l,yy+self.r.uniform(-1,1))],c,.45)
    def stars(self,n=70):
        for _ in range(n):
            x=self.r.uniform(12,788);y=self.r.uniform(12,245);r=self.r.choice([.35,.5,.8,1.15]); self.oval((x-r,y-r,x+r,y+r),self.r.choice(['aab6ac','e7d2a4','788d96']))
    def finish(self):
        # Fine, seeded print grain and a very gentle optical vignette.
        noise=Image.frombytes('L',(400,225),self.r.randbytes(400*225)).resize((W,H),Image.Resampling.BICUBIC)
        grain=ImageOps.colorize(noise,'#4a4036','#e3daca')
        return Image.blend(self.im,grain,.075)

def person(a,x,y,h,c='263638'):
    # A small anonymous silhouette, not a portrait of the author.
    k=h/100;a.oval((x-9*k,y-100*k,x+9*k,y-82*k),c)
    a.poly([(x-11*k,y-80*k),(x+10*k,y-80*k),(x+17*k,y-33*k),(x-16*k,y-33*k)],c)
    a.line([(x-8*k,y-38*k),(x-10*k,y)],c,6*k);a.line([(x+8*k,y-38*k),(x+13*k,y)],c,6*k)

def bird(a,x,y,s,c='293d40'):
    a.poly([(x-30*s,y-8*s),(x-11*s,y-1*s),(x,y+7*s),(x+13*s,y-1*s),(x+31*s,y-11*s),(x+12*s,y+12*s),(x,y+9*s),(x-13*s,y+10*s)],c)

def table(a,y=310,c='695a49'):
    a.poly([(0,y+10),(800,y-13),(800,450),(0,450)],c)
    a.flecks((0,y+15,790,445),mix(c,'c8b89b',.17),180)

def landscape(a):
    a.glow(520,153,125,'f0d7a1',130);a.oval((511,125,550,164),'ead5ae')
    a.rect((0,210,800,300),'9caea5');a.flecks((15,215,790,277),'bbc5b6',130)
    a.ridge(270,30,'85998a',2);a.ridge(305,55,'637d6d',4);a.ridge(366,60,'395d55',.7)
    a.poly([(0,371),(210,333),(305,350),(450,321),(590,370),(800,342),(800,450),(0,450)],'304c48')
    a.poly([(164,450),(237,413),(367,370),(443,355),(484,329),(470,329),(411,351),(338,360),(189,397),(87,450)],'b8a98b')
    a.poly([(452,330),(474,312),(503,319),(503,344),(452,344)],'cdbb9b');a.poly([(447,330),(474,307),(510,329)],'4c5955');a.rect((470,332,479,344),'4c5955');a.rect((488,331,496,337),'dfc58f')
    a.flecks((0,369,795,450),'526f5d',160);bird(a,625,107,.48)

def mirror(a):
    a.glow(399,202,185,'cad3b9',100);a.oval((257,36,543,322),'495b60');a.oval((268,47,532,311),'b1bdb2');a.oval((276,55,524,303),'748c90')
    a.rect((0,310,800,450),'22343f');a.shadow((290,323,510,372),'13242b',170)
    # Reflection and observer share one axis, without a literal question mark.
    a.oval((379,123,421,167),'c4a98c');a.poly([(375,166),(425,166),(455,244),(345,244)],'4c6368');person(a,400,373,128,'1b2932')
    for i in range(13):
        y=318+i*10;w=45+i*10;a.line([(400-w,y),(400+w,y)],mix('6e9090','22343f',i/15),.8)

def window(a):
    a.rect((0,0,800,450),'31423f');a.rect((190,43,610,365),'c5b895');a.glow(410,175,150,'f1d2a4',90)
    a.rect((206,59,594,349),'b9c2ae');a.rect((206,235,594,349),'80998d')
    a.poly([(206,265),(280,212),(370,265),(455,210),(594,269),(594,349),(206,349)],'9aab98')
    a.poly([(190,43),(90,103),(90,352),(190,365)],'786e57');a.poly([(190,55),(103,109),(103,340),(190,348)],'ac9e7d')
    a.rect((187,43,202,365),'5c5444');a.rect((595,43,610,365),'5c5444');a.rect((190,43,610,58),'5c5444');a.rect((177,351,624,377),'89775a');a.poly([(177,377),(624,377),(695,450),(106,450)],'4f4b3d')
    bird(a,468,145,1.06,'374d4a');bird(a,527,112,.45,'5c6d5c')
    a.shadow((312,375,439,421),'292d28',140,5);a.arc((335,373,367,402),0,359,'d3b780',5);a.line([(364,391),(419,409),(431,398)],'d3b780',5);a.line([(403,404),(409,392)],'d3b780',4)

def dawn(a):
    a.stars(100);a.glow(431,270,145,'f2c69a',150);a.oval((415,235,456,276),'f1d2a6')
    a.ridge(290,40,'858b83',2);a.ridge(326,39,'52646a',.9);a.ridge(382,52,'273e46',3);a.poly([(0,403),(260,383),(390,365),(570,389),(800,374),(800,450),(0,450)],'24383d');person(a,399,370,45,'1c2c32')
    a.flecks((8,399,792,449),'425951',85)

def chairs(a):
    a.rect((0,0,800,450),'424c45');a.rect((180,32,620,298),'9ca99b');a.glow(438,150,100,'f4cd97',145)
    a.rect((192,44,608,284),'bfc3ac');a.oval((465,104,528,167),'e6c698');a.poly([(192,205),(287,172),(381,208),(465,184),(608,217),(608,284),(192,284)],'8b9e8c')
    a.rect((180,32,191,298),'655d4c');a.rect((609,32,620,298),'655d4c');a.rect((395,32,405,298),'655d4c');a.rect((180,159,620,168),'655d4c');a.rect((174,290,626,305),'b0a080');a.poly([(0,305),(800,305),(800,450),(0,450)],'796f59')
    a.poly([(215,305),(580,305),(750,450),(86,450)],'93856a')
    for x,cc in [(281,'524b3f'),(515,'4a5147')]:
        a.shadow((x-83,376,x+80,431),'3a3b32',140,9);a.line([(x-41,263),(x-41,365),(x-53,423)],cc,8);a.line([(x+40,263),(x+40,365),(x+52,423)],cc,8)
        a.rect((x-44,263,x+44,307),cc);a.rect((x-36,270,x+36,300),'9b8768');a.poly([(x-43,350),(x+43,350),(x+57,373),(x-57,373)],cc);a.line([(x-48,369),(x-64,426)],cc,7);a.line([(x+48,369),(x+64,426)],cc,7)

def hourglass(a):
    a.glow(355,173,220,'f1d6a5',150);table(a,329,'85735c');a.shadow((248,346,554,416),'46392f',150,12)
    a.rect((275,80,525,99),'655040');a.rect((275,341,525,360),'655040');a.rect((285,99,296,341),'90765a');a.rect((504,99,515,341),'90765a')
    a.poly([(310,102),(490,102),(485,155),(445,193),(407,219),(452,254),(485,295),(490,340),(310,340),(315,295),(348,254),(393,219),(355,193),(315,155)],'a6aa97')
    a.poly([(320,130),(480,130),(475,156),(443,184),(400,214),(357,184),(325,156)],'dbc18d');a.poly([(320,332),(347,300),(400,267),(452,300),(480,332)],'dbc18d');a.line([(400,219),(400,274)],'ead2a3',1.3)
    a.line([(312,105),(317,149),(357,190),(393,216)],'e3d8bd',2);a.line([(488,105),(483,149),(443,190),(407,216)],'d5d0b7',2)
    a.line([(602,350),(634,280),(655,243)],'565e49',3);a.oval((615,270,638,295),'7b8766');a.oval((645,230,674,259),'9b9d73')

def cups(a):
    a.glow(380,190,240,'f4d7a6',150);table(a,244,'776b56');a.shadow((119,287,371,414),'3b3c33',150,10);a.shadow((436,264,710,399),'3b3c33',150,10)
    for x,y,c in [(245,305,'cdbb9a'),(566,281,'8ca59a')]:
        a.oval((x-108,y-22,x+108,y+93),'a89b81');a.oval((x-95,y-17,x+95,y+76),'b7a98c');a.arc((x+52,y-31,x+114,y+38),-90,90,c,10)
        a.poly([(x-68,y-9),(x+68,y-9),(x+53,y+54),(x-53,y+54)],c);a.oval((x-68,y-30,x+68,y+12),c);a.oval((x-58,y-24,x+58,y+6),'55483a');a.arc((x-49,y-20,x+49,y+2),185,330,'bfa079',1.6)
        for k in range(2):a.arc((x-29+k*19,y-132,x+24+k*19,y-35),190,300,'b9c0ac',1)
    a.poly([(337,350),(437,340),(475,391),(375,405)],'d5c8ab');a.line([(358,359),(438,352)],'b6a58a',1);a.line([(369,367),(446,359)],'b6a58a',1)

def arch(a):
    a.glow(407,190,210,'f2d6a7',130);a.ridge(255,30,'9caa96',2);a.ridge(305,35,'627e70',1)
    a.poly([(0,365),(800,365),(800,450),(0,450)],'626d59')
    # Open arch in weathered stone, deliberately missing its rightmost upper blocks.
    a.rect((196,188,275,374),'927f67');a.rect((520,203,598,374),'927f67')
    for k in range(10):
        angle=math.pi+(math.pi*.80)*k/9;ang2=angle+.24
        p=[(397+r*math.cos(t),205+r*math.sin(t)) for r,t in [(201,angle),(201,ang2),(126,ang2),(126,angle)]]
        a.poly(p,mix('8b7a63','c3ad8c',.24+(k%3)*.17));a.line(p[:2],'d2bfa0',1.5)
    for x in (196,520):
        for y in range(219,375,35):a.line([(x,y),(x+78,y)],'776d59',1.4)
    for k in range(5):
        y=448-k*20;wide=195-k*20;a.poly([(400-wide,y),(400+wide,y),(400+wide-17,y-18),(400-wide+17,y-18)],mix('b7a382','746d5b',k*.10));a.line([(400-wide+17,y-18),(400+wide-17,y-18)],'d4c3a1',2)
    a.flecks((20,375,185,450),'8d9276',70);a.flecks((615,375,780,450),'8d9276',70)

def scale(a):
    a.glow(391,175,180,'e4c693',115);table(a,340,'645747');a.shadow((215,352,587,418),'2c332e',150,11)
    a.line([(397,110),(397,337)],'bd9a61',10);a.oval((386,94,408,116),'dfc48b');a.line([(220,164),(575,147)],'c1a370',7);a.poly([(350,336),(447,336),(482,368),(317,368)],'a98a58')
    for x,y in [(230,164),(568,147)]:
        a.line([(x,y),(x-65,285)],'c0a475',1.5);a.line([(x,y),(x+65,285)],'c0a475',1.5);a.arc((x-70,268,x+70,315),0,180,'d1b786',5)
    a.poly([(203,263),(252,263),(246,286),(209,286)],'ad9271');a.line([(227,264),(226,216)],'9dae86',3);a.oval((195,213,226,235),'8eab7c');a.oval((226,200,255,224),'a4b48b')
    for j in range(4):a.rect((530+j*5,269-j*12,599-j*5,280-j*12),mix('b8a17a','8a6e4e',j*.13));a.line([(531+j*5,269-j*12),(599-j*5,269-j*12)],'e0c9a2',1)

def ink(a):
    a.glow(400,175,220,'f4e6ca',140);table(a,85,'9c8d74');a.shadow((123,102,685,420),'514c42',150,11)
    left=[(149,102),(386,133),(380,405),(117,366)];right=[(403,125),(666,86),(692,365),(400,405)]
    a.poly(left,'e9dbc0');a.poly(right,'e5d5b4');a.line([(394,132),(390,403)],'a69678',2)
    for j in range(9):
        for x,y,sign in [(178,143+j*24,1),(630,139+j*24,-1)]:
            p=[(x,y)];
            for k in range(1,22):p.append((x+sign*k*7,y+math.sin(k*.9+j)*2.4+(k%5==0)*4))
            a.line(p,'7b8172',1.25)
    a.line([(260,360),(530,136)],'4a5550',7);a.poly([(525,137),(545,126),(536,149)],'a38a62')
    a.arc((352,189,454,265),40,250,'a16b57',2)

def tracks(a):
    a.glow(403,160,150,'edcf9f',105);a.ridge(244,31,'8f9d94',2);a.ridge(293,36,'536d65',.6);a.poly([(0,315),(800,315),(800,450),(0,450)],'455851')
    # The fork is a choice, not a judgement: two woodland paths lead into mist.
    a.poly([(353,450),(445,450),(418,349),(495,296),(674,251),(657,244),(474,280),(395,330),(314,280),(143,244),(126,251),(290,296),(377,350)],'b4a78b')
    for x,y,h in [(38,406,260),(106,353,192),(178,326,145),(715,360,200),(765,425,279),(621,307,126)]:
        c='344a43';a.poly([(x-9,y),(x+10,y),(x+3,y-h),(x-2,y-h)],c)
        for j in range(4):
            yy=y-h+32+j*28;a.line([(x,yy+20),(x-24-j*4,yy-13)],c,3);a.line([(x,yy+22),(x+27+j*3,yy-9)],c,3)
    person(a,400,399,58,'293b38');a.flecks((0,322,800,449),'718071',120)

def door(a):
    a.rect((0,0,800,450),'3e4942');a.rect((417,48,660,343),'786f58');a.rect((430,62,648,333),'d8c49c');a.glow(542,179,110,'f6d7a0',110)
    a.poly([(430,63),(499,93),(499,309),(430,332)],'84775e');a.oval((480,199,487,206),'d0b582');a.poly([(0,334),(800,334),(800,450),(0,450)],'676352');a.poly([(498,333),(648,333),(758,450),(381,450)],'a79776');person(a,561,331,116,'3a4540')
    a.shadow((77,292,371,440),'29352f',150,8);a.poly([(91,294),(335,268),(370,405),(117,434)],'e0d2b4');a.poly([(110,293),(340,272),(364,388),(131,415)],'e8dec5')
    for i in range(8):a.line([(144,310+i*11),(300-(i%3)*22,296+i*11)],'95978a',1.7)

def river(a):
    a.glow(398,152,160,'edc6a0',115);a.rect((0,250,800,450),'6d8986');a.flecks((0,260,800,450),'9fa99b',260)
    # Two banks, suggested by ghat steps and London-like rooflines, not a literal map.
    a.poly([(0,229),(286,231),(366,288),(0,363)],'69746b');a.poly([(800,217),(555,228),(476,275),(800,355)],'54666a')
    for i in range(6):
        x=12+i*49;h=[80,119,68,95,61,105][i];a.rect((x,230-h,x+40,243),'a18f75');a.poly([(x-3,230-h),(x+20,205-h),(x+43,230-h)],'746e5c');a.rect((x+12,245-h,x+21,262-h),'586660')
    for i in range(5):a.line([(0,251+i*13),(278+i*10,251+i*7)],'b4a78b',3)
    for x,h,w in [(550,89,35),(590,56,58),(651,136,23),(682,86,43),(733,114,34),(773,70,30)]:
        a.rect((x,230-h,x+w,244),'455d61');a.poly([(x,230-h),(x+w/2,214-h),(x+w,230-h)],'455d61')
    a.line([(661,94),(661,71)],'455d61',3);a.arc((705,122,785,202),0,360,'86938b',2)
    a.poly([(348,333),(429,326),(446,339),(365,348)],'3b5152');a.line([(395,331),(405,304)],'3b5152',2);bird(a,414,101,.55)

def notebook(a):
    a.rect((73,24,727,332),'59696c');a.rect((89,40,711,314),'253e4e');a.stars(83);a.oval((524,73,580,129),'d9c9a5');a.oval((542,68,585,112),'253e4e');a.rect((394,24,407,332),'5e6a66');a.rect((73,24,89,332),'5e6a66');a.rect((711,24,727,332),'5e6a66');a.rect((73,24,727,40),'5e6a66')
    a.poly([(0,332),(800,332),(800,450),(0,450)],'5d6256');a.shadow((210,339,630,448),'293b38',150,8);a.poly([(217,327),(395,348),(395,435),(191,412)],'d8c9aa');a.poly([(395,348),(594,319),(621,411),(395,435)],'e0d1b3');a.line([(395,349),(395,434)],'a4957c',2)
    for i in range(4):a.line([(235,349+i*13),(369,365+i*13)],'9d9e88',1);a.line([(421,364+i*13),(574,340+i*13)],'9d9e88',1)
    a.line([(469,414),(574,350)],'4d625f',5);a.poly([(571,351),(584,342),(578,355)],'b9a583')

DRAW={'wales':landscape,'mirror':mirror,'window':window,'dawn':dawn,'chairs':chairs,'hourglass':hourglass,'cups':cups,'arch':arch,'scale':scale,'ink':ink,'tracks':tracks,'door':door,'river':river,'notebook':notebook}
def render(slug):
    scene,top,bottom,accent=SCENES[slug]
    a=Art(top,bottom,slug);DRAW[scene](a);return a.finish()
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    for p in sorted((ROOT/'blog/content').glob('*.json')):
        m=json.loads(p.read_text());slug=m.get('slug')
        if slug not in SCENES:continue
        assert m['category']=='Personal perspectives' and m['approvedForPublication'] and m['privacyChecked']
        prefix=m['heroPrefix'];stamp=OUT/(prefix+'-visual-version.txt')
        variants=[OUT/(prefix+'-1600.jpg'),OUT/(prefix+'-social.jpg')]+[OUT/(prefix+'-'+str(w)+'.webp') for w in (640,1200,1600)]
        # Preserve the author's approved cinematic images, including on rebuilds.
        if stamp.exists() and stamp.read_text().strip()=='cinematic-editorial-2026-12-12:'+slug:
            assert all(f.exists() for f in variants), 'Approved cover assets missing: '+slug
            continue
        if stamp.exists() and stamp.read_text().strip()==VERSION+':'+slug and all(f.exists() for f in variants):continue
        im=render(slug)
        im.save(OUT/(prefix+'-1600.jpg'),quality=86,optimize=True)
        im.crop((0,30,1600,870)).resize((1200,630),Image.Resampling.LANCZOS).save(OUT/(prefix+'-social.jpg'),quality=86,optimize=True)
        for w in (640,1200,1600):
            im.resize((w,w*9//16),Image.Resampling.LANCZOS).save(OUT/(prefix+'-'+str(w)+'.webp'),format='WEBP',quality=82,method=5)
        stamp.write_text(VERSION+':'+slug+'\n')
    print('Literary editorial covers generated for approved essays')
if __name__=='__main__': main()
