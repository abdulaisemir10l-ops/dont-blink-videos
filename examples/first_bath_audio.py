"""Challenge "Which marshmallow gets the first hot bath?": timing, voice and sounds. Needs sim.json: run the code between //SIM and //END of first_bath3d.js in node and save {TM,win,A:A.map(a=>a.F),B:B.F}. -> t.json, mix.wav"""
import sys,os,json
sys.path.insert(0,os.environ.get('KIT') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine'))
from kit import *
Z=json.load(open('sim.json'));TM=Z['TM'];NUM='zero one two three four five six'.split();a,b=[NUM[i] for i in Z['win']];VO='lively_woman'
L=[("Who gets the first hot bath?",.15),("Pick a number.",TM['pick1']-.05),("Here it comes!",TM['go1']-.2),(f"Number {a}!",TM['f1']+.1),("Now the hard one.",TM['turn']-.35),("Look very closely.",TM['pick2']+.1),
   (f"It's number {b}!",TM['f2']+.1),("Uh oh.",TM['shake']+.15),("Okay, everybody gets a bath!",TM['pop']+.3),("Except number four.",TM['line4']+.35)]
A0=Audio([(0,x,0,.95) for x,_ in L],VO,lead=0);d=[A0.end(i)-A0.start(i) for i in range(len(L))];print([round(x,2) for x in d]);q=[]
for i,(x,s) in enumerate(L):
    nx=L[i+1][1] if i+1<len(L) else TM['end'];g=nx-s-d[i];assert g>.04,(x,g);q.append((0,x,g/.9,.95))
A=Audio(q,VO,lead=L[0][1]);N=lambda s:rng.standard_normal(int(s*SR));n=A.N;t=np.arange(n)/SR
def add(y,pan=0):m=min(n,len(y));A.fx[:m]+=np.outer(y[:m],[1-pan,1+pan])
# flow of the tap and of every pipe, level of every jar, from the real run
def track(f):y=np.array([f(k/30) for k in range(int(A.dur*30)+2)]);return np.interp(t,np.arange(len(y))/30,y)
def st(r,x):
    if r==0:F,t0=Z['A'][0],TM['go1']
    elif x<TM['f2']:F,t0=Z['A'][1],TM['go2']
    else:F,t0=Z['B'],TM['f2']
    return F[int(np.clip(round((x-t0)*30),0,len(F)-1))]
tap=track(lambda x:1. if TM['go1']<x<TM['f1'] or TM['go2']<x<TM['f2'] else 1.9 if TM['pop']<x<TM['all'] else 0.)
run=track(lambda x:sum(a*b for s in[st(0 if x<TM['turn'] else 1,x)] for a,b in zip(s['o'],s['q'])) if x>TM['go1'] and not TM['f1']+2<x<TM['go2'] else 0.)
sm=lambda y:np.convolve(y,np.hanning(4001)/2000,'same')
noise=nrm(bp(N(n/SR+.1)[:n],500,2600))+.6*nrm(bp(N(n/SR+.1)[:n],180,500));add(noise*sm(tap)*.045,.05)
add(nrm(bp(N(n/SR+.1)[:n],700,3600))*sm(run)*.10*(.7+.3*np.sin(t*19)),-.1)
def blip(f,s=.07):u=U(s);return np.sin(2*np.pi*(f*u+f*3.2*u*u))*np.sin(np.pi*u/s)**1.5       # one bubble
# bubbles get higher as the jar that fills up gets fuller
for x in np.arange(0,A.dur-.2,1/30):
    i=int(x*SR)
    if tap[i]>.5 or run[i]>.05:
        s=st(0 if x<TM['turn'] else 1,x);v=max([b for b in s['v'][1:]]+[s['v'][0]*.6])
        if rng.random()<.42*max(tap[i],.6):A.hit(x+rng.random()*.03,blip((260+520*v)*rng.uniform(.75,1.35),rng.uniform(.04,.08)),rng.uniform(.03,.085),rng.uniform(-.4,.4))
def drip():return blip(620,.09)
def squeak(f=900,s=.22):u=U(s);return np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(u*30)+.5*u/s))/SR)*np.sin(np.pi*u/s)**.8*(.6+.4*np.sign(np.sin(2*np.pi*70*u)))
def glass():u=U(.5);return nrm(sum(np.sin(2*np.pi*f*u)*g for f,g in((1870,1),(3120,.5),(4650,.25))))*np.exp(-u*14)
def pop():u=U(.16);return np.sin(2*np.pi*(190*u+1500*u*u))*np.exp(-u*26)+.5*nrm(bp(N(.16),500,3500))*np.exp(-u*70)
def voice(s,f):      # a tiny marshmallow voice
    u=U(s);p=u/s;f0=np.interp(p,[0,.35,1],f);ph=2*np.pi*np.cumsum(f0)/SR;x=sum(np.sin(k*ph)/k**1.1*np.exp(-((k*f0-np.interp(p,[0,1],[900,1500]))/900)**2) for k in range(1,8));return nrm(x)*np.minimum(1,p*10)*np.minimum(1,(1-p)*5)
def squee(x,g=.07,p=0):A.hit(x,voice(.3,[520,880,760]),g,p)
def splash():u=U(.45);return nrm(bp(N(.45),500,5000))*np.exp(-u*9)*np.minimum(1,u*60)
for x in(.9,1.75):A.hit(x,drip(),.09,.05)
for a_,b_ in((TM['pick1'],TM['go1']),(TM['pick2'],TM['go2'])):       # a wall clock ticks while the bar runs, faster at the end
    x=a_
    while x<b_-.05:
        A.hit(x,click(),.16,.2);A.hit(x,knock(),.05,.2);x+=.5 if (x-a_)/(b_-a_)<.7 else .25
for x in(TM['go1'],TM['go2'],TM['pop']):A.hit(x-.12,squeak(),.055)
for x in(TM['f1'],TM['f2'],TM['all']):A.hit(x+.02,squeak(1100,.15),.045);A.hit(x+.3,drip(),.08);A.hit(x+.75,drip(),.05)
for x,p in((TM['f1'],0),(TM['f2'],.4),(TM['all'],-.4),(TM['all']+.05,.3)):
    A.hit(x,glass(),.12,p);A.hit(x+.25,splash(),.10,p)
    for k in range(3):squee(x+.95+.24*k if x!=TM['all'] else x+.25+.22*k,.055 if x!=TM['all'] else .03,p)
    for k in range(9):A.hit(x+.05+k*.05,blip(700+rng.random()*700,.035),.04,p)
u=U(1.55);A.hit(TM['turn'],nrm(bp(N(1.55),60,420))*np.sin(np.pi*u/1.55)**.6,.20);A.hit(TM['turn']+.05,creak(1.35,26),.11);A.hit(TM['turn']+1.45,step(),.5);A.hit(TM['turn']+1.47,glass(),.05)   # the wall turns
for x in np.arange(TM['shake'],TM['pop'],.055):A.hit(x,knock(),.05+.12*(x-TM['shake']),rng.uniform(-.3,.3));A.hit(x,glass()[:4000],.02)
A.hit(TM['shake']+.1,creak(1.0,60),.06)
for k,p in((0,-.5),(.06,.3)):A.hit(TM['pop']+k,pop(),.5,p)
A.hit(TM['pop']+.05,splash(),.14)
A.hit(TM['line4']+2.0,voice(.55,[620,560,330]),.07)
A.save()
