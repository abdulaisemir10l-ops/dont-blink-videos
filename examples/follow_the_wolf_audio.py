"""Challenge "One of these sheep is a wolf": timing, voice and sounds. Needs sim.json: run the code between //SIM and //END of follow_the_wolf3d.js in node and save {ANS,A1:A1.F,A2:A2.F,A3:A3.F,TM}. -> t.json, mix.wav"""
import sys,os,json
sys.path.insert(0,os.environ.get('KIT') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine'))
from kit import *
Z=json.load(open('sim.json'));TM=Z['TM'];NUM='zero one two three four five six seven eight'.split();a=NUM[Z['ANS']['a']].capitalize();b,c=[NUM[i] for i in Z['ANS']['b']]
VO='british_woman'
L=[("One of these sheep is a wolf.",.3),("Don't lose him.",TM['hide1']+.15),("Which one is he?",TM['end1']+.1),(f"Number {a.lower()}.",TM['rev1']+.3),
   ("Too easy. Now there are two.",TM['back1']+.35),("Where are they?",TM['end2']+.1),(f"{b.capitalize()} and {c}.",TM['rev2']+.3),("Got both? Good.",TM['line']),("So who are the others?",TM['others']+.0),("There were never any sheep.",39.0)]
A0=Audio([(0,x,0,.95) for x,_ in L],VO,lead=0);d=[A0.end(i)-A0.start(i) for i in range(len(L))];print([round(x,2) for x in d]);q=[]
for i,(x,s) in enumerate(L):
    nx=L[i+1][1] if i+1<len(L) else s+d[i]+1.0;g=nx-s-d[i];assert g>.04,(x,g);q.append((0,x,g/.9,.95))
A=Audio(q,VO,lead=L[0][1]);N=lambda s:rng.standard_normal(int(s*SR))
def voice(s,f,F,am=0,br=.05):      # an animal voice: harmonics shaped by two moving resonances
    u=U(s);p=u/s;f0=np.interp(p,*f)*(1+.01*np.sin(2*np.pi*5*u));ph=2*np.pi*np.cumsum(f0)/SR;x=0
    for k in range(1,22):
        h=k*f0;e=sum(g*np.exp(-((h-np.interp(p,*r))/w)**2) for r,w,g in F);x=x+np.sin(k*ph)*(e+.04)/k**.35
    return nrm(nrm(x)+br*nrm(bp(N(s),900,5000)))*(1-am+am*np.sin(2*np.pi*8.5*u)**2)*np.minimum(1,p*12)*np.minimum(1,(1-p)*6)
def baa(s=.7,f=330):return voice(s,([0,.2,1],[f*.9,f,f*.82]),[(([0,.2,1],[500,950,800]),260,1),(([0,1],[1750,1500]),350,.6)],.62,.08)
def howl(s=2.6,f=300):return voice(s,([0,.22,.7,1],[f*.62,f*1.25,f*1.2,f*.7]),[(([0,1],[420,420]),260,1),(([0,1],[850,800]),200,.15)],0,.03)
def grunt(s=.3,f=120):return voice(s,([0,1],[f,f*.8]),[(([0,1],[500,380]),220,1),(([0,1],[1200,1000]),300,.4)],.3,.2)
def hoof():u=U(.09);return .7*np.sin(2*np.pi*(95*u+.7*(1-np.exp(-u*60))))*np.exp(-u*55)+.5*nrm(bp(N(.09),400,2600))*np.exp(-u*70)
def pop():u=U(.14);return np.sin(2*np.pi*(260*u+900*u*u))*np.exp(-u*30)+.3*nrm(bp(N(.14),700,3000))*np.exp(-u*60)     # the mask comes off
def rustle(s=.4):u=U(s);return nrm(bp(N(s),900,4200))*np.sin(np.pi*u/s)**2
t=np.arange(A.N)/SR;day=np.interp(t,[0,33,35],[1,1,.35])                         # a breeze over the meadow
for k in(0,1):A.fx[:,k]+=.022*nrm(bp(rng.standard_normal(A.N),250,1100)*(.6+.4*np.sin(t*.7+k)))*day
def bird(t0,p):
    for j in range(3):u=U(.09);A.hit(t0+j*.13,np.sin(2*np.pi*((2900+250*j)*u+5200*u*u))*np.sin(np.pi*u/.09)**2,.035,p)
for x,p in((2.2,-.6),(6.1,.6),(8.6,-.4),(12.2,.5)):bird(x,p)
for x in np.arange(34.6,A.dur-.3,.52):                                            # crickets once it is dark
    for j in range(3):u=U(.035);A.hit(x+j*.05,np.sin(2*np.pi*4300*u)*np.sin(np.pi*u/.035),.018,.5)
for key,t0 in(('A1',TM['go1']),('A2',TM['go2']),('A3',TM['others'])):             # every hoof step comes from the real walk
    F=Z[key]
    for i in range(len(F[0])):
        for f in range(1,len(F)):
            if int(F[f][i][3]/np.pi)!=int(F[f-1][i][3]/np.pi) and F[f][i][4]>.5:A.hit(t0+f/30,hoof(),.055+.03*rng.random(),np.clip(F[f][i][0]/4,-.6,.6))
for x,f,p,g in((1.55,350,-.5,.16),(5.4,310,.4,.09),(7.9,390,-.4,.08),(11.6,330,.3,.08),(22.3,300,-.5,.08),(24.9,370,.5,.09),(29.6,340,-.3,.08)):A.hit(x,baa(.62,f),g,p)
for x in(1.05,TM['rev1'],TM['show2'],TM['show2']+.3,TM['rev2'],TM['rev2']+.25):A.hit(x+.03,pop(),.24,.1);A.hit(x+.04,rustle(.3),.08)
for x in(TM['hide1'],TM['back1'],TM['hide2']):A.hit(x-.02,rustle(.35),.12);A.hit(x+.28,knock(),.14)
A.hit(2.35,grunt(.35,130),.15,.3);A.hit(TM['rev1']+1.35,grunt(.35,130),.13,.1)
for k in range(3):                                                                # three more jump the fence
    x=TM['jump']+k*.38;A.hit(x+.02,rustle(.5),.07,.5);A.hit(x+.95,knock(),.2,.4);A.hit(x+.97,hoof(),.2,.4)
A.hit(TM['jump']+1.5,baa(.55,400),.1,.5)
for a_,b_ in((TM['end1'],TM['rev1']),(TM['end2'],TM['rev2'])):                    # a cowbell counts the three parts of the bar
    for j in range(3):u=U(.5);A.hit(a_+(b_-a_)*j/3,nrm(sum(np.sin(2*np.pi*f*u)*g for f,g in((562,1),(845,.8),(1410,.4),(2210,.25))))*np.exp(-u*13),.10,.2)
for k,o in enumerate([0,.3,.55,.75,.92,1.06]):A.hit(TM['unm']+o+.03,pop(),.26,(-.4,.4,-.2,.3,0,.1)[k])
A.hit(37.75,howl(1.3,330),.13,-.3);A.hit(41.0-.25,howl(1.2,290),.0)
A.save()
