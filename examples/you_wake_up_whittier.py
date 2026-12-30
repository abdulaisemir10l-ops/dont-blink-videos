"""Format "You wake up in a real place": second person, only true facts, about 20 cartoon shots of 2 to 4 seconds, split-flap board as opening.
char() draws our own cast (square heads, thick outlines). Run: python3 you_wake_up_whittier.py audio|sheet|render"""
import sys,os,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine'))
from kit import *
LINES=[(0,"You wake up. But where?",.75,.95),(0,"Whittier, Alaska.",.55,.88),
(1,"You open the curtain. Snow. Only snow.",.45,.93),
(2,"Your best friend? She lives two floors up.",.3,.98),
(3,"Your teacher? Down the hall.",.3,.98),
(4,"The police? Downstairs.",.35,.98),
(5,"The shop. The post office. The church. All in the same building.",.4,.98),
(6,"Because almost the whole town lives in this one tower.",.4,.95),
(7,"Two hundred and seventy-two people, at the last count.",.45,.98),
(8,"You're late for school. But you don't need a coat.",.35,.98),
(9,"There is a tunnel, under the snow.",.55,.9),
(10,"So, you try to leave.",.35,.93),
(11,"One road out. Straight through a mountain. For two and a half miles.",.4,.96),
(12,"It has one lane. And you share it with trains.",.75,.95),
(13,"And every night, they lock it.",.75,.88),
(14,"Nobody drives in. Nobody drives out. Until morning.",.5,.92),
(15,"But look up at the hill.",.4,.9),
(16,"A second giant. It had a theater. A bowling alley. Even a jail.",.4,.96),
(17,"It has been empty for decades.",.8,.85),
(18,"This town is real. Could you live here?",.5,.95),
(19,"Close your eyes. Next time, you wake up somewhere else.",.7,.88)]
if sys.argv[1]=='audio':
    A=Audio(LINES,voice='british_narrator',lead=1.0);A.wind(.035);s,e=A.start,A.end
    def flap():u=U(.03);return nrm(bp(rng.standard_normal(len(u)),900,5000))*np.exp(-u*160)
    t=.05
    while t<s(1)-.1:A.hit(t,flap(),.28,rng.uniform(-.4,.4));t+=.045 if t<s(1)-.9 else .09
    A.hit(s(1)-.08,knock(),.6)
    u=U(.6);A.hit(s(2)+.35,nrm(bp(rng.standard_normal(len(u)),1200,5000))*np.sin(np.pi*u/.6),.16)
    for i in(3,4):A.hit(s(i)-.25,knock(),.4);A.hit(s(i)-.08,knock(),.4)
    A.hit(s(5)-.15,creak(.5,48),.1)
    for j in range(3):A.hit(s(6)+.05+.95*j,click(),.35)
    for z in np.arange(s(9)-.1,e(9)+.3,.42):A.hit(z,step(),.25)
    for z in np.arange(s(10)-.1,e(10)+.4,.5):A.hit(z,step(),.4)
    d=e(13)-s(11)+1;u=U(d);en=bp(rng.standard_normal(len(u)),45,160)*(.7+.3*np.sin(2*np.pi*13*u));A.hit(s(11)-.2,nrm(en)*np.minimum(1,np.minimum(u/.3,(d-u)/.3)),.3)
    u=U(1.5);h=sum(nrm(np.tanh(3*np.sin(2*np.pi*f*u))) for f in(277,311,370,415))/4*np.minimum(1,np.minimum(u/.05,(1.5-u)/.25));A.hit(e(13)-.75,bp(h,200,2500),.3)   # train horn
    u=U(.9);cl=(np.sin(2*np.pi*70*u)*np.exp(-u*9)+.5*nrm(bp(rng.standard_normal(len(u)),300,2600))*np.exp(-u*12));A.hit(s(14)-.05,creak(1.1,60),.14);A.hit(e(14)+.12,cl,.9)
    A.hit(s(17)-.2,step(),.3);A.hit(s(18)+.3,creak(1.7,28),.26);A.hit(e(20)-.1,breath(1.1),.25)
    A.save();sys.exit()
