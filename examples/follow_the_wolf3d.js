// Challenge "One of these sheep is a wolf": follow the disguised wolf through the flock, first 1 of 5, then 2 of 8. Sound and timing: follow_the_wolf_audio.py
// The walk is a real run of a small flock simulation (below, no three.js, so node can run it too); the answers are read from it.
//SIM
const TM={hide1:3.0,go1:4.3,end1:10.0,rev1:13.3,back1:15.3,jump:15.6,show2:17.9,hide2:19.5,go2:20.3,end2:27.6,rev2:31.1,others:34.9,line:33.0,unm:36.6};
const srnd=s=>{let a=s*7919+1;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const XM=z=>2.55-.07*(z+5),ZA=-5.9,ZB=2.7;            // the field is a little narrower near the camera
function walk(st,sec,sp,seed,slots){                  // st: [{x,z,h}], returns frames of [x,z,heading,phase,speed]
 const r=srnd(seed),A=st.map((s,i)=>({x:s.x,z:s.z,h:0,vx:0,vz:0,ph:i*1.7,t:null})),F=[],n=Math.round(sec*30),dt=1/30;let mn=9;
 const tgt=a=>{for(let i=0;i<20;i++){const z=ZA+r()*(ZB-ZA),x=(r()*2-1)*XM(z);if(Math.hypot(x-a.x,z-a.z)>3)return{x,z}}return{x:0,z:-1}};
 for(let f=0;f<=n;f++){const t=f*dt,left=sec-t,go=slots?1:Math.min(1,t/.5)*Math.min(1,Math.max(0,(left-.9)/.5));
  A.forEach((a,i)=>{if(slots)a.t=slots[i];else if(!a.t||Math.hypot(a.t.x-a.x,a.t.z-a.z)<.6)a.t=tgt(a);
   let dx=a.t.x-a.x,dz=a.t.z-a.z,d=Math.hypot(dx,dz)||1,v=sp*go*(slots?Math.min(1,d/.8):1),ax=dx/d*v,az=dz/d*v;
   A.forEach((b,j)=>{if(i==j)return;const ex=a.x-b.x,ez=(a.z-b.z)*(slots?1:.7),e=Math.hypot(ex,ez)||.01,q=Math.max(0,(slots?1.5:1.95)-e);ax+=ex/e*q*4.2-ez/e*q*1.1*go;az+=ez/e*q*4.2+ex/e*q*1.1*go});
   const m=XM(a.z);ax-=Math.max(0,a.x-m)*6+Math.min(0,a.x+m)*6;az-=Math.max(0,a.z-ZB)*6+Math.min(0,a.z-ZA)*6;
   const l=Math.hypot(ax,az),mx=sp*1.25;if(l>mx){ax*=mx/l;az*=mx/l}a.vx+=(ax-a.vx)*.2;a.vz+=(az-a.vz)*.2});
  A.forEach(a=>{a.x+=a.vx*dt;a.z+=a.vz*dt;const s=Math.hypot(a.vx,a.vz),w=s>.45?Math.atan2(a.vx,a.vz):0;let q=w-a.h;q=Math.atan2(Math.sin(q),Math.cos(q));a.h+=q*(s>.45?.2:.13);a.ph+=s*dt*4.6;a.s=s});
  for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)mn=Math.min(mn,Math.hypot(A[i].x-A[j].x,A[i].z-A[j].z));
  F.push(A.map(a=>[a.x,a.z,a.h,a.ph,a.s]))}
 return{F,mn,len:A.map((a,i)=>{let l=0;for(let f=1;f<F.length;f++)l+=Math.hypot(F[f][i][0]-F[f-1][i][0],F[f][i][1]-F[f-1][i][1]);return l})}}
