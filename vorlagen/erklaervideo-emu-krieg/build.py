# Wortgenaue Szenen: sc.js nutzt a('wort') statt fester Sekunden. words.json = [[wort, start], ...]
import json,re,sys
SRC,END=sys.argv[1],float(sys.argv[2]);W=json.load(open('words.json'));N=[re.sub(r'\W','',w[0].lower()) for w in W]
G=[];c=[]
for i,(q,t) in enumerate(W):
    c.append([q,t])
    if i+1==len(W) or q[-1] in '.,?!:' or len(c)==4 or sum(len(x[0])+1 for x in c)+len(W[i+1][0])>22:G.append(c);c=[]
s=open(SRC).read();a=s.index('const SC=[');b=s.index('function draw(t)')
js=open('sc.js').read()+f'''
const WT={json.dumps([[n,w[1]] for n,w in zip(N,W)],ensure_ascii=False)},SUB={json.dumps(G,ensure_ascii=False)},END={END};
const find=(p,from=0)=>{{const q=p.split(' ');for(let i=0;i<WT.length;i++)if(WT[i][1]>=from-.01&&q.every((x,j)=>WT[i+j]&&WT[i+j][0]==x))return WT[i][1];throw Error('Wort fehlt: '+p)}};
const SC=[];SCW.forEach(([p,q,f],i)=>{{const st=i?find(p,SC[i-1][0])-.06:0;SC.push([st,q,t=>f(t,w=>find(w,st)-st-.04)])}});
const FL=[...Array(34)].map((_,i)=>[(i*397)%1080,(i*731)%2000,3+(i*7)%5,40+(i*37)%50]);
const snow=t=>{{CID=0;return `<g fill="${{HL}}" opacity=.28>`+FL.map(([x,y,r,v],i)=>`<circle cx=${{(x+Math.sin(t*.8+i)*24).toFixed(1)}} cy=${{((y+t*v)%1980-30).toFixed(1)}} r=${{r}} />`).join('')+'</g>'}};
'''
s=s[:a]+js+s[b:]
sub=re.search(r"const subt=.*?\n(?=function draw)",open('../erklaervideo-dassler-plus/page.html').read(),re.S)[0]
s=s.replace('function draw(t)',sub+"function draw(n){drawOld(n);v.insertAdjacentHTML('beforeend',subt(n))}\nfunction drawOld(t)",1)
o='translate(540 960) scale(${z}) translate(-540 -960)';assert o in s
s=s.replace(o,o+' translate(540 330) scale(.92) translate(-540 -330)');open('page.html','w').write(s)
T={};
def f(p,fr=0):
    q=p.split()
    return next(W[i][1] for i in range(len(N)) if W[i][1]>=fr and N[i:i+len(q)]==q)
st=[];x=0
for p in re.findall(r"^\['([^']+)','",open('sc.js').read(),re.M):x=f(p,x);st.append(x)
r=open('r.js').read();r=re.sub(r'Array\(\d+\)',f'Array({round(END*30)})',r)
mid=[round((p+q)/2+.35*(q-p),1) for p,q in zip(st,st[1:]+[END])]
r=re.sub(r"mode=='test'\?\[[^\]]*\]",f"mode=='test'?{[0.3]+mid+[f('vögel')-.3,f('bis'),f('holpert')-.4,f('am')-.2]}",r);open('r.js','w').write(r)
h=open('sfx.py').read();i=h.index('for t in [');d=h[h.index('def boom'):h.index('for t in [',h.index('def boom'))];h=h[:i]+d
h=re.sub(r'N=int\([\d.]+\*sr\)',f'N=int({END}*sr)',h)
h+=f'for t in {st[1:]+[f("rückzug"),f("am"),f("riesigen")]}:whoosh(t)\n'
h+=f'for t in {[f("soldaten"),f("maschinengewehren"),f("bis"),f("viele"),f("major"),f("zwei",26),f("zehntausend"),f("kopfgeld"),f("mensch"),f("emu")]}:popp(t,520)\n'
h+=f'for t in {[f("vögel"),f("verliert"),f("für"),f("rückzug"),f("riesigen")+.4]}:boom(t)\n'
h+=f'''for s0,n in [({f("maschinengewehren")+.5},6),({f("holpert")},9),({f("versuchen")+.6},6)]:
    for i in range(n):
        m=int(.07*sr);add(s0+i*.09,rng.normal(size=m)*np.exp(-np.arange(m)/sr*70)*.13)
for i in range(3):bell({f("klemmt")}+i*.16,900,.09)
for i in range(4):boom({f("holpert")}+i*.35,.3)
'''
h+="w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())\n"
open('sfx.py','w').write(h);print(len(st),'Szenen',st)
