import json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from kokoro_onnx import Kokoro
S=[(0,"Our house has thirteen stairs.",.35,.9),(0,"I've counted them every night since I was six.",.35,.92),
(1,"My dad taught me to.",.25,.92),(1,"Count them, he said. And never go to sleep if the number is wrong.",.55,.9),(1,"I thought it was a game.",.6,.9),
(2,"Last night, I came home late. I climbed in the dark, counting.",.4,.93),(2,"Eleven.",.35,.88),(2,"Twelve.",.35,.88),(2,"Thirteen.",.6,.86),(2,"Fourteen.",.8,.78),
(3,"The last one was soft.",.35,.86),(3,"And it was warm.",.5,.84),(3,"Then, under my foot, it breathed in.",.7,.84),
(4,"I locked my bedroom door and called my dad.",.3,.95),(4,"He didn't say hello. He only asked: how many?",.45,.92),(4,"Fourteen, I whispered.",.8,.86),(4,"Go and count them again.",.5,.86),
(5,"I opened the door a crack, and shone my light down the stairs.",.4,.92),(5,"Thirteen.",.45,.86),(5,"I almost laughed.",.6,.9),
(6,"Good, he said. Now count the doors in the hallway.",.7,.86),(6,"There have always been four.",.7,.86),(6,"I counted five.",1.1,.78),(6,"And one of them was opening.",2.2,.8)]
k=Kokoro('tts/full.onnx','tts/voices.bin');SR=48000;PF=.97
rng=np.random.default_rng(3);nrm=lambda x:x/(abs(x).max()+1e-9)
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
pos=.35;T=[];P=[]
for sc,tx,p,sp in S:
    a,r=k.create(tx,voice='af_nicole',speed=1.04*sp/.9,lang='en-us');a=resample_poly(a,2,1)
    i=np.where(abs(a)>.008)[0];a=a[max(0,i[0]-900):i[-1]+3000].copy();a[-1200:]*=np.linspace(1,0,1200)
    P.append((pos,a));T.append(dict(scene=sc,text=tx,start=pos,end=pos+len(a)/SR));pos+=len(a)/SR+p*.9
N=int(pos*SR);x=np.zeros(N+SR)
for s,a in P:i=int(s*SR);x[i:i+len(a)]+=a/np.sqrt((a**2).mean())*.08
sf.write('a.wav',x[:N]*.5,SR)
subprocess.run(f'ffmpeg -y -v error -i a.wav -af "asetrate={int(SR*PF)},aresample={SR},atempo={1/PF:.5f},highpass=f=70,equalizer=f=140:t=q:w=1:g=4,equalizer=f=380:t=q:w=1.2:g=-3,equalizer=f=3000:t=q:w=1:g=2,deesser=i=0.4,acompressor=threshold=-26dB:ratio=3.5:attack=6:release=120:makeup=3" -ar {SR} e.wav',shell=True,check=True)
d=sf.read('e.wav')[0];d=nrm(np.tanh(1.3*nrm(np.pad(d,(0,max(0,N-len(d))))[:N])))
n=int(1.8*SR);h=rng.standard_normal((n,2))*np.exp(-np.arange(n)/SR*3.4)[:,None];h[:900]=0
h=np.stack([bp(h[:,c],200,4200) for c in(0,1)],1);h/=np.sqrt((h**2).sum(0))
wet=np.stack([fftconvolve(d,h[:,c])[:N] for c in(0,1)],1);voice=d[:,None]*.75+wet*.09
# real-world sounds only: no drones, notes, risers or stings
fx=np.zeros((N,2));t=np.arange(N)/SR
for c in(0,1):fx[:,c]=.03*nrm(bp(rng.standard_normal(N),150,600)*(.55+.45*np.sin(t*.55+c)))
def hit(at,y,q,pan=0):
    i=max(0,int(at*SR));y=y[:max(0,N-i)];fx[i:i+len(y)]+=np.outer(y*q,[1-pan,1+pan])
A=lambda n:T[n]['start'];B=lambda n:T[n]['end'];U=lambda s:np.arange(int(s*SR))/SR
def step(g=1):
    u=U(.3);return g*(np.sin(2*np.pi*(62*u+1.2*(1-np.exp(-u*35))))*np.exp(-u*22)+.35*nrm(bp(rng.standard_normal(len(u)),200,1500))*np.exp(-u*45))
def creak(s,f0):
    u=U(s);f=f0*(1+.35*np.sin(u*4.3+f0)+.1*np.sin(u*17));ph=np.cumsum(f)/SR;p=np.diff(np.floor(ph),prepend=0)*rng.uniform(.5,1,len(u))
    return nrm(sum(bp(p,a,b)*g for a,b,g in((380,520,1),(900,1200,.8),(1900,2500,.5))))*np.sin(np.pi*u/s)**.7
def breath(s):u=U(s);return nrm(bp(rng.standard_normal(len(u)),350,2200))*np.sin(np.pi*u/s)**2
q=U(.35);beat=np.sin(2*np.pi*(46*q+(1-np.exp(-q*30))))*np.exp(-q*12)
for j,z in enumerate(np.arange(A(5)+.3,A(6)-.4,.85)):hit(z,step(),.28,.15*(-1)**j)
for n in(6,7,8):hit(A(n)-.3,step(),.45);hit(A(n)-.2,creak(.6,46+5*n),.10)
def hearts(a,b,p,g):
    while a<b:hit(a,beat,g);hit(a+.22,beat,g*.7);a+=p
hearts(A(9)+.2,B(12),1.0,.34)
hit(B(12)-.15,breath(1.5),.26)
hit(A(13)-.1,step(1),.6);u=U(.08);hit(A(13)+.25,nrm(bp(rng.standard_normal(len(u)),1500,6000))*np.exp(-u*70),.3)  # door shut, lock
for z in(0,.75,1.5):hit(A(15)+z,step(.8),.22,.5-.35*z)            # footsteps outside the door
hit(A(17)-.05,creak(1.1,38),.12)
hearts(A(20),pos-1.0,.82,.34)
hit(A(23)-.7,creak(1.3,33),.24);hit(A(23)+1.0,creak(1.9,27),.26);hit(pos-1.7,breath(1.5),.4)
m=voice+fx;e=int(.15*SR);m[-e:]*=np.linspace(1,0,e)[:,None];sf.write('m.wav',m/abs(m).max()*.95,SR)
subprocess.run('ffmpeg -y -v error -i m.wav -af loudnorm=I=-15:TP=-1.5 -ar 48000 mix.wav',shell=True,check=True)
json.dump(dict(dur=pos,lines=T),open('t.json','w'),indent=1)
i=slice(int(A(0)*SR),int(B(0)*SR));print('dur',pos,'voice/fx dB',20*np.log10(voice[i].std()/fx[i].std()))
for l in T:print(round(l['start'],1),round(l['end']-l['start'],1),l['text'])
