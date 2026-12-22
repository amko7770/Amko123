# Krimi-Stil: im Videoordner aufrufen: python3 ../krimi/build.py <sekunden>
# Braucht dort: sc.js (Szenen, erste Zeile CFG), words.json (Wortzeiten), optional Fotos ph/*.jpg (1080x1920)
# CFG-Woerter: erstes Vorkommen; 'wort@12' = erstes Vorkommen ab Sekunde 12
import json,re,sys,base64,glob,os
END=float(sys.argv[1]);W=json.load(open('words.json'));N=[re.sub(r'\W','',w[0].lower()) for w in W]
PH={os.path.basename(p)[:-4]:'data:image/'+('png' if p.endswith('png') else 'jpeg')+';base64,'+base64.b64encode(open(p,'rb').read()).decode() for p in glob.glob('ph/*.jpg')+glob.glob('ph/*.png')}
def f(p,fr=0):
    q=p.split();return next(W[i][1] for i in range(len(N)) if W[i][1]>=fr-.01 and N[i:i+len(q)]==q)
D=os.path.dirname(os.path.abspath(__file__));sc=open('sc.js').read();C=json.loads(re.search(r'CFG (.*?) \*/',sc)[1]);src=open(D+'/lib.js').read()+sc
def F(x):
    w,_,t=x.partition('@');return f(w,float(t or 0))
