const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,mode,k,n]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/page.html');await p.evaluate(()=>Promise.all([document.fonts.load('50px Bebas'),document.fonts.ready]));
const T=mode=='test'?[0.3, 5.4, 8.2, 10.2, 14.6, 18.4, 23.0, 28.3, 32.1, 35.6, 37.7, 42.7, 45.5, 50.3, 53.2, 56.7, 61.6, 7.3, 12.32, 40.160000000000004, 47.16]:[...Array(1872).keys()].filter(i=>i%n==k&&(!process.env.RNG||JSON.parse(process.env.RNG).some(([a,b])=>i>=a*30-2&&i<=b*30+2))).map(i=>i/30);
for(const t of T){await p.evaluate(t=>draw(t),t);await p.screenshot({path:mode=='test'?`t_${String(T.indexOf(t)).padStart(2,'0')}.jpg`:`f/${String(Math.round(t*30)).padStart(5,'0')}.jpg`,type:'jpeg',quality:95})}
await b.close()})()
