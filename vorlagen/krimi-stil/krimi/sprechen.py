# python sprechen.py <ref.wav> <base> <teil> <teile> ordner1 [ordner2 ...] : spricht lines.json jedes Ordners (Zeile 0 = Text der Referenz)
import sys,json,os,torch,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
ref,base,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
torch.set_num_threads(2);torch.manual_seed(11+k)
m=Qwen3TTSModel.from_pretrained(base,device_map="cpu",dtype=torch.float32);p=None
for d in sys.argv[5:]:
    L=json.load(open(d+'/lines.json'));p=p or m.create_voice_clone_prompt(ref_audio=ref,ref_text=L[0])
    for i in range(1+k,len(L),n):
        f=f"{d}/s_{i:02d}.wav"
        if os.path.exists(f):continue
        t=time.time();w,sr=m.generate_voice_clone(text=L[i],language="German",voice_clone_prompt=p,max_new_tokens=220)
        sf.write(f,w[0],sr);print(f,round(len(w[0])/sr,1),"took",round(time.time()-t),flush=True)
