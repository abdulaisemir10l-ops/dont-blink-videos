// Challenge "Which marshmallow gets the first hot bath?": cocoa runs through glass pipes, some are blocked by a cookie, one climbs too high. Sound and timing: first_bath_audio.py
// The cocoa is a real run of a small flow simulation (below, no three.js, so node can run it too); the answers and the timing are read from it.
//SIM
const JH=1.35,JR=.68,IN=1.2,Q=.29,CAP=.42,DT=1/30,FULL=.95;            // jar height, radius, cocoa height when full, tap, widest flow of a pipe
const rounds=[
 {tap:-.05,jars:[[-.35,5.1],[-2.25,2.6],[1.95,3.0],[0,.1]],pipes:[
   {a:0,b:1,h:.3,plug:.62,p:[[-1.03],[-1.85,0],[-1.85,4.25]]},
   {a:0,b:2,h:.5,p:[[.33],[1.55,0],[1.55,4.65]]},
   {a:1,b:3,h:.35,p:[[-1.57],[-.42,0],[-.42,1.75]]},
   {a:2,b:3,h:.35,p:[[1.27],[.42,0],[.42,1.75]]}]},
 {tap:-.3,jars:[[-.6,5.4],[-2.35,2.9],[1.2,3.45],[-.8,1.0],[2.3,1.05],[.75,-1.05]],pipes:[
   {a:0,b:1,h:.28,plug:.62,p:[[-1.28],[-1.95,0],[-1.95,4.55]]},
   {a:0,b:2,h:.45,p:[[.08],[.8,0],[.8,5.1]]},
   {a:2,b:3,h:.28,hump:1,p:[[.52],[.2,0],[.2,4.62],[-.42,4.62],[-.42,2.65]]},
   {a:2,b:4,h:.55,p:[[1.88],[2.7,0],[2.7,2.7]]},
   {a:4,b:5,h:.3,plug:.55,p:[[1.62],[1.13,0],[1.13,.6]]}]}];
function path(P,J){const y0=J[1]+.06+P.h*IN,V=P.p.map(([x,y],i)=>[x,i==0||y===0?y0:y]),o=[V[0]];             // rounded corners, then even steps
 for(let i=1;i<V.length-1;i++){const a=V[i-1],b=V[i],c=V[i+1],u=Math.hypot(a[0]-b[0],a[1]-b[1]),w=Math.hypot(c[0]-b[0],c[1]-b[1]),r=Math.min(.26,u*.48,w*.48),s=[b[0]+(a[0]-b[0])/u*r,b[1]+(a[1]-b[1])/u*r],e=[b[0]+(c[0]-b[0])/w*r,b[1]+(c[1]-b[1])/w*r];for(let k=0;k<=8;k++){const t=k/8;o.push([0,1].map(q=>(1-t)**2*s[q]+2*t*(1-t)*b[q]+t*t*e[q]))}}
 o.push(V[V.length-1]);const D=[0];for(let i=1;i<o.length;i++)D.push(D[i-1]+Math.hypot(o[i][0]-o[i-1][0],o[i][1]-o[i-1][1]));const L=D[D.length-1],S=[];for(let k=0;k<=80;k++){const d=k/80*L;let i=1;while(i<D.length-1&&D[i]<d)i++;const t=(d-D[i-1])/(D[i]-D[i-1]||1);S.push([0,1].map(q=>o[i-1][q]+(o[i][q]-o[i-1][q])*t))}return{S,L}}
rounds.forEach(R=>R.pipes.forEach(p=>Object.assign(p,path(p,R.jars[p.a]))));
// one step of the flow. st: {v:[levels 0..1], f:[how far the cocoa is in each pipe], q:[flow now], o:[still running out of the end]}
function step(R,st,tap,open){const v=st.v.slice(),f=st.f.slice(),q=[],o=[];v[0]+=tap*DT;
 R.pipes.forEach((p,i)=>{const l=st.v[p.a],ya=R.jars[p.a][1]+.06+l*IN;q[i]=0;o[i]=0;
  if(p.hump){const top=Math.max(...p.S.map(s=>s[1]));if(ya>top-.17)throw'over the hump';let k=0;if(l>p.h)while(k<80&&p.S[k][1]<=ya)k++;f[i]=Math.max(f[i],k/80*p.L);return}
  const d=Math.max(0,Math.min(CAP,(l-p.h)*7));if(p.plug&&!open){if(d>0){const m=p.plug*p.L-.2,e=Math.min(m-f[i],3*DT);if(e>0)f[i]+=e}return}
  if(d>.004){f[i]=Math.min(p.L,f[i]+4.5*DT);v[p.a]-=d*DT;q[i]=d;if(f[i]>=p.L-1e-6){v[p.b]+=d*DT;o[i]=1}else v[p.b]+=0}});
 return{v:v.map(x=>Math.min(x,FULL+.01)),f,q,o}}
