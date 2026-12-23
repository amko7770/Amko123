# im Videoordner: setzt s_XX.wav zusammen -> voice.wav, words.json; pausen.json = Pause nach jedem Satz
import json,re,subprocess,difflib,numpy as np,wave
from faster_whisper import WhisperModel
T=json.load(open('lines.json'))[1:];sr=48000;out=[np.zeros(int(.05*sr))];pos=.05;W=[];M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
n=lambda w:re.sub(r'\W','',w.lower());GAP=json.load(open('pausen.json'))
for i,s in enumerate(T):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f's_{i+1:02d}.wav','-af','atempo=1.04','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
    e=np.abs(a)>.012*np.abs(a).max()/.5;ix=np.where(e)[0];a=a[max(0,ix[0]-1200):ix[-1]+3600].copy();a*=.7/np.sqrt((a**2).mean())/6;a[-1200:]*=np.linspace(1,0,1200)
    b=np.interp(np.arange(0,len(a),3),np.arange(len(a)),a).astype(np.float32)
    H=[(w.word,w.start) for x in M.transcribe(b,language='de',word_timestamps=True)[0] for w in x.words]
    w=s.split();t=[None]*len(w)
    for p,q,k in difflib.SequenceMatcher(None,[n(x) for x in w],[n(x[0]) for x in H],False).get_matching_blocks():
        for z in range(k):t[p+z]=H[q+z][1]
    t[0]=.02
    K=[j for j in range(len(w)) if t[j] is not None];K2=K+[len(w)];v=[t[j] for j in K]+[len(a)/sr]
    t=np.interp(range(len(w)),K2,v)
    W+=[[x,round(pos+float(y),2)] for x,y in zip(w,t)]
    out+=[a,np.zeros(int(GAP[i]*sr))];pos+=len(a)/sr+GAP[i]
o=np.clip(np.concatenate(out),-1,1);f=wave.open('voice.wav','wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),ensure_ascii=False);print(round(pos,2),' '.join(f'{x}@{y}' for x,y in W))
