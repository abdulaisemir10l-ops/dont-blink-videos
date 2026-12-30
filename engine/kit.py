"""Toolkit for Dont Blink Every Day shorts: whisper narration, real-world sound effects, captions, rendering.
No music, ever: no drones, notes, risers or stings. See GUIDE.md and examples/."""
import os,sys,json,subprocess,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
HERE=os.path.dirname(os.path.abspath(__file__));SR=48000;W,H,FPS=1080,1920,30
nrm=lambda x:x/(abs(x).max()+1e-9)
rng=np.random.default_rng(3)
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def U(s):return np.arange(int(s*SR))/SR
# ---------- sound ----------
# name: (voice blend, language, speed factor, pitch, quiet low layer 0..1, room 0..1). Choose per video; see GUIDE.md.
VOICES={
 'whisper_woman':({'af_nicole':1},'en-us',1.155,.97,0,.09),       # close, breathy
 'deep_trailer':({'am_onyx':.6,'am_fenrir':.4},'en-us',.98,.87,.2,.10),   # huge, slow
 'british_narrator':({'bm_george':.55,'bm_lewis':.45},'en-gb',.98,.93,.10,.07),  # calm, dark
 'old_storyteller':({'am_onyx':.5,'bm_lewis':.5},'en-us',.94,.89,.14,.08),  # rough, by the fire
 'british_woman':({'bf_emma':.7,'bf_isabella':.3},'en-gb',1.0,.98,0,.06),   # elegant, cold
 'warm_woman':({'af_heart':1},'en-us',1.08,1,0,.03),               # friendly, natural
 'lively_woman':({'af_bella':.6,'af_sarah':.4},'en-us',1.18,1.02,0,.02),   # quick, upbeat
 'hype_guy':({'am_puck':.6,'am_michael':.4},'en-us',1.2,1.0,0,.02),        # quick, playful
 'cheeky_brit':({'bm_fable':1},'en-gb',1.14,1.02,0,.02),           # witty
 'calm_guy':({'am_michael':1},'en-us',1.04,.97,0,.03),             # neutral, puzzles
}
class Audio:
    """lines: [(scene, text, pause_after, speed[, voice])]; speed .78 (slow) to 1. A fifth value gives that line another
        voice (dialogue). voice is a name in VOICES. T holds start/end of each line."""
    def __init__(s,lines,voice='whisper_woman',lead=.35):
        from kokoro_onnx import Kokoro
        k=Kokoro(HERE+'/tts/full.onnx',HERE+'/tts/voices.bin');pos=lead;s.T=[];P=[]
        for sc,tx,p,sp,*o in lines:
            nm=o[0] if o else voice;mixv,lang,sf_,pt,sub,room=VOICES[nm]
            a,_=k.create(tx,voice=sum(k.get_voice_style(v)*w for v,w in mixv.items()),speed=float(np.clip(sp*sf_,.5,2)),lang=lang);a=resample_poly(a,2,1)
            i=np.where(abs(a)>.008)[0];a=a[max(0,i[0]-900):i[-1]+3000].copy();a[-1200:]*=np.linspace(1,0,1200)
            P.append((pos,a/np.sqrt((a**2).mean())*.08,nm));s.T.append(dict(scene=sc,text=tx,start=pos,end=pos+len(a)/SR));pos+=len(a)/SR+p*.9
        s.dur=pos;s.N=N=int(pos*SR);s.voice=np.zeros((N,2));s.fx=np.zeros((N,2))
        for nm in dict.fromkeys(q[2] for q in P):                     # each voice gets its own processing
            x=np.zeros(N+SR);_,_,_,pt,sub,room=VOICES[nm]
            for t,a,m in P:
                if m==nm:i=int(t*SR);x[i:i+len(a)]+=a
            def shift(f,af=''):
                sf.write('_a.wav',x[:N]*.5,SR);subprocess.run(f'ffmpeg -y -v error -i _a.wav -af "asetrate={int(SR*f)},aresample={SR},atempo={1/f:.5f}{af}" -ar {SR} _e.wav',shell=True,check=True)
                y=sf.read('_e.wav')[0];return np.pad(y,(0,max(0,N-len(y))))[:N]
            d=nrm(shift(pt))
            if sub:d=nrm(d+sub*nrm(shift(pt*.6,',lowpass=f=900')))    # low layer
            sf.write('_a.wav',d*.5,SR);subprocess.run(f'ffmpeg -y -v error -i _a.wav -af "highpass=f=65,equalizer=f=140:t=q:w=1:g=3,equalizer=f=380:t=q:w=1.2:g=-3,equalizer=f=3000:t=q:w=1:g=2,deesser=i=0.4,acompressor=threshold=-26dB:ratio=3.5:attack=6:release=120:makeup=3" -ar {SR} _e.wav',shell=True,check=True)
            d=sf.read('_e.wav')[0];d=nrm(np.tanh(1.3*nrm(np.pad(d,(0,max(0,N-len(d))))[:N])))
            n=int(1.8*SR);h=rng.standard_normal((n,2))*np.exp(-np.arange(n)/SR*3.4)[:,None];h[:900]=0
            h=np.stack([bp(h[:,c],200,4200) for c in(0,1)],1);h/=np.sqrt((h**2).sum(0))
            s.voice+=d[:,None]*.75+np.stack([fftconvolve(d,h[:,c])[:N] for c in(0,1)],1)*room
    def start(s,i):return s.T[i]['start']
    def end(s,i):return s.T[i]['end']
    def hit(s,at,y,gain,pan=0):
        i=max(0,int(at*SR));y=y[:max(0,s.N-i)];s.fx[i:i+len(y)]+=np.outer(y*gain,[1-pan,1+pan])
    def wind(s,gain=.03):
        t=np.arange(s.N)/SR
        for c in(0,1):s.fx[:,c]+=gain*nrm(bp(rng.standard_normal(s.N),150,600)*(.55+.45*np.sin(t*.55+c)))
    def heartbeat(s,a,b,period=.9,gain=.34):
        q=U(.35);y=np.sin(2*np.pi*(46*q+(1-np.exp(-q*30))))*np.exp(-q*12)
        while a<b:s.hit(a,y,gain);s.hit(a+.22,y,gain*.7);a+=period
    def save(s,wav='mix.wav',meta='t.json'):
        m=s.voice+s.fx;e=int(.15*SR);m[-e:]*=np.linspace(1,0,e)[:,None];sf.write('_m.wav',m/abs(m).max()*.95,SR)
        subprocess.run(f'ffmpeg -y -v error -i _m.wav -af loudnorm=I=-15:TP=-1.5 -ar {SR} {wav}',shell=True,check=True)
        json.dump(dict(dur=s.dur,lines=s.T),open(meta,'w'),indent=1)
        for f in('_a.wav','_e.wav','_m.wav'):os.remove(f)
        print('duration',round(s.dur,1),'s')
