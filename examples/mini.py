"""Smallest complete episode: shows how kit.py is used. Run: python3 mini.py audio|sheet|render"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','engine'))
from kit import *
LINES=[(0,"Someone is knocking.",.5,.9),(1,"But the knocking comes from inside the mirror.",1.4,.85)]
if sys.argv[1]=='audio':
    A=Audio(LINES);A.wind()
    for j in range(3):A.hit(A.end(0)+.05+.17*j,knock(),.5)
    A.hit(A.end(1),breath(),.35);A.save();sys.exit()
im,d=new((40,52,70));d.rectangle(P((300,420),(780,1180)),fill=(120,100,80));d.rectangle(P((330,450),(750,1150)),fill=(12,16,24));BG=done(im)
def scene(s,t,p):
    a=cam(BG,1+.12*p+.15*s,540,800)
    if s==1:
        for x in(490,590):cv2.ellipse(a,(x,720),(16,int(24*ease(p*2))+1),0,0,360,(255,243,214),-1,cv2.LINE_AA)
    return a*up(.15+1.1*light(540,800,480,700))
Movie(scene).main(os.path.abspath(__file__),'mini.mp4')
