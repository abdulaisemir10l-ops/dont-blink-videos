"""'You wake up in Green Bank': voice and sounds. Run: python3 you_wake_up_green_bank_audio.py  -> t.json, mix.wav; pictures: green_bank3d.js"""
import sys,os,json
for p in('../engine','engine'):sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),p))
from kit import *
LINES=[(0,"You wake up. And it's quiet.",.5,.98),(0,"Green Bank, West Virginia.",.5,.98),
(1,"You grab your phone.",.3,1.02),(1,"No signal.",.45,.95),
(2,"You climb on a chair. No signal.",.35,1.0),
(3,"You climb on the roof.",.35,1.0),(3,"Still nothing.",.45,.95),
(4,"Your phone isn't broken. For miles around, there's almost no cell service.",.4,1.02),
(5,"And that's on purpose.",.5,.95),
(6,"For decades, even Wi-Fi was banned close by. That only changed recently.",.4,1.02),
(7,"Some people here can't even microwave their coffee at work.",.4,1.02),
(8,"Even a car can be trouble. Its spark plugs make radio noise.",.4,1.02),
(9,"And it's somebody's job to hunt down stray signals.",.5,1.0),
(10,"So, who is everyone being so quiet for?",.55,.96),
(11,"For this.",.8,.9),(11,"A radio telescope. Its dish is a hundred meters wide.",.45,1.0),
(12,"It doesn't look at space. It listens.",.5,.95),
(13,"And next to something that faint, your phone is screaming.",.5,1.0),
(14,"But this giant isn't the first one.",.45,.97),
(15,"In November 1988, the old telescope suddenly collapsed.",1.7,.98),
(16,"And do you know what else they listen for here?",.6,.97),
(17,"Aliens.",.55,.88),(17,"The first modern search for them began in this town.",.5,1.0),
(18,"So far? Silence.",.8,.92),
(19,"A town with no signal. Waiting for one.",.7,.92),
(20,"Could you live here, without your phone?",.45,.98),
(21,"Close your eyes. Next time, you wake up somewhere else.",2.6,.95)]
A=Audio(LINES,voice='warm_woman',lead=.5);s,e=A.start,A.end
nz=lambda u:rng.standard_normal(len(u))
S=lambda sc:next(i for i,l in enumerate(LINES) if l[0]==sc)
def windy(a,b,g,lo=150,hi=650):
    u=U(b-a);A.hit(a,nrm(bp(nz(u),lo,hi)*(.6+.4*np.sin(u*.9)))*np.minimum(1,np.minimum(u/.4,(b-a-u)/.3)),g)
def chirp(f=3600,n=3):
    u=U(.09);y=np.sin(2*np.pi*(f*u+5200*u*u))*np.sin(np.pi*u/.09)**2;g=np.zeros(int(.05*SR));return np.concatenate([np.concatenate([y,g]) for _ in range(n)])
def buzz(sec=.35):u=U(sec);return np.sign(np.sin(2*np.pi*155*u))*.35*np.minimum(1,np.minimum(u/.02,(sec-u)/.03))+.3*nrm(bp(nz(u),140,420))*np.minimum(1,(sec-u)/.03)
def crackle(sec,dens=60):
    u=U(sec);y=nrm(bp(nz(u),1800,7000))*.18;k=rng.integers(0,len(u)-400,int(dens*sec))
    for i in k:y[i:i+300]+=rng.uniform(.3,1)*np.exp(-np.arange(300)/50)*rng.standard_normal(300)
    return nrm(y)*np.minimum(1,np.minimum(u/.04,(sec-u)/.05))
