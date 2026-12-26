import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/addons/geometries/RoundedBoxGeometry.js';
const D=await (await fetch('timing.json')).json(); // {L:[[start,end]..], W:[[w,s,e]..], env:[], dur}
const L=D.L,W=D.W,Wd=+new URLSearchParams(location.search).get('w')||1080,Hd=Wd*16/9;
await document.fonts.load('700 100px Fredoka');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(Wd,Hd,false);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;
const tl=new T.TextureLoader(),tex=async u=>{const t=await tl.loadAsync(u);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const TF=await tex('tex_front.png'),TS=await tex('tex_side.png');
const cam=new T.PerspectiveCamera(50,9/16,.1,400);
const mat=(c,o={})=>new T.MeshLambertMaterial({color:c,...o});
const S=x=>Math.max(0,Math.min(1,x)),ease=x=>{x=S(x);return x*x*(3-2*x)},back=x=>{x=S(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2};
const mix=(a,b,k)=>a+(b-a)*k;
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
function add(p,m,x=0,y=0,z=0){m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
const bx=(p,w,h,d,c,x,y,z,r=.06)=>add(p,new T.Mesh(r?new RB(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)):new T.BoxGeometry(w,h,d),mat(c)),x,y,z);
const cyl=(p,a,b,h,c,x,y,z,n=20)=>add(p,new T.Mesh(new T.CylinderGeometry(a,b,h,n),mat(c)),x,y,z);
const sph=(p,r,c,x,y,z)=>add(p,new T.Mesh(new T.SphereGeometry(r,18,14),mat(c)),x,y,z);
function canv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
function sign(p,w,h,txt,bg,fg,x,y,z,sz=90){const m=add(p,new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshLambertMaterial({map:canv(1024,1024*h/w|0,(g,W,H)=>{g.fillStyle=bg;g.fillRect(0,0,W,H);g.fillStyle=fg;g.textAlign='center';g.textBaseline='middle';g.font=`700 ${sz}px Fredoka`;const a=txt.split('\n');a.forEach((s,i)=>g.fillText(s,W/2,H/2+(i-(a.length-1)/2)*sz*1.1))})})),x,y,z);m.castShadow=false;return m}
// ---- Gesichter
const FC={};
function face(kind,skin,o={}){const k=kind+skin+JSON.stringify(o);if(FC[k])return FC[k];
 return FC[k]=canv(256,256,(g)=>{g.fillStyle=skin;g.fillRect(0,0,256,256);
 const big=kind=='shock'||kind=='shockopen',ey=108;
 for(const x of[80,176]){g.fillStyle='#fff';g.beginPath();g.ellipse(x,ey,big?27:21,big?32:26,0,0,7);g.fill();g.fillStyle='#1c1410';g.beginPath();g.ellipse(x,ey+2,big?9:14,big?10:18,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+5,ey-6,4,0,7);g.fill();
  if(kind=='angry'){g.fillStyle=skin;g.beginPath();const s=x<128?1:-1;g.moveTo(x-30*s,ey-34);g.lineTo(x+30*s,ey-34);g.lineTo(x+30*s,ey+0);g.lineTo(x-30*s,ey-20);g.fill()}
  g.strokeStyle=o.brow||'#2a1a10';g.lineWidth=10;g.lineCap='round';g.beginPath();const s=x<128?1:-1;const u=big?62:46;const a=kind.startsWith('angry')?14:big?-8:0;g.moveTo(x-22*s,ey-u-a+6);g.lineTo(x+22*s,ey-u+a+6);g.stroke()}
 if(o.glass){g.strokeStyle='#222';g.lineWidth=8;g.strokeRect(46,76,68,62);g.strokeRect(142,76,68,62);g.beginPath();g.moveTo(114,100);g.lineTo(142,100);g.stroke()}
 if(o.must){g.fillStyle=o.brow||'#444';g.beginPath();g.ellipse(100,166,34,13,-.2,0,7);g.ellipse(156,166,34,13,.2,0,7);g.fill()}
 if(o.choc){g.fillStyle='#5a2d14';for(const[a,b,r]of[[92,196,17],[164,200,15],[128,214,20],[108,178,9],[178,180,8]]){g.beginPath();g.arc(a,b,r,0,7);g.fill()}}
 const my=198;g.lineWidth=8;g.strokeStyle='#3a1510';g.fillStyle='#5b1520';g.beginPath();
 if(kind.endsWith('open')){g.ellipse(128,my,26,20,0,0,7);g.fill();g.fillStyle='#e8707a';g.beginPath();g.ellipse(128,my+11,15,8,0,0,7);g.fill()}
 else if(kind=='shock'){g.ellipse(128,my,13,17,0,0,7);g.fill()}
 else if(kind=='angry'){g.arc(128,my+24,28,Math.PI*1.2,Math.PI*1.8);g.stroke()}
 else {g.arc(128,my-24,32,Math.PI*.2,Math.PI*.8);g.stroke()}
 })}
function ch(p,o,x=0,y=0,z=0,ry=0){const g=new T.Group();g.position.set(x,y,z);g.rotation.y=ry;p.add(g);
 const sk=o.skin||'#f0c09a',b=new T.Group();g.add(b);
 bx(b,2,2,1,o.shirt,0,3,0,.1);
 if(o.tie){bx(b,.3,1.4,.08,o.tie,0,3.2,.53,.03)}
 if(o.jacket){for(const s of[-1,1])bx(b,.62,2.04,.1,o.jacket,s*.7,3,.5,.03)}
 if(o.star){const m=add(b,new T.Mesh(new T.ShapeGeometry((()=>{const q=new T.Shape();for(let i=0;i<10;i++){const a=Math.PI/2+i*Math.PI/5,z=i%2?.27:.62;q[i?'lineTo':'moveTo'](Math.cos(a)*z,Math.sin(a)*z)}return q})()),mat(o.star)),0,3.1,.52)}
 if(o.sash){const m=bx(b,.35,2.5,.06,o.sash,0,3,.54,.02);m.rotation.z=.72}
 const limb=(w,h,c,px,py,tip)=>{const q=new T.Group();q.position.set(px,py,0);b.add(q);bx(q,w,h,w,c,0,-h/2+.12,0,.12);bx(q,w*1.02,h*.26,w*1.02,tip,0,-h+.32,0,.1);return q};
 g.la=limb(.86,2,o.shirt2||o.shirt,1.46,3.85,sk);g.ra=limb(.86,2,o.shirt2||o.shirt,-1.46,3.85,sk);
 g.ll=limb(.94,2,o.pants||'#2f3f66',.5,1.95,o.shoe||'#e9e9e9');g.rl=limb(.94,2,o.pants||'#2f3f66',-.5,1.95,o.shoe||'#e9e9e9');
 if(o.skirt)bx(b,2.1,1.2,1.4,o.skirt,0,1.6,0,.1);
 const h=new T.Group();h.position.set(0,4.05,0);b.add(h);g.h=h;bx(h,1.6,1.5,1.5,sk,0,.78,0,.2);
 const f=new T.Mesh(new T.PlaneGeometry(1.36,1.36),new T.MeshLambertMaterial());f.position.set(0,.78,.757);h.add(f);
 g.f=k=>{f.material.map=face(k,sk,o.fo||{});f.material.needsUpdate=true};g.f(o.face||'smile');
 const hc=o.hair;if(hc&&o.style!='bun'){bx(h,1.74,.5,1.68,hc,0,1.5,-.04,.15);bx(h,1.74,1,.4,hc,0,1.15,-.68,.12);for(let i=0;i<5;i++){const m=bx(h,.42,.36,.5,hc,-.65+i*.33,1.62,.62,.1);m.rotation.z=(i-2)*.12}}
 if(o.style=='bun'){bx(h,1.76,.55,1.7,hc,0,1.46,-.03,.22);bx(h,1.76,1.1,.5,hc,0,1.05,-.65,.2);sph(h,.55,hc,0,2.1,-.2)}
 if(o.hat){cyl(h,1.25,1.25,.12,o.hat,0,1.6,0);cyl(h,.78,.78,1.2,o.hat,0,2.2,0);cyl(h,.8,.8,.22,'#c22',0,1.78,0)}
 g.b=b;return g}
const walk=(c,t,v=9,a=.8)=>{const s=Math.sin(t*v);c.ll.rotation.x=s*a;c.rl.rotation.x=-s*a;c.la.rotation.x=-s*a;c.ra.rotation.x=s*a;c.b.position.y=Math.abs(Math.cos(t*v))*.15};
const env=t=>D.env[Math.max(0,Math.min(D.env.length-1,Math.round(t*30)))]||0;
const talk=(c,G,k='',calm='smile')=>{const e=env(G);c.f(e>.22?k+'open':(k||calm));c.h.rotation.x=-.12*e;c.h.rotation.z=.07*Math.sin(G*5)};
// ---- Requisiten
function pack(p,w=4.4){const h=w*336/733,d=w*.135,g=new T.Group();const s=mat('#c90f16'),t=new T.MeshLambertMaterial({map:TS}),f=new T.MeshLambertMaterial({map:TF});
 const m=new T.Mesh(new T.BoxGeometry(w,h,d),[s,s,t,t,f,s]);m.castShadow=m.receiveShadow=true;g.add(m);p.add(g);return g}
function bar(p,s=1,bite=0){const g=new T.Group();for(let i=0;i<5;i++)for(let j=0;j<2;j++){if(bite&&i>=5-bite)continue;bx(g,.98,.98,.3,'#7a4420',(i-2)*1,j-.5,0,.05);bx(g,.78,.78,.14,'#8f5328',(i-2)*1,j-.5,.18,.06)}g.scale.setScalar(s);p.add(g);return g}
function nut(p,s=1){const g=new T.Group();const a=sph(g,.5,'#a4622a',0,0,0);a.scale.y=1.12;const b=sph(g,.4,'#d8b083',0,.27,0);b.scale.y=.75;g.scale.setScalar(s);p.add(g);return g}
function base(sky,ground,sun='#fff3d8',si=2.1,hi=1.55,hs='#cfe6ff',hg='#8b7a66'){const s=new T.Scene();s.background=canv(4,512,(g)=>{const q=g.createLinearGradient(0,0,0,512);sky.forEach((c,i)=>q.addColorStop(i/(sky.length-1),c));g.fillStyle=q;g.fillRect(0,0,4,512)});
 hi*=1.3;si*=1.25;s.add(new T.HemisphereLight(hs,hg,hi));const d=new T.DirectionalLight(sun,si);d.position.set(9,18,14);d.castShadow=true;d.shadow.mapSize.set(2048,2048);const q=d.shadow.camera;q.left=q.bottom=-22;q.right=q.top=22;q.far=80;d.shadow.bias=-.0006;d.shadow.normalBias=.04;s.add(d,d.target);s.sun=d;
 if(ground){const m=add(s,new T.Mesh(new T.PlaneGeometry(300,300),mat(ground)));m.rotation.x=-Math.PI/2;m.castShadow=false}return s}
function cloud(s,x,y,z,k=1){for(const[a,b,c,r]of[[0,0,0,2],[2,.3,0,1.6],[-2,.2,0,1.5],[.8,1.1,0,1.5]]){const m=new T.Mesh(new T.SphereGeometry(r*k,14,10),new T.MeshBasicMaterial({color:'#fff'}));m.position.set(x+a*k,y+b*k,z+c);s.add(m)}}
function house(s,x,z,c,ro,ry=0,h=6){const g=new T.Group();g.position.set(x,0,z);g.rotation.y=ry;s.add(g);bx(g,6,h,5,c,0,h/2,0,.05);const r=add(g,new T.Mesh(new T.CylinderGeometry(.01,4.6,2.8,4),mat(ro)),0,h+1.4,0);r.rotation.y=Math.PI/4;bx(g,1.3,2.5,.15,'#6b3f22',0,1.25,2.52,.03);for(const a of[-1.9,1.9])for(let y=h-1.6;y>2.5;y-=2.4){bx(g,1.4,1.3,.12,'#fff',a,y,2.52,.03);bx(g,1.1,1,.14,'#8fd0f5',a,y,2.54,.02)}return g}
function tree(s,x,z,k=1){cyl(s,.3*k,.4*k,2.4*k,'#7a4e2a',x,1.2*k,z);sph(s,1.6*k,'#4cb944',x,3.4*k,z);sph(s,1.2*k,'#5fcf52',x+.7*k,4.3*k,z+.3)}
function town(s){const c=['#ffd36b','#f58a7a','#8fd3c8','#c9a7eb','#ffb46b','#9cc7f5'],r=['#b5432e','#7d3b52','#3f5f8a'];for(let i=0;i<9;i++)house(s,-28+i*7,-17-(i%2)*2,c[i%6],r[i%3],0,i%3?6:8);house(s,-13,-7,c[1],r[2],.9);house(s,13,-7,c[4],r[1],-.9);tree(s,-9,-9);tree(s,9.5,-11,1.2);tree(s,-8,2,.8);cloud(s,-16,26,-40,2);cloud(s,14,31,-45,2.4);cloud(s,2,20,-50,1.4)}
const P={kid:{shirt:'#2f7de0',star:'#ffd52e',hair:'#5a3018',shoe:'#d22'},a:{shirt:'#ffc62e',hair:'#1c1410',skin:'#8a5636'},b:{shirt:'#e24b4b',hair:'#e2a23b'},c:{shirt:'#46b36a',hair:'#3a2415',skin:'#c98d62'},d:{shirt:'#ef7fb2',hair:'#7b3f1c'},e:{shirt:'#7c5cd6',hair:'#17120f',skin:'#6e432b'},
 boss:{shirt:'#f4f4f4',shirt2:'#2d3446',jacket:'#2d3446',tie:'#d22',pants:'#2d3446',hair:'#6b6b70',shoe:'#1c1c1c',fo:{brow:'#55555a',must:1}},
 teach:{shirt:'#7a9a55',tie:'#8a4b22',pants:'#6b5536',hair:'#b5651d',shoe:'#4a2c17',fo:{glass:1}},
 may:{shirt:'#22356b',sash:'#d8232a',pants:'#1c274d',hat:'#20202a',hair:'#ddd',shoe:'#111',fo:{brow:'#ccc',must:1}},
 oma:{shirt:'#b06ad0',shirt2:'#b06ad0',skirt:'#7a3fa0',pants:'#d9b79a',hair:'#e8e6ea',style:'bun',shoe:'#5a3a6a',fo:{brow:'#bbb',glass:1}}};
const choc=o=>({...o,fo:{...(o.fo||{}),choc:1}});
const look=(x,y,z,a,b,c,f=50)=>{cam.fov=f;cam.position.set(x,y,z);cam.lookAt(a,b,c);cam.updateProjectionMatrix()};
const sky=['#1f7fe0','#6fc0ff','#d6f0ff'];
function holdBar(c,bite,s=.36){const q=bar(c.ra,s,bite);q.position.set(0,-1.75,.55);q.rotation.set(0,0,0);return q}
function room(wall,floor){const s=base([wall,wall],floor,'#fff0d0',1.5,1.7,'#fff','#b09a80');bx(s,40,24,.5,wall,0,12,-8,0);return s}
// ---- Szenen: je [Start, build -> update(t,dur,G)]
const SC=[
[L[0][0]-9,()=>{const s=base(sky,'#6cc24a');town(s);const m=add(s,new T.Mesh(new T.CircleGeometry(12,40),mat('#d9cdb8')),0,.02,0);m.rotation.x=-Math.PI/2;m.castShadow=false;
 const p=pack(s,14.5);const C=[];const K=['a','b','c','d','e','kid','b','d','a'];K.forEach((k,i)=>{const c=ch(s,{...P[k],face:'shockopen'},-6+i*1.6,0,2+(i%3)*2.4);C.push(c)});
 const dust=[];for(let i=0;i<26;i++){const d=sph(s,.7,'#efe6d4',0,-3,0);d.castShadow=false;dust.push(d)}
 return(t,d)=>{const k=S((t+.3)/.55),y=mix(22,8.2,k*k),im=t-.25;p.position.set(0,y+(im>0?Math.abs(Math.sin(im*11))*Math.exp(-im*5)*1.4:0),-3);p.rotation.set(.05,Math.sin(t*1.2)*.05,(1-k)*.35+(im>0?Math.sin(im*16)*.05*Math.exp(-im*3):0));
 C.forEach((c,i)=>{const dir=i%2?1:-1;walk(c,t+i,13,1);c.la.rotation.x=c.ra.rotation.x=Math.PI+Math.sin(t*16+i)*.4;c.rotation.y=dir*1.0;c.position.x=(i-4)*1.7+dir*t*1.2;c.position.z=1+(i%3)*2+t*1.1});
 dust.forEach((q,i)=>{const a=i/26*6.28,r=im>0?4+9*ease(im*1.3):0;q.position.set(Math.cos(a)*r*1.2,im>0?.5+im*1.1:-3,-3+Math.sin(a)*r*.7);q.scale.setScalar(im>0?Math.max(.01,1.5-im*1.5):.01)});
 const sh=im>0?Math.exp(-im*5)*.6:0;look(Math.sin(t*70)*sh-1+t*.5,4.4+Math.cos(t*83)*sh,29-t*1.2,0,6.6,0,54)}}],
[L[1][0],()=>{const s=base(['#c81018','#ff4a3a'],null,'#ffe9c8',2.2,1.6,'#fff','#a55');const ra=new T.Group();s.add(ra);for(let i=0;i<14;i++){const g=new T.Shape();g.moveTo(0,0);g.lineTo(60,-6);g.lineTo(60,6);const m=new T.Mesh(new T.ShapeGeometry(g),new T.MeshBasicMaterial({color:'#e9232a'}));m.rotation.z=i/14*6.283;ra.add(m)}ra.position.set(0,4.6,-12);
 const c=ch(s,P.kid),c2=ch(s,{...choc(P.kid)});c2.visible=false;const b=bar(s,.42),b2=bar(s,.42,1);const cr=[];for(let i=0;i<22;i++)cr.push([bx(s,.13,.13,.13,i%2?'#7a4420':'#c89058',0,-9,0,.02),rnd()*6.28,rnd()*2+1.2,rnd()*3]);
 const bt=(W.find(w=>/reinbei/i.test(w[0]))||[0,L[1][0]+.8])[1]-L[1][0]+.12;
 return(t,d,G)=>{ra.rotation.z=t*.35;const k=ease(t/bt),af=t>bt;c.visible=!af;c2.visible=af;b.visible=!af;b2.visible=af;c.f('open');const u=t-bt;
 for(const q of[c,c2]){q.ra.rotation.set(-1.75-.35*k,0,.32)}b.position.set(mix(-2.6,-.92,k),mix(3.4,4.48,k),1.75);b.rotation.set(-.1,-.25,.1);b2.position.set(-.92-S(u*2)*.5,4.48-S(u*2)*.5,1.75);b2.rotation.copy(b.rotation);
 if(af){c2.f(u<.55?'smile':'shock');c2.h.rotation.z=u<.55?Math.sin(u*28)*.05:0;c2.h.scale.setScalar(u>.55?1+.12*Math.exp(-(u-.55)*5):1)}
 cr.forEach(([m,a,v,w])=>{if(af){m.position.set(.1+Math.cos(a)*v*u,4.5+w*u-5*u*u,1.9+Math.sin(a)*v*u*.6);m.rotation.set(a+u*8,u*6,0)}});
 look(.9-t*.25,4.9,mix(7.4,5.4,ease(t/d)),0,4.35,0,50)}}],
[L[2][0],()=>{const s=room('#e9d9bb','#a9713f');bx(s,7,.3,3,'#7a4a26',0,2.5,1.4,.08);bx(s,6.6,2.4,.3,'#8b5630',0,1.2,2.6,.05);sign(s,3,.8,'DER CHEF','#c9a227','#2a1a08',0,1.4,2.78,190);bx(s,5,6,.2,'#fff',-4.5,8.4,-7.6,.05);bx(s,4.5,5.5,.22,'#8fd0f5',-4.5,8.4,-7.55,.03);sign(s,3,3.4,'UMSATZ\n↗','#fff','#d22',3.4,9.6,-7.6,210);pack(s,2).position.set(2.1,3.12,1.6);
 const c=ch(s,choc(P.boss),0,.9,0);const b=holdBar(c,1);bx(s,2.6,5,.6,'#33241a',0,3.2,-1.2,.2);return(t,d)=>{const k=ease(t/.5);c.ra.rotation.x=-1.1-.72*k;c.ra.rotation.z=.5*k;c.f(t>.7?'shock':'open');c.h.rotation.z=t>.6?Math.sin(t*26)*.04:0;look(-3+t*1.2,5.6,13-t*1.5,0,4.6,0,46)}}],
[L[3][0],()=>{const s=room('#e9d9bb','#a9713f');const c=ch(s,choc(P.boss),0,.9,0);bx(s,2.8,5.4,.6,'#33241a',0,3.6,-1.2,.2);bx(s,8,.3,3,'#7a4a26',0,2.5,1.6,.08);sign(s,2.8,3,'UMSATZ\n↗','#fff','#d22',1.7,11,-7.6,210);const A=ch(s,{...P.d,face:'shock'},-3.1,.6,-3.4,.4),B=ch(s,{...P.a,face:'shock'},3.1,.6,-3.4,-.4);
 return(t,d,G)=>{talk(c,G);c.la.rotation.set(-.9,0,.7+.15*Math.sin(t*6));c.ra.rotation.set(-.9,0,-.7-.15*Math.sin(t*6));A.h.scale.setScalar(1+.1*Math.exp(-Math.abs(t-1.2)*4));look(.8-t*.3,5.9,9.2-t*.7,0,5.5,0,46)}}],
[L[4][0],()=>{const s=room('#bfe0d2','#c79a63');bx(s,11,6,.3,'#8a5a30',0,7.2,-7.6,.05);sign(s,10.4,5.4,'HEUTE:\nTESTS ZURÜCK','#1f5a3c','#fff',0,7.2,-7.4,130);const c=ch(s,P.teach,-5,0,-3,1);bar(c.ra,.34,1).position.set(0,-1.8,.5);const K=[];['kid','d','a','c'].forEach((k,i)=>{const q=ch(s,P[k],[-4.7,-2.2,2.2,4.7][i],-1.9,4.4,Math.PI);K.push(q);bx(s,2.3,.2,1.4,'#d9a765',[-4.7,-2.2,2.2,4.7][i],1,2.6,.05)});
 return(t,d)=>{const k=ease(t/.5);c.position.x=mix(-6,0,k);c.rotation.y=k<.98?1.3:0;if(k<.98)walk(c,t,12);else{c.ll.rotation.x=c.rl.rotation.x=0}c.ra.rotation.x=-1.6;c.f(t>.6?"shock":"smile");look(0,6.2,15.5-t,0,4.8,-2,48)}}],
[L[5][0],()=>{const s=room('#bfe0d2','#c79a63');sign(s,7.6,4,'HEUTE:\nTESTS ZURÜCK','#1f5a3c','#fff',0,9.6,-7.4,125);const c=ch(s,choc(P.teach),0,0,-3);const K=[];['a','kid'].forEach((k,i)=>{K.push(ch(s,P[k],-2.1+i*4.2,-2.9,2.2,Math.PI))});const con=[];for(let i=0;i<50;i++){const m=bx(s,.22,.3,.04,['#ff4','#f44','#4cf','#6e6','#f7c'][i%5],0,-9,0,0);con.push([m,rnd()*10-5,rnd()*4,rnd()*5-2])}
 return(t,d,G)=>{talk(c,G);c.la.rotation.set(-.6,0,1.1+.2*Math.sin(t*7));c.ra.rotation.set(-.6,0,-1.1-.2*Math.sin(t*7));const u=t-d*.55;K.forEach((q,i)=>{const j=u>0?Math.abs(Math.sin(u*9+i)):0;q.position.y=-2.9+j*.9;q.la.rotation.x=q.ra.rotation.x=u>0?Math.PI-.2:0});con.forEach(([m,x,y,z],i)=>{if(u>0){m.position.set(x,10+y-u*6,z);m.rotation.set(u*7+i,u*5,i)}});look(-.8+t*.35,5.4,9.6-t*.5,0,4.6,-3,48)}}],
[L[6][0],()=>{const s=base(sky,'#cfc4b2');town(s);bx(s,14,10,4,'#f3efe6',0,5,-7,.05);for(let i=0;i<5;i++)cyl(s,.55,.6,9,'#fff',-5+i*2.5,4.5,-4.2);bx(s,15,1.6,5.4,'#e2dccd',0,9.6,-6,.05);sign(s,8,1,'RATHAUS','#e2dccd','#7a1016',0,9.7,-3.25,120);bx(s,5,1,4,'#b3232a',0,.5,0,.05);const c=ch(s,P.may,0,1,0);bx(s,2.4,2.6,1,'#7a4a26',0,2.3,1.4,.06);cyl(s,.05,.05,1,'#222',0,4,1.5);sph(s,.18,'#222',0,4.5,1.5);bar(c.ra,.34,1).position.set(0,-1.8,.5);
 const tv=new T.Group();s.add(tv);tv.position.set(2.7,3,7.4);tv.rotation.y=.4;bx(tv,1.6,1.4,2.2,'#2a2a30',0,0,0);cyl(tv,.5,.5,.7,'#111',0,0,-1.3).rotation.x=Math.PI/2;sph(tv,.14,'#f22',.6,.8,.9);['b','e'].forEach((k,i)=>ch(s,P[k],-4.4+i*1.9,-1.4,6.4,Math.PI));
 return(t,d)=>{c.ra.rotation.x=-1.1-ease((t-.6)/.5)*.72;c.ra.rotation.z=.5*ease((t-.6)/.5);c.la.rotation.x=-1.6+Math.sin(t*8)*.2;c.f(t>1.3?'shock':'open');look(-1.5+t*.6,5.6,19-t*1.5,0,5.8,0,48)}}],
[L[7][0],()=>{const s=base(sky,'#cfc4b2');bx(s,30,16,4,'#f3efe6',0,8,-7,.05);for(let i=0;i<7;i++)cyl(s,.6,.65,16,'#fff',-7.5+i*2.5,8,-4.2);const c=ch(s,choc(P.may),0,1,0);bx(s,2.6,2.6,1,'#7a4a26',0,2.2,1.5,.06);for(const x of[-.35,0,.35]){cyl(s,.05,.05,.8,'#222',x,3.8,1.6);sph(s,.17,['#d22','#222','#27c'][Math.round(x*3)+1],x,4.25,1.6)}
 return(t,d,G)=>{talk(c,G,'shock');c.la.rotation.set(-.5,0,1.3+.25*Math.sin(t*9));c.ra.rotation.set(-.5,0,-1.3-.25*Math.sin(t*9));look(.6*Math.sin(t),6,9.5-t*.8,0,5.7,0,46)}}],
[L[8][0],()=>{const s=base(sky,'#cfc4b2');town(s);const G=[];for(let r=0;r<4;r++)for(let i=0;i<4-r;i++){const p=pack(s,3.6);p.position.set((i-(3-r)/2)*3.75,.86+r*1.67,0);G.push(p)}const v=new T.Group();s.add(v);const m=add(v,new T.Mesh(new T.TorusGeometry(3.2,.42,12,40),mat('#e0141c')));const q=bx(v,6.2,.8,.5,'#e0141c',0,0,0,.05);q.rotation.z=-.78;const A=ch(s,{...P.may,face:'angry'},-3.5,0,3.6,.35),B=ch(s,{...P.boss,face:'angry'},3.5,0,3.6,-.35);
 return(t,d)=>{const k=back((t-.9)/.35);v.visible=t>.9;v.position.set(0,3.6,2.4);v.scale.setScalar(Math.max(.01,k));v.rotation.z=(1-k)*2;A.la.rotation.x=-1.5+Math.sin(t*10)*.2;B.ra.rotation.x=-1.5+Math.sin(t*10)*.2;look(1-t*.4,4.8,20-t,0,4.6,0,48)}}],
['oma',()=>{const s=base(['#3a1c5a','#e0523a','#ffb347'],'#b98a66','#ffb070',2.4,1.0,'#ffd0a0','#6a3a50');for(const x of[-1,1])for(let i=0;i<6;i++)house(s,x*9,-i*8,['#c98b6b','#b87a8a','#d9a56b'][i%3],'#5a2a3a',-x*1.57,7);const su=new T.Mesh(new T.CircleGeometry(7,40),new T.MeshBasicMaterial({color:'#ffe08a'}));su.position.set(0,7,-80);s.add(su);s.sun.position.set(4,12,10);const c=ch(s,{...P.oma,face:'angry'});const st=cyl(c.la,.09,.09,3.4,'#4a2a16',0,-2.3,.6);
 return(t,d)=>{walk(c,t,7,.45);c.position.z=-7+t*4.2;c.la.rotation.x*=.5;look(0,1.2,8.5,0,3.6+t*.3,-4+t*2,48);cam.position.x=Math.sin(t*44)*.05*(Math.abs(Math.sin(t*7))>.9?1:0)}}],
[L[9][0],()=>{const s=base(['#3a1c5a','#e0523a','#ffb347'],'#b98a66','#ffc890',2.1,1.5,'#ffd8b0','#7a4a50');for(const x of[-1,1])for(let i=0;i<4;i++)house(s,x*9,-6-i*8,['#c98b6b','#b87a8a','#d9a56b'][i%3],'#5a2a3a',-x*1.57,7);const c=ch(s,P.oma);const p=pack(s,4.3);
 return(t,d,G)=>{talk(c,G,'angry','angry');const w=Math.sin(t*14)*.05;c.ra.rotation.set(-2.95,0,-.08+w);c.la.rotation.set(-2.95,0,.08+w);p.position.set(-w*3,7.45,.5);p.rotation.set(.08,0,w);look(.5-t*.2,4.8,12.2-t*1.3,0,5.4,0,46)}}],
['stille',()=>{const s=base(['#3a1c5a','#e0523a','#ffb347'],'#b98a66','#ffc890',2.2,1.6,'#ffd8b0','#7a4a50');for(let i=0;i<6;i++)house(s,-20+i*8,-12,['#c98b6b','#b87a8a','#d9a56b'][i%3],'#5a2a3a',0,7);const C=[];['boss','may','teach','a','kid','d','e','c','b'].forEach((k,i)=>{const r=i<3?1:i<6?2:3;const n=i%3;C.push(ch(s,{...choc(P[k])},(n-1)*2.9+(r==2?.5:0),r==1?-.0:(r-1)*1.1,2-(r-1)*2.4))});const T0=L[10][0]-tStille;
 return(t,d)=>{const u=t-T0;C.forEach((c,i)=>{c.f(u>0?'open':'shock');c.h.rotation.y=u>0?0:Math.sin(t*3+i*1.9)*.55;c.ra.rotation.x=-Math.PI*back(u/.22+.0)*(u>0?1:0);c.b.position.y=u>0?Math.abs(Math.sin(u*9))*.35*Math.exp(-u*1.5):0});look(0,5.2,u>0?18.5:20.2-t*.5,0,4.6,0,50)}}],
[L[11][0],()=>{const s=base(['#c81018','#ff5a3c'],null,'#fff',2.0,1.8,'#fff','#c66');rays(s);const p=pack(s,6.6);const b=bar(s,.85);const N=[];for(let i=0;i<26;i++){const n=nut(s,.5+rnd()*.5);N.push([n,rnd()*11-5.5,rnd()*20,rnd()*6-5.5,rnd()*6])}
 return(t,d)=>{const k=back(t/.4);p.scale.setScalar(Math.max(.01,k));p.position.set(0,1.7,0);p.rotation.set(.04,Math.sin(t*1.8)*.32,Math.sin(t*1.3)*.03);const q=back((t-.35)/.4);b.visible=t>.35;b.scale.setScalar(Math.max(.01,.95*q));b.position.set(.1,-5.1,1);b.rotation.set(-.5,Math.sin(t*1.5)*.3-.15,.12);N.forEach(([n,x,y,z,r])=>{n.position.set(x,((y-t*4.5+100)%20)-10,z-2);n.rotation.set(r+t*2,r,t*1.5)});s.r.rotation.z=t*.25;look(0,0,17-t*.5,0,-.9,0,46)}}],
[L[12][0],()=>{const s=base(sky,'#6cc24a');town(s);const p=pack(s,8);const C=[];['kid','oma','teach','boss','may','d'].forEach((k,i)=>C.push(ch(s,choc(P[k]),-5.6+i*2.25,0,i%2?1.6:3.2)));
 return(t,d)=>{p.position.set(0,8.2+Math.sin(t*3)*.2,-1);p.rotation.set(.02,Math.sin(t*1.7)*.2,Math.sin(t*2)*.03);C.forEach((c,i)=>{c.h.rotation.x=Math.max(0,Math.sin(t*9+i*.4))*.3;c.la.rotation.x=0;c.ra.rotation.set(-2.2,0,.2+Math.sin(t*8+i)*.1);c.f(Math.sin(t*7+i)>0?'open':'smile')});look(1-t*.5,5.2,20.5-t*.8,0,5.6,0,48)}}],
[L[13][0],()=>{const s=base(['#c81018','#ff5a3c'],null,'#fff',2.0,1.8,'#fff','#c66');rays(s);const p=pack(s,7);const A=ch(s,choc(P.kid),-2.3,-6.6,-1,.2),B=ch(s,choc(P.oma),2.3,-6.6,-1,-.2);
 return(t,d)=>{const k=back(t/.35);p.scale.setScalar(Math.max(.01,k)*(1+.025*Math.sin(t*9)));p.position.set(0,2.4,1);p.rotation.set(0,Math.sin(t*2)*.16,Math.sin(t*3)*.03);A.ra.rotation.set(0,0,0);for(const q of[A,B]){q.b.position.y=Math.abs(Math.sin(t*7))*.35;q.f('open')}A.la.rotation.x=B.ra.rotation.x=0;A.ra.rotation.z=-2.6+Math.sin(t*12)*.3;B.la.rotation.z=2.6+Math.sin(t*12)*.3;s.r.rotation.z=t*.25;look(0,0,17,0,-.6,0,46)}}]];
function rays(s){const r=new T.Group();for(let i=0;i<12;i++){const g=new T.Shape();g.moveTo(0,0);g.lineTo(60,-7);g.lineTo(60,7);const m=new T.Mesh(new T.ShapeGeometry(g),new T.MeshBasicMaterial({color:'#e62028'}));m.rotation.z=i/12*6.283;r.add(m)}r.position.set(0,1,-14);s.add(r);s.r=r}
var tStille=L[9][1]+.12;const wo=W.find(w=>w[1]>L[8][0]&&/^doch/i.test(w[0]));SC.forEach(a=>{if(a[0]=='oma')a[0]=wo?wo[1]:L[8][0]+2.4;if(a[0]=='stille')a[0]=tStille});SC[0][0]=0;
// kleine Vorlaufzeit pro Schnitt
for(let i=1;i<SC.length;i++)if(SC[i][0]!=tStille)SC[i][0]-=.06;
window.cuts=SC.map(a=>a[0]);
const out=document.createElement('canvas');out.width=Wd;out.height=Hd;document.body.append(out);const g=out.getContext('2d');
const U=Wd/1080;
function txt(s,x,y,sz,c,k=1,lw=.2){g.save();g.translate(x*U,y*U);g.scale(k*U,k*U);g.font=`700 ${sz}px Fredoka`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';const w=g.measureText(s).width;if(w>960)g.scale(960/w,960/w);g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=14*U;g.shadowOffsetY=7*U;g.strokeStyle='#0b0b0b';g.lineWidth=sz*lw;g.strokeText(s,0,0);g.shadowColor='transparent';g.fillStyle=c;g.fillText(s,0,0);g.restore()}
let ci=-1,cu,cs;
window.frame=n=>{const G=n/30;let i=SC.length-1;while(i&&SC[i][0]>G)i--;
 if(i!=ci){ci=i;seed=7+i*99;const f=SC[i][1]();cu=f;}
 const t0=SC[i][0],d=(SC[i+1]?SC[i+1][0]:D.dur)-t0;const keep=cur;cu(G-t0,d,G);R.render(cur.s,cam);g.drawImage(R.domElement,0,0,Wd,Hd);
 const v=G-t0;if(v<.07&&i){g.fillStyle=`rgba(255,255,255,${.35*(1-v/.07)})`;g.fillRect(0,0,Wd,Hd)}
 const wi=W.findLastIndex(w=>w[1]-.03<=G);if(wi>=0){const w=W[wi],nx=W[wi+1];if(G<Math.max(w[2]+.15,Math.min(nx?nx[1]:1e9,w[2]+.35))){const k=.55+.45*back((G-w[1]+.03)/.13);const hot=/chaos|lügen|nichts|verloren|ahnung|oma|war.s!|schokoellsen|gelogen|shop/i.test(w[0]);txt(w[0].replace(/[.,:]$/,''),540,1310,hot?138:112,hot&&!/oma/i.test(w[0])?'#ffe81f':'#e6ff2a',k)}}
 if(i==6||i==7){g.save();g.scale(U,U);g.fillStyle='#e0141c';g.beginPath();g.roundRect(70,250,210,84,16);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(112,292,(G%1<.55)?15:9,0,7);g.fill();g.font='700 54px Fredoka';g.textBaseline='middle';g.fillText('LIVE',140,295);g.restore()}
 if(i==SC.length-1){const y=1475+Math.abs(Math.sin(G*6))*28;g.save();g.translate(540*U,y*U);g.scale(U,U);g.beginPath();g.moveTo(-34,-50);g.lineTo(34,-50);g.lineTo(34,0);g.lineTo(78,0);g.lineTo(0,80);g.lineTo(-78,0);g.lineTo(-34,0);g.closePath();g.lineJoin='round';g.lineWidth=24;g.strokeStyle='#0b0b0b';g.stroke();g.fillStyle='#e6ff2a';g.fill();g.restore()}
 g.save();g.scale(U,U);g.font='600 38px Fredoka';g.fillStyle='rgba(255,255,255,.85)';g.shadowColor='#000';g.shadowBlur=6;g.fillText('Werbung',60,190);g.restore();
};
// aktuelle Szene merken
const _b=T.Scene;var cur={s:null};
SC.forEach(a=>{const f=a[1];a[1]=()=>{hold=null;const u=f();cur.s=hold;return u}});
var hold=null;const oa=T.Object3D.prototype.add;T.Object3D.prototype.add=function(...x){if(this.isScene)hold=this;return oa.apply(this,x)};
window.grab=q=>out.toDataURL('image/jpeg',q);window.ready=1;
