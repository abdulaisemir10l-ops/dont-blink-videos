"""python3 render.py <episode.js> sheet|render|frame [out.mp4|frame numbers]   (t.json and mix.wav from engine/kit.py Audio lie in the current folder)
sheet = one frame from the middle of every scene -> sheet3d.jpg"""
import http.server,threading,functools,base64,sys,os,io,json,subprocess,shutil,math
from playwright.sync_api import sync_playwright
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def main(ep,mode,*a):
    root=os.path.abspath('_web%d'%os.getpid());shutil.copytree(HERE+'/web',root);shutil.copy(ep,root+'/episode.js')
    open(root+'/index.html','w').write('<!doctype html><body><canvas id=o></canvas><script type=module src=episode.js></script>')
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=root));threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as p:
            b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page()
            g.on('console',lambda m:None if 'GL Driver' in m.text else print('LOG',m.text[:400]));g.on('pageerror',lambda e:print('ERR',str(e)[:600],flush=True))
            g.goto(f'http://127.0.0.1:{s.server_port}/index.html');g.wait_for_function('window.ready',timeout=60000)
            I=g.evaluate('t=>setup(t)',json.load(open('t.json')));fr=lambda f:base64.b64decode(g.evaluate('f=>frame(f)',f).split(',')[1])
            if mode in('sheet','frame'):
                q=[int(x) for x in a] if a else [int((x+(y-x)*.55)*30) for x,y in zip(I['starts'],I['ends'])];J=[Image.open(io.BytesIO(fr(f))) for f in q]
                if mode=='frame':[j.save(f'f{n}.jpg',quality=92) for j,n in zip(J,q)];return
                c=6;k=Image.new('RGB',(360*c,640*math.ceil(len(J)/c)));[k.paste(j.resize((360,640),Image.LANCZOS),(360*(n%c),640*(n//c))) for n,j in enumerate(J)];k.save('sheet3d.jpg',quality=90);return
            lo,hi,o=int(a[0]),min(int(a[1]),I['frames']),a[2]
            f=subprocess.Popen(f'ffmpeg -y -v error -f mjpeg -framerate 30 -i - -c:v libx264 -crf 21 -maxrate 6M -bufsize 12M -preset veryfast -threads 1 -pix_fmt yuv420p {o}.tmp.mp4'.split(),stdin=subprocess.PIPE)
            for n in range(lo,hi):f.stdin.write(fr(n))
            f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o)
    finally:shutil.rmtree(root,ignore_errors=True)
if __name__=='__main__':
    ep,mode=sys.argv[1:3]
    if mode!='render':main(ep,mode,*sys.argv[3:])
    else:   # resumable: pieces of 150 frames that exist are kept; run again after an interruption
        out=sys.argv[3];N=int(json.load(open('t.json'))['dur']*30);os.makedirs('parts',exist_ok=True);todo=[i for i in range(0,N,150) if not os.path.exists(f'parts/{i:05d}.mp4')]
        def work():
            while todo:
                i=todo.pop(0);r=subprocess.run([sys.executable,__file__,ep,'part',str(i),str(min(i+150,N)),f'parts/{i:05d}.mp4']);print(i,'ok' if r.returncode==0 else 'FAILED',flush=True)
        T=[threading.Thread(target=work) for _ in range(2)];[t.start() for t in T];[t.join() for t in T]
        L=[f'parts/{i:05d}.mp4' for i in range(0,N,150)];assert all(map(os.path.exists,L)),'missing parts, run again';open('_c.txt','w').write(''.join(f"file '{x}'\n" for x in L))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','_c.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True);print(out,os.path.getsize(out)//1000000,'MB')
