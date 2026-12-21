import numpy as np,subprocess,json,re,difflib,wave
def rd(f,r=24000): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(r),'-f','s16le','-'],capture_output=True).stdout,dtype=np.int16).astype(np.float32)/32768
out=[]
for i in range(11):
    a=rd(f'../qwen/s_{i:02d}.wav');n=480
    e=np.array([np.sqrt((a[j:j+n]**2).mean()) for j in range(0,len(a)-n,n)]);k=np.where(e>.012)[0]
    a=a[max(0,k[0]*n-960):(k[-1]+1)*n+1900].copy();a*=.09/np.sqrt((a**2).mean());f=240;a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f)
    wave_=(a*32767*.9).clip(-32767,32767).astype(np.int16).tobytes()
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar','24000','-ac','1','-i','-','-af','atempo=0.96','-f','s16le','-'],input=wave_,capture_output=True).stdout,dtype=np.int16).astype(np.float32)/32768
    out+=[a,np.zeros(int(24000*.36),np.float32)]
v=np.clip(np.concatenate(out[:-1]),-.98,.98);w=wave.open('voice.wav','wb');w.setparams((1,2,24000,0,'NONE',''));w.writeframes((v*32767).astype(np.int16).tobytes());w.close()
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
def ws(f):
    s,_=M.transcribe(rd(f,16000),language='de',beam_size=1,word_timestamps=True);return [(re.sub(r'\W','',x.word.lower()),x.start) for q in s for x in q.words]
A,B=ws('../dassler/voice.mp3'),ws('voice.wav')
p=[(0.,0.)]
for b in difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in B],autojunk=False).get_matching_blocks():
    for i in range(b.size):
        n,o=B[b.b+i][1],A[b.a+i][1]
        if n>p[-1][0]+.35 and o>p[-1][1]+.2:p.append((round(n,3),round(o,3)))
D=len(v)/24000;END=round(np.ceil((max(D+1.6,61.4))*30/4)*4/30,3);p.append((END,65.6))
open('END','w').write(str(END));print('dur',round(D,2),'END',END,'frames',round(END*30),'anchors',len(p),'max gap',max(b[0]-a[0] for a,b in zip(p,p[1:])))
L=json.load(open('../qwen/lines.json'));SW=[]
for li,l in enumerate(L):
    l=l.replace('Neunzehnhundertsechsunddreißig','1936').replace('Neunzehnhundertachtundvierzig','1948')
    for q in l.split():SW.append([q,li])
n=[re.sub(r'\W','',q[0].lower()) for q in SW];st=[None]*len(n)
for b in difflib.SequenceMatcher(None,n,[x[0] for x in B],autojunk=False).get_matching_blocks():
    for i in range(b.size):st[b.a+i]=B[b.b+i][1]
k=[i for i in range(len(st)) if st[i] is not None];st=np.interp(range(len(st)),k,[st[i] for i in k])
print('unmatched',[SW[i][0] for i in range(len(n)) if i not in k])
G=[];c=[]
for i,(q,li) in enumerate(SW):
    c.append([q,round(float(st[i]),2)])
    if i+1==len(SW) or SW[i+1][1]!=li or q[-1] in '.,?!:' or len(c)==4 or sum(len(x[0])+1 for x in c)+len(SW[i+1][0])>22:G.append(c);c=[]
s=open('page.html').read();s=s.replace('function draw(t)','const WARP='+json.dumps(p)+''';
const wt=n=>{for(let i=1;i<WARP.length;i++)if(n<=WARP[i][0]){const [a,b]=WARP[i-1],[c,d]=WARP[i];return b+(n-a)/(c-a)*(d-b)}return 65.59};
const SUB='''+json.dumps(G,ensure_ascii=False)+''';
const subt=n=>{let i=-1;while(i<SUB.length-1&&n>=SUB[i+1][0][1]-.06)i++;if(i<0)i=0;const c=SUB[i],nx=i<SUB.length-1?SUB[i+1][0][1]:1e9,lw=c[c.length-1][1];if(n>lw+1.3&&n<nx)return '';const s=c.map(x=>x[0]).join(' '),fs=Math.min(98,900/(s.length*.43)),z=.9+.1*back(cl((n-c[0][1]+.06)/.16));let a=0;c.forEach((x,j)=>{if(n>=x[1]-.04)a=j});return `<g transform="translate(540 1590) scale(${z})"><text class=h font-size=${fs} y=${fs*.36} fill="#fff0e8" stroke="#1c0605" stroke-width=16 stroke-linejoin=round paint-order=stroke xml:space=preserve>${c.map((x,j)=>`<tspan fill="${j==a?'#ffbe55':'#fff0e8'}">${x[0].toUpperCase()}</tspan>`).join(' ')}</text></g>`};
function draw(n){drawOld(wt(n));v.insertAdjacentHTML('beforeend',subt(n))}
function drawOld(t)''',1);s=s.replace('translate(540 960) scale(${z}) translate(-540 -960)','translate(540 960) scale(${z}) translate(-540 -960) translate(540 330) scale(.92) translate(-540 -330)');assert 'scale(.92) translate(-540 -330)' in s;open('page.html','w').write(s)
r=open('r.js').read().replace('Array(1968)',f'Array({round(END*30)})');open('r.js','w').write(r)
f=open('sfx.py').read().replace('65.6',str(END));X=[x[0] for x in p];Y=[x[1] for x in p]
f=re.sub(r'for t in \[([^\]]*)\]:',lambda m:'for t in '+str([round(float(np.interp(float(x),Y,X)),2) for x in m[1].split(',')])+':',f)
f=re.sub(r'(bell|crack)\((\d+\.\d+)\+',lambda m:f'{m[1]}({np.interp(float(m[2]),Y,X):.2f}+',f);open('sfx.py','w').write(f)
print([x for x in f.splitlines() if x.startswith('for')])
