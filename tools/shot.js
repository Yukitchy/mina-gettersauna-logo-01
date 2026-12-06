// node tools/shot.js [URL] → /tmp/gl-sp.png（390幅）・/tmp/gl-pc.png（1440幅）・out/og.jpg（モック部分 1200x630）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const path=require('path');
(async()=>{const b=await chromium.launch({channel:'chrome'});const u=process.argv[2]||'file://'+path.resolve('index.html');
for(const [w,d] of [[390,'sp'],[1440,'pc']]){const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:1});
 await p.goto(u,{waitUntil:'networkidle'});await p.screenshot({path:`/tmp/gl-${d}.png`,fullPage:true});console.log(d,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth));await p.close()}
const p=await b.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1});await p.goto(u,{waitUntil:'networkidle'});
await p.evaluate(()=>{document.querySelector('.wrap').style.padding='40px 48px';});await p.screenshot({path:'out/og.jpg',type:'jpeg',quality:88});await b.close()})();