keys=re.findall(r"^\['([^']+)',",src,re.M);st=[];x=0
for p in keys:x=f(p,x);st.append(x)
CUT=C['cut']
HIT=[F(x) for x in C['hit']]
open('page.html','w').write('''<!DOCTYPE html><meta charset=utf-8><style>*{margin:0}body{background:#000}svg{display:block;font-family:Inter}</style><svg id=v width=1080 height=1920 viewBox="0 0 1080 1920"></svg><script>
const v=document.getElementById('v'),PH='''+json.dumps(PH)+';\n'+src+f'''
const WT={json.dumps([[n,w[1]] for n,w in zip(N,W)],ensure_ascii=False)},END={END},ST0={json.dumps(st)},HIT={json.dumps(HIT)},CUT={json.dumps(sorted(st[1:]+[F(c) for c in CUT]))};
'''+'''const find=(p,from)=>{const q=p.split(' ');for(let i=0;i<WT.length;i++)if(WT[i][1]>=from-.01&&q.every((x,j)=>WT[i+j]&&WT[i+j][0]==x))return WT[i][1];throw Error('Wort fehlt: '+p)};
const DEF=`<defs><linearGradient id=dk1 x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#060506" stop-opacity=.55 /><stop offset=.3 stop-color="#060506" stop-opacity=.08 /><stop offset=.55 stop-color="#060506" stop-opacity=.3 /><stop offset=.8 stop-color="#060506" stop-opacity=.86 /><stop offset=1 stop-color="#060506" stop-opacity=.97 /></linearGradient><linearGradient id=dk2 x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#060506" stop-opacity=.85 /><stop offset=.38 stop-color="#060506" stop-opacity=.35 /><stop offset=.6 stop-color="#060506" stop-opacity=.12 /><stop offset=1 stop-color="#060506" stop-opacity=.94 /></linearGradient><radialGradient id=rd cx=.5 cy=.45 r=.75><stop offset=0 stop-color="#ff2b24"/><stop offset=.6 stop-color="#e01b17"/><stop offset=1 stop-color="#9d0d0c"/></radialGradient><radialGradient id=bk cx=.5 cy=.5 r=.8><stop offset=0 stop-color="#1c191a"/><stop offset=1 stop-color="#070607"/></radialGradient><radialGradient id=sun><stop offset=0 stop-color="#ff4a30"/><stop offset=.35 stop-color="#d3201a" stop-opacity=.85 /><stop offset=1 stop-color="#3a0a0a" stop-opacity=0 /></radialGradient><radialGradient id=gl><stop offset=0 stop-color="#ff1a14" stop-opacity=.6 /><stop offset=1 stop-color="#ff1a14" stop-opacity=0 /></radialGradient><radialGradient id=vg cx=.5 cy=.5 r=.78><stop offset=.55 stop-color="#000" stop-opacity=0 /><stop offset=1 stop-color="#000" stop-opacity=.62 /></radialGradient><filter id=gr x=0 y=0 width=1 height=1><feTurbulence type=fractalNoise baseFrequency=.9 numOctaves=1 seed=SEED /><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 .9 0 0 0 -.42"/></filter></defs>`;
const cam=t=>1+HIT.reduce((a,h)=>t>=h-.03?Math.max(a,.07*Math.exp(-(t-h+.03)*6)):a,0),shk=t=>HIT.reduce((a,h)=>a+(t>=h&&t<h+.35?Math.sin(t*97)*15*(1-(t-h)/.35):0),0);
const dust=t=>[...Array(26)].map((_,i)=>`<circle cx=${(rnd(i)*1080+Math.sin(t*.7+i)*30).toFixed(1)} cy=${((rnd(i+40)*1960-t*(18+rnd(i+80)*30))%1960+1960)%1960} r=${1.5+rnd(i+5)*2.5} fill="#fff" opacity=${.12+rnd(i+3)*.3} />`).join('');
function draw(t){ID=0;let i=0;while(i<ST0.length-1&&t>=ST0[i+1]-.06)i++;const s0=i?ST0[i]-.06:0,a=w=>find(w,ST0[i])-s0;
const c=CUT.filter(x=>t>=x-.08).pop(),fl=c===undefined?0:cl(1-(t-c+.08)/.12);
v.innerHTML=DEF.replace('SEED',Math.floor(t*15)%7+1)+`<g transform="translate(${540+shk(t)} ${960+shk(t+2)*.8}) scale(${cam(t)*(1+fl*.05)}) translate(-540 -960)">${SCW[i][1](t-s0,a)}</g>`+dust(t)+`<rect width=1080 height=1920 fill="url(#vg)"/><rect width=1080 height=1920 filter="url(#gr)" opacity=.13 />`+(fl>0?`<rect width=1080 height=1920 fill="#fff" opacity=${fl*.32} />`:'')+`<rect y=0 width=${1080*t/END} height=9 fill="${R}"/>`}
</script>''')
r=open(D+'/r.js').read().replace("document.fonts.load('50px Bebas')","document.fonts.load('900 50px Inter')")
r=re.sub(r'Array\(\d+\)',f'Array({round(END*30)})',r)
nx=st[1:]+[END];T=[.05,1.2]+[round(q-.15,2) for q in nx]+[round(F(c)-.12,2) for c in CUT]
r=re.sub(r"mode=='test'\?\[[^\]]*\]",f"mode=='test'?{T}",r);open('r.js','w').write(r)
h='''import numpy as np,wave
sr=48000;N=int(%s*sr);a=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x):
    i=int(max(0,t)*sr);x=x[:N-i];a[i:i+len(x)]+=x
def whoosh(t):
    n=int(.35*sr);x=np.convolve(rng.normal(size=n),np.ones(24)/24,'same');add(t-.2,x*np.sin(np.linspace(0,np.pi,n))**2*.4)
def boom(t,v=.6):
    u=np.arange(int(.5*sr))/sr;add(t,v*np.sin(2*np.pi*(38*u+4*(1-np.exp(-u*25))))*np.exp(-u*8)+.12*rng.normal(size=len(u))*np.exp(-u*60))
def tick(t,v=.12):
    u=np.arange(int(.02*sr))/sr;add(t,v*np.sin(2*np.pi*2600*u)*np.exp(-u*300))
def riser(t,d):
    u=np.arange(int(d*sr))/sr;add(t,(.13*np.sin(2*np.pi*(60*u+70*u*u/d))+.05*rng.normal(size=len(u)))*(u/d)**2)
'''%END
h+=f'for t in {sorted(st[1:]+[F(c) for c in CUT])}:whoosh(t)\nfor t in {HIT}:boom(t)\n'
for w,n,d,o in C['tick']:h+=f'for i in range({n}):tick({F(w)+o}+i*{d},.1)\n'
for p,q in C['rise']:h+=f'riser({F(p)},{F(q)-F(p)})\n'
h+='''w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
'''
open('sfx.py','w').write(h);print(len(st),'Szenen',len(T),'Testbilder')