def step():
    u=U(.3);return np.sin(2*np.pi*(62*u+1.2*(1-np.exp(-u*35))))*np.exp(-u*22)+.35*nrm(bp(rng.standard_normal(len(u)),200,1500))*np.exp(-u*45)
def creak(sec=1.2,f0=34):
    u=U(sec);f=f0*(1+.35*np.sin(u*4.3+f0)+.1*np.sin(u*17));p=np.diff(np.floor(np.cumsum(f)/SR),prepend=0)*rng.uniform(.5,1,len(u))
    return nrm(sum(bp(p,a,b)*g for a,b,g in((380,520,1),(900,1200,.8),(1900,2500,.5))))*np.sin(np.pi*u/sec)**.7
def breath(sec=1.5):u=U(sec);return nrm(bp(rng.standard_normal(len(u)),350,2200))*np.sin(np.pi*u/sec)**2
def click():u=U(.08);return nrm(bp(rng.standard_normal(len(u)),1500,6000))*np.exp(-u*70)
def knock():u=U(.18);return np.sin(2*np.pi*(150*u+1.5*(1-np.exp(-u*60))))*np.exp(-u*34)+.4*nrm(bp(rng.standard_normal(len(u)),500,2500))*np.exp(-u*80)
# ---------- picture ----------
def _font(*c):
    for f in c:
        if os.path.exists(f):return f
    return subprocess.run(['fc-match','-f','%{file}','sans:bold'],capture_output=True,text=True).stdout
