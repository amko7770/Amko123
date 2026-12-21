const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,mode,k,n]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/page.html');await p.evaluate(()=>Promise.all([document.fonts.load('50px Bebas'),document.fonts.ready]));
const T=mode=='test'?[2.5,3.6,8,10.5,13.5,15.3,19.5,23.8,26.5,29,41,44.5,47,50,53,57,59,60.2,63.5,66.5]:[...Array(2016).keys()].filter(i=>i%n==k).map(i=>i/30);
for(const t of T){await p.evaluate(t=>draw(t),t);await p.screenshot({path:mode=='test'?`t_${String(T.indexOf(t)).padStart(2,'0')}.jpg`:`f/${String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:95})}
await b.close()})()
