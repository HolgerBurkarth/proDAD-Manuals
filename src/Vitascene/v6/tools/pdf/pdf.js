const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///tmp/vita.html',{waitUntil:'networkidle'});
const d=process.argv[3];
await p.evaluate(()=>{for(const i of document.images){const f=i.src.includes('prodad.png')?2:1.5;i.style.width=(i.naturalWidth/f)+'px';}});
await p.pdf({path:process.argv[2],format:'A4',printBackground:true,displayHeaderFooter:true,
margin:{top:'1.5cm',bottom:'1.5cm',left:'1cm',right:'1cm'},
headerTemplate:`<div style="font-size:9px;width:100%;margin:0 1cm;display:flex;justify-content:space-between"><span>Vitascene 6</span><span>${d}</span></div>`,
footerTemplate:'<div style="font-size:9px;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'});
await b.close();})();
