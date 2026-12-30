import http.server,threading,functools,base64,sys,time
from playwright.sync_api import sync_playwright
from PIL import Image
import io
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='web');h.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),h);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('console',lambda m:print('LOG',m.text[:300]));g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.goto(f'http://127.0.0.1:{s.server_port}/index.html');g.wait_for_function('window.ready',timeout=60000)
    I=[]
    for n in (sys.argv[1:] or g.evaluate('names')):
        g.evaluate('n=>still(n)[1]',n);d,ms=g.evaluate('n=>still(n)',n);print(n,ms,'ms');im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])));im.save(f'st_{n}.jpg',quality=93);I.append(im.resize((540,960)))
    k=Image.new('RGB',(540*3,960*((len(I)+2)//3)));[k.paste(i,(540*(q%3),960*(q//3))) for q,i in enumerate(I)];k.save('sheet.jpg',quality=90)
