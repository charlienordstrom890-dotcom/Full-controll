const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const D='/home/user/Full-controll/byra/granskningar/pdf/';
 for (const [h,o] of process.argv.slice(2).map(x=>x.split(':'))) {
  const p = await b.newPage(); await p.goto('file://'+D+h+'.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  const over = await p.evaluate(()=>[...document.querySelectorAll('.page')].map(s=>s.scrollHeight>s.clientHeight+2));
  await p.pdf({ path:D+'Fullt-Hus-granskning-'+o+'.pdf', format:'A4', printBackground:true, preferCSSPageSize:true }); await p.close(); console.log(o, 'overflow', JSON.stringify(over)); }
 await b.close(); })();
