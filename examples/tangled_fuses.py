"""Challenge format: tangled fuses, one gets lit, which rocket flies? The tangle is generated, checked to be traceable, and the spark really follows it.
The first run searches for the tangle (about 5 minutes) and keeps it in tangle.pkl; SEED=n gives another one.
Run: python3 tangled_fuses.py audio|sheet|render"""
import sys,os,math,pickle
ENG=os.environ.get('KIT') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine');sys.path.insert(0,ENG)
from kit import *
COL=[(238,72,62),(250,176,40),(52,178,120),(58,140,235),(172,96,214)]
YT,YB,SKY=640,1175,1000                                   # fuse area, extra sky above the picture
# ---------- the tangle ----------
def spline(c):
    c=np.array(c,float);c=np.array([2*c[0]-c[1]]+list(c)+[2*c[-1]-c[-2]],float);o=[]
    for i in range(1,len(c)-2):
        t=np.linspace(0,1,60,endpoint=False)[:,None];a,b,d,e=c[i-1:i+3]
        o.append(.5*(2*b+(d-a)*t+(2*a-5*b+4*d-e)*t*t+(3*b-a-3*d+e)*t**3))
    o=np.vstack(o+[c[-2][None]]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))];q=np.arange(0,s[-1],6)
    return np.c_[np.interp(q,s,o[:,0]),np.interp(q,s,o[:,1])]                  # one point every 6 px
def cross(p,q,same=False):
    """crossings of two strands, or None if they touch at a flat angle or run too close to follow"""
    d=np.hypot(p[:,None,0]-q[None,:,0],p[:,None,1]-q[None,:,1]);I,J=np.indices(d.shape)
    if same:d=np.where(J-I<22,999,d)
    a,b=p[:-1],np.diff(p,axis=0);c,e=q[:-1],np.diff(q,axis=0)
    den=b[:,None,0]*e[None,:,1]-b[:,None,1]*e[None,:,0];w=c[None]-a[:,None];den=np.where(abs(den)<1e-9,1e-9,den)
    t=(w[...,0]*e[None,:,1]-w[...,1]*e[None,:,0])/den;u=(w[...,0]*b[:,None,1]-w[...,1]*b[:,None,0])/den
    h=(t>=0)&(t<1)&(u>=0)&(u<1)
    if same:h&=(J-I)[:-1,:-1]>=22
    X=[(i,j) for i,j in zip(*np.where(h))];near=d<46
    for i,j in X:
        if abs(den[i,j])/36<math.sin(math.radians(48)):return None
        near&=~((abs(I-i)<14)&(abs(J-j)<14))
    return None if near.any() else X
R1=None
def tangle(n,seed,k,want):
    r=np.random.default_rng(seed);sx=np.linspace(130,910,n) if n>3 else np.array([230,520,810]);
    while 1:
        perm=r.permutation(n)
        if (perm==np.arange(n)).any():continue
        S=[];C=[];ok=True
        for i in range(n):
            for _ in range(700):
                mid=[(r.uniform(100,930),np.clip(YB-(j+1)/(k+1)*(YB-YT)+r.uniform(-130,130),YT+55,YB-55)) for j in range(k)]
                p=spline([(sx[i],YB),(sx[i],YB-50)]+mid+[(sx[perm[i]],YT+45),(sx[perm[i]],YT)])
                if p[:,0].min()<80 or p[:,0].max()>945 or p[:,1].max()>YB+4 or p[:,1].min()<YT-4:continue
                x=cross(p,p,True)
                if x is None or x:continue
                new_=[(i,a,i,b) for a,b in x]
                for j,q in enumerate(S):
                    x=cross(p,q)
                    if x is None:break
                    new_+=[(i,a,j,b) for a,b in x]
                else:
                    al=C+new_;pt=np.array([(S+[p])[a][b] for a,b,_,_ in al]).reshape(-1,2)
                    dd=np.hypot(*(pt[:,None]-pt[None]).transpose(2,0,1))+np.eye(len(pt))*999 if len(pt) else np.array([999])
                    if dd.min()>78:S.append(p);C=al;break
            else:ok=False;break
        if not ok:continue
        cnt=[sum((c[0]==i)+(c[2]==i) for c in C) for i in range(n)]
        for w in np.argsort([-c for c in cnt]):
            if cnt[w]>=want and abs(perm[w]-w)>=1 and (n<5 or (perm[w]!=R1 and w!=0)):return S,C,perm,int(w),cnt,sx
