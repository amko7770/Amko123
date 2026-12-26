import json,numpy as np,subprocess,re,wave
from faster_whisper import WhisperModel
SR=44100;L=json.load(open('lines.json'));N=len(L)
# Stimmlage je Zeile: Chef tief, Lehrer hoeher, Buergermeister tief, Oma hoch
P={4:.86,6:1.13,8:.92,10:1.22};TEMPO={i:1.08 for i in range(1,N)};TEMPO[10]=1.0
GAP={1:.12,2:.18,3:.15,4:.3,5:.12,6:.35,7:.12,8:.3,9:.22,10:1.15,11:.45,12:.2,13:.22}
def load(f,sr=SR,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
trim='silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.06,areverse'
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
t=.08;out=np.zeros(SR*70,'f4');T=[];W=[]
for i in range(1,N):
    p=P.get(i,1);af=f'{trim},rubberband=pitch={p}:tempo={TEMPO[i]}:formant=preserved' if p==1 else f'{trim},rubberband=pitch={p}:tempo={TEMPO[i]}'
    a=load(f's_{i:02d}.wav',af=af)
    if i==11:
        v=[load(f's_{i:02d}.wav',af=f'{trim},rubberband=pitch={q}') for q in(.8,1,1.2,1.38)];n=max(map(len,v))+4000;a=np.zeros(n,'f4')
        for k,x in enumerate(v): a[k*500:k*500+len(x)]+=x*(1 if k==1 else .5)
    a*=.13/np.sqrt((a[np.abs(a)>.01]**2).mean());a=np.tanh(a*1.1);s=int(t*SR);out[s:s+len(a)]+=a;d=len(a)/SR
    b=np.interp(np.arange(int(d*16000))/16000,np.arange(len(a))/SR,a).astype('f4')
    seg,_=M.transcribe(b,language='de',word_timestamps=True,beam_size=2,initial_prompt=L[i] if i==10 else None);h=[(x.word.strip(),x.start,x.end) for q in seg for x in q.words]
    g=[]
    for x in h:
        if g and x[0].startswith('-'): g[-1]=(g[-1][0]+x[0],g[-1][1],x[2])
        else: g.append(x)
    h=g
    w=L[i].split();print(i,round(t,2),round(d,2),' '.join(x[0] for x in h))
    if len(h)==len(w): tm=[(x[1],x[2]) for x in h]
    else:
        c=np.cumsum([0]+[len(x)+1 for x in w])/sum(len(x)+1 for x in w);tm=[(c[k]*d,c[k+1]*d) for k in range(len(w))];print('  ^ geschaetzt',len(h),len(w))
    for x,(q,r) in zip(w,tm): W.append([x.replace('Schoko-Ellsen','Schokoellsen'),t+q,t+min(r,d)])
    T.append([t,t+d]);t+=d+GAP.get(i,0)
dur=round((t+1.3)*30)/30;out=out[:int(dur*SR)]
hop=SR//30;env=[float(np.sqrt((out[k*hop:(k+1)*hop]**2).mean())) for k in range(int(dur*30))];mx=np.percentile(env,95);env=[min(1,e/mx) for e in env]
json.dump(dict(L=T,W=W,env=env,dur=dur),open('timing.json','w'));print('dur',dur)
np.save('voice.npy',out)
