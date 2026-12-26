# python clone.py <ref.wav> <part> <parts>
import sys,json,torch,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
ref,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
torch.set_num_threads(2);torch.manual_seed(11+k)
L=json.load(open('lines.json'));m=Qwen3TTSModel.from_pretrained("base",device_map="cpu",dtype=torch.float32)
p=m.create_voice_clone_prompt(ref_audio=ref,ref_text=L[0])
for i in range(k or n,len(L),n):
    t=time.time();w,sr=m.generate_voice_clone(text=L[i],language="German",voice_clone_prompt=p,max_new_tokens=220)
    sf.write(f"s_{i:02d}.wav",w[0],sr);print(i,round(len(w[0])/sr,1),"took",round(time.time()-t),flush=True)
