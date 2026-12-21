const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,mode,k,n]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/page.html');await p.evaluate(()=>Promise.all([document.fonts.load('50px Bebas'),document.fonts.ready]));
const T=mode=='test'?[1,3,6,13.8,22.8,30.8,35.8,41.5,49.8,65]:[...Array(1720).keys()].filter(i=>i%n==k).map(i=>i/30);
for(const t of T){await p.evaluate(t=>draw(t),t);await p.screenshot({path:mode=='test'?`t_${String(T.indexOf(t)).padStart(2,'0')}.jpg`:`f/${String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:95})}
await b.close()})()