L_=json.load(open('t.json'))['lines'];ST=lambda i:L_[i]['start'];EN=lambda i:L_[i]['end']
OUT=(20,22,34);O=14
# ---------- cast ----------
def layer(w,h):i=Image.new('RGBA',(w*2,h*2),(0,0,0,0));return i,ImageDraw.Draw(i)
def fin(i):return np.asarray(i.resize((i.width//2,i.height//2),Image.LANCZOS)).astype(np.float32)
def char(kind,mood='calm',look=(0,0),lid=.3,arm=None):
    C=dict(you=((238,190,150),(196,60,54),(228,168,46)),friend=((150,98,70),(60,140,150),(40,26,30)),teacher=((240,204,178),(112,92,150),(214,214,220)),cop=((222,170,132),(44,66,110),(34,50,88)))[kind]
    sk,cl,hr=C;dk=tuple(int(v*.78) for v in sk);i,d=layer(760,1700);cx,cy=380,380
    R=lambda a,b,c,e,r,f,o=O:d.rounded_rectangle([(a*2,b*2),(c*2,e*2)],r*2,fill=f,outline=OUT,width=o*2)
    if kind=='friend':d.ellipse(P((cx-265,cy-300),(cx+265,cy+190)),fill=hr,outline=OUT,width=O*2)
    R(cx-75,cy+170,cx+75,cy+330,20,dk);R(cx-265,cy+270,cx+265,1900,120,cl)
    d.polygon(P((cx+90,cy+284),(cx+240,cy+330),(cx+250,1700),(cx+130,1700)),fill=tuple(int(v*.75) for v in cl))
    if kind=='you':d.line(P((cx-45,cy+300),(cx-55,cy+430)),fill=(240,236,225),width=16);d.line(P((cx+45,cy+300),(cx+52,cy+430)),fill=(240,236,225),width=16)
    if kind=='teacher':d.polygon(P((cx-90,cy+275),(cx,cy+480),(cx+90,cy+275)),fill=(236,230,220),outline=OUT,width=16)
    if kind=='cop':d.polygon(P((cx-25,cy+290),(cx+25,cy+290),(cx+34,cy+470),(cx,cy+510),(cx-34,cy+470)),fill=(24,30,50));d.regular_polygon(((cx-150)*2,(cy+430)*2,70),6,fill=(240,196,70),outline=OUT)
    for q in(-1,1):d.ellipse(P((cx+q*205-38,cy-30),(cx+q*205+38,cy+62)),fill=dk if q>0 else sk,outline=OUT,width=O*2)
    R(cx-205,cy-215,cx+205,cy+215,115,sk)
    m=Image.new('L',i.size,0);ImageDraw.Draw(m).rounded_rectangle([((cx-191)*2,(cy-201)*2),((cx+191)*2,(cy+201)*2)],202,fill=255)
    sh=Image.new('RGBA',i.size,(0,0,0,0));q=ImageDraw.Draw(sh);q.polygon(P((cx+70,cy-220),(cx+215,cy-220),(cx+215,cy+215),(cx+20,cy+215),(cx+120,cy+60)),fill=dk+(255,))
    i.paste(sh,(0,0),Image.composite(sh.getchannel('A'),Image.new('L',i.size,0),m));d=ImageDraw.Draw(i)
    big=mood in('shock','fear');ew,eh=(66,64) if big else (58,48);L=0 if big else lid
    for q in(-1,1):
        ex,ey=cx+q*88,cy-12;d.ellipse(P((ex-ew,ey-eh),(ex+ew,ey+eh)),fill=(250,248,240),outline=OUT,width=18)
        r=15 if big else 21;px,py=ex+look[0]*26,ey+look[1]*18+(0 if big else 6);d.ellipse(P((px-r,py-r),(px+r,py+r)),fill=OUT)
        if L>0:
            d.chord(P((ex-ew,ey-eh),(ex+ew,ey+eh)),180+0,360,fill=dk,outline=OUT,width=16) if L>=.5 else d.pieslice(P((ex-ew,ey-eh),(ex+ew,ey+eh)),205,335,fill=dk)
            if L<.5:d.line(P((ex-ew*.9,ey-eh*.42),(ex+ew*.9,ey-eh*.42)),fill=OUT,width=16)
            if L>=1:d.ellipse(P((ex-ew,ey-eh),(ex+ew,ey+eh)),fill=dk,outline=OUT,width=16);d.arc(P((ex-ew+8,ey-34),(ex+ew-8,ey+34)),10,170,fill=OUT,width=20)
        by=ey-eh-(38 if big else 20);t=dict(calm=0,shock=-10,fear=16,smug=-8).get(mood,0);d.line(P((ex-50,by+q*t),(ex+50,by-q*t)),fill=hr if kind=='teacher' else (54,36,34),width=30)
    d.polygon(P((cx-4,cy+6),(cx-34,cy+84),(cx+18,cy+88)),fill=dk,outline=OUT,width=12)
    if mood=='shock':d.ellipse(P((cx-34,cy+112),(cx+34,cy+186)),fill=(90,24,32),outline=OUT,width=16)
    elif mood=='fear':d.rounded_rectangle([((cx-70)*2,(cy+122)*2),((cx+70)*2,(cy+168)*2)],30,fill=(246,244,236),outline=OUT,width=14);[d.line(P((cx+x,cy+124),(cx+x,cy+166)),fill=OUT,width=8) for x in(-35,0,35)]
    elif mood=='smug':d.arc(P((cx-70,cy+70),(cx+74,cy+160)),20,160,fill=OUT,width=20)
    else:d.line(P((cx-48,cy+146),(cx+52,cy+140)),fill=OUT,width=18)
    if kind=='you':
        d.pieslice(P((cx-222,cy-330),(cx+222,cy+40)),180,360,fill=hr,outline=OUT,width=O*2);R(cx-228,cy-172,cx+228,cy-100,34,(250,206,96));d.ellipse(P((cx-52,cy-398),(cx+52,cy-300)),fill=(250,238,214),outline=OUT,width=O*2)
        for x,y in((-150,62),(-128,82),(-108,60)):d.ellipse(P((cx+x-6,cy+y-6),(cx+x+6,cy+y+6)),fill=dk)
    if kind=='friend':d.chord(P((cx-212,cy-262),(cx+212,cy+60)),190,350,fill=hr,outline=OUT,width=O*2);d.ellipse(P((cx-190,cy-190),(cx-130,cy-130)),fill=(240,110,130),outline=OUT,width=14)
    if kind=='teacher':
        for q in(-1,1):d.ellipse(P((cx+q*88-80,cy-88),(cx+q*88+80,cy+66)),outline=(60,40,44),width=20)
        d.line(P((cx-10,cy-14),(cx+10,cy-14)),fill=(60,40,44),width=20)
        for x in(-150,-80,0,80,150):d.ellipse(P((cx+x-62,cy-290),(cx+x+62,cy-170)),fill=hr,outline=OUT,width=16)
    if kind=='cop':d.polygon(P((cx-245,cy-240),(cx+245,cy-240),(cx+200,cy-140),(cx-200,cy-140)),fill=hr,outline=OUT,width=O*2);d.chord(P((cx-225,cy-180),(cx+225,cy-90)),0,180,fill=OUT);d.regular_polygon((cx*2,(cy-196)*2,56),6,fill=(240,196,70),outline=OUT);d.rounded_rectangle([((cx-80)*2,(cy+98)*2),((cx+84)*2,(cy+132)*2)],30,fill=(70,44,36))
    if arm=='wave':
        d.line(P((cx+230,cy+470),(cx+300,cy+230)),fill=OUT,width=170);d.line(P((cx+230,cy+470),(cx+300,cy+230)),fill=cl,width=118);d.ellipse(P((cx+240,cy+110),(cx+362,cy+232)),fill=sk,outline=OUT,width=O*2)
        for x in(-38,0,38):d.rounded_rectangle([((cx+300+x-17)*2,(cy+66)*2),((cx+300+x+17)*2,(cy+150)*2)],30,fill=sk,outline=OUT,width=14)
    if arm=='mug':R(cx-210,cy+380,cx-90,cy+510,18,(240,240,236));d.ellipse(P((cx-190,cy+440),(cx-70,cy+540)),fill=sk,outline=OUT,width=O*2)
    return fin(i)
_S={}
def sp(*a,**k):
    q=(a,tuple(sorted(k.items())))
    if q not in _S:_S[q]=char(*a,**k)
    return _S[q]
def put(a,o,cx,cy,z=1.,rot=0):
    h,w=o.shape[:2];cy+=350*z if h==1700 else 0;o=o.copy();o[...,:3]*=o[...,3:]/255          # premultiplied, so edges stay clean
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,z);nw,nh=int(w*z)+4,int(h*z)+4;M[:,2]+=[nw/2-w/2,nh/2-h/2]
    o=cv2.warpAffine(o,M,(nw,nh),flags=cv2.INTER_AREA if z<.7 else cv2.INTER_LINEAR);x,y=int(cx-nw/2),int(cy-nh/2)
    x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+nw),min(H,y+nh)
    if x1>x0 and y1>y0:o=o[y0-y:y1-y,x0-x:x1-x];a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-o[...,3:]/255)+o[...,:3]