const clear=E=>{let m=9;for(let i=0;i<E.length;i++)for(let j=0;j<i;j++){const dx=Math.abs(E[i][0]-E[j][0]),dz=Math.abs(E[i][1]-E[j][1]);m=Math.min(m,Math.max(dx/1.4,dz/2.25))}return m};   // >1: nobody hides another at the end
const number=E=>{const o=E.map((e,i)=>[e,i]).sort((a,b)=>a[0][1]-b[0][1]),R=[];for(const q of o){const l=R[R.length-1];l&&q[0][1]-l[0][0][1]<1?l.push(q):R.push([q])}const n=[];let k=1;R.forEach(w=>w.sort((a,b)=>a[0][0]-b[0][0]).forEach(q=>n[q[1]]=k++));return n};
const START=[[-1.65,.9],[0,1.5],[1.65,.9],[-.95,-1.5],[.95,-1.5]].map(([x,z])=>({x,z})),W1=2,W2=[2,6];
function pick(st,sec,sp,w,min){let best;for(let s=1;s<1500;s++){const q=walk(st,sec,sp,s),E=q.F[q.F.length-1],c=clear(E),mv=Math.min(...w.map(i=>Math.hypot(E[i][0]-st[i].x,E[i][1]-st[i].z))),ok=q.mn>min&&c>1&&mv>2.4,sc=Math.min(q.mn,1.5)+Math.min(c,1.1)+(ok?5:0)+Math.min(...w.map(i=>q.len[i]))*.03;if(!best||sc>best.sc)best={...q,seed:s,sc,c,ok};if(ok&&s>400)break}return best}
const A1=pick(START,TM.end1-TM.go1,2.5,[W1],1.28),E1=A1.F[A1.F.length-1],N1=number(E1);
const SP=(()=>{const P=E1.map(e=>({x:e[0],z:e[1]})),o=[];for(let k=0;k<3;k++){let b,bd=-1;for(let z=ZA+.6;z<ZB;z+=.3)for(const s of[-1,1])for(const f of[.95,.6]){const x=s*XM(z)*f,d=Math.min(...P.map(p=>Math.hypot(p.x-x,(p.z-z)*.85)));if(d>bd){bd=d;b={x,z,sd:s}}}P.push(b);o.push(b)}return o})();
const ST2=[...E1.map(e=>({x:e[0],z:e[1]})),...SP],A2=pick(ST2,TM.end2-TM.go2,2.75,W2,1.22),E2=A2.F[A2.F.length-1],N2=number(E2);
const SL=[[-.85,2.0],[.85,2.0],[-1.75,-.2],[0,-.2],[1.75,-.2],[-1.9,-2.5],[0,-2.5],[1.9,-2.5]].map(([x,z])=>({x,z}));
const AS=(()=>{const l=SL.map((_,i)=>i),a=[];E2.map((e,i)=>[e[1],i]).sort((p,q)=>q[0]-p[0]).forEach(([,i])=>{l.sort((p,q)=>Math.hypot(SL[p].x-E2[i][0],SL[p].z-E2[i][1])-Math.hypot(SL[q].x-E2[i][0],SL[q].z-E2[i][1]));a[i]=SL[l.shift()]});return a})(),A3=walk(E2.map(e=>({x:e[0],z:e[1]})),3.2,2.6,1,AS);
const ANS={a:N1[W1],b:W2.map(i=>N2[i]).sort((a,b)=>a-b)};
//END
import{T,TEX,cv,rnd,INK,tx,M,col,glow,mk,ease,lerp,out,back,film,W,H}from'./engine.js';
const bk=new T.MeshBasicMaterial({color:INK,side:T.BackSide});
const merge=L=>{const p=[],n=[],u=[];for(const g0 of L){const g=g0.index?g0.toNonIndexed():g0;p.push(...g.attributes.position.array);n.push(...g.attributes.normal.array);u.push(...g.attributes.uv.array)}const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));return g};
const balls=(L,k=0)=>merge(L.map(([x,y,z,r])=>new T.SphereGeometry(r+k,16,12).rotateY(x*5+z*3).translate(x,y,z)));
const ell=(a,b,c,m,ink=.028,seg=24)=>{const g=new T.Mesh(new T.SphereGeometry(1,seg,seg*.75|0),m);g.scale.set(a,b,c);const k=new T.Mesh(g.geometry,bk);k.scale.set(1+ink/a,1+ink/b,1+ink/c);if(ink)g.add(k);return g};
const at=(m,x,y,z,rx=0,ry=0,rz=0)=>{m.position.set(x,y,z);m.rotation.set(rx,ry,rz);return m};
const cone=(r,h,m,s=4,k=1.2)=>{const g=new T.Mesh(new T.ConeGeometry(r,h,s),m);const q=new T.Mesh(new T.ConeGeometry(r*k,h*(1+(k-1)*1.1),s),bk);g.add(q);return g};
const wool=()=>{const[k,g]=cv(512,256),r=rnd(4);g.fillStyle='#fbf3e2';g.fillRect(0,0,512,256);g.lineCap='round';for(let i=0;i<46;i++){const x=r()*512,y=r()*256,s=10+r()*13;g.strokeStyle=r()<.6?'rgba(150,120,120,.42)':'rgba(255,255,255,.9)';g.lineWidth=3.5;g.beginPath();g.arc(x,y,s,r()*6,r()*6+3.4);g.stroke();g.beginPath();g.arc(x,y,s*.45,r()*6,r()*6+3);g.stroke()}return k};
const turf=()=>{const[k,g]=cv(1024,1024),r=rnd(8);g.fillStyle='#6fb345';g.fillRect(0,0,1024,1024);for(let i=0;i<60;i++){const X=r()*1024,Y=r()*1024,s=60+r()*150,c=r()<.5?'40,110,50':'190,215,90';for(const x of[X-1024,X,X+1024])for(const y of[Y-1024,Y,Y+1024]){const q=g.createRadialGradient(x,y,0,x,y,s);q.addColorStop(0,`rgba(${c},.35)`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(x-s,y-s,2*s,2*s)}}g.lineCap='round';for(let i=0;i<2600;i++){const x=r()*1024,y=r()*1024;g.strokeStyle=r()<.5?'rgba(30,90,45,.45)':'rgba(205,230,110,.45)';g.lineWidth=2+r()*2;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+r()*6-3,y-10,x+r()*16-8,y-14-r()*16);g.stroke()}return k};
const B=[[0,.82,0,.46],[.27,.78,.32,.31],[-.27,.78,.32,.31],[.3,.78,-.32,.32],[-.3,.78,-.32,.32],[0,1.08,.3,.3],[0,1.1,-.1,.33],[0,1.02,-.45,.3],[.33,.95,0,.3],[-.33,.95,0,.3],[0,.72,-.56,.27],[.36,.66,0,.27],[-.36,.66,0,.27],[0,.66,.42,.28]];
const CAPB=[[0,.3,-.02,.2],[.17,.24,-.03,.16],[-.17,.24,-.03,.16],[0,.34,-.2,.18],[.1,.34,.1,.13],[-.1,.33,.1,.13]];
function sheep(mt){const G=new T.Group,bd=new T.Group;G.add(bd);G.bd=bd;const w=new T.Mesh(mt.bg,mt.wool);w.add(new T.Mesh(mt.bk,bk));bd.add(w);
 G.legs=[[-.24,.34],[.24,.34],[-.24,-.34],[.24,-.34]].map(([x,z])=>{const l=new T.Group;const a=new T.Mesh(new T.CylinderGeometry(.085,.075,.5,10),mt.skin);a.add(new T.Mesh(new T.CylinderGeometry(.115,.105,.54,10),bk));a.position.y=-.2;const h=ell(.1,.07,.12,mt.hoof,.02,12);h.position.set(0,-.43,.02);l.add(a,h);l.position.set(x,.5,z);bd.add(l);return l});
 const hd=G.hd=new T.Group;hd.position.set(0,1.12,.66);bd.add(hd);
 // the sheep's face: a mask with cap, ears and eyes
 const m=G.mask=new T.Group;hd.add(m);m.add(ell(.27,.34,.27,mt.skin));m.add(at(ell(.2,.17,.17,mt.muz,.022),0,-.17,.17));
 for(const s of[-1,1]){m.add(at(ell(.2,.085,.1,mt.skin,.024,16),s*.4,.07,-.02,0,0,-s*.35));m.add(at(ell(.105,.125,.07,mt.white,.022,18),s*.125,.06,.235));m.add(at(ell(.05,.068,.04,mt.ink,0,12),s*.115,.05,.295));m.add(at(ell(.018,.02,.014,mt.white,0,8),s*.115-.02,.08,.335));m.add(at(ell(.018,.026,.01,mt.ink,0,8),s*.055,-.13,.335))}
 {const c=new T.Mesh(mt.cg,mt.wool);c.add(new T.Mesh(mt.ck,bk));m.add(c)}
 {const q=new T.Mesh(new T.TorusGeometry(.055,.013,6,14,Math.PI),mt.ink);m.add(at(q,0,-.2,.335,0,0,Math.PI))}
 // the wolf below it
 const f=G.wolf=new T.Group;hd.add(f);f.add(ell(.33,.31,.27,mt.fur));for(const s of[-1,1]){f.add(at(cone(.14,.38,mt.fur,4),s*.22,.38,-.02,0,.78,-s*.2));f.add(at(new T.Mesh(new T.ConeGeometry(.07,.22,4),mt.pink),s*.225,.36,.085,.1,.78,-s*.2));
  for(const[y,a]of[[-.06,1.75],[-.18,2.05]])f.add(at(cone(.1,.26,mt.fur,4,1.25),s*.33,y,0,0,0,-s*a));
  f.add(at(ell(.1,.1,.06,mt.yel,.022,18),s*.135,.07,.235));f.add(at(ell(.035,.058,.03,mt.ink,0,12),s*.12,.065,.29));const b=new T.Mesh(new T.BoxGeometry(.2,.05,.05),mt.ink);f.add(at(b,s*.135,.18,.27,0,0,s*.38))}
 f.add(at(ell(.17,.12,.25,mt.furl,.024),0,-.08,.34));f.add(at(ell(.075,.055,.05,mt.ink,0,14),0,-.01,.58));
 {const j=at(ell(.15,.075,.2,mt.furl,.022),0,-.2,.28,.25);f.add(j);const r=at(ell(.145,.05,.215,mt.mouth,0),0,-.155,.335,.1);f.add(r);for(const s of[-1,1])for(const[x,z]of[[.06,.545],[.115,.47],[.145,.38]]){f.add(at(new T.Mesh(new T.ConeGeometry(.026,.085,5),mt.white),s*x,-.165,z,Math.PI,0,0))}}
 // paw that lifts the mask, and the tail
 const a=G.arm=new T.Group;const c=new T.Mesh(new T.CylinderGeometry(.065,.075,.95,10),mt.fur);c.add(new T.Mesh(new T.CylinderGeometry(.092,.1,.98,10),bk));c.position.y=.47;a.add(c,at(ell(.12,.11,.11,mt.fur,.024,14),0,.97,0));a.position.set(.34,1.0,.42);bd.add(a);
 const tl=G.tail=new T.Group;tl.add(at(ell(.13,.13,.34,mt.fur,.024,16),0,0,-.28));tl.add(at(ell(.09,.09,.13,mt.white,.022,12),0,0,-.58));tl.position.set(0,.95,-.7);bd.add(tl);
 G.scale.setScalar(1.06);G.traverse(q=>{if(q.isMesh&&q.material!==bk){q.castShadow=q.receiveShadow=true}});return G}
