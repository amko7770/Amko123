// node r.js <w> stills f1,f2..  |  node r.js <w> part k n total
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const [w,mode,a,b,c]=process.argv.slice(2);
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)||!f.startsWith(__dirname)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1');
await new Promise(r=>srv.on('listening',r));
const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await br.newPage({viewport:{width:200,height:300}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto(`http://127.0.0.1:${srv.address().port}/page.html?w=${w}`);await p.waitForFunction('window.ready',null,{timeout:40000});
const get=async(n,q)=>Buffer.from((await p.evaluate(([n,q])=>{frame(n);return grab(q)},[n,q])).split(',')[1],'base64');
if(mode=='stills'){console.log(JSON.stringify(await p.evaluate('cuts')));let i=0;for(const n of a.split(','))fs.writeFileSync(`st_${String(i++).padStart(2,'0')}.jpg`,await get(+n,.85))}
else{const k=+a,n=+b,N=+c,s=Math.floor(N*k/n),e=Math.floor(N*(k+1)/n);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=1080:1920:flags=lanczos:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','17','-threads','1',`part${k}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=s;i<e;i++){if(!ff.stdin.write(await get(i,.95)))await new Promise(r=>ff.stdin.once('drain',r));if((i-s)%50==0)console.log(k,i-s,e-s)}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(k,'done')}
await br.close();srv.close()})();