def blink(t,k=0):return 1. if (t+k)%2.7<.11 else .3
# ---------- places ----------
def T(d,s,x,y,size,f=FONT,c=(255,255,255),an='mm'):d.text((x*2,y*2),s,font=ImageFont.truetype(f,size*2),fill=c,anchor=an)
def mount(d,y,c,sn,seed,hh=420):
    r=np.random.default_rng(seed);x=-150
    while x<W+100:
        w=r.uniform(380,560);h=r.uniform(.6,1)*hh;d.polygon(P((x,y),(x+w/2,y-h),(x+w,y)),fill=c,outline=OUT,width=14)
        d.polygon(P((x+w/2,y-h+8),(x+w*.38,y-h*.72),(x+w*.45,y-h*.66),(x+w*.5,y-h*.74),(x+w*.57,y-h*.64),(x+w*.63,y-h*.72)),fill=sn);x+=w*.62
def corridor(wall,door,floor):
    i,d=new(wall)
    for x in range(0,W,120):d.rectangle(P((x,0),(x+60,1480)),fill=tuple(int(v*.94) for v in wall))
    d.rectangle(P((0,1060),(W,1080)),fill=OUT);d.rectangle(P((0,1480),(W,H)),fill=floor);d.rectangle(P((0,1450),(W,1480)),fill=(232,226,214),outline=OUT,width=10)
    d.rounded_rectangle([(150*2,330*2),(930*2,1480*2)],20,fill=door,outline=OUT,width=28);return i,d
