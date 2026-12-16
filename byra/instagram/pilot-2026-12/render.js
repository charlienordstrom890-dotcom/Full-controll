const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/slides.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(let i=1;i<=5;i++){const e=await p.$('#s'+i);const o=await e.evaluate(n=>n.scrollHeight>n.clientHeight);console.log(i,'overflow',o);await e.screenshot({path:__dirname+`/bild-${i}.png`});}
await b.close();})();
