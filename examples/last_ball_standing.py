"""Challenge format: 8 balls in a rotating ring with one gap, the last one inside wins. A real physics run, seed chosen for length and tension.
Run: python3 last_ball_standing.py audio|sheet|render"""
import sys,os,math,pickle;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine'))
from kit import *
COL=[('RED',(240,52,60)),('ORANGE',(255,140,26)),('YELLOW',(255,218,40)),('GREEN',(60,200,90)),('CYAN',(60,215,235)),('BLUE',(60,110,255)),('PURPLE',(165,85,245)),('PINK',(255,120,190))]
CX,CY,R,BR,HZ=540,800,430,46,240
def gap(t):return .7+1.15*t+.9*math.sin(t*.55)      # centre angle of the opening
HALF=.21
def sim(seed,tmax=45):
    r=np.random.default_rng(seed);n=8;a=np.arange(n)*2*np.pi/n+r.uniform(0,6)
    p=np.c_[np.cos(a),np.sin(a)]*210+r.normal(0,8,(n,2));q=r.uniform(0,2*np.pi,n);v=np.c_[np.cos(q),np.sin(q)]*620
    alive=np.ones(n,bool);out=[];hits=[];F=[];dt=1/HZ;end=None
    for k in range(int(tmax*HZ)):
        t=k*dt;v[:,1]+=620*dt;p+=v*dt
        for i in range(n):
            if not alive[i]:continue
            d=math.hypot(*p[i])
            if d>R-BR:
                w=(math.atan2(p[i,1],p[i,0])-gap(t)+math.pi)%(2*math.pi)-math.pi
                if abs(w)<HALF and end is None:
                    if d>R+BR*.6:alive[i]=False;out.append((t,i));hits.append((t,9))
                elif d<R+BR*.3 or end is not None:
                    u=p[i]/d;s=v[i]@u
                    if s>0:
                        v[i]-=2*s*u;tn=np.array([-u[1],u[0]]);v[i]+=tn*r.normal(0,60);z=math.hypot(*v[i]);v[i]*=np.clip(z,560,980)/z;hits.append((t,min(1,s/800)))
                    p[i]=u*(R-BR)
        I=[i for i in range(n) if alive[i]]
        for x in range(len(I)):
            for y in range(x+1,len(I)):
                i,j=I[x],I[y];d=p[j]-p[i];z=math.hypot(*d)
                if 0<z<2*BR:
                    u=d/z;s=(v[i]-v[j])@u;o=(2*BR-z)/2;p[i]-=u*o;p[j]+=u*o
                    if s>0:v[i]-=s*u;v[j]+=s*u;hits.append((t,min(1,s/900)*.8))
        F.append((p.copy(),alive.copy(),v.copy()))
        if end is None and alive.sum()==1:end=t
        if end is not None and t>end+4:break
    return F,out,hits,end
def pick():
    best=None
    for s in range(400):
        F,o,h,e=sim(s)
        if e is None or not 19<e<27:continue
        t=[x for x,_ in o];g=np.diff([0]+t)
        if g[0]<2 or g[-1]<2.5 or max(g)>6:continue
        q=min(g[1:])-abs(e-23)*.05
        if best is None or q>best[0]:best=(q,s)
    print('seed',best);return sim(best[1])
LEAD=1.7                                               # the run starts after the hook
if sys.argv[1]=='audio' or not os.path.exists('sim.pkl'):pickle.dump(pick(),open('sim.pkl','wb'))
F,OUT,HITS,END=pickle.load(open('sim.pkl','rb'))
S0,S1,SL=END-.75,END+.15,.35                           # slow motion around the last exit
def s2v(t):return LEAD+(t if t<S0 else S0+(t-S0)/SL if t<S1 else S0+(S1-S0)/SL+t-S1)
def v2s(t):
    t-=LEAD
    if t<S0:return max(0,t)
    m=S0+(S1-S0)/SL;return S0+(t-S0)*SL if t<m else S1+t-m
WIN=[i for i in range(8) if F[-1][1][i]][0]
if sys.argv[1]=='audio':
    A0=Audio([(0,"Pick a color. Don't blink.",.1,.95)],lead=.15);gapv=(s2v(END)+.5-A0.end(0))/.9
    A=Audio([(0,"Pick a color. Don't blink.",gapv,.95),(0,"Did yours survive?",.8,.9),(0,"Go again. Pick another one.",.5,.92)],lead=.15)
    u=U(.09)
    def tok(f):return np.sin(2*np.pi*f*u)*np.exp(-u*75)+.5*nrm(bp(rng.standard_normal(len(u)),700,3000))*np.exp(-u*110)
    for t,g in HITS:
        if t>END+3.5:continue
        if g==9:
            w=U(.55);A.hit(s2v(t),nrm(bp(rng.standard_normal(len(w)),300,1800))*np.exp(-w*7),.5);A.hit(s2v(t),knock(),.8)
        elif g>.12:A.hit(s2v(t),tok(rng.uniform(170,210)),.22*g)
    for j in range(7):A.hit(s2v(END)+.25+.07*j,click(),.5)
    A.save();print('order',[COL[i][0] for _,i in OUT],'winner',COL[WIN][0],'end',s2v(END));sys.exit()