i,d=new((24,28,46));d.rectangle(P((60,380),(1020,1180)),fill=(44,48,66),outline=OUT,width=28);d.rectangle(P((90,410),(990,1150)),fill=(16,18,28));T(d,'YOU WAKE UP IN',540,500,74,c=(250,206,96));d.line(P((200,0),(200,380)),fill=OUT,width=30);d.line(P((880,0),(880,380)),fill=OUT,width=30);BO=done(i)
def cell(ch,s=98,h=170):
    i,d=layer(s,h);d.rounded_rectangle([(4,4),(s*2-4,h*2-4)],20,fill=(52,56,76,255));T(d,ch,s/2,h/2+4,112,c=(250,246,232));d.line(P((0,h/2),(s,h/2)),fill=(16,18,28),width=8);return fin(i)
CE={c:cell(c) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ '}
i,d=new((116,150,186));mount(d,1080,(88,112,146),(240,246,252),3,520);d.rectangle(P((0,1060),(W,H)),fill=(226,236,246));OUTSIDE=done(i)
def frame_win():
    i,d=layer(W,H);d.rectangle(P((0,0),(W,H)),fill=(62,58,84,255));d.rectangle(P((170,300),(910,1130)),fill=(0,0,0,0));d.rectangle(P((150,280),(930,1150)),outline=OUT+(255,),width=60)
    d.rectangle(P((162,292),(918,1138)),outline=(206,180,146,255),width=36);d.rectangle(P((525,300),(555,1130)),fill=(206,180,146,255),outline=OUT,width=10);d.rectangle(P((170,690),(910,718)),fill=(206,180,146,255),outline=OUT,width=10);return fin(i)
WINF=frame_win()
i,d=layer(440,1010);d.rectangle(P((6,6),(434,1000)),fill=(176,70,74),outline=OUT,width=24);[d.line(P((x,20),(x-8,990)),fill=(140,50,58),width=20) for x in range(70,430,70)];CUR=fin(i)
i,d=corridor((92,140,140),(60,42,44),(92,74,70));CO1=done(i)
i,d=corridor((168,120,96),(66,46,48),(96,70,62));CO2=done(i)
i,d=new((92,108,140));[d.rectangle(P((x,0),(x+60,1300)),fill=(86,102,132)) for x in range(0,W,120)];d.rounded_rectangle([(200*2,190*2),(880*2,330*2)],24,fill=(38,58,104),outline=OUT,width=28);T(d,'POLICE',540,262,96);CO3=done(i)
i,d=layer(W,520);d.rectangle(P((-20,40),(1100,520)),fill=(124,84,58),outline=OUT,width=28);d.ellipse(P((760,-10),(900,90)),fill=(240,196,70),outline=OUT,width=24);DESK=fin(i)
# cross-section
i,d=new((40,52,84));d.rectangle(P((110,190),(970,1240)),fill=(206,196,180),outline=OUT,width=32);R3=[(150,230,930,540,(250,200,110),'SHOP'),(150,570,930,880,(160,204,222),'POST OFFICE'),(150,910,930,1210,(214,170,206),'CHURCH')]
for x0,y0,x1,y1,c,n in R3:
    d.rectangle(P((x0,y0),(x1,y1)),fill=c,outline=OUT,width=24);T(d,n,x0+250 if n!='POST OFFICE' else x0+310,y0+60,62,c=OUT)
    if n=='SHOP':
        for r in(0,1):
            d.rectangle(P((430,y0+165+r*100),(900,y0+180+r*100)),fill=(120,76,50),outline=OUT,width=8)
            for k in range(7):d.rounded_rectangle([((445+k*64)*2,(y0+110+r*100)*2),((445+k*64+42)*2,(y0+165+r*100)*2)],12,fill=[(214,64,60),(70,150,96),(250,240,220),(64,110,190)][(k+r)%4],outline=OUT,width=10)
    if n=='POST OFFICE':
        d.rectangle(P((590,y0+110),(880,y1-40)),fill=(250,246,232),outline=OUT,width=20);d.line(P((590,y0+110),(735,y0+210),(880,y0+110)),fill=OUT,width=20);d.rectangle(P((230,y0+140),(420,y1-6)),fill=(60,92,170),outline=OUT,width=20);d.rectangle(P((265,y0+180),(385,y0+196)),fill=OUT)
    if n=='CHURCH':
        d.polygon(P((620,y1-10),(620,y0+140),(740,y0+40),(860,y0+140),(860,y1-10)),fill=(250,246,232),outline=OUT,width=20);d.rectangle(P((731,y0+90),(749,y0+190)),fill=(196,60,54));d.rectangle(P((705,y0+118),(775,y0+134)),fill=(196,60,54))
        for k in(0,1):d.rectangle(P((200+k*180,y1-110),(330+k*180,y1-60)),fill=(134,90,60),outline=OUT,width=16)
XS=done(i)
# the tower
i,d=new((34,46,84));mount(d,1250,(52,68,110),(196,212,236),5,760);d.rectangle(P((0,1230),(W,H)),fill=(176,196,224));d.rectangle(P((230,300),(850,1330)),fill=(196,176,150),outline=OUT,width=32);d.polygon(P((700,316),(834,316),(834,1314),(700,1314)),fill=(158,138,120));d.rectangle(P((480,1240),(600,1330)),fill=(66,46,48),outline=OUT,width=20)
WN=[(268+c*70,335+r*63) for r in range(14) for c in range(8)]
for x,y in WN:d.rectangle(P((x,y),(x+44,y+40)),fill=(44,50,78),outline=OUT,width=8)
TW=done(i);WO=np.random.default_rng(2).permutation(len(WN))
# rows of faces for 272
i,d=new((58,48,70))
hd=[sp(k,m,look=l) for k,m,l in(('you','calm',(1,0)),('friend','smug',(-1,0)),('teacher','calm',(0,0)),('cop','calm',(1,0)),('friend','shock',(0,0)),('teacher','smug',(-1,0)))]
FA=done(i)
for r in range(5):
    for c in range(4):
        x,y=150+c*260,560+r*250;cv2.rectangle(FA,(x-112,y-108),(x+112,y+108),(255,205,112),-1);b=FA[y-108:y+108,x-112:x+112].copy();t_=np.zeros_like(FA);t_[:]=FA;put(t_,hd[(r*3+c*5)%6],x,y+58,.42);FA[y-108:y+108,x-112:x+112]=t_[y-108:y+108,x-112:x+112];cv2.rectangle(FA,(x-112,y-108),(x+112,y+108),OUT,12)
i,d=corridor((120,104,132),(78,56,58),(84,66,70));d.rounded_rectangle([(560*2,430*2),(900*2,470*2)],10,fill=(134,90,60),outline=OUT,width=16)
d.polygon(P((640,470),(820,470),(880,980),(590,980)),fill=(60,120,90),outline=OUT,width=26);d.line(P((730,480),(730,970)),fill=OUT,width=14);CT=done(i)
def tube(c1,c2,fl,rail=False,rock=False):
    i,d=new(OUT);vx,vy=540,760;Z=np.geomspace(.7,14,30)
    for n,(a,b) in enumerate(zip(Z,Z[1:])):
        g=max(.12,1.1-n/26);cc=c1 if n%2 else c2
        q=lambda x,y,z:(vx+x/z,vy+y/z);arch=lambda z:[q(700*math.cos(t),-820*math.sin(t) if math.sin(t)>0 else 0,z) for t in np.linspace(0,math.pi,18)]
        r=np.random.default_rng(n);j=(lambda p:[(x+r.uniform(-16,16)/a,y+r.uniform(-16,16)/a) for x,y in p]) if rock else (lambda p:p)
        d.polygon(P(q(-700,900,a),*arch(a)[::-1],q(700,900,a)),fill=tuple(int(v*g) for v in cc));d.polygon(P(*[(max(-50,min(W+50,x)),y) for x,y in(q(-700,900,a),q(700,900,a),q(700,900,b),q(-700,900,b))]),fill=tuple(int(v*g) for v in fl))
        if rail:
            for s in(-260,260):d.polygon(P(q(s-26,898,a),q(s+26,898,a),q(s+26,898,b),q(s-26,898,b)),fill=tuple(int(v*g) for v in(206,206,216)))
        elif n%4==1:d.ellipse(P((vx-90/a,vy-800/a),(vx+90/a,vy-740/a)),fill=(255,236,170))
    return done(i)
SCH=tube((150,170,150),(138,158,140),(110,104,96));RK=tube((104,98,108),(92,88,98),(74,70,78),True,True)
# mountain with portal
i,d=new((70,96,140));mount(d,700,(74,92,126),(226,236,248),8,460);d.polygon(P((-100,1340),(120,640),(420,380),(700,420),(960,700),(1180,1340)),fill=(92,92,110),outline=OUT,width=28);d.polygon(P((300,480),(420,392),(690,430),(790,520),(640,500),(540,560),(450,490)),fill=(236,242,250))
d.rectangle(P((0,1290),(W,H)),fill=(214,226,240));d.polygon(P((360,1290),(720,1290),(1000,H),(80,H)),fill=(88,88,100),outline=OUT,width=20);d.rectangle(P((300,820),(780,1300)),fill=(178,172,166),outline=OUT,width=28);d.pieslice(P((370,880),(710,1240)),180,360,fill=OUT);d.rectangle(P((370,1058),(710,1300)),fill=OUT);MT=done(i)
i,d=layer(420,330);d.rounded_rectangle(P((30,20),(390,200)),60,fill=(214,84,60),outline=OUT,width=26);d.rounded_rectangle(P((70,50),(350,150)),30,fill=(150,190,214),outline=OUT,width=18);d.rounded_rectangle(P((10,150),(410,290)),40,fill=(214,84,60),outline=OUT,width=26)
for x in(40,320):d.rounded_rectangle(P((x,190),(x+60,235)),14,fill=(255,70,60),outline=OUT,width=12)
d.rectangle(P((160,195),(260,240)),fill=(246,240,220),outline=OUT,width=12);[d.rounded_rectangle(P((x,280),(x+80,326)),12,fill=OUT) for x in(40,300)];CAR=fin(i)
i,d=layer(620,640);d.rounded_rectangle(P((30,20),(590,620)),120,fill=(44,66,130),outline=OUT,width=30);d.rectangle(P((44,330),(576,420)),fill=(250,206,96));d.rounded_rectangle(P((110,110),(290,260)),24,fill=(24,30,50),outline=OUT,width=18);d.rounded_rectangle(P((330,110),(510,260)),24,fill=(24,30,50),outline=OUT,width=18);[d.ellipse(P((x,440),(x+110,550)),fill=(255,248,214),outline=OUT,width=20) for x in(80,255,430)];TR=fin(i)
i,d=layer(480,520);d.rectangle(P((4,4),(476,516)),fill=(150,154,166),outline=OUT,width=24);[d.line(P((10,y),(470,y)),fill=(104,108,124),width=14) for y in range(70,510,64)];d.rectangle(P((60,200),(420,300)),fill=(200,52,50),outline=OUT,width=18);T(d,'CLOSED',240,252,76);GATE=fin(i)
# hill with the empty giant
i,d=new((26,32,58));mount(d,900,(36,44,76),(120,134,166),12,560);d.polygon(P((-60,1300),(140,1000),(940,960),(1160,1240),(1160,H),(-60,H)),fill=(92,106,140),outline=OUT,width=24);d.polygon(P((70,1020),(70,560),(1010,500),(1010,1000)),fill=(98,96,104),outline=OUT,width=30)
rr=np.random.default_rng(6)
for r in range(5):
    for c in range(12):
        x,y=108+c*74,600+r*78-c*4;d.rectangle(P((x,y),(x+48,y+46)),fill=(14,16,28),outline=OUT,width=8)
        if rr.random()<.4:d.polygon(P((x+4,y+42),(x+rr.uniform(10,40),y+8),(x+24,y+42)),fill=(120,130,150))
for x in(250,560,800):d.line(P((x,560),(x+30,700),(x-10,800),(x+20,960)),fill=(60,60,72),width=12)
HI=done(i)
def pan3():
    i,d=new((24,22,34))
    B=[(190,520,(104,34,44)),(545,875,(120,84,54)),(900,1230,(72,80,92))]
    for y0,y1,c in B:d.rectangle(P((60,y0),(1020,y1)),fill=c,outline=OUT,width=28)
    d.rectangle(P((330,220),(750,370)),fill=(214,214,204),outline=OUT,width=20);[d.rounded_rectangle([((x)*2,(y)*2),((x+76)*2,(y+90)*2)],24,fill=(172,48,54),outline=OUT,width=14) for y in(400,455) for x in range(110,960,92)]
    for x,y in((690,600),(770,600),(850,600),(730,625),(810,625),(770,655)):d.ellipse(P((x-24,y+40),(x+24,y+150)),fill=(244,240,228),outline=OUT,width=12);d.ellipse(P((x-15,y),(x+15,y+58)),fill=(244,240,228),outline=OUT,width=12);d.rectangle(P((x-13,y+42),(x+13,y+52)),fill=(196,60,54))
    d.ellipse(P((180,690),(330,840)),fill=(40,60,120),outline=OUT,width=22);[d.ellipse(P((x,y),(x+20,y+20)),fill=OUT) for x,y in((230,720),(268,722),(248,752))]
    d.rectangle(P((420,1090),(760,1130)),fill=(134,90,60),outline=OUT,width=14)
    for x in range(110,1010,90):d.rectangle(P((x,914),(x+22,1216)),fill=(170,176,188),outline=OUT,width=10)
    return done(i),B
P3,PB=pan3()
EM=tube((74,78,82),(64,68,74),(48,46,52));i,d=layer(380,760);d.rectangle(P((6,6),(374,754)),fill=(96,70,60),outline=OUT,width=26);[d.rectangle(P((60,y),(320,y+260)),fill=(78,56,50),outline=OUT,width=14) for y in(70,410)];d.ellipse(P((310,370),(346,406)),fill=(200,170,100),outline=OUT,width=8);DO=fin(i)
r_=np.random.default_rng(1);SN=r_.uniform(0,1,(230,4))
def snow(a,t,n=160,v=1.,x0=0,x1=W,y0=0,y1=H):
    for x,y,s,f in SN[:n]:
        X=x0+((x+t*(.06+.05*s)*v+.02*math.sin(t*2+f*9))%1)*(x1-x0);Y=y0+((y+t*(.16+.2*s)*v)%1)*(y1-y0);cv2.circle(a,(int(X),int(Y)),int(3+6*s),(250,252,255),-1,cv2.LINE_AA)
N272=text('272',330,FONT,(250,206,96),18)
def scene(s,t,p):
    t0=M.a[s];k=t-t0
    if s==0:
        a=BO.copy();g=ST(1)
        for row,(w,y) in enumerate((('WHITTIER',700),('ALASKA',930))):
            for j,ch in enumerate(w):
                fix=g-.55+.07*(j+row*4);c=ch if t>=fix else 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[(int(t*22)*7+j*5+row*11)%26];paste(a,CE[c],540+(j-(len(w)-1)/2)*104,y)
        a=cam(a,1+.05*p+.05*ease((t-g)/.25),540,780);return a*up(.75+.75*light(540,780,620,560)*(1.12 if t>g else 1))
    if s==1:
        a=cam(OUTSIDE,1.02+.05*p,540,700);snow(a,t,230,2.2,160,920,280,1150);o=ease((k-.45)/.7);paste(a,WINF,540,960)
        for q in(-1,1):paste(a,CUR,540+q*(215+400*o),760)
        put(a,sp('you','shock' if k>1.3 else 'calm',(.0,-.5),lid=blink(t)),540,1180+10*math.sin(t*2),.8);return a*up(.45+.7*light(540,700,560,620)*(.35+.65*o))
    if s==2:
        a=CO1.copy();put(a,sp('friend','smug',(0,0),lid=blink(t),arm='wave'),500,1120+14*math.sin(t*5),1.18,2.5*math.sin(t*6));return cam(a,1.0+.07*p,520,860)*up(.5+.7*light(540,800,640,760))
    if s==3:
        a=CO2.copy();put(a,sp('teacher','calm',(.6*math.sin(t*1.5),0),lid=blink(t,1),arm='mug'),545,1130+10*math.sin(t*3),1.2);return cam(a,1.07-.06*p,540,860)*up(.5+.7*light(540,800,640,760))
    if s==4:
        a=CO3.copy();put(a,sp('cop','calm',(-.9 if k%1.6<.8 else .9,0),lid=blink(t,2)),540,970+8*math.sin(t*3),1.18);paste(a,cv2.resize(DESK,(W,740)),540,1600);return cam(a,1+.07*p,540,860)*up(.5+.7*light(540,760,640,760))
    if s==5:
        q=(t-ST(6))/.95;m=np.full(xx.shape,.34,np.float32)
        for n,(x0,y0,x1,y1,c,nn) in enumerate(R3):
            if q>=n:m+=.8*((xx>x0)&(xx<x1)&(yy>y0)&(yy<y1))
        if q>3.2:m[:]=np.maximum(m,1)
        return cam(XS*up(m),1.06-.05*p,540,740)
    if s==6:
        a=TW.copy()
        for j in WO[:int(len(WN)*min(1,.15+p*.9))]:x,y=WN[j];cv2.rectangle(a,(x+4,y+4),(x+40,y+36),(255,214,116),-1)
        a=cam(a,1.5-.48*ease(p*1.15),540,800);snow(a,t,150);return a*up(.75+.35*light(540,800,520,700))
    if s==7:
        a=cam(FA,1.0,540,900);a=np.roll(a,int(-40*p),0)*up(.72+.3*light(540,900,700,800));a[:400]=a[:400]*.0+np.array([44,38,58]);z=1+.3*math.exp(-k*9);o=N272 if z<1.01 else cv2.resize(N272,None,fx=z,fy=z);paste(a,o,540,235);return a
    if s==8:
        a=CT.copy();put(a,sp('you','shock' if k<1.3 else 'smug',(.9,-.1) if k>1.3 else (0,0),lid=blink(t)),330,1130+12*abs(math.sin(t*7)),1.05);return cam(a,1+.06*p,540,860)*up(.5+.7*light(540,780,640,760))
    if s==9:
        z=1+.5*p;a=cam(SCH,z,540,760);y=1010+10*abs(math.sin(t*7.5));put(a,BACK,540+8*math.sin(t*7.5),y,.62);return a*up(.42+.75*light(540,640,480,620))
    if s==10:
        a=MT.copy();q=ease(p);put(a,CAR,540,1560-300*q,1.25-.72*q);a=cam(a,1+.12*p,540,1080);snow(a,t,120);return a*up(.8+.25*light(540,1000,600,700))
    if s==11:
        a=cam(RK,1+.10*((k*3.2)%1)*1+.02,540,760);put(a,CAR,540+10*math.sin(t*4),1330,1.12);return a*up(.22+1.0*light(540,900,420,480)+.15)
    if s==12:
        q=ease((t-ST(13)-1.25)/1.7);f=t>EN(13)-.95
        if f:
            a=cam(RK,1.5,540,760);put(a,sp('you','fear',(0,0)),540,1090+rng2(t),1.35);return a*up(.42+.72*light(540,800,560,700))*np.array([1.12,1.05,.9],np.float32)
        a=cam(RK,1.02+.04*p,540,760);z=.12+.5*q*q
        put(a,TR,540,800+90*q,z*1.6);a=a+255*.55*q*up(light(540,830,200+260*q,200+240*q))*np.array([1,.95,.75],np.float32);return a*up(.4+.7*light(540,860,500,560))
    if s==13:
        q=min(1,max(0,(t-ST(14))/(EN(14)-ST(14)+.12)))**1.3;a=MTN.copy();o=GATE;y=1300-520*(1-0)+260-540*(1-q);sub=np.zeros((H,W,4),np.float32);paste_a(sub,o,540,1060-520*(1-q),.86,1.02);sub[:880]=0;m=sub[...,3:]/255;a=a*(1-m)+sub[...,:3]*m
        sh=7*math.exp(-(t-EN(14)-.12)*9)*math.sin(t*80) if t>EN(14)+.12 else 0;return cam(a,1.35+.04*p,540+sh,1080)*up(.35+.85*light(540,1050,420,420))
    if s==14:
        a=MTN.copy();paste(a,cv2.resize(GATE,(414,530)),540,1055);put(a,CAR,540,1500,1.1);a=cam(a,1.12-.06*p,540,1100);snow(a,t,230,1.6);return a*up(.42+.5*light(540,1080,360,360))
    if s==15:
        a=cam(HI,1.25-.2*ease(p),540,800);put(a,sp('you','fear' if k>.9 else 'calm',(.2,-1)),540,1165,.75);return a*up(.75+.3*light(540,760,620,420))
    if s==16:
        w=[ST(17)+1.3,ST(17)+(EN(17)-ST(17))*.52,ST(17)+(EN(17)-ST(17))*.76];m=np.full(xx.shape,.16,np.float32)
        for q,(y0,y1,c) in zip(w,PB):
            if t>q:m+=.75*((yy>y0)&(yy<y1)&(xx>50)&(xx<1030))*(1+.1*np.sin(t*20) if t<q+.4 else 1)
        return cam(P3*up(m),1+.05*p,540,720)
    if s==17:
        a=cam(EM,1+.14*p,540,760);w=.55+.32*math.sin(k*1.6);d_=cv2.resize(DO,(max(20,int(330*w)),700));paste(a,d_,200+165*w,1000);x,y=540+150*math.sin(t*1.1),820;return a*up(.22+1.0*light(x,y,320,380,1.5))*np.array([.9,1,1.12],np.float32)
    if s==18:
        a=TW.copy()
        for j in WO:x,y=WN[j];cv2.rectangle(a,(x+4,y+4),(x+40,y+36),(255,214,116),-1)
        a=cam(a,1.05+.05*p,540,700);snow(a,t,170);put(a,sp('you','smug' if k>1.6 else 'calm',(0,0),lid=blink(t)),540,1185+8*math.sin(t*3),.8);return a*up(.75+.3*light(540,900,620,700))
    a=TW.copy();a=cam(a,1.12,540,700)*.6;snow(a,t,170);put(a,sp('you','calm',(0,0),lid=1. if k>.75 else .3),540,1130+10*math.sin(t*2),1.5);q=ease((t-EN(20)-.05)/.55);return a*up(.8+.2*light(540,900,600,700))*(1-q)
def rng2(t):return 6*math.sin(t*70)
def paste_a(dst,o,cx,cy,sx,sy):
    o=cv2.resize(o,(int(o.shape[1]*sx),int(o.shape[0]*sy)));h,w=o.shape[:2];x,y=int(cx-w/2),int(cy-h/2);y0,y1=max(0,y),min(H,y+h);dst[y0:y1,x:x+w]=o[y0-y:y1-y]
i,d=layer(500,760);d.rounded_rectangle(P((110,300),(390,640)),90,fill=(196,60,54),outline=OUT,width=26);[d.rounded_rectangle(P((x,600),(x+84,750)),26,fill=(52,60,96),outline=OUT,width=24) for x in(150,266)];d.rounded_rectangle(P((150,340),(350,560)),50,fill=(60,120,150),outline=OUT,width=24);d.rounded_rectangle(P((100,90),(400,320)),90,fill=(238,190,150),outline=OUT,width=26);d.pieslice(P((92,20),(408,330)),180,360,fill=(228,168,46),outline=OUT,width=26);d.rounded_rectangle(P((86,168),(414,250)),24,fill=(250,206,96),outline=OUT,width=22);d.ellipse(P((210,-6),(290,60)),fill=(250,238,214),outline=OUT,width=20);BACK=fin(i)
MTN=MT*np.array([.42,.5,.78],np.float32)
M=Movie(scene,vignette=.35);M.main(os.path.abspath(__file__),'whittier.mp4')
