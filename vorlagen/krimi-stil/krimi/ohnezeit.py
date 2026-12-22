# python3 ohnezeit.py <gen_id> <Sitzungsprotokoll.jsonl>: Stimme laden, wenn keine Wortzeiten geliefert wurden; Zeiten per Whisper an den bekannten Text angleichen
import json,re,subprocess,sys,difflib,numpy as np
L=[l for l in open(sys.argv[2]) if sys.argv[1] in l and 'fallback_download_url' in l]
o=[None]
def walk(x):
    if isinstance(x,str) and x.lstrip().startswith('{') and 'generation_links' in x:
        try:o[0]=json.loads(x)
        except Exception:pass
    elif isinstance(x,dict):[walk(y) for y in x.values()]
    elif isinstance(x,list):[walk(y) for y in x]
for l in L:walk(json.loads(l))
b=o[0];subprocess.run(['curl','-sS','-m','60','-o','voice.mp3',b['generation_links'][0]['fallback_download_url']],check=True)
T=b['media'][0]['prompt'].split()
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.mp3','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,dtype=np.int16).astype(np.float32)/32768
s,_=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4).transcribe(a,language='de',word_timestamps=True,beam_size=2)
H=[(w.word.strip(),w.start) for x in s for w in x.words];n=lambda w:re.sub(r'\W','',w.lower())
t=[None]*len(T)
for i,j,k in difflib.SequenceMatcher(None,[n(w) for w in T],[n(w[0]) for w in H],False).get_matching_blocks():
    for q in range(k):t[i+q]=H[j+q][1]
print('gehört:',' '.join(w[0] for w in H));print('ohne Treffer:',[T[i] for i in range(len(T)) if t[i] is None])
K=[i for i in range(len(T)) if t[i] is not None]
t=list(np.interp(range(len(T)),K,[t[i] for i in K]))
json.dump([[w,round(float(x),2)] for w,x in zip(T,t)],open('words.json','w'),ensure_ascii=False)
print(' '.join(f'{w}@{x:.2f}' for w,x in zip(T,t)))
