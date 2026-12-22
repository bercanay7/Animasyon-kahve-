// node mitolojiler/kapak/ciz.js CIKTI_KLASORU K1 K2 …  (depo kökünden)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const {serve}=require('../../biyografi/gorsel/tools/sunucu');
(async()=>{const [o,...K]=process.argv.slice(2);fs.mkdirSync(o,{recursive:true});const s=await serve(),b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('HATA',e.message));p.on('console',m=>/HATA/.test(m.text())&&console.log(m.text()));
await p.goto(`http://127.0.0.1:${s.address().port}/mitolojiler/kapak/kapak.html`);await p.waitForFunction(()=>window.READY,null,{timeout:30000});
for(const k of K)fs.writeFileSync(path.join(o,k+'.jpg'),Buffer.from((await p.evaluate(k=>window.ciz(k),k)).split(',')[1],'base64'));await b.close();s.close()})();
