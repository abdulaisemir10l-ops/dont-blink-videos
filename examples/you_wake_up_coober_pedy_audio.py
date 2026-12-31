"""'You wake up in Coober Pedy': voice and sounds. Run: python3 you_wake_up_coober_pedy_audio.py  -> t.json, mix.wav; pictures: coober_pedy3d.js"""
import sys,os,json
for p in('../engine','engine'):sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),p))
from kit import *
LINES=[(0,"You wake up. Underground.",.6,1.05),(0,"Koober Peedy, Australia.",.5,1.0),
(1,"You look for the window.",.35,1.08),(1,"There is no window.",.5,1.03),
(2,"Your neighbour? In the next cave.",.3,1.1),
(3,"The bookshop? Underground.",.3,1.1),
(4,"The hotel? Underground.",.3,1.1),
(5,"Even the church is down here.",.5,1.06),
(6,"Then, you open the front door.",.75,1.06),
(7,"In summer, it can hit a hundred and thirteen degrees. That's forty-five Celsius.",.4,1.12),
(8,"So, many people here dug their homes into the hills.",.35,1.1),
(9,"Inside, it stays cool. All year.",.45,1.06),
(10,"They even play golf at night. With glowing balls.",.4,1.1),
(11,"There's no grass. So you tee off from a little mat.",.5,1.1),
(12,"But out here, there are rules.",.35,1.02),(12,"Don't run.",.45,1.0),
(13,"And never walk backwards.",.6,.98),
(14,"Because the desert is full of holes.",.4,1.02),
(15,"More than two hundred and fifty thousand mine shafts. Many of them, unmarked.",.5,1.1),
(16,"All dug for this. Opal. A teenager found the first one, in 1915.",.5,1.08),
(17,"Now, take a photo. One step back.",.7,1.05),
(18,"Stop.",2.3,.95),
(19,"Look behind you.",.8,.95),
(20,"This town is real. Would you sleep down there?",.45,1.06),
(21,"Close your eyes. Next time, you wake up somewhere else.",.9,1.0)]
A=Audio(LINES,voice='old_storyteller',lead=.5);s,e=A.start,A.end
nz=lambda u:rng.standard_normal(len(u))
i0=next(i for i,l in enumerate(LINES) if l[0]==6);S=lambda sc:next(i for i,l in enumerate(LINES) if l[0]==sc)
# wind only outside
def windy(a,b,g):
    u=U(b-a);A.hit(a,nrm(bp(nz(u),150,650)*(.6+.4*np.sin(u*.9)))*np.minimum(1,np.minimum(u/.4,(b-a-u)/.3)),g)
windy(s(S(7))-.45,s(S(9))-.1,.09);windy(s(S(10))-.1,s(S(21))-.2,.05)
def flap():u=U(.03);return nrm(bp(nz(u),900,5000))*np.exp(-u*160)
t=.05
while t<s(1)-.1:A.hit(t,flap(),.26,rng.uniform(-.4,.4));t+=.045 if t<s(1)-.8 else .09
A.hit(s(1)-.08,knock(),.6)
A.hit(s(3)-.2,click(),.6)                                           # lamp on
def pick():u=U(.25);return np.sin(2*np.pi*1900*u)*np.exp(-u*45)*.5+nrm(bp(nz(u),300,3500))*np.exp(-u*40)
for d in(-.15,.75,1.6):A.hit(s(S(2))+d,pick(),.22,.3)
u=U(.45);A.hit(s(S(3))-.1,nrm(bp(nz(u),1500,7000))*np.sin(np.pi*u/.45)**2*(.6+.4*np.sin(u*60)),.16)   # page
def ding():u=U(1.1);return sum(np.sin(2*np.pi*f*u)*np.exp(-u*d) for f,d in((2100,5),(4350,8),(6200,12)))/3
A.hit(s(S(4))-.1,ding(),.16)                                       # desk bell
for z in np.arange(s(S(5))-.1,e(S(5)),.55):A.hit(z,step(),.2)
A.hit(s(S(6))+.3,creak(1.5,42),.2);u=U(.9);A.hit(e(S(6))+.05,nrm(bp(nz(u),200,2500))*np.minimum(1,u/.1)*np.exp(-u*3),.22)
u=U(.12);wh=nrm(bp(nz(u),1200,6000))*np.exp(-u*60)+np.sin(2*np.pi*900*u)*np.exp(-u*50)
u=U(.35);sw=nrm(bp(nz(u),500,3000))*np.sin(np.pi*u/.35)**3
A.hit(s(S(10))+.35,sw,.2);A.hit(s(S(10))+.6,wh,.35)
u=U(.05);ck=np.sin(2*np.pi*4300*u)*np.sin(np.pi*u/.05)
for z in np.arange(s(S(10)),e(S(11))+.2,.62):[A.hit(z+q*.07,ck,.018,.5) for q in range(3)]   # crickets
A.hit(e(S(11))-.5,knock(),.22)
A.hit(s(S(12))+.1,creak(.8,75),.08);A.hit(s(S(12)+1)-.1,knock(),.45);A.hit(s(S(13))-.1,knock(),.45)
A.hit(s(S(16))-.1,pick(),.25);
A.hit(e(S(17))-1.15,click(),.5);A.hit(e(S(17))-1.05,click(),.35)       # shutter
for z in(e(S(17))-.35,e(S(17))+.1):A.hit(z,step(),.45)
b=e(S(18));                                                          # a stone falls down the shaft
for d,g in((.05,.5),(.35,.42),(.62,.32),(.95,.22),(1.25,.15)):A.hit(b+d,pick()*.6+knock()[:int(.18*SR)].repeat(2)[:len(pick())].mean()*0,g,rng.uniform(-.5,.5))
A.hit(b+1.95,knock(),.16)
A.hit(e(S(19))+.05,breath(.8),.3)
u=U(1.3);A.hit(e(S(20))-1.0,nrm(bp(nz(u),200,1800))*(u/1.3)**2*np.minimum(1,(1.3-u)/.08),.2)
A.hit(e(S(21))+.12,click(),.6)
A.save()
D=json.load(open('t.json'));D['lines'][1]['text']='Coober Pedy, Australia.';json.dump(D,open('t.json','w'),indent=1)
