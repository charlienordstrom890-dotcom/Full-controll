const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(__dirname,'video.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const T=await p.evaluate(()=>TOTAL);const fps=30,dir=process.argv[2];fs.mkdirSync(dir,{recursive:true});
for(let f=0;f<Math.round(T*fps);f++){await p.evaluate(t=>render(t),f/fps);await p.screenshot({path:`${dir}/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await p.evaluate(t=>render(t),1.6);await p.screenshot({path:path.resolve(__dirname,'omslag.png')});
await b.close();console.log(T);})();