def flap():u=U(.03);return nrm(bp(nz(u),900,5000))*np.exp(-u*160)
def metal(f,sec=1.2,d=4):u=U(sec);return sum(np.sin(2*np.pi*f*r*u+r)*np.exp(-u*d*(1+.3*i)) for i,r in enumerate((1,1.73,2.41,3.86,5.3)))/4+nrm(bp(nz(u),300,4000))*np.exp(-u*9)*.5
t=.05
while t<s(1)-.1:A.hit(t,flap(),.24,rng.uniform(-.4,.4));t+=.045 if t<s(1)-.8 else .09
A.hit(s(1)-.08,knock(),.55)
u=U(.3);cloth=nrm(bp(nz(u),400,3500))*np.sin(np.pi*u/.3)**2
A.hit(s(S(1))+.1,cloth,.14);A.hit(s(3)-.15,buzz(.12),.3);A.hit(s(3)+.05,buzz(.12),.3)
A.hit(s(S(2))-.05,creak(.7,60),.12);A.hit(s(S(2))+.5,knock(),.3)
windy(s(S(3))-.15,s(S(6))-.15,.045)
for z in(.2,.55,.9):A.hit(s(S(3))+z,step(),.3)
for z,f,n,p in((1.6,3600,3,.6),(3.4,4300,2,-.6),(5.2,3300,4,.4),(7.4,4300,2,-.5)):A.hit(s(S(3))+z,chirp(f,n),.05,p)
A.hit(s(S(5))-.1,knock(),.4)
A.hit(s(S(6))-.05,click(),.4);A.hit(s(S(6)+0)+.9,crackle(.9,30),.08);A.hit(e(S(6))-1.0,click(),.5)
u=U(.5);A.hit(e(S(7))-.1,nrm(bp(nz(u),500,2500))*np.sin(np.pi*u/.5)**2*(.5+.5*np.sign(np.sin(u*90))),.06);A.hit(s(S(7))+.3,knock(),.25)
a,b=s(S(8))-.1,s(S(9))-.15;u=U(b-a);f=11+3*np.sin(u*1.3);p=np.diff(np.floor(np.cumsum(f)/SR),prepend=0);A.hit(a,nrm(fftconvolve(p,knock()))[:len(u)]*np.minimum(1,np.minimum(u/.2,(b-a-u)/.15)),.16)
for z in np.arange(s(S(8))+1.6,e(S(8)),.33):A.hit(z,crackle(.08,300),.22,rng.uniform(-.5,.5))
a=s(S(9));A.hit(a,crackle(e(S(9))-a+.25,40),.1,.3)
for z in(.5,1.1,1.6,2.0,2.3,2.55,2.75):A.hit(a+z,click(),.3,.3)
u=U(.55);A.hit(e(S(10))-.1,nrm(bp(nz(u),900,5000))*np.sin(np.pi*u/.55)**2*(.7+.3*np.sin(u*110)),.16)    # curtain
windy(s(S(11))-.15,s(S(13))-.1,.07,90,420)
g=e(S(11))+.1;A.hit(g,creak(1.6,26),.14)                                # the dish turns
a=s(S(13))+1.9
for z in np.arange(s(S(13))+.1,e(S(13))+.25,.42):A.hit(z,buzz(.28),.3)
windy(s(S(14))-.1,s(S(16))-.1,.07,90,500)
A.hit(s(S(14))+.6,creak(1.5,22),.13)
c=s(S(15))+1.75                                                         # the old dish comes down
A.hit(c-.5,creak(1.0,18),.3)
for z,f,g,p in((0,310,.35,-.3),(.28,190,.4,.3),(.5,420,.3,-.5),(.72,140,.5,.1),(.95,520,.22,.5),(1.2,260,.28,-.2),(1.6,610,.14,.4),(2.05,380,.1,-.4)):A.hit(c+.25+z,metal(f),g,p)
u=U(2.6);A.hit(c+.55,nrm(bp(nz(u),40,260))*np.minimum(1,u/.15)*np.exp(-u*1.5),.5)
a=s(S(18))-.1;b=e(S(18))+.6
u=U(b-a);A.hit(a,nrm(bp(nz(u),1500,5000))*(.55+.45*np.sin(u*17))*np.minimum(1,np.minimum(u/.1,(b-a-u)/.1)),.035)    # pen on paper
def crick():u=U(.05);return np.sin(2*np.pi*4300*u)*np.sin(np.pi*u/.05)
for z in np.arange(s(S(19))-.1,s(S(21))-.2,.62):[A.hit(z+q*.07,crick(),.02,.5) for q in range(3)]
windy(s(S(19))-.1,s(S(20)),.04)
A.hit(e(S(21))+.15,click(),.45)                                         # lamp off
for z in(1.15,1.6):A.hit(e(S(21))+z,buzz(.3),.5)                        # a message arrives
A.save()