FONT=_font('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
SERIF=_font('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4
def light(x,y,rx,ry,pw=1.):return np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)**pw)   # soft pool of light, quarter size
def up(m):return cv2.resize(m.astype(np.float32),(W,H))[...,None]                  # light map to full size: frame*up(.12+1.2*light(..))
def new(c):i=Image.new('RGB',(W*2,H*2),c);return i,ImageDraw.Draw(i)               # draw at 2x with P(), then done()
def P(*p):return [(x*2,y*2) for x,y in p]
def done(i):
    a=np.asarray(i.resize((W,H),Image.LANCZOS)).astype(np.float32);r=np.random.default_rng(1)
    n=cv2.resize(r.normal(0,1,(H//6,W//6)).astype(np.float32),(W,H))*3+cv2.resize(r.normal(0,1,(H//60,W//3)).astype(np.float32),(W,H))*2
    return np.clip(a*(1+n[...,None]/60),0,255)
def cam(a,z,cx=540,cy=900,rot=0):return cv2.warpAffine(a,cv2.getRotationMatrix2D((cx,cy),rot,z),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def ease(p):p=min(1,max(0,p));return p*p*(3-2*p)
def text(s,size,font=FONT,fill=(255,255,255),stroke=0):
    f=ImageFont.truetype(font,size);b=f.getbbox(s,stroke_width=stroke);p=30;i=Image.new('RGBA',(int(b[2]-b[0]+2*p),int(b[3]-b[1]+2*p)),(0,0,0,0))
    ImageDraw.Draw(i).text((p-b[0],p-b[1]),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0));return np.asarray(i).astype(np.float32)
def paste(a,o,cx,cy,al=1):
    h,w=o.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0:o=o[y0-y:y1-y,x0-x:x1-x];m=o[...,3:]/255*al;a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+o[...,:3]*m
class Movie:
    """scene(s,t,p) returns a float32 HxWx3 frame; s scene number, t seconds, p 0..1 progress in the scene."""
    def __init__(s,scene,meta='t.json',highlight=(),caption_y=1310,vignette=.55):
        D=json.load(open(meta));s.scene=scene;s.L=D['lines'];s.dur=D['dur'];s.n=int(s.dur*FPS);s.cy=caption_y
        k=max(l['scene'] for l in s.L)+1;s.a=[next(l['start'] for l in s.L if l['scene']==i)-.15 for i in range(k)];s.a[0]=0;s.b=s.a[1:]+[s.dur]
        s.vig=up(1-vignette*np.clip(((xx-540)/760)**2+((yy-930)/1250)**2,0,1))
        s.grain=[cv2.resize(np.random.default_rng(i).normal(0,4.2,(H//2,W//2)).astype(np.float32),(W,H))[...,None] for i in range(6)];s.C=[]
        for l in s.L:
            g=[];c=[]
            for q in l['text'].split():
                c.append(q)
                if len(' '.join(c))>=17 or q[-1] in '.,:?!':g.append(' '.join(c));c=[]
            if c:
                if g and len(' '.join(c))<7:g[-1]+=' '+' '.join(c)
                else:g.append(' '.join(c))
            n=[len(x)+(5 if x[-1] in '.:?,' else 0) for x in g];t=l['start'];u=(l['end']-t)/sum(n)
            for x,m in zip(g,n):
                o=text(x,78,FONT,(255,226,120) if x in highlight else (255,255,255),9)
                if o.shape[1]>960:o=cv2.resize(o,None,fx=960/o.shape[1],fy=960/o.shape[1])
                s.C.append([t,t+m*u,o]);t+=m*u
        for a,b in zip(s.C,s.C[1:]):a[1]=min(b[0],a[1]+.45)
        s.C[-1][1]+=.5
    def start(s,i):return s.L[i]['start']
    def frame(s,i):
        t=i/FPS;k=max(j for j in range(len(s.a)) if t>=s.a[j]-1e-9)
        a=s.scene(k,t,(t-s.a[k])/(s.b[k]-s.a[k])).astype(np.float32)*s.vig
        a=a*(min((t-s.a[k])/.18,1) if k else min(t/.12+.4,1))+s.grain[i%6]
        for x,y,o in s.C:
            if x<=t<y:paste(a,o,540,s.cy);break
        return np.clip(a,0,255).astype(np.uint8)
    def main(s,script,out):
        """python3 episode.py sheet  -> sheet.png;  python3 episode.py render -> out"""
        m=sys.argv[1]
        if m=='sheet':
            r=[s.frame(int((q+.5)/14*s.n)) for q in range(14)];r=[cv2.resize(f,(360,640),interpolation=cv2.INTER_AREA) for f in r]
            Image.fromarray(np.vstack([np.hstack(r[:7]),np.hstack(r[7:])])).save('sheet.png')
        elif m=='part':
            j,a,b=map(int,sys.argv[2:5]);cv2.setNumThreads(1)
            q=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 24 -maxrate 4M -bufsize 8M -preset fast -threads 1 -pix_fmt yuv420p _p{j}.mp4'.split(),stdin=subprocess.PIPE)
            for i in range(a,b):q.stdin.write(s.frame(i).tobytes())
            q.stdin.close();sys.exit(q.wait())
        else:
            c=max(1,os.cpu_count() or 1);e=[s.n*j//c for j in range(c+1)]
            q=[subprocess.Popen([sys.executable,script,'part',str(j),str(e[j]),str(e[j+1])]) for j in range(c)]
            assert all(x.wait()==0 for x in q),'render failed'
            open('_c.txt','w').write(''.join(f"file _p{j}.mp4\n" for j in range(c)))
            subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','_c.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
            for f in['_c.txt']+[f'_p{j}.mp4' for j in range(c)]:os.remove(f)
            print(out,os.path.getsize(out)//1000000,'MB')