function run(R){let st={v:R.jars.map(()=>0),f:R.pipes.map(()=>0),q:[],o:[]};const F=[st];let w=-1;while(w<0&&F.length<900){st=step(R,st,F.length<7?0:Q);F.push(st);w=st.v.findIndex(x=>x>=FULL)}return{F,win:w}}
const A=rounds.map(run),TM={pick1:2.3,go1:7.0};TM.f1=TM.go1+(A[0].F.length-1)/30;TM.turn=TM.f1+2.7;TM.pick2=TM.turn+1.7;TM.go2=TM.pick2+6.0;TM.f2=TM.go2+(A[1].F.length-1)/30;TM.shake=TM.f2+1.9;TM.pop=TM.shake+1.15;
// the tap is shut when somebody is full; then the cookies give way and the tap is fully open
const B=(()=>{let st=A[1].F[A[1].F.length-1];const F=[st],n=Math.round((TM.pop-TM.f2)*30);let end=0;for(let k=1;k<900;k++){const open=k>n,full=st.v[1]>=FULL&&st.v[5]>=FULL;if(full&&!end)end=k;st=step(rounds[1],st,open&&!end?.84:0,open);F.push(st);if(end&&k>end+200)break}return{F,end}})();
TM.all=TM.f2+B.end/30;
A.forEach((a,i)=>{const r=a.F[a.F.length-1];a.F0=r});
// round 1 after the tap is shut
const A1b=(()=>{let st=A[0].F0;const F=[st];for(let k=0;k<200;k++)F.push(st=step(rounds[0],st,0));return F})();
const state=(r,t)=>{const c=(F,t0)=>F[Math.max(0,Math.min(F.length-1,Math.round((t-t0)*30)))];return r==0?(t<TM.f1?c(A[0].F,TM.go1):c(A1b,TM.f1)):(t<TM.f2?c(A[1].F,TM.go2):c(B.F,TM.f2))};
TM.line4=TM.all-.3;TM.end=TM.line4+3.3;
//END
import{T,TEX,cv,rnd,INK,mix,tx,M,col,glow,mk,ease,lerp,out,back,film,W,H}from'./engine.js';
const ink=new T.MeshBasicMaterial({color:INK,side:T.BackSide});
const at=(m,x,y,z,rx=0,ry=0,rz=0)=>{m.position.set(x,y,z);m.rotation.set(rx,ry,rz);return m};
const ell=(a,b,c,m,k=.028,seg=22)=>{const g=new T.Mesh(new T.SphereGeometry(1,seg,seg*.75|0),m);g.scale.set(a,b,c);if(k){const q=new T.Mesh(g.geometry,ink);q.scale.set(1+k/a,1+k/b,1+k/c);g.add(q)}return g};
const cyl=(r,h,m,k=.03,r2=r,seg=32)=>{const g=new T.Mesh(new T.CylinderGeometry(r2,r,h,seg),m);if(k)g.add(new T.Mesh(new T.CylinderGeometry(r2+k,r+k,h+2*k,seg),ink));return g};
const bx=(w,h,d,m,k=.03)=>{const g=new T.Mesh(new T.BoxGeometry(w,h,d),m);if(k)g.add(new T.Mesh(new T.BoxGeometry(w+2*k,h+2*k,d+2*k),ink));return g};
const tiles=(c,c2,seed)=>{const[k,g]=cv(1024,1024),r=rnd(seed);g.fillStyle=mix(c,'#fff4e0',.55);g.fillRect(0,0,1024,1024);for(let y=0;y<8;y++)for(let x=0;x<8;x++){const X=x*128+5,Y=y*128+5,q=(x+y)%2?c:c2;g.fillStyle=mix(q,r()<.5?INK:'#fff0d8',r()*.13);g.beginPath();g.roundRect(X,Y,118,118,14);g.fill();g.strokeStyle='rgba(23,19,31,.45)';g.lineWidth=4;g.stroke();g.strokeStyle='rgba(255,250,235,.5)';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(X+16,Y+40);g.lineTo(X+16,Y+18);g.lineTo(X+48,Y+18);g.stroke();if((x*3+y*5)%7==0){g.fillStyle='rgba(255,244,224,.6)';for(let i=0;i<6;i++){g.save();g.translate(X+59,Y+59);g.rotate(i*1.047);g.beginPath();g.ellipse(0,-24,8,17,0,0,7);g.fill();g.restore()}}}return k};
const copper=()=>{const[k,g]=cv(512,512),r=rnd(3),l=g.createLinearGradient(0,0,0,512);for(const[a,c]of[[0,'#f0a368'],[.25,'#ffd2a0'],[.45,'#d98046'],[.8,'#a2522f'],[1,'#c56d3c']])l.addColorStop(a,c);g.fillStyle=l;g.fillRect(0,0,512,512);for(let i=0;i<90;i++){g.strokeStyle=r()<.5?'rgba(80,25,20,.16)':'rgba(255,230,190,.22)';g.lineWidth=2;const y=r()*512;g.beginPath();g.moveTo(r()*400,y);g.lineTo(r()*512,y+r()*6);g.stroke()}return k};
const plaque=(n,c)=>{const[k,g]=cv(256,256);g.fillStyle=INK;g.beginPath();g.arc(128,128,126,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(128,128,110,0,7);g.fill();g.fillStyle=INK;g.font="bold 170px Poppins, 'DejaVu Sans', sans-serif";g.textAlign='center';g.textBaseline='middle';g.fillText(n,128,137);return tx(k)};
const Zj=1.05,MC=['#fff6ea','#ffc9d6','#fff1b8','#d6f3df','#ffd8bd','#dfd9ff'];
function mallow(c,i,mt){const G=new T.Group,b=new T.Group;G.add(b);const pts=[[0,0],[.27,0],[.34,.05],[.36,.12],[.355,.31],[.36,.5],[.34,.57],[.27,.62],[0,.62]].map(p=>new T.Vector2(...p));const bd=new T.Mesh(new T.LatheGeometry(pts,30),col(c,{emissive:c,emissiveIntensity:.25}));bd.add(new T.Mesh(new T.LatheGeometry([[0,-.03],[.28,-.03],[.37,.035],[.392,.12],[.386,.31],[.392,.5],[.37,.59],[.28,.65],[0,.65]].map(p=>new T.Vector2(...p)),30),ink));bd.castShadow=true;b.add(bd);
 G.eyes=[-1,1].map(s=>{const e=new T.Group;const o=new T.Group;o.add(ell(.095,.115,.05,mt.white,.02,18));const p=ell(.05,.066,.03,mt.ink,0,14);p.position.z=.04;const h=ell(.018,.02,.012,mt.white,0,8);h.position.set(-.016,.024,.07);o.add(p,h);o.p=p;o.h=h;e.add(o);const q=new T.Mesh(new T.TorusGeometry(.07,.02,8,16,Math.PI),mt.ink);e.add(q);e.o=o;e.q=q;at(e,s*.14,.38,.325);b.add(e);b.add(at(ell(.05,.032,.02,mt.cheek,0,12),s*.255,.235,.27,0,s*.6));return e});
 const sm=new T.Mesh(new T.TorusGeometry(.065,.018,8,16,Math.PI),mt.ink),oo=ell(.05,.065,.03,mt.mouth,.016,14),hp=new T.Mesh(new T.CircleGeometry(.1,20,Math.PI,Math.PI),mt.mouth),sd=new T.Mesh(new T.TorusGeometry(.065,.018,8,16,Math.PI),mt.ink);hp.add(at(new T.Mesh(new T.RingGeometry(.1,.122,20,1,Math.PI,Math.PI),mt.ink),0,0,0),at(new T.Mesh(new T.PlaneGeometry(.24,.022),mt.ink),0,0,.002));at(sm,0,.215,.365,0,0,Math.PI);at(oo,0,.17,.35);at(hp,0,.23,.385);at(sd,0,.13,.365);b.add(sm,oo,hp,sd);G.m={sm,oo,hp,sd};
 // arms
 G.arms=[-1,1].map(s=>{const a=new T.Group;const q=cyl(.035,.24,bd.material,.022,.035,10);q.position.y=.12;a.add(q,at(ell(.06,.06,.06,bd.material,.02,12),0,.25,0));at(a,s*.33,.27,.1);b.add(a);return a});
 // what each one wears
 const A=new T.Group;b.add(A);
 if(i==0){const c=ell(.34,.22,.34,mt.blue,.026);A.add(at(c,0,.6,0));const k=new T.Mesh(new T.TorusGeometry(.33,.05,10,26),mt.white2);A.add(at(k,0,.58,0,Math.PI/2));for(const[x,y]of[[-.15,.74],[.13,.76],[0,.68]])A.add(at(ell(.04,.04,.02,mt.white,0,10),x,y,.24))}      // shower cap
 if(i==1){for(const s of[-1,1])A.add(at(ell(.12,.085,.05,mt.red,.022,14),s*.11,.7,.08,0,0,s*.45));A.add(at(ell(.05,.05,.05,mt.red,.02,12),0,.68,.12))}      // bow
 if(i==2){const t=new T.Mesh(new T.TorusGeometry(.31,.085,12,28),mt.teal);t.scale.z=.9;const t2=new T.Mesh(new T.ConeGeometry(.3,.42,24),mt.teal);t2.add(new T.Mesh(new T.ConeGeometry(.335,.49,24),ink));A.add(at(t,0,.6,0,Math.PI/2),at(t2,.06,.84,0,0,0,-.25))}      // towel
 if(i==3){const t=new T.Mesh(new T.TorusGeometry(.43,.1,12,30),mt.ring);t.add(new T.Mesh(new T.TorusGeometry(.43,.125,12,30),ink));A.add(at(t,0,.04,0,Math.PI/2));G.eyes.forEach(e=>e.position.y+=.05);for(const m of[sm,oo,hp,sd])m.position.y+=.045;for(const s of[-1,1]){const g=new T.Mesh(new T.TorusGeometry(.12,.03,8,22),mt.blue);A.add(at(g,s*.14,.43,.36))}const p=cyl(.035,.6,mt.orange,.02,.035,10);A.add(at(p,.42,.6,.05))}      // swimming ring, goggles, snorkel
 if(i==4){const c=ell(.34,.2,.34,mt.red,.026);A.add(at(c,0,.6,0));const k=ell(.07,.07,.07,mt.white2,.02,12);A.add(at(k,0,.83,0))}
 if(i==5){for(let j=0;j<7;j++){const a=j*.9;A.add(at(ell(.055,.085,.04,mt.pink,.018,10),Math.cos(a)*.1-.14,.68+Math.sin(a)*.1,.14,0,0,a-1.57))}A.add(at(ell(.055,.055,.05,mt.yel,.018,10),-.14,.68,.17))}
 G.body=b;return G}
function face(G,mood,lx,ly,bl){const hp=mood=='happy';G.eyes.forEach(e=>{e.o.visible=!hp;e.q.visible=hp;e.o.scale.y=bl?.12:1;e.o.p.position.set(lx*.035,ly*.04,.04);e.o.h.position.set(lx*.035-.016,ly*.04+.024,.07)});G.m.sm.visible=mood=='calm';G.m.oo.visible=mood=='oh';G.m.hp.visible=hp;G.m.sd.visible=mood=='sad'}
function cookie(mt,small=.3){const g=new T.Group,d=cyl(small,.16,mt.cookie,.03);d.rotation.x=Math.PI/2;g.add(d);for(const[x,y]of[[-.17,.15],[.18,.13],[.02,.22],[-.2,-.1],[.21,-.09],[.05,-.22]])g.add(at(ell(.045,.04,.03,mt.choc,0,10),x,y,.09));for(const s of[-1,1]){g.add(at(ell(.055,.065,.02,mt.white,.016,12),s*.085,.03,.09));g.add(at(ell(.028,.034,.02,mt.ink,0,10),s*.08,.03,.108))}g.add(at(new T.Mesh(new T.TorusGeometry(.05,.014,6,14,Math.PI),mt.ink),0,-.13,.1));return g}
function side(S,R,ri,mt){const G=new T.Group,wl=S.box(10.4,19,.3,mt.wall[ri],0,3,-.17,0);S.s.remove(wl);G.add(wl);wl.castShadow=false;
 const shadow=m=>m.traverse(q=>{if(q.isMesh&&q.material!==ink&&!q.material.transparent){q.castShadow=q.receiveShadow=true}});
 // jars
 G.j=R.jars.map(([x,y],i)=>{const g=new T.Group;at(g,x,y,Zj);G.add(g);
  const sh=bx(1.62,.14,1.5,mt.wood);at(sh,0,-.1,-.3);g.add(sh);shadow(sh);for(const s of[-1,1]){const b=bx(.1,.4,.5,mt.cop,.025);g.add(at(b,s*.6,-.36,-.75));shadow(b)}
  const pl=new T.Mesh(new T.CircleGeometry(.3,30),new T.MeshBasicMaterial({map:plaque(i+1,'#fff3d6'),transparent:true}));g.add(at(pl,0,-.27,.8));const pw=new T.Mesh(pl.geometry,new T.MeshBasicMaterial({map:plaque(i+1,'#ffd84a'),transparent:true}));g.add(at(pw,0,-.27,.81));pw.visible=false;
  const bk=new T.Mesh(new T.CylinderGeometry(JR,JR,JH,40,1,true),mt.glassB);at(bk,0,JH/2,0);bk.receiveShadow=true;const ob=new T.Mesh(new T.CylinderGeometry(JR+.04,JR+.04,JH+.02,40,1,true),ink);at(ob,0,JH/2,0);const fl=cyl(JR,.06,mt.glassF,.035);at(fl,0,.03,0);const rim=new T.Mesh(new T.TorusGeometry(JR,.035,10,44),mt.white2);at(rim,0,JH,0,Math.PI/2);
  const fr=new T.Mesh(new T.CylinderGeometry(JR,JR,JH,40,1,true),mt.glass);at(fr,0,JH/2,0);fr.renderOrder=5;const hi=new T.Mesh(new T.CapsuleGeometry(.03,.75,4,8),mt.hi);at(hi,-JR*.72,JH*.55,JR*.72);hi.renderOrder=6;g.add(bk,ob,fl,rim,fr,hi);
  const lq=new T.Mesh(new T.CylinderGeometry(JR-.03,JR-.03,1,36),[mt.coS,mt.coT,mt.coS]);g.add(lq);const ml=mallow(MC[i],i,mt);const sd=R.pipes.filter(p=>p.b==i).map(p=>Math.sign(p.p[p.p.length-1][0]-x));const off=i==0?-.2*Math.sign(R.tap-x||1):sd.length==1?-.2*sd[0]:0;at(ml,off,.06,.12);g.add(ml);
  const fm=[...Array(16)].map((_,k)=>{const a=k*2.4,q=ell(.07+.05*(k%3),.07+.05*(k%3),.07+.05*(k%3),mt.foam,.016,12);g.add(q);q.u=[Math.cos(a)*.5,Math.sin(a)*.45];return q});
  const dk=new T.Group;dk.add(ell(.14,.1,.11,mt.yel,.02,14),at(ell(.085,.085,.085,mt.yel,.02,14),.08,.13,0),at(ell(.05,.025,.04,mt.orange,.014,10),.17,.12,0),at(ell(.014,.018,.014,mt.ink,0,8),.11,.16,.075));g.add(dk);
  return{g,lq,ml,fm,dk,pw,off,x,y}});
 // pipes
 G.p=R.pipes.map(p=>{const g=new T.Group;G.add(g);const c=new T.CatmullRomCurve3(p.S.map(([x,y])=>new T.Vector3(x,y,Zj)));const tb=(r,m,n=80,q=14)=>new T.Mesh(new T.TubeGeometry(c,n,r,q),m);g.add(tb(.17,mt.glassB),tb(.205,ink));const lq=tb(.135,mt.coS);lq.position.z=.02;g.add(lq);const tip=ell(.135,.135,.135,mt.coS,0,14);g.add(tip);const fr=tb(.17,mt.glass);fr.renderOrder=5;g.add(fr);
  const hc=new T.CatmullRomCurve3(p.S.map(([x,y],i)=>new T.Vector3(x-.05,y+.05,Zj+.15)));const hh=new T.Mesh(new T.TubeGeometry(hc,80,.018,6),mt.hi);hh.renderOrder=6;g.add(hh);
  for(const k of[0,80]){const[x,y]=p.S[k],cu=cyl(.235,.12,mt.cop,.028);at(cu,x,y,Zj,0,0,k?0:Math.PI/2);if(!k)cu.position.x+=.05*Math.sign(p.S[3][0]-x);g.add(cu);shadow(cu);if(k){const m=new T.Mesh(new T.CircleGeometry(.15,18),mt.ink)}}
  const st=new T.Mesh(new T.CylinderGeometry(.075,.095,1,12),mt.coS);g.add(st);let ck=null;if(p.plug){const s=p.S[Math.round(p.plug*80)];const bu=new T.Mesh(new T.SphereGeometry(.345,24,18),mt.glass);bu.renderOrder=5;const bo=new T.Mesh(new T.SphereGeometry(.38,24,18),ink),bb=new T.Mesh(new T.SphereGeometry(.345,24,18),mt.glassB);for(const q of[bu,bo,bb])g.add(at(q,s[0],s[1],Zj));ck=cookie(mt);at(ck,s[0],s[1],Zj+.16);g.add(ck);ck.h=[s[0],s[1]];ck.bu=bu}return{p,c,lq,tip,st,ck}});
 // the copper pot with the tap
 {const g=new T.Group;at(g,R.tap,R.jars[0][1]+1.95,Zj);g.scale.setScalar(.78);G.add(g);const b=cyl(.62,2.5,mt.cop,.045,.62,40);b.rotation.z=Math.PI/2;g.add(at(b,0,.62,0,0,0,Math.PI/2));for(const s of[-1,1]){g.add(at(ell(.16,.62,.62,mt.cop,.04,26),s*1.25,.62,0));const r=new T.Mesh(new T.TorusGeometry(.64,.05,10,40),mt.brass);g.add(at(r,s*.95,.62,0,0,Math.PI/2))}
  G.pe=[-1,1].map(s=>{const e=new T.Group;e.add(ell(.17,.19,.08,mt.white,.028,20));const p=ell(.085,.1,.05,mt.ink,0,14),h=ell(.03,.034,.02,mt.white,0,8);e.add(p,h);e.p=p;e.h=h;g.add(at(e,s*.27,.78,.6));return e});const ms=new T.Mesh(new T.TorusGeometry(.17,.03,8,20,Math.PI),mt.ink);g.add(at(ms,0,.5,.64,0,0,Math.PI));G.ms=ms;
  for(const s of[-1,1])g.add(at(ell(.11,.07,.03,mt.cheek,0,12),s*.55,.58,.6));
  const n=cyl(.13,.34,mt.brass,.03);g.add(at(n,0,-.1,0));const nz=cyl(.17,.1,mt.brass,.03);g.add(at(nz,0,-.28,0));const lv=new T.Group;lv.add(at(cyl(.05,.5,mt.red,.025,.05,12),.25,0,0,0,0,Math.PI/2),at(ell(.1,.1,.1,mt.red,.025,14),.52,0,0));g.add(at(lv,0,-.06,.2));G.lv=lv;G.pot=g;shadow(g);G.ty=R.jars[0][1]+1.95-.26;G.tx=R.tap;const st=new T.Mesh(new T.CylinderGeometry(.085,.1,1,12),mt.coS);G.add(st);G.st=st}
 // steam and splashes
 G.sm=[...Array(14)].map((_,i)=>{const q=new T.Mesh(new T.SphereGeometry(.16,12,10),mt.steam);q.renderOrder=8;G.add(q);return q});
 G.sp=[...Array(10)].map(()=>{const q=ell(.04,.04,.04,mt.coS,0,8);G.add(q);return q});
 return G}
function build(){const S=mk('#2a1a26');const ct=copper();
 const mt={white:glow('#fffdf5'),white2:col('#fff8ea',{emissive:'#8a8078',emissiveIntensity:.5}),ink:glow(INK),cheek:glow('#ff9fae'),mouth:glow('#a3303f'),blue:col('#3f8fd8',{emissive:'#163a60'}),red:col('#e0413f',{emissive:'#501010'}),ring:col('#ff7a4a',{emissive:'#5a2010'}),teal:col('#26b5b0',{emissive:'#0a4a4a'}),orange:col('#ff8a2a',{emissive:'#5a2a08'}),pink:col('#ff7fa8',{emissive:'#5a1a30'}),yel:col('#ffd23a',{emissive:'#6a4a08'}),
  cop:M(ct,1,1),brass:col('#f0bd4a',{emissive:'#4a3008'}),wood:M(TEX.wood('#a8683c',5,3),.6,.3),cookie:col('#d99a55',{emissive:'#4a2c10'}),choc:col('#4a2416'),
  coS:col('#6b3318',{emissive:'#3a1a0c',emissiveIntensity:.8}),coT:col('#9a5a30',{emissive:'#4a2410',emissiveIntensity:.8}),
  glassB:col('#f3fbf8',{side:T.BackSide,emissive:'#b8ccc8',emissiveIntensity:.45}),glassF:col('#dceeea'),glass:new T.MeshBasicMaterial({color:'#e8fbff',transparent:true,opacity:.13,depthWrite:false}),hi:new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.75,depthWrite:false}),foam:col('#ffffff',{emissive:'#a8b4c8',emissiveIntensity:.5}),steam:new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.16,depthWrite:false}),
  wall:[M(tiles('#e0708c','#f0a0ac',4),.55*2,1.1*2),M(tiles('#4fa88c','#86c9a6',9),.55*2,1.1*2)]};
 S.w=new T.Group;S.s.add(S.w);S.A=side(S,rounds[0],0,mt);S.B=side(S,rounds[1],1,mt);S.w.add(S.A);S.B.rotation.y=Math.PI;S.B.position.z=-.34;S.w.add(S.B);S.w.position.z=.17;S.A.position.z=-.17+.17;S.B.position.z=-.34+.17;S.A.position.z=-.0;
 // the dark room behind the turning wall
 const bw=S.box(40,40,.3,M(TEX.brick('#7a4a44',3),5,5),0,4,-9,0);for(const[x,y]of[[-5,7],[5,6],[-5,1],[5,0]]){const q=new T.Mesh(new T.SphereGeometry(.4,16,12),glow('#ffd98a'));S.s.add(at(q,x,y,-8));S.pt('#ffb860',14,x,y,-7,9)}
 S.a=new T.AmbientLight('#fff',1);S.s.add(S.a);S.sun=S.spot('#fff',200,-6,13,13,0,3,0,.55,.5);S.sun.shadow.mapSize.set(2048,2048);S.f=S.pt('#ffd9a8',20,4,2,8);return S}