if not os.path.exists('tangle.pkl'):
    R=[tangle(3,5,3,3)];R1=int(R[0][2][R[0][3]]);R.append(tangle(5,int(os.environ.get("SEED",13)),3,6));pickle.dump(R,open('tangle.pkl','wb'))
    for S,C,pe,w,c,_ in R:print('lit end',w+1,'-> rocket',pe[w]+1,'crossings',len(C),'on the lit fuse',c[w],'length',len(S[w])*6)
R=pickle.load(open('tangle.pkl','rb'))
# ---------- timeline ----------
VO="cheeky_brit"
TX=["I'm lighting this fuse. Which rocket flies?","Too easy? Now there are five.","Be honest. Did you get both?"]
BURN=[(4.9,3.9),(17.6,7.6)];CD=[3,5]                     # spark starts, burning time, countdown
R2=11.6;RISE=.95;LAST=28.4
fl=[a+b for a,b in BURN];bo=[x+RISE for x in fl]           # lift-off, burst
if sys.argv[1]=='audio':
    A0=Audio([(0,x,0,.95) for x in TX],VO,lead=0);ln=[A0.end(i)-A0.start(i) for i in range(3)]
    A=Audio([(0,TX[0],(R2-.2-ln[0])/.9,.95),(1,TX[1],(LAST-R2-ln[1])/.9,.95),(1,TX[2],.95,.95)],VO,lead=.2)
    N=lambda s:rng.standard_normal(int(s*SR));A.wind(.012)
    for (t0,d),c in zip(BURN,CD):
        for j in range(c):A.hit(t0-c+j,knock(),.13)
        u=U(.5);A.hit(t0-.35,nrm(bp(N(.5),1800,7000))*np.minimum(1,u*30)*np.exp(-u*7),.3)          # match touches the fuse
        u=U(d);z=nrm(bp(N(d),2500,9000))*(.6+.25*np.sin(u*31)*np.sin(u*13));z*=np.minimum(1,u*8)
        cr=(rng.random(len(u))<22/SR)*rng.uniform(.4,1,len(u));k=np.exp(-U(.02)*350)*rng.standard_normal(int(.02*SR));z=z*.5+.7*fftconvolve(cr,k)[:len(u)]
        A.hit(t0,z,.17)
        u=U(1.3);A.hit(t0+d,nrm(bp(N(1.3),400,3500))*np.minimum(1,u*12)*np.exp(-u*1.7),.38)           # lift-off
        b=t0+d+RISE;u=U(1.6);A.hit(b,(np.sin(2*np.pi*(44*u+2.2*(1-np.exp(-u*22))))*np.exp(-u*4.5)+.6*nrm(bp(N(1.6),90,1400))*np.exp(-u*5)),.62)
        for _ in range(60):q=rng.uniform(.35,1.9);A.hit(b+q,click(),.11*rng.uniform(.3,1)*(1.1-q/2),rng.uniform(-.5,.5))
    A.save();sys.exit()