function setU(G,u,t,i,off=0){G.mask.visible=off<1.1;const e=back(u/1),k=Math.max(0,Math.min(1,u*1.0));G.mask.position.set(0,.98*e,-.06*e);G.mask.rotation.set(-.25*e-off*7,0,.2*e+off*2);if(off>0){G.mask.position.y+=off*7.5-off*off*2.5;G.mask.position.x=(i%2?1:-1)*off*2}G.wolf.visible=u>.02;const s=lerp(.55,1.12,back(k));G.wolf.scale.setScalar(s);G.arm.visible=G.tail.visible=u>.02;G.arm.scale.set(1,Math.max(.01,1.02*e),1);G.arm.rotation.set(.12+1.9*ease((off-.15)/.35),0,.12+Math.sin(t*6+i)*.03);G.tail.scale.setScalar(Math.max(.01,e));G.tail.rotation.set(.5,Math.sin(t*9+i)*.5*k,0)}
const SKY=[['#3f9fe0','#d8f1f5','#9fd2e0'],['#e0693f','#ffd48a','#f0b070'],['#27306e','#8a6fb5','#5a5a9a']];
const C3=(a,q)=>{const i=Math.min(1,Math.floor(q)),c=new T.Color(a[i]).lerp(new T.Color(a[i+1]),q-i);return c};
function build(){const S=mk('#9fd2e0',[24,75]),r=rnd(21);S.bgc=cv(16,512);S.bgt=tx(S.bgc[0]);S.s.background=S.bgt;
 const gr=new T.Mesh(new T.PlaneGeometry(150,120),M(turf(),22,18));gr.rotation.x=-Math.PI/2;S.add(gr,0,0,-30);
 // hills, trees, clouds
 for(const[x,z,a,b,c]of[[-17,-34,20,7,'#5aa048'],[16,-38,24,9,'#4b9150'],[0,-50,30,11.5,'#3f8258'],[-32,-46,22,10,'#4b9150'],[36,-44,20,8,'#5aa048']]){const h=ell(a,b,12,col(c),.12,40);S.add(h,x,-1.5,z,0)}
 const tr=col('#3c8a45'),tr2=col('#57a544'),bark=col('#7a5236');for(const[x,z,s]of[[-7.6,-15,1.3],[-10.5,-18,1.6],[9.5,-20,1.7],[12,-17,1.4],[-5.2,-21,1.5],[4.2,-24,1.4]]){const g=new T.Group;const tk=new T.Mesh(new T.CylinderGeometry(.2,.28,1.6,10),bark);tk.add(new T.Mesh(new T.CylinderGeometry(.25,.33,1.62,10),bk));tk.position.y=.8;g.add(tk,at(ell(1.05,1.1,1.05,tr,.05),0,2.2,0),at(ell(.75,.75,.75,tr2,.05),-.6,2.6,.35),at(ell(.7,.7,.7,tr2,.05),.55,2.9,.3));g.scale.setScalar(s);g.traverse(q=>{if(q.material!==bk)q.castShadow=true});S.s.add(at(g,x,0,z))}
 S.cl=[[-7,13,-40,1],[6,16,-42,1.3],[1,11,-44,.8]].map(([x,y,z,s])=>{const g=new T.Group;for(const[a,b,c]of[[0,0,1.6],[1.6,-.2,1.2],[-1.6,-.25,1.15],[.7,.7,1.1]])g.add(at(ell(c*1.2,c,c,new T.MeshLambertMaterial({color:'#ffffff',emissive:'#8a8fa8',fog:false}),.09),a,b,0));g.scale.setScalar(s);S.s.add(at(g,x,y,z));return g});
 // moon for the end
 {const[k,g]=cv(512,512),q=g.createRadialGradient(256,256,120,256,256,250);q.addColorStop(0,'rgba(255,240,190,.75)');q.addColorStop(1,'rgba(255,240,190,0)');g.fillStyle=q;g.fillRect(0,0,512,512);g.fillStyle='#fff3cf';g.beginPath();g.arc(256,256,150,0,7);g.fill();g.fillStyle='rgba(200,170,130,.4)';for(const[x,y,s]of[[210,210,34],[300,270,44],[230,320,24],[310,180,18]]){g.beginPath();g.arc(x,y,s,0,7);g.fill()}S.moon=new T.Mesh(new T.PlaneGeometry(15,15),new T.MeshBasicMaterial({map:tx(k),transparent:true,fog:false,depthWrite:false}));S.s.add(at(S.moon,2.5,9,-62))}
 // barn
 {const red=M(TEX.wood('#b5382e',6,8),1,1),wh=col('#f5ead4'),g=new T.Group;const bx=(w,h,d,m,x,y,z,k=.05)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,d),m);q.add(new T.Mesh(new T.BoxGeometry(w+2*k,h+2*k,d+2*k),bk));q.castShadow=q.receiveShadow=true;g.add(at(q,x,y,z));return q};bx(4.4,2.8,3.4,red,0,1.4,0);const sh=new T.Shape;sh.moveTo(-2.2,0);sh.lineTo(-1.5,1.2);sh.lineTo(0,1.9);sh.lineTo(1.5,1.2);sh.lineTo(2.2,0);const e=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:3.4,bevelEnabled:false}),col('#b5382e'));g.add(at(e,0,2.8,-1.7));const rf=col('#5b4a58');for(const s of[-1,1]){bx(1.5,.16,3.9,rf,s*1.9,3.42,0).rotation.z=-s*1.04;bx(1.75,.16,3.9,rf,s*.76,4.42,0).rotation.z=-s*.44}
  bx(1.9,2.1,.1,wh,0,1.05,1.72);bx(1.6,1.85,.1,red,0,.95,1.8,.02);for(const a of[-1,1]){const q=bx(.14,2.3,.06,wh,0,.97,1.88,.02);q.rotation.z=a*.7}bx(.8,.7,.1,wh,0,3.5,1.72);bx(.55,.46,.1,col('#3a2430'),0,3.5,1.78,.02);g.rotation.y=.28;g.scale.setScalar(1.15);S.s.add(at(g,-3.0,0,-13.5))}
 // fence
 const wd=M(TEX.wood('#e8d2a6',9,4),.5,1);const po=(x,z)=>{S.box(.2,1.25,.2,wd,x,.6,z,.03)};for(let x=-4;x<=4;x+=1.6)po(x,-7.6);for(const s of[-1,1])for(let z=-6;z<=7;z+=1.9)po(s*4,z);for(const y of[.5,.95]){S.box(8.2,.14,.08,wd,0,y,-7.5,.025);for(const s of[-1,1])S.box(.08,.14,15,wd,s*4,y,-.2,.025)}
 // flowers and tufts
 {const n=170,tu=new T.InstancedMesh(new T.ConeGeometry(.05,.34,4).translate(0,.15,0),col('#4b9a3c'),n*3),mm=new T.Matrix4,q=new T.Quaternion,eu=new T.Euler,v=new T.Vector3,o=new T.Vector3(1,1,1);let k=0;for(let i=0;i<n;i++){const x=(r()-.5)*14,z=-12+r()*19;for(const s of[-1,0,1]){eu.set(0,0,-s*.45);q.setFromEuler(eu);mm.compose(v.set(x+s*.05,0,z),q,o);tu.setMatrixAt(k++,mm)}}tu.castShadow=true;S.s.add(tu);
  for(const[c,sd]of[['#fff6e6',1],['#ffd84a',2],['#f0799a',3]]){const f=new T.InstancedMesh(new T.SphereGeometry(.075,8,6),col(c,{emissive:c,emissiveIntensity:.25}),45);for(let i=0;i<45;i++){mm.makeScale(1,.6,1);mm.setPosition((r()-.5)*14,.14+r()*.08,-12+r()*19);f.setMatrixAt(i,mm)}S.s.add(f)}}
 const mt={bg:balls(B),bk:balls(B,.032),cg:balls(CAPB),ck:balls(CAPB,.028),wool:M(wool(),1,1),skin:col('#dca17e'),muz:col('#f0c3a4'),hoof:col('#4a3440'),white:glow('#fffdf5'),ink:glow(INK),fur:col('#77809a'),furl:col('#b9c0d0'),pink:col('#e79aa0'),yel:glow('#ffdf3f'),mouth:glow('#8a1f33')};mt.wool.emissive=new T.Color('#3a332c');
 S.sh=[...Array(8)].map(()=>{const g=sheep(mt);S.s.add(g);return g});
 S.a=new T.AmbientLight('#ffffff',1);S.s.add(S.a);S.sun=S.spot('#fff',100,-9,17,9,0,0,-1.5,.5,.5);S.sun.shadow.mapSize.set(2048,2048);S.fl=S.pt('#ffe0b0',0,0,4,9);return S}
