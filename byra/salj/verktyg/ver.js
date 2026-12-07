const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const chk=async(u,f)=>{try{await p.goto(u,{waitUntil:'networkidle',timeout:45000});await p.waitForTimeout(1500);const t=await p.evaluate(()=>document.body.innerText);const h=await p.content();console.log(u,'=>',await f(t,h));}catch(e){console.log(u,'ERR',e.message.slice(0,80));}};
await chk('https://www.fikaterian.se/',(t,h)=>({jul:/\bjul|nyår/i.test(t),epost:h.includes('info@fikaterian.se')}));
await chk('https://bistrosickla.se/meny',(t,h)=>({pdf:/Fancy%20Restaurant%20Menu|\.pdf/i.test(h),textlen:t.length,epost:h.includes('info@bistrosickla.se')}));
await chk('https://www.kacksbageri.se/',async(t,h)=>({imgs:await p.evaluate(()=>[...document.images].filter(i=>i.naturalWidth>50).length),jul:/\bjul/i.test(t),epost:h.includes('kacksbageri@gmail.com')}));
await chk('https://www.cafesagott.se/',(t,h)=>({pris:/\d+\s*(kr|:-|sek)/i.test(t),jul:/\bjul|nyår|glögg/i.test(t),epost:h.includes('cafesagott@gmail.com')}));
for (const u of ['https://www.parkkafe.se/','https://www.parkkafe.se/bestallatartacatering','https://www.parkkafe.se/telefon']) await chk(u,(t,h)=>({jul:/\bjul|nyår/i.test(t),glogg:/glöggmingel/i.test(t),epost:h.includes('maryam@parkkafe.se')}));
await b.close();})();
