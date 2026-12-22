# python3 hole.py <generation_id> <Sitzungsprotokoll.jsonl>: holt voice.mp3 und words.json aus der letzten ElevenLabs-Antwort im Sitzungsprotokoll
import json,subprocess,sys,glob
best=None
for l in open(sys.argv[2]):
    if sys.argv[1] not in l or 'fallback_download_url' not in l:continue
    def walk(o):
        global best
        if isinstance(o,str):
            if o.lstrip().startswith('{') and '"words"' in o:
                try:best=json.loads(o)
                except Exception:pass
        elif isinstance(o,dict):[walk(x) for x in o.values()]
        elif isinstance(o,list):[walk(x) for x in o]
    walk(json.loads(l))
subprocess.run(['curl','-sS','-m','60','-o','voice.mp3',best['generation_links'][0]['fallback_download_url']],check=True)
json.dump([[w['text'],round(w['start'],2)] for w in best['media'][0]['words']],open('words.json','w'),ensure_ascii=False)