const stream=(m,x,y0,y1,z,t,w=1)=>{const h=y0-y1;m.visible=h>.02;if(m.visible){m.scale.set(w*(1+Math.sin(t*23)*.07),h,w*(1+Math.sin(t*23)*.07));m.position.set(x+Math.sin(t*17)*.008,(y0+y1)/2,z)}};
function act(G,ri,t){const R=rounds[ri],s=state(ri,t),go=ri?TM.go2:TM.go1,f=ri?TM.f2:TM.f1,win=A[ri].win,fin=ri==1&&t>TM.pop,won=t>f,shk=ri==1&&t>TM.shake&&t<TM.pop,all=t>TM.all;
 const tapOn=t>go&&t<f||fin&&t<TM.all,surf=i=>R.jars[i][1]+.06+Math.max(.01,s.v[i])*IN;
 G.lv.rotation.z=tapOn?-1.2*out((t-(fin?TM.pop:go)+.1)/.25):-1.2*(t>f&&!fin?1-out((t-f)/.3):t>=TM.all&&ri?1-out((t-TM.all)/.3):0);
 const g0=fin?TM.pop:go;stream(G.st,G.tx,tapOn?G.ty:-9,tapOn?Math.max(surf(0),G.ty-9*(t-g0)):-9,Zj+.05,t,fin?1.6:1);
 G.pot.rotation.z=(tapOn?Math.sin(t*31)*.006:0)+(shk?Math.sin(t*47)*.02:0);G.pe.forEach(e=>{const lx=won?(R.jars[win][0]-G.tx)*.2:Math.sin(t*1.1)*.5,l=Math.max(-1,Math.min(1,lx));e.p.position.set(l*.05,-.06,.05);e.h.position.set(l*.05-.03,-.02,.1);e.scale.y=(t+.7)%3.1<.1?.12:1});
 G.j.forEach((j,i)=>{const v=s.v[i],wb=Math.sin(t*3+i)*.01;j.lq.visible=v>.004;j.lq.scale.y=Math.max(.01,v*IN);j.lq.position.y=.06+v*IN/2;
  const fl=Math.max(0,v*IN-.27),wn=won&&i==win&&!fin||fin&&v>.9||fin&&i==win,bt=v>.35&&i!=win;
  const hopK=wn?Math.abs(Math.sin((t-f)*6.5))*.13:0;j.ml.position.y=(i==3?.16:.1)+(wn?.2*Math.min(1,Math.max(0,(t-(fin&&i!=win?TM.all-.3:f))/.3)):0)+fl+(fl>0?wb*2:0)+hopK;j.ml.rotation.z=fl>0?Math.sin(t*2.3+i*2)*.07:Math.sin(t*1.9+i*1.3)*.025;
  const sq=fl>0?1:1+Math.sin(t*3.4+i*1.7)*.02;j.ml.body.scale.set(1/Math.sqrt(sq),sq,1/Math.sqrt(sq));
  const four=ri==1&&i==3,sad=four&&t>TM.line4-.3||!fin&&won&&i!=win&&v<.1,mood=sad?'sad':wn?'happy':v>.04?'oh':shk?'oh':won&&i!=win?'calm':'calm';
  const q=four&&t>TM.line4+.6;let lx=Math.sin(t*.8+i*2.1)*.6,ly=t>go&&t<f?.8:.15;if(won&&!fin&&i!=win){const d=R.jars[win];lx=Math.sign(d[0]-j.x)*.9;ly=d[1]>j.y?.7:-.7}if(q){lx=0;ly=0}else if(four&&fin){lx=Math.sin(t*3)*.9;ly=.5}face(j.ml,mood,lx,ly,(t*1+i*.83)%3.3<.1);
  j.ml.arms.forEach((a,k)=>{const s=k?1:-1;a.rotation.z=-s*(wn?.35+Math.sin(t*13+k)*.35:sad?2.6:i==3&&!q?1.1+Math.sin(t*5)*.25:1.9+Math.sin(t*3+i+k)*.15)});
  j.pw.visible=won&&i==win&&(ri==0||!fin);if(j.pw.visible)j.pw.scale.setScalar(1+.25*Math.exp(-(t-f)*3)+.06*Math.sin(t*9));
  // foam and the duck in a full jar
  const fk=i==win?t-f:fin&&v>=.93?t-TM.all+.2:-1;j.fm.forEach((q,k)=>{const e=back((fk-k*.03)/.3);q.visible=fk>k*.03;const r=(.07+.05*(k%3))*(q.u[1]>.12?.62:1);q.scale.setScalar(Math.max(.001,r*e));q.position.set(q.u[0]*1.08,.1+v*IN+.02+Math.sin(t*2+k)*.012,q.u[1]*1.08+.03)});
  j.dk.visible=fk>.25;j.dk.position.set(-Math.sign(j.off||-1)*.36,.24+v*IN+Math.sin(t*3.2)*.03+.5*Math.max(0,1-(fk-.25)/.25),.38);j.dk.rotation.set(0,Math.sin(t*1.3)*.5+(j.off<0?0:Math.PI*0),Math.sin(t*3)*.08)});
 G.p.forEach((o,i)=>{const p=o.p,n=Math.round(Math.min(1,s.f[i]/p.L)*80);o.lq.visible=n>0;o.lq.geometry.setDrawRange(0,n*14*6);const c=p.S[n];o.tip.visible=n>0&&n<80;o.tip.position.set(c[0],c[1],Zj+.02);if(p.hump&&n>0)o.tip.scale.set(.135,.05,.135);const e=p.S[80],on=s.o[i]&&s.q[i]>.01;stream(o.st,e[0],on?e[1]:-9,on?surf(p.b):-9,Zj+.02,t+i,.5+Math.min(1,s.q[i]*1.6));
  if(o.ck){const k=o.ck,pr=s.f[i]>=p.plug*p.L-.3,u=fin?t-TM.pop:0;if(!fin){const a=shk?.035:pr?.006:0;k.position.set(k.h[0]+Math.sin(t*61+i)*a,k.h[1]+Math.cos(t*53+i)*a,Zj+.16);k.rotation.z=Math.sin(t*(shk?40:1.5)+i)*(shk?.16:.05);k.scale.setScalar(shk?1+.12*(t-TM.shake)/1.15:1)}else{k.position.set(k.h[0]+u*(i?1.0:-.3)*1.2,k.h[1]+u*5.5-u*u*9,Zj+.16+u*6);k.rotation.set(u*3,u*2,u*9);k.visible=u<1.6}}});
 const hot=G.j.map((j,i)=>i).filter(i=>s.v[i]>.3);G.sm.forEach((q,k)=>{q.visible=hot.length>0;if(!q.visible)return;const i=hot[k%hot.length],u=(t*.55+k*.37)%1;q.position.set(G.j[i].x+Math.sin(k*2.3+t)*.3,R.jars[i][1]+JH+.05+u*1.1,Zj+.3);q.scale.setScalar(.5+u*1.1);q.material.opacity=.13});
 const act_=[];if(tapOn&&t>g0+.25)act_.push([G.tx,surf(0)]);G.p.forEach((o,i)=>{if(s.o[i]&&s.q[i]>.05)act_.push([o.p.S[80][0],surf(o.p.b)])});G.sp.forEach((q,k)=>{q.visible=act_.length>0;if(!q.visible)return;const a=act_[k%act_.length],u=(t*2.1+k*.27)%1,d=k*2.4;q.position.set(a[0]+Math.cos(d)*u*.2,a[1]+.55*u-.75*u*u+.02,Zj+.2+Math.sin(d)*u*.15)})}
