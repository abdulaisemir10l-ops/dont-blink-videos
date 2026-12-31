"""Challenge "Don't blink: what changed?": timing, voice and sounds. python3 dont_blink_audio.py  -> t.json, mix.wav"""
import sys,os
sys.path.insert(0,os.environ.get('KIT') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine'))
from kit import *
VO='calm_guy'
# (scene, text, start). The same times stand in dont_blink3d.js
L=[(0,"Don't blink.",.35),(0,"Too late. What changed?",4.15),(0,"Again. Look closely.",10.3),(0,"Last one. This is hard.",18.5),
   (0,"Found all three? Two more things changed while you were watching.",27.5),(0,"This was the start.",32.6),(0,"The wall was yellow.",34.9),(0,"And there was no cat.",36.7),(0,"Go back and look.",39.6)]
A0=Audio([(0,x,0,.95) for _,x,_ in L],VO,lead=0);d=[A0.end(i)-A0.start(i) for i in range(len(L))];print([round(x,2) for x in d])
q=[];
for i,(s,x,a) in enumerate(L):
    nx=L[i+1][2] if i+1<len(L) else a+d[i]+.75;g=nx-a-d[i];assert g>.05,(x,g);q.append((s,x,g/.9,.95))
A=Audio(q,VO,lead=L[0][2]);N=lambda s:rng.standard_normal(int(s*SR))
def tick(f):u=U(.05);return nrm(bp(N(.05),f,f*2.2))*np.exp(-u*130)
def ceramic(fs,dec=16,s=.5):u=U(s);return nrm(sum(np.sin(2*np.pi*f*u)*np.exp(-u*dec*(1+i*.6))/(1+i*.5) for i,f in enumerate(fs))+.5*nrm(bp(N(s),2000,7000))*np.exp(-u*90))
BL=[3.5,13.0,21.6];RV=[8.7,17.0,25.8]
t=.2
while t<27.2:                                   # the alarm clock on the shelf ticks, louder while you search
    s=any(b+.6<t<r for b,r in zip(BL,RV));A.hit(t,tick(2600 if int(t*2)%2 else 2000),.17 if s else .06,-.3);t+=.5
for b in BL:                                    # eyelids: a soft flutter
    for o,g in((0,.10),(.42,.07)):u=U(.16);A.hit(b+o,nrm(bp(N(.16),180,1100))*np.sin(np.pi*u/.16)**2,g)
r=RV[0];A.hit(r+.05,ceramic([2140,3470,5230]),.16,.1);A.hit(r+.48,ceramic([1980,3290,5010],24),.2,.1);A.hit(r+.48,knock(),.14)
r=RV[1];u=U(.45);A.hit(r+.02,nrm(bp(N(.45),900,3200))*(np.sin(np.pi*u/.45)**.7)*(.6+.4*np.sin(u*110)),.09)
for i in range(5):A.hit(r+.1+i*.075,ceramic([2900+130*i,4300],55,.15),.09)
A.hit(r+.62,knock(),.18);A.hit(r+.62,ceramic([1600,2700,4100],26),.12)
r=RV[2];A.hit(r,click(),.4,-.3);A.hit(r+.01,knock(),.3,-.3);u=U(.35);A.hit(r+.02,nrm(np.sin(2*np.pi*(310*u+9*np.sin(2*np.pi*27*u)*np.exp(-u*9))))*np.exp(-u*15),.12,-.3);A.hit(r+.62,knock(),.12,-.3)
for a in(32.45,34.75):u=U(.45);A.hit(a,nrm(bp(N(.45),500,2600))*np.sin(np.pi*u/.45)**2,.07)   # the page slides
def meow(s=.75):
    u=U(s);p=u/s;f=np.interp(p,[0,.25,.6,1],[430,640,600,400])*(1+.012*np.sin(2*np.pi*7*u));ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k**1.05 for k in range(1,16));o=np.zeros(len(u));F1=np.interp(p,[0,.3,.65,1],[450,1050,950,480]);F2=np.interp(p,[0,.3,.65,1],[2300,1900,1500,1000])
    X=sum(np.sin(k*ph)/k**.9*(np.exp(-((k*f-F1)/260)**2)+.6*np.exp(-((k*f-F2)/330)**2)+.05) for k in range(1,16))
    return nrm(X+.04*nrm(bp(N(s),1500,6000)))*np.minimum(1,p*9)*np.minimum(1,(1-p)*4)
A.hit(38.35,meow(),.27,-.15)
for i in range(4):A.hit(37.95+i*.07,nrm(bp(N(.06),700,4000))*np.exp(-U(.06)*50),.12,-.2)     # paws on cardboard
A.save()
