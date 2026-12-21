import sys,numpy as np,subprocess
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,dtype=np.int16).astype(np.float32)/32768
    s,i=M.transcribe(a,beam_size=1);s=list(s)
    print(f,i.language,round(i.language_probability,3),round(sum(x.avg_logprob for x in s)/len(s),2),''.join(x.text for x in s))