const TX=(g,s,y,px,c='#fffaf0',x=540)=>{g.font=`bold ${px}px Poppins, 'DejaVu Sans', sans-serif`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=px*.27;g.strokeStyle='#0d0a14';g.strokeText(s,x,y);g.fillStyle=c;g.fillText(s,x,y)};
const fr=(A,t,t0)=>A.F[Math.max(0,Math.min(A.F.length-1,Math.round((t-t0)*30)))],ramp=(t,a,b,d=.32)=>Math.min(1,Math.max(0,(t-a)/d))*(1-Math.min(1,Math.max(0,(t-b)/d)));
const ORD=[0,1,2,3,4,5,6,7].filter(i=>!W2.includes(i)).sort((a,b)=>AS[b].z-AS[a].z),UN=ORD.map((_,k)=>TM.unm+[0,.3,.55,.75,.92,1.06][k]);
const V=new T.Vector3,CL=[0,2.0,10.6,11.6,1.0,1.0],HI=[0,11.6,11.3,0,0,-.75],LO=[0,2.5,12.4,0,2.25,-1.0];
film([{build,act(S,{t}){
 // light: noon, sunset, moonrise
 const q=ease((t-14.6)/3)+ease((t-33.2)/3),g=S.bgc[1],a=C3(SKY.map(x=>x[0]),q),b=C3(SKY.map(x=>x[1]),q),l=g.createLinearGradient(0,0,0,300);l.addColorStop(0,'#'+a.getHexString());l.addColorStop(1,'#'+b.getHexString());g.fillStyle=l;g.fillRect(0,0,16,512);S.bgt.needsUpdate=true;S.s.fog.color.copy(C3(SKY.map(x=>x[2]),q));
 S.a.color.copy(C3(['#e8f2ff','#ffe6d8','#a9b0ff'],q));S.a.intensity=q<1?lerp(1.5,1.35,q):lerp(1.35,1.45,q-1);S.sun.color.copy(C3(['#fff2cf','#ffcf94','#b9c8ff'],q));S.sun.intensity=q<1?lerp(150,165,q):lerp(165,95,q-1);S.sun.position.set(lerp(-9,-13,Math.min(1,q)),lerp(17,11,Math.min(1,q)),8);S.fl.intensity=q>1?(q-1)*22:0;S.moon.material.opacity=Math.max(0,q-1);S.moon.position.y=lerp(2,8.4,Math.max(0,q-1));
 S.cl.forEach((c,i)=>{c.position.x=[-7,6,1][i]+t*.12;c.visible=q<1.95});
 // the flock
 S.sh.forEach((G,i)=>{let p,y=0;
  if(t<TM.go1)p=i<5?[START[i].x,START[i].z,0,i*1.7,0]:0;else if(t<TM.go2){p=i<5?fr(A1,t,TM.go1)[i]:0;if(i>=5){const k=(t-TM.jump-(i-5)*.38)/.95;if(k>0){const s=SP[i-5],e=Math.min(1,k);p=[lerp(s.sd*6.4,s.x,e),s.z,k<1?-s.sd*1.35*(1-ease((k-.75)/.25)):0,k*5,k<1?1:0];y=e<1?Math.sin(e*Math.PI)*1.75:0}}}
  else if(t<TM.others)p=fr(A2,t,TM.go2)[i];else p=fr(A3,t,TM.others)[i];
  G.visible=!!p;if(!p)return;const mv=Math.min(1,p[4]/1.2);G.position.set(p[0],y+Math.abs(Math.sin(p[3]))*.1*mv,p[1]);G.rotation.y=p[2];G.bd.rotation.z=Math.sin(p[3])*.05*mv;G.bd.scale.y=1+Math.sin(t*3+i*1.9)*.012;
  G.legs.forEach((L,j)=>L.rotation.x=y>0?(j<2?-.9:.9):Math.sin(p[3]+(j==0||j==3?0:Math.PI))*.65*mv);
  let u=0;if(i==W1)u=Math.max(u,ramp(t,1.05,TM.hide1),ramp(t,TM.rev1,TM.back1));if(W2.includes(i))u=Math.max(u,ramp(t,TM.show2+(i==W2[1]?.3:0),TM.hide2),ramp(t,TM.rev2+(i==W2[1]?.25:0),99));const k=ORD.indexOf(i);if(k>=0)u=Math.max(u,ramp(t,UN[k],99));setU(G,u,t,i,Math.max(0,t-(k>=0?UN[k]+.42:TM.others+.5+.25*(i==W2[1]))));
  // heads look up to the viewer when standing; sheep glance at an unmasked wolf
  const st=1-mv;let lk=0;const wv=t<TM.go1?[W1]:t>TM.rev1&&t<TM.back1?[W1]:[];if(wv.length&&u==0&&(t>1.2)&&t<TM.hide1+.2||wv.length&&u==0&&t>TM.rev1){const w=S.sh[wv[0]].position;lk=Math.max(-.75,Math.min(.75,Math.atan2(w.x-p[0],w.z-p[1]+3)))*(.8)}
  const hi=t>4&&t<TM.others+.4?-.5:-.12;G.hd.rotation.set(hi*st+Math.sin(t*2+i)*.03,lk+Math.sin(t*.9+i*2)*.12*st,Math.sin(t*1.3+i)*.05)});
 // camera: low, rises for the game, low again for the end
 const e=ease((t-TM.hide1)/1.5)-ease((t-TM.others)/1.7),w=E2;let c=LO.map((v,i)=>lerp(v,HI[i],e));c[0]+=Math.sin(t*.4)*.15;
 const z1=ease((t-.9)/.5)*(1-ease((t-TM.hide1)/.7));c[2]-=.7*z1;c[0]+=.3*z1;c[3]+=.25*z1;c[4]-=.25*z1;const en=ease((t-TM.unm)/4.5);c[2]-=.5*en;const eb=ease((t-TM.others)/1.7);c[1]+=2.1*eb;c[2]+=.8*eb;c[4]-=.35*eb;
 const zr=ease((t-TM.rev1)/.5)*(1-ease((t-TM.back1+.2)/.7));if(zr>0){c[3]+=E1[W1][0]*.3*zr;c[5]+=(E1[W1][1]+1)*.3*zr;c[1]-=1.6*zr;c[2]-=1.6*zr}S.cam(...c);
 S.over=g=>{const tag=(i,n,on,al,s=1)=>{const o=S.sh[i].position;V.set(o.x,1.55,o.z-.35).project(S.c);const x=(V.x+1)/2*W,y=(1-V.y)/2*H-50;g.save();g.globalAlpha=al;g.translate(x,y);g.scale(s,s);g.beginPath();g.arc(0,0,41,0,7);g.fillStyle=on?'#ffd84a':'#fffaf0';g.fill();g.lineWidth=10;g.strokeStyle='#0d0a14';g.stroke();g.font="bold 54px Poppins, sans-serif";g.textAlign='center';g.textBaseline='middle';g.fillStyle='#0d0a14';g.fillText(n,0,4);g.restore()};
  for(const[a,rv,z,N,ws]of[[TM.end1,TM.rev1,TM.back1-.1,N1,[W1]],[TM.end2,TM.rev2,TM.line-.1,N2,W2]])if(t>a&&t<z){N.forEach((n,i)=>{const on=t>rv&&ws.includes(i),k=(t-a-n*.05)/.25;if(k>0&&!on)tag(i,n,0,t>rv?Math.max(0,1-(t-rv)/.2):1,back(k))});
   if(t<rv){const p=(t-a)/(rv-a),n=Math.ceil((1-p)*3),f=(p*3)%1;if(t>a+1.15||1){const y=1555,w=620;g.fillStyle='#0d0a14';g.beginPath();g.roundRect(540-w/2-12,y-30,w+24,60,30);g.fill();g.fillStyle=n==1?'#ff6b4a':'#ffd84a';g.beginPath();g.roundRect(540-w/2,y-18,Math.max(36,w*(1-p)),36,18);g.fill()}}
   else ws.forEach(i=>{const o=S.sh[i].position;V.set(o.x,1.15,o.z+.35).project(S.c);const x=(V.x+1)/2*W,y=(1-V.y)/2*H,k=out((t-rv)/.4);for(const[lw,c]of[[28,'#0d0a14'],[15,'#ffd84a']]){g.beginPath();g.ellipse(x,y,175*(1+zr*.12),190*(1+zr*.12),-.08,-1.9,-1.9+6.4*k);g.lineWidth=lw;g.lineCap='round';g.strokeStyle=c;g.stroke()}})}
  if(t>TM.go1+.3&&t<TM.end1-.3)TX(g,'FOLLOW THE WOLF',1440,68,'#ffd84a');if(t>TM.go2+.3&&t<TM.end2-.3)TX(g,'FOLLOW BOTH',1440,76,'#ffd84a')}
 }}],{y:1440});