# ---------- pictures ----------
INK=(38,28,46);sh=4;q=lambda x:int(round(x*16))
def disc(a,x,y,r,c):cv2.circle(a,(q(x),q(y)),max(1,q(r)),c,-1,cv2.LINE_AA,sh)
def poly(a,p,c):cv2.fillPoly(a,[np.round(np.array(p)*16).astype(np.int32)],c,cv2.LINE_AA,sh)
def world(top,low,seed,snow):
    HH=H+SKY;r=np.random.default_rng(seed);g=np.linspace(0,1,HH)[:,None,None]
    f=np.clip(np.arange(HH)/(SKY+600),0,1)[:,None,None]**1.4;a=(np.array(top)*(1-f)+np.array(low)*f)*np.ones((1,W,1));a=np.ascontiguousarray(a.astype(np.float32))
    for _ in range(230):y=r.uniform(0,SKY+430);disc(a,r.uniform(0,W),y,r.uniform(1,3.2),(235,238,255))
    disc(a,850,SKY-75,62,(255,244,214));disc(a,824,SKY-90,54,tuple(float(v) for v in a[SKY-255,700]))
    for lv,(c,b,am) in enumerate([((.55),SKY+470,38),((.38),SKY+525,26)]):
        m=np.array(low)*c+np.array((14,24,44))*(1-c);X=np.arange(0,W+20,20);Y=b+am*np.sin(X/150+seed+lv*2)+am*.5*np.sin(X/61+lv)
        poly(a,list(zip(X,Y))+[(W,HH),(0,HH)],tuple(m))
        if lv==0:
            for x in(60,175,330,610,745,1010):
                y=b+am*np.sin(x/150+seed)-14
                poly(a,[(x-34,y+60),(x-34,y),(x,y-32),(x+34,y),(x+34,y+60)],tuple(m*.6));poly(a,[(x-42,y+3),(x,y-40),(x+42,y+3),(x+32,y+3),(x,y-27),(x-32,y+3)],(215,226,240))
                cv2.rectangle(a,(int(x-13),int(y+4)),(int(x+11),int(y+24)),(255,206,104),-1);cv2.line(a,(int(x-1),int(y+4)),(int(x-1),int(y+24)),tuple(m*.6),3)
    X=np.arange(0,W+20,20);Y=SKY+585+9*np.sin(X/170)+5*np.sin(X/47);poly(a,list(zip(X,Y))+[(W,HH),(0,HH)],snow)
    ys=np.arange(HH)[:,None,None];m=np.clip((ys-SKY-585)/900,0,1)*(a.sum(2,keepdims=True)>560);a*=1-m*.12
    for _ in range(26):
        x,y=r.uniform(0,W),r.uniform(SKY+1230,HH-40);cv2.ellipse(a,(int(x),int(y)),(int(r.uniform(30,110)),7),0,0,360,tuple(np.array(snow)*.8),-1,cv2.LINE_AA)
    return a