INK=(20,16,34)
bg=np.zeros((H,W,3),np.float32);bg[:]=(30,22,56);bg+=up(light(CX,CY,620,760))*np.array([34,26,60],np.float32)
NUM={n:text(str(n),420,FONT,(78,64,128)) for n in range(1,9)}
T1=text('LAST ONE INSIDE WINS',62,FONT,(255,255,255));OT={i:text(COL[i][0]+' IS OUT',84,FONT,COL[i][1],9) for i in range(8)};WT=text(COL[WIN][0]+' WINS',128,FONT,COL[WIN][1],12)
sh=4;q=lambda x:int(round(x*2**sh))
def disc(a,x,y,r,c):cv2.circle(a,(q(x),q(y)),q(r),c,-1,cv2.LINE_AA,sh)
def ball(a,x,y,r,i,v,mood,t):
    disc(a,x,y,r+4,INK);disc(a,x,y,r,COL[i][1]);k=r/46;L=np.array(v)/(math.hypot(*v)+1e-6)
    bl=mood=='calm' and (t*1.3+i*.77)%3<.12
    for s in(-1,1):
        ex,ey=x+s*16*k,y-8*k;e=(15 if mood=='out' else 12)*k
        if bl:cv2.line(a,(int(ex-9*k),int(ey)),(int(ex+9*k),int(ey)),INK,max(2,int(5*k)),cv2.LINE_AA)
        else:disc(a,ex,ey,e,(255,255,255));disc(a,ex+L[0]*5*k,ey+L[1]*5*k,(5 if mood=='out' else 6.5)*k,INK)
    if mood=='out':cv2.ellipse(a,(int(x),int(y+21*k)),(int(8*k),int(12*k)),0,0,360,INK,-1,cv2.LINE_AA)
    elif mood=='win':cv2.ellipse(a,(int(x),int(y+12*k)),(int(17*k),int(17*k)),0,0,180,INK,-1,cv2.LINE_AA)
    elif mood=='fear':cv2.ellipse(a,(int(x),int(y+24*k)),(int(12*k),int(7*k)),0,180,360,INK,max(2,int(5*k)),cv2.LINE_AA)
    else:cv2.ellipse(a,(int(x),int(y+12*k)),(int(12*k),int(8*k)),0,0,180,INK,max(2,int(5*k)),cv2.LINE_AA)
cr=np.random.default_rng(8);CONF=[(cr.uniform(0,2*np.pi),cr.uniform(500,1300),cr.uniform(0,6),COL[int(cr.integers(8))][1]) for _ in range(90)]
def scene(s,t,p):
    a=bg.copy();st=v2s(t);k=min(len(F)-1,int(st*HZ));P_,al,V=F[k];gone=[(x,i) for x,i in OUT if x<=st];left=8-len(gone);won=st>=END
    sx=sy=0
    if gone and s2v(gone[-1][0])+.25>t:z=1-(t-s2v(gone[-1][0]))/.25;sx,sy=9*z*math.sin(t*90),9*z*math.cos(t*77)
    paste(a,T1,540,232);
    for i in range(8):
        x=540+(i-3.5)*104;dead=i in[j for _,j in gone]
        if dead:
            disc(a,x,320,32,(62,52,92));cv2.line(a,(int(x-13),307),(int(x+13),333),(150,140,180),6,cv2.LINE_AA);cv2.line(a,(int(x-13),333),(int(x+13),307),(150,140,180),6,cv2.LINE_AA)
        else:ball(a,x,320,32,i,(0,1),'calm',t)
    if not won:paste(a,NUM[left],CX,CY)
    g=math.degrees(gap(st)) if not won else math.degrees(gap(END));h=math.degrees(HALF);rc=(255,255,255) if left>2 else (255,90,90)
    close=min(1,(st-END)/.3) if won else 0;h*=1-close
    cv2.ellipse(a,(int(CX+sx),int(CY+sy)),(R+9,R+9),0,g+h,g+360-h,rc,16,cv2.LINE_AA)
    if h>1:
        for e in(g-h,g+h):disc(a,CX+sx+(R+9)*math.cos(math.radians(e)),CY+sy+(R+9)*math.sin(math.radians(e)),13,(255,90,90))
    ga=np.array([math.cos(gap(st)),math.sin(gap(st))])*R
    for i in np.argsort(al):
        x,y=P_[i]
        if not al[i]:
            if CY+y<H+80:ball(a,CX+x,CY+y,BR,i,V[i],'out',t)
        elif not(won and i==WIN):ball(a,CX+x+sx,CY+y+sy,BR,i,V[i],'fear' if math.hypot(*(P_[i]-ga))<190 else 'calm',t)
    if won:
        w=ease((t-s2v(END)-.1)/.5);x,y=P_[WIN]*(1-w);u=t-s2v(END)-.3
        if u>0:
            for an,sp,ph,c in CONF:
                d=sp*(1-math.exp(-u*2.2))/2.2;X,Y=CX+d*math.cos(an),CY+d*math.sin(an)+260*u*u;c1=abs(math.cos(ph+u*7))
                cv2.ellipse(a,(int(X),int(Y)),(11,max(1,int(8*c1))),math.degrees(ph),0,360,c,-1,cv2.LINE_AA)
        ball(a,CX+x,CY+y+(-26*abs(math.sin(u*6)) if u>.3 else 0),BR*(1+2.1*w),WIN,(0,-1),'win',t)
        if u>0:paste(a,WT,540,CY+295,min(1,u/.15))
    elif gone and t<s2v(gone[-1][0])+1.3:
        u=t-s2v(gone[-1][0]);paste(a,OT[gone[-1][1]],540,1330-20*ease(u/.2),min(1,u/.08))
    return a
Movie(scene,vignette=.25,caption_y=1360).main(os.path.abspath(__file__),'last-ball-standing.mp4')