const TXT=(g,s,y,px,c='#fffaf0',x=540)=>{g.font=`bold ${px}px Poppins, 'DejaVu Sans', sans-serif`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=px*.27;g.strokeStyle='#0d0a14';g.strokeText(s,x,y);g.fillStyle=c;g.fillText(s,x,y)};
const V=new T.Vector3;
film([{build,act(S,{t}){const tr=ease((t-TM.turn)/1.5),r2=tr>.5;S.w.rotation.y=Math.PI*tr;S.A.visible=tr<.999;S.B.visible=tr>.001;act(S.A,0,Math.min(t,TM.turn+1.6));act(S.B,1,t);
 S.a.color.set('#fff0e6');S.a.intensity=1.55;S.sun.color.set('#fff0d6');S.sun.intensity=150;S.f.intensity=12;S.sun.position.x=-6+Math.sin(t*.5)*.3;
 // camera: whole wall for the puzzle, close to the winner, close to number four
 const wide1=[.2,3.25,18.1,-.05,3.02,.9],wide2=[.1,2.45,19.9,0,2.2,.9],near=(j,d)=>[j[0]*.75,j[1]+1.3,d,j[0]*.85,j[1]+.45,1];let c=wide1.map((v,i)=>lerp(v,wide2[i],ease((t-TM.turn)/1.5)));c[0]+=Math.sin(t*.35)*.35;
 const k0=1-ease((t-.15)/1.7),j1=rounds[0].jars[3],j5=rounds[1].jars[4],j4=rounds[1].jars[3];
 const mixc=(k,n)=>{if(k>0)c=c.map((v,i)=>lerp(v,n[i],k))};mixc(k0*.2,[-.3,4.4,11,-.2,3.6,0]);mixc(ease((t-TM.f1+.1)/.7)*(1-ease((t-TM.turn+.45)/.7))*.88,near(j1,8.3));mixc(ease((t-TM.f2+.1)/.7)*(1-ease((t-TM.shake+.35)/.6))*.88,near(j5,8.3));mixc(ease((t-TM.line4-.1)/1.0)*.9+.03*Math.max(0,t-TM.line4-1),near(j4,5.6));
 const sh=t>TM.shake&&t<TM.pop+.35?.03:0;c[0]+=Math.sin(t*71)*sh;c[1]+=Math.cos(t*63)*sh;const rt=t>TM.turn&&t<TM.turn+1.5?.015:0;c[1]+=Math.sin(t*80)*rt;S.cam(...c);
 S.over=g=>{for(const[a,b]of[[TM.pick1,TM.go1],[TM.pick2,TM.go2]])if(t>a&&t<b){const p=(t-a)/(b-a),w=640,y=1600;g.fillStyle='#0d0a14';g.beginPath();g.roundRect(540-w/2-12,y-30,w+24,60,30);g.fill();g.fillStyle=p>.7?'#ff6b4a':'#ffd84a';g.beginPath();g.roundRect(540-w/2,y-18,Math.max(36,w*(1-p)),36,18);g.fill();if(a==TM.pick1?t>a+1.0:t>a+1.9)TXT(g,'PICK A NUMBER',1480,74,'#ffd84a')}
  if(t>TM.go1+1.5&&t<TM.f1-.1||t>TM.go2+.3&&t<TM.f2-.1)TXT(g,'WHO IS FIRST?',1480,74)}
}}],{y:1480});
