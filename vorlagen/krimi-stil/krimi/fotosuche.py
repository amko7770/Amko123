import sys,json,urllib.request,urllib.parse,re
from concurrent.futures import ThreadPoolExecutor
def q(s):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',generator='search',gsrsearch=s+' filetype:bitmap',gsrnamespace=6,gsrlimit=9,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=1280,format='json'))
    try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'video-tool/1.0'}),timeout=30))
    except Exception as e:return s,str(e)
    r=[]
    for p in d.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i['extmetadata'];g=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','')).strip()[:60]
        r.append((p['title'],i['width'],i['height'],g('LicenseShortName'),g('Artist'),g('DateTimeOriginal')))
    return s,r
import time
for s in sys.argv[1:]:
    for k in range(3):
        a,r=q(s)
        if not isinstance(r,str):break
        time.sleep(12)
    print('##',a);print(r if isinstance(r,str) else '\n'.join(map(str,r)),flush=True)
    if isinstance(r,str):break
    time.sleep(2)