BG=[world((26,46,104),(238,140,120),2,(240,244,252)),world((8,14,42),(44,92,140),7,(224,236,252))]
def ropes(S,C,w,burnt):
    """all fuses with real over/under crossings; also a map of how far along the lit fuse each pixel is"""
    im=np.zeros((H,W,4),np.float32);sm=np.full((H,W),1e9,np.float32)
    def seg(i,a,b,edge):
        p=S[i];a,b=max(0,a),min(len(p)-1,b)
        for wd,m in((edge,0),(24,1),(16,2)):
            for j in range(a,b):
                x,y=p[j],p[j+1];s=(q(x[0]),q(x[1])),(q(y[0]),q(y[1]))
                if m==0:cv2.line(im,*s,(222,230,244,255),wd,cv2.LINE_AA,sh);cv2.line(sm,*s,1e9,wd,cv2.LINE_8,sh)
                else:
                    f=burnt and i==w
                    c=INK if m==1 else ((74,66,72) if (j//2)%2 else (52,46,54)) if f else ((206,58,52) if (j//2)%2 else (244,196,150))
                    cv2.line(im,*s,(*c,255),wd,cv2.LINE_AA,sh)
                    if m==1:cv2.line(sm,*s,float(j*6) if i==w else 1e9,wd,cv2.LINE_8,sh)
    for i in range(len(S)):seg(i,0,len(S[i])-1,26)
    for c,(i,a,j,b) in enumerate(C):
        if (a+c)%2:seg(i,a-5,a+5,38)
        else:seg(j,b-5,b+5,38)
    return im,sm
RP=[(ropes(S,C,w,False),ropes(S,C,w,True)) for S,C,_,w,_,_ in R]
NUM=[text(str(i+1),46,FONT,(255,255,255),3) for i in range(5)]
def rocket(a,x,y,c,look,mood,t,i,rot=0,k=1):
    """y is the bottom of the rocket"""
    R_=np.array([[math.cos(rot),-math.sin(rot)],[math.sin(rot),math.cos(rot)]]);f=lambda *p:[tuple(R_@np.array(v)*k+(x,y)) for v in p]
    dk=tuple(v*.62 for v in c)
    for s in(-1,1):poly(a,f((s*36,-66),(s*70,-14),(s*66,8),(s*30,-8)),INK);poly(a,f((s*36,-54),(s*62,-13),(s*60,0),(s*34,-12)),dk)
    poly(a,f((-47,-146),(47,-146),(47,-4),(-47,-4)),INK);poly(a,f((-40,-140),(40,-140),(40,-11),(-40,-11)),c)
    poly(a,f((-40,-34),(40,-34),(40,-20),(-40,-20)),(255,246,226))
    poly(a,f((-60,-138),(0,-226),(60,-138)),INK);poly(a,f((-47,-145),(0,-213),(47,-145)),dk)
    (nx,ny),=f((0,-168));paste(a,NUM[i],nx,ny)
    bl=(t*1.1+i*.63)%2.7<.12 and mood!='fly';L=np.array(look,float)-(x,y-95);L=L/(math.hypot(*L)+1e-6)
    for s in(-1,1):
        (ex,ey),=f((s*17,-104))
        if bl:cv2.line(a,(int(ex-10),int(ey)),(int(ex+10),int(ey)),INK,5,cv2.LINE_AA)
        else:disc(a,ex,ey,(17 if mood=='fly' else 14)*k,(255,255,255));disc(a,ex+L[0]*6*k,ey+L[1]*6*k,7*k,INK)
    (mx,my),=f((0,-68));mx,my=int(mx),int(my)
    if mood=='fly':cv2.ellipse(a,(mx,my-4),(int(16*k),int(20*k)),math.degrees(rot),0,180,INK,-1,cv2.LINE_AA)
    elif mood=='near':cv2.ellipse(a,(mx,my+2),(9,11),0,0,360,INK,-1,cv2.LINE_AA)
    elif mood=='sad':cv2.ellipse(a,(mx,my+9),(14,9),0,180,360,INK,5,cv2.LINE_AA)
    else:cv2.ellipse(a,(mx,my-4),(12,8),0,0,180,INK,5,cv2.LINE_AA)
def glow(a,x,y,r,c,g=1.):
    x,y,r=int(x),int(y),int(r);x0,x1,y0,y1=max(0,x-r),min(W,x+r),max(0,y-r),min(H,y+r)
    if x1<=x0 or y1<=y0:return
    v,u=np.mgrid[y0:y1,x0:x1];m=np.clip(1-np.hypot(u-x,v-y)/r,0,1)**2*g;a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m[...,None]*.6)+np.array(c)*m[...,None]
def spark(a,x,y,t,k=1):
    glow(a,x,y,130*k,(255,170,60),.9);r=np.random.default_rng(int(t*30))
    for _ in range(16):
        an,l=r.uniform(0,2*np.pi),r.uniform(26,78)*k;cv2.line(a,(int(x+12*math.cos(an)),int(y+12*math.sin(an))),(int(x+l*math.cos(an)),int(y+l*math.sin(an))),(255,236,150) if r.random()<.6 else (255,130,30),4,cv2.LINE_AA)
    disc(a,x,y,17*k,(255,196,70));disc(a,x,y,10*k,(255,255,240))
def mitten(a,x,y,t,lit):
    """a mitten holds a long match, its tip at x,y"""
    x1,y1=x+46,y+190;cv2.line(a,(int(x),int(y)),(int(x1),int(y1)),INK,20,cv2.LINE_AA);cv2.line(a,(int(x),int(y)),(int(x1),int(y1)),(232,196,138),11,cv2.LINE_AA)
    poly(a,[(x1+4,y1+70),(x1+96,y1+44),(x1+260,H+60),(x1+90,H+60)],INK);poly(a,[(x1+14,y1+74),(x1+88,y1+54),(x1+246,H+60),(x1+102,H+60)],(34,96,110))
    cv2.ellipse(a,(int(x1+22),int(y1+20)),(62,74),-18,0,360,INK,-1,cv2.LINE_AA);cv2.ellipse(a,(int(x1+22),int(y1+20)),(54,66),-18,0,360,(240,150,60),-1,cv2.LINE_AA)
    cv2.ellipse(a,(int(x1-26),int(y1+6)),(24,44),28,0,360,INK,-1,cv2.LINE_AA);cv2.ellipse(a,(int(x1-26),int(y1+6)),(17,37),28,0,360,(240,150,60),-1,cv2.LINE_AA)
    poly(a,[(x1+4,y1+66),(x1+94,y1+40),(x1+106,y1+76),(x1+14,y1+104)],INK);poly(a,[(x1+12,y1+70),(x1+89,y1+48),(x1+97,y1+72),(x1+19,y1+95)],(255,246,226))
    disc(a,x,y,13,INK)
    fl_=1+.12*math.sin(t*23);glow(a,x,y-18,90,(255,170,60),.8)
    poly(a,[(x-15,y),(x-9,y-24),(x+3*math.sin(t*17),y-52*fl_),(x+10,y-24),(x+15,y),(x,y+12)],(255,150,40));poly(a,[(x-7,y+2),(x,y-26*fl_),(x+7,y+2),(x,y+8)],(255,240,170))
T1=text('WHICH ROCKET FLIES?',74,FONT,(255,255,255),7);T2=text('ROUND 2',92,FONT,(255,214,90),8);DG={i:text(str(i),150,FONT,(255,255,255),9) for i in range(1,6)}
WN={i:text(f'ROCKET {i+1}!',120,FONT,tuple(min(255,int(v*1.1+20)) for v in COL[i]),11) for i in range(5)}
fr=np.random.default_rng(4);FL=[(fr.uniform(0,W),fr.uniform(0,H),fr.uniform(2,6),fr.uniform(50,140),fr.uniform(0,6)) for _ in range(70)]
BP=[(an,s) for an,s in zip(fr.uniform(0,2*np.pi,150),470*np.sqrt(fr.uniform(.12,1,150)))]
_m=text('2027',330,FONT)[...,3];_y,_x=np.where(_m>128);_k=[];
for i in fr.permutation(len(_x)):
    if len(_k)>=430:break
    v=np.array([_x[i]-_m.shape[1]/2,_y[i]-_m.shape[0]/2])
    if not _k or np.min(np.hypot(*(np.array(_k)-v).T))>13.5:_k.append(v)
YR=np.array(_k)
def burst(a,cx,cy,u,c,year):
    glow(a,cx,cy,620,tuple(v*.8 for v in c),max(0,.75*math.exp(-u*2.2)))
    for n,(an,s) in enumerate(BP):
        for j in range(6):
            w=u-j*.05
            if w<=0:continue
            d=s*(1-math.exp(-3.2*w));b=max(0,1-u/2.1)*(1-j/6)
            if b<=0:continue
            x,y=cx+d*math.cos(an),cy+d*math.sin(an)+95*w*w;cc=np.array(c if n%3 else (255,244,200))
            if 0<=x<W and 0<=y<H:disc(a,x,y,(6-j*.7),tuple(cc*b+a[int(y),int(x)]*(1-b)))
    if year:
        e=1-math.exp(-4.5*max(0,u-.12))
        if u>.12:
            for n,v in enumerate(YR):
                x,y=cx+v[0]*e,cy+v[1]*e+3*math.sin(u*3+n);b=.8+.2*math.sin(u*11+n*2.1);cc=np.array((255,214,96) if n%4 else (255,250,226))*b
                disc(a,x,y,6.8,tuple(cc))
def scene(k,t,p):
    S,C,pe,w,_,sx=R[k];t0,d=BURN[k];n=len(S);W_=int(pe[w]);path=S[w];up_=0;tf,tb=fl[k],bo[k]
    if t>tf:up_=ease((t-tf-.1)/(RISE-.05))*SKY
    a=BG[k][int(SKY-up_):int(SKY-up_)+H].copy();oy=up_
    L=len(path)*6;s=0 if t<t0 else min(1,(t-t0)/d)*L;j=min(len(path)-1,int(s/6));sp=path[j];st=(sp[0],sp[1]+oy)
    if oy<H-500:
        (U_,_),(B_,sm)=RP[k];m=(sm<s)[...,None];im=np.where(m,B_,U_)
        if s>0:h=np.clip(1-(s-sm)/110,0,1)*(sm<s);h=h[...,None];rgb=im[...,:3]*(1-h)+np.array((255,120,24))*h
        else:rgb=im[...,:3]
        o=int(oy);al=im[:H-o,:,3:]/255;a[o:]=a[o:]*(1-al)+rgb[:H-o]*al
    for i in range(n):
        if i==W_ and t>=tf:continue
        dd=math.hypot(sx[i]-sp[0],YT-sp[1]);mo='sad' if t>tf else 'near' if t>=t0 and dd<230 else 'calm'
        hop=0
        if k:hop=-130*(1-ease((t-R2-.05*i+.1)/.3))                       # round 2: they drop in
        jx=2.5*math.sin(t*50+i) if mo=='near' else 0
        rocket(a,sx[i]+jx,YT-6+hop+oy,COL[i],st if t<tf else (sx[W_],-400),mo,t,i)
    if t<t0+.55:
        z=ease((t-t0-.05)/.5);bx,by=path[0];b=0 if t<t0 else z
        if t<t0:
            rr=26+10*(t*1.6%1)*2.2;cv2.circle(a,(int(bx),int(by)),int(rr+10),(255,120,30),6,cv2.LINE_AA)
        mitten(a,bx+10+90*b,by+34-30*ease((t-t0+.35)/.3)+330*b,t,True)
    if t0<=t<tf:spark(a,*st,t)
    if t>=tf and t<tb:
        u=(t-tf)/RISE;x=sx[W_]+(540-sx[W_])*ease(u);yw=YT-6+(-300-YT)*u**1.7;y=yw+oy;ro=.25*math.sin(math.pi*u)*np.sign(540-sx[W_])
        for g in range(14):
            v=u-g*.028
            if v>0:X=sx[W_]+(540-sx[W_])*ease(v);Y=YT-6+(-300-YT)*v**1.7+oy+20;disc(a,X+6*math.sin(g*9+t*40),Y,20-g,(255,230-g*12,150-g*9))
        spark(a,x,y+22,t,.9);rocket(a,x,y,COL[W_],(540,-600),'fly',t,W_,ro)
    if t>=tb:
        burst(a,540,650,t-tb,COL[W_],k==1);u=t-tb
        paste(a,WN[W_],540,240 if k==0 else 330,min(1,u/.12))
    for x,y,r,v,ph in FL:
        yy_=(y+v*t+oy*.7)%H;disc(a,(x+22*math.sin(t*.9+ph))%W,yy_,r*.8,(250,252,255))
    if t<tf:
        if k==0 or t>R2+1.2:paste(a,T1,540,185,1 if k==0 else min(1,(t-R2-1.2)/.15))
        else:z=ease((t-R2+.1)/.2);paste(a,T2,540,185,z)
        c=t0-t
        if 0<c<=CD[k]:
            i=math.ceil(c);v=i-c;o=DG[i];f=1+.35*max(0,1-v/.15);cv2.circle(a,(540,325),82,INK,-1,cv2.LINE_AA);cv2.ellipse(a,(540,325),(76,76),-90,0,360*c/CD[k],(255,150,40),12,cv2.LINE_AA)
            o=cv2.resize(o,None,fx=.62*f,fy=.62*f);paste(a,o,540,325)
    if t>tb:
        u=(t-tb)/.12
        if u<1:a+=(1-u)*70
    return a
Movie(scene,vignette=.13,caption_y=1310).main(os.path.abspath(__file__),'tangled-fuses.mp4')
