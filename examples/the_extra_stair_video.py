import numpy as np,cv2,json,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
D=json.load(open('t.json'));L=D['lines'];NF=int(D['dur']*FPS)
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
SF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
st=lambda n:L[n]['start']
starts=[next(l['start'] for l in L if l['scene']==s)-.15 for s in range(7)];starts[0]=0;ends=starts[1:]+[D['dur']]
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4
def light(x,y,rx,ry,pw=1.):
    return np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)**pw)
def up(m): return cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
def new(c): i=Image.new('RGB',(W*2,H*2),c);return i,ImageDraw.Draw(i)
def done(i):
    a=np.asarray(i.resize((W,H),Image.LANCZOS)).astype(np.float32)
    r=np.random.default_rng(1);n=cv2.resize(r.normal(0,1,(H//6,W//6)).astype(np.float32),(W,H))*3+cv2.resize(r.normal(0,1,(H//60,W//3)).astype(np.float32),(W,H))*2
    return np.clip(a*(1+n[...,None]/60),0,255)
P=lambda *p:[(x*2,y*2) for x,y in p]
def stairs(n=13):
    im,d=new((22,26,38))
    s=lambda i:.885**i
    vy=560;Y=lambda i:vy+(1720-vy)*s(i);X=lambda i:430*s(i)
    # side walls with paper stripes
    top=lambda i:vy-1150*s(i)
    for side in(-1,1):
        for j in range(60):
            a,b=j*.35-7,j*.35-6.82
            c=(52,62,84) if j%2 else (44,53,74)
            a2=j*.35-7;b2=a2+.36
            d.polygon(P((540+side*X(a2),top(a2)),(540+side*X(b2),top(b2)),(540+side*X(b2),Y(b2)),(540+side*X(a2),Y(a2))),fill=c)
        for a in(0,): d.line(P((540+side*X(-6),Y(-6)-230*s(-6)),(540+side*X(n),Y(n)-230*s(n))),fill=(98,70,52),width=26)
    d.rectangle(P((0,Y(0)),(W,H)),fill=(50,44,46))
    for k in range(7): d.line(P((540+(k-3)*150,Y(0)),(540+(k-3)*420,H)),fill=(32,28,32),width=6)
    for i in range(n):
        y0,y1=Y(i),Y(i+1);r=y0-(y0-y1)*.66;x0,x1=X(i),X(i+1)
        d.polygon(P((540-x0,y0),(540+x0,y0),(540+x0,r),(540-x0,r)),fill=(66,54,56))
        d.polygon(P((540-x0,r),(540+x0,r),(540+x1,y1),(540-x1,y1)),fill=(128,106,98))
        q=.52
        d.polygon(P((540-x0*q,y0),(540+x0*q,y0),(540+x0*q,r),(540-x0*q,r)),fill=(82,26,34))
        d.polygon(P((540-x0*q,r),(540+x0*q,r),(540+x1*q,y1),(540-x1*q,y1)),fill=(140,44,54))
        d.line(P((540-x0,r),(540+x0,r)),fill=(176,150,134),width=max(3,int(9*s(i))))
    y=Y(n);x=X(n)
    d.rectangle(P((540-x,y-330*s(n)*3),(540+x,y)),fill=(12,13,20))
    d.rectangle(P((540-x*.42,y-150),(540+x*.42,y)),fill=(30,30,42))
    return done(im)
def person(d,x,y,h,c=(5,6,10),arm=0):
    # simple back-view silhouette, feet at y
    u=h/100
    d.ellipse(P((x-8.5*u,y-100*u),(x+8.5*u,y-80*u)),fill=c)
    d.rounded_rectangle(P((x-15*u,y-80*u),(x+15*u,y-34*u)),radius=int(20*u),fill=c)
    for s in(-1,1):
        d.rounded_rectangle(P((x+s*8*u-6*u,y-45*u),(x+s*8*u+6*u,y)),radius=int(6*u),fill=c)
        if s==arm: d.line(P((x+s*13*u,y-73*u),(x+s*27*u,y-88*u)),fill=c,width=int(15*u)); d.ellipse(P((x+s*27*u-4*u,y-92*u),(x+s*27*u+4*u,y-84*u)),fill=c)
        else: d.line(P((x+s*15*u,y-74*u),(x+s*19*u,y-40*u)),fill=c,width=int(15*u))
def scene1():
    base=Image.fromarray(ST.astype(np.uint8)).resize((W*2,H*2));d=ImageDraw.Draw(base)
    person(d,660,1800,760,arm=-1);person(d,330,1800,440)
    return np.asarray(base.resize((W,H),Image.LANCZOS)).astype(np.float32)
def scene4():
    im,d=new((34,40,58))
    for j in range(0,W,90): d.rectangle(P((j,0),(j+45,1500)),fill=(38,45,65))
    d.rectangle(P((0,1500),(W,H)),fill=(40,34,38));d.rectangle(P((0,1465),(W,1500)),fill=(58,58,72))
    d.rectangle(P((285,360),(795,1500)),fill=(64,60,74));d.rectangle(P((320,395),(760,1478)),fill=(84,74,80))
    for a,b in((450,860),(930,1400)):
        for x in(365,565): d.rectangle(P((x,a),(x+155,b)),fill=(68,60,68),outline=(104,94,98),width=6)
    d.ellipse(P((700,890),(738,928)),fill=(190,160,96));d.rectangle(P((320,1478),(760,1500)),fill=(255,190,96))
    return done(im)
def hall():
    im,d=new((14,15,22));vx,vy=540,860
    pr=lambda X,Y,z:(vx+X/z,vy+Y/z)
    zs=np.linspace(.9,4,34)
    for a,b in zip(zs,zs[1:]):
        k=int(round(a*20))%2
        for s in(-1,1): d.polygon(P(pr(s*560,-900,a),pr(s*560,-900,b),pr(s*560,900,b),pr(s*560,900,a)),fill=(56,66,72) if int((a-.9)*11)%2 else (50,59,66))
        d.polygon(P(pr(-560,900,a),pr(560,900,a),pr(560,900,b),pr(-560,900,b)),fill=(70,56,50) if int((a-.9)*11)%2 else (62,49,45))
        d.polygon(P(pr(-240,900,a),pr(240,900,a),pr(240,900,b),pr(-240,900,b)),fill=(112,36,44))
        d.polygon(P(pr(-560,-900,a),pr(560,-900,a),pr(560,-900,b),pr(-560,-900,b)),fill=(30,33,42))
    for s in(-1,1):
        d.line(P(pr(s*560,800,.9),pr(s*560,800,4)),fill=(110,100,92),width=8)
        for a,b in((1.18,1.6),(2.15,3.05)):
            q=lambda ya,za,yb,zb:P(pr(s*560,ya,za),pr(s*560,ya,zb),pr(s*560,yb,zb),pr(s*560,yb,za))
            d.polygon(q(-520,a,900,b),fill=(120,108,98));e=(b-a)*.09
            d.polygon(q(-460,a+e,900,b-e),fill=(88,72,64));e=(b-a)*.22
            d.polygon(q(-350,a+e,140,b-e),fill=(70,57,52));d.polygon(q(260,a+e,780,b-e),fill=(70,57,52))
            zz=b-(b-a)*.15;x,y=pr(s*560,200,zz);r=13/zz;d.ellipse(P((x-r,y-r),(x+r,y+r)),fill=(210,180,110))
    x0,y0=pr(-560,-900,4);x1,y1=pr(560,900,4);d.rectangle(P((x0,y0),(x1,y1)),fill=(44,51,58))
    return done(im),(vx-70,vy-130,vx+70,y1)
def stepclose():
    im,d=new((30,30,42))
    for j in range(0,W,120): d.rectangle(P((j,0),(j+60,700)),fill=(36,37,52))
    d.rectangle(P((0,700),(W,1180)),fill=(74,60,62));return done(im)
ST=stairs();S1=scene1();S4=scene4();HA,DR=hall();S3=stepclose()
grain=[np.random.default_rng(i).normal(0,4.2,(H//2,W//2,1)).astype(np.float32) for i in range(6)]
grain=[cv2.resize(g,(W,H))[...,None] for g in grain]
VIG=up(1-.55*np.clip((((xx-540)/760)**2+((yy-930)/1250)**2),0,1))
def cam(a,z,cx,cy,rot=0):
    M=cv2.getRotationMatrix2D((cx,cy),rot,z);M[0,2]+=(540-cx)*(z-1)/z*0;return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def ease(p):p=min(1,max(0,p));return p*p*(3-2*p)
COLD=np.array([.72,.88,1.15],np.float32);WARM=np.array([1.25,.95,.62],np.float32)
def txt(s,size,font=SF,fill=(255,255,255),stroke=0):
    f=ImageFont.truetype(font,size);b=f.getbbox(s,stroke_width=stroke);p=30
    i=Image.new('RGBA',(b[2]-b[0]+2*p,b[3]-b[1]+2*p),(0,0,0,0));ImageDraw.Draw(i).text((p-b[0],p-b[1]),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
    return np.asarray(i).astype(np.float32)
def paste(a,o,cx,cy,al=1):
    h,w=o.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    o=o[y0-y:y1-y,x0-x:x1-x];m=o[...,3:]/255*al;a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+o[...,:3]*m
NUM={n:txt(str(n),330,fill=(230,40,44) if n in(14,5) else (238,234,222)) for n in(11,12,13,14,4,5)}
PH=None
def phone():
    i=Image.new('RGBA',(840,1500),(0,0,0,0));d=ImageDraw.Draw(i)
    d.rounded_rectangle((30,30,810,1470),90,fill=(10,11,15,255),outline=(70,76,90,255),width=6);d.rounded_rectangle((58,58,782,1442),66,fill=(26,36,58,255))
    d.ellipse((300,260,540,500),fill=(92,112,150,255));d.text((420,380),'D',font=ImageFont.truetype(F,130),fill=(235,240,250),anchor='mm')
    d.text((420,600),'Dad',font=ImageFont.truetype(F,96),fill=(245,247,252),anchor='mm')
    d.ellipse((335,1130,505,1300),fill=(214,52,52,255));d.rounded_rectangle((372,1200,468,1230),14,fill=(255,255,255,255))
    return i
PHI=phone()
def number(a,n,t,at,y=560):
    if t<at:return
    k=t-at;al=min(1,k/.08);z=1+.25*np.exp(-k*9)
    o=NUM[n] if z<1.01 else cv2.resize(NUM[n],None,fx=z,fy=z);paste(a,o,540,y,al)
def scene(s,t):
    a0,b0=starts[s],ends[s];p=(t-a0)/(b0-a0);fl=1+.05*np.sin(t*9)*np.sin(t*3.7)
    if s==0:
        a=cam(ST,1.02+.16*p,540,760);m=.16+1.25*light(540,520,430,900)*fl;return a*up(m)*COLD
    if s==1:
        a=cam(S1,1.10-.07*p,540,1100);return a*up(.13+1.25*light(540,800,620,950)*fl)*WARM
    if s==2:
        z=1.05+.12*ease(p*3);
        for n in(6,7,8,9): z+=.30*ease((t-st(n)+.2)/.45)
        a=cam(ST,z,540,640,.8*np.sin(t*2));m=.10+.95*light(540,900,480,800)*fl
        a=a*up(m)*COLD
        if t>st(9): a=a*np.array([1.25,.72,.72],np.float32)
        for i,n in enumerate((6,7,8,9)):
            nx=st(n+1) if n<9 else 1e9
            if st(n)<=t<nx: number(a,11+i,t,st(n))
        return a
    if s==3:
        a=S3.copy();k=t-st(12);b=.5-.5*np.cos(max(0,k)*2*np.pi/2.6) if k>0 else .06*np.sin(t*3)
        xs=np.arange(0,W+20,20);bump=lambda A:A*np.exp(-((xs-560)/330)**2)
        yt=830-bump(95*b+22);yf=1190-bump(50*b+10)
        cv2.fillPoly(a,[np.int32(np.r_[np.c_[xs,yt],np.c_[xs,yf][::-1]])],(146,92,88),cv2.LINE_AA)
        for q in np.linspace(.12,.9,7):
            y=yt*(1-q)+yf*q+8*np.sin(xs/90+q*9);cv2.polylines(a,[np.int32(np.c_[xs,y])],False,(122,70,70),4,cv2.LINE_AA)
        for j,(x,dx) in enumerate(((180,80),(420,-60),(700,70),(900,-70))):   # veins
            q=np.linspace(0,1,30);px=x+dx*q+14*np.sin(q*9+j);yy0=np.interp(px,xs,yt);yy1=np.interp(px,xs,yf)
            cv2.polylines(a,[np.int32(np.c_[px,yy0+(yy1-yy0)*q])],False,(104,34,46),int(6+4*b),cv2.LINE_AA)
        cv2.fillPoly(a,[np.int32(np.r_[np.c_[xs,yf],[[W,H],[0,H]]])],(62,42,46),cv2.LINE_AA)
        cv2.polylines(a,[np.int32(np.c_[xs,yf])],False,(196,140,130),7,cv2.LINE_AA)
        dy=-(95*b+22)*.8+150
        leg=np.array([[470,-50],[690,-50],[672,640],[700,730],[846,800],[866,872],[470,872]],float)+[0,dy-20]
        cv2.fillPoly(a,[np.int32(leg)],(16,17,24),cv2.LINE_AA)
        cv2.fillPoly(a,[np.int32(np.array([[462,866],[872,866],[872,902],[462,902]])+[0,dy-20])],(52,50,58),cv2.LINE_AA)
        a=cam(a,1.03+.1*p,560,950);return a*up(.12+1.1*light(600,900,560,520)*fl)*np.array([1.08,.86,.86],np.float32)
    if s==4:
        a=S4.copy()
        g=.9;pos=np.interp(t,[a0,st(15),st(15)+2.2,st(16),b0],[-400,250,500,520,520])
        for f in(0,95): cv2.rectangle(a,(int(np.clip(pos+f,320,760)),1478),(int(np.clip(pos+f+62,320,760)),1500),(10,8,10),-1)
        a=cam(a,1.02+.08*p,540,1000)
        m=.17+1.2*light(540,1500,420,120)+.5*light(230,1200,380,480);a=a*up(m)*np.array([1,.95,1.05],np.float32)
        i=PHI.copy();sec=max(0,int(t-st(14)+1));ImageDraw.Draw(i).text((420,710),f'00:{sec:02d}' if t>st(14)-.3 else 'calling...',font=ImageFont.truetype(F,54),fill=(170,184,212),anchor='mm')
        i=i.resize((400,714),Image.LANCZOS).rotate(6+1.2*np.sin(t*7),expand=True,resample=Image.BICUBIC)
        paste(a,np.asarray(i).astype(np.float32),250,840+500*(1-ease((t-a0)/.6)));return a
    if s==5:
        a=cam(ST,1.12,540,900)
        q=ease((t-st(17)-.8)/3);y=1450-650*q+20*np.sin(t*2.1);x=540+60*np.sin(t*1.3)*(1-.5*q)
        m=.035+1.6*light(x,y,330,330,1.8);a=a*up(m)*np.array([1.1,1.05,.85],np.float32)
        if t<st(19)+.2:number(a,13,t,st(18),520)
        return a
    if s==6:
        a=HA.copy();x0,y0,x1,y1=[int(v) for v in DR]
        if t>st(21)+1.2:   # the door that was never there
            o=ease((t-st(23)+.2)/2.6);cv2.rectangle(a,(x0-12,y0-14),(x1+12,y1),(128,112,100),-1);cv2.rectangle(a,(x0,y0),(x1,y1),(2,2,3),-1)
            if o>.25:
                g=min(1,(o-.25)*1.8);c=tuple(float(v*g) for v in(255,240,215));bl=0 if .62<o<.66 else 1
                for ex in(-15,15): cv2.ellipse(a,(x0+88+ex,y0+75),(6,max(1,8*bl)),0,0,360,c,-1,cv2.LINE_AA)
            w=(x1-x0)*(1-.72*o);sk=34*o
            cv2.fillPoly(a,[np.int32([[x0,y0],[x0+w,y0-sk],[x0+w,y1+sk],[x0,y1]])],(92,40,42),cv2.LINE_AA)
            cv2.circle(a,(int(x0+w*.85),(y0+y1)//2+20),5,(220,190,120),-1,cv2.LINE_AA)
        z=1.0+.12*p+(2.0*ease((t-st(23)+.3)/3.6));a=cam(a,z,540,820)
        k=1 if t<st(23) else (.35 if int(t*13)%5==0 else 1)
        a=a*up(.09+1.25*light(540,840,470,760)*fl*k)*np.array([.86,1.0,1.02],np.float32)
        if st(21)<=t<st(21)+1.3:number(a,4,t,st(21)+.9,430)
        if st(22)<=t<st(23)-.2:number(a,5,t,st(22)+.4,430)
        return a
# captions: short chunks timed by length
CH=[]
for l in L:
    w=l['text'].split();g=[];c=[]
    for q in w:
        c.append(q)
        if len(' '.join(c))>=17 or q[-1] in '.,:?!': g.append(' '.join(c));c=[]
    if c:
        if g and len(' '.join(c))<7:g[-1]+=' '+' '.join(c)
        else:g.append(' '.join(c))
    n=[len(x)+(5 if x[-1] in '.:?,' else 0) for x in g];s=l['start'];u=(l['end']-s)/sum(n)
    for x,k in zip(g,n):
        sz=78
        o=txt(x,sz,F,(255,226,120) if x in('Fourteen.','I counted five.') else (255,255,255),9)
        if o.shape[1]>960:o=cv2.resize(o,None,fx=960/o.shape[1],fy=960/o.shape[1])
        CH.append([s,s+k*u,o]);s+=k*u
for a,b in zip(CH,CH[1:]): a[1]=min(b[0],a[1]+.45)
CH[-1][1]+=.5
def frame(i):
    t=i/FPS;s=max(j for j in range(7) if t>=starts[j]-1e-9)
    a=scene(s,t)*VIG
    k=min((t-starts[s])/.18,1) if s else min(t/.12+.4,1);a=a*k+grain[i%6]
    for x,y,o in CH:
        if x<=t<y:paste(a,o,540,1310);break
    if t>D['dur']-.35:a*=0
    return np.clip(a,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[1.5,10,23,25,29,32,40,49.5,51,57,59.9,62.3,65,66.8]
        Image.fromarray(np.vstack([np.hstack([cv2.resize(frame(int(t*FPS)),(360,640),interpolation=cv2.INTER_AREA) for t in ts[r:r+7]]) for r in(0,7)])).save('sheet.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);b=min(b,NF);tmp=f'p{sys.argv[1]}.tmp.mp4'
        cv2.setNumThreads(1)
        q=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 23 -maxrate 7M -bufsize 14M -preset veryfast -threads 1 -pix_fmt yuv420p {tmp}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):q.stdin.write(frame(i).tobytes())
        q.stdin.close()
        if q.wait()==0:os.rename(tmp,f'p{sys.argv[1]}.mp4')
