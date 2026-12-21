import torch,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4);torch.manual_seed(7)
t=time.time();m=Qwen3TTSModel.from_pretrained("vd",device_map="cpu",dtype=torch.float32);print("load",round(time.time()-t),flush=True)
T="Adidas und Puma. Zwei Weltmarken, gegründet von zwei Brüdern, die sich nicht ausstehen konnten."
for n,i in [("a","Männlicher deutscher Muttersprachler, etwa 30 Jahre, akzentfreies Hochdeutsch. Warme, energiegeladene Erzählerstimme für kurze Erklärvideos, klar, flott und spannend."),("b","A native German male narrator in his thirties, perfect standard German without accent, confident deep voice, lively documentary storytelling, brisk pace.")]:
    t=time.time();w,sr=m.generate_voice_design(text=T,language="German",instruct=i)
    sf.write(f"d_{n}.wav",w[0],sr);print(n,"audio",round(len(w[0])/sr,1),"took",round(time.time()-t),flush=True)
