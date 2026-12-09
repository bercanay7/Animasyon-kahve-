const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:+(process.argv[4]||1)});
const fs=require('fs');const svg=fs.readFileSync(process.argv[2],'utf8');
const m=svg.match(/width="(\d+)" height="(\d+)"/);await p.setViewportSize({width:+m[1],height:+m[2]});
await p.setContent(`<body style="margin:0">${svg}</body>`);await p.screenshot({path:process.argv[3],omitBackground:true});await b.close();})();
