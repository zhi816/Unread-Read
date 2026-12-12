const fs=require('fs'),path=require('path');const {chromium}=require(path.join(process.env.HOME,'.claude/skills/subagent-dispatch/scripts/gemini-web/node_modules/playwright-core'));
(async()=>{const b=await chromium.connectOverCDP(process.env.AM_CDP||'http://127.0.0.1:9336');const ctx=b.contexts()[0];let k=0;
for(const p of ctx.pages()){if(!p.url().includes('mtid='))continue;const srcs=await p.evaluate(()=>[...document.querySelectorAll('img')].map(i=>i.src).filter(s=>s.includes('banana')));
console.log(p.url().match(/mtid=([^&]+)/)[1],srcs.length);for(const s of srcs){const b64=await p.evaluate(async s=>{const r=await fetch(s);const u=new Uint8Array(await (await r.blob()).arrayBuffer());let x='';for(const c of u)x+=String.fromCharCode(c);return btoa(x)},s).catch(()=>null);if(b64){k++;const o=process.argv[2]+'-'+k+'.png';fs.writeFileSync(o,Buffer.from(b64,'base64'));console.log('saved',o)}}}
await b.close()})().catch(e=>{console.error(e.message);process.exit(1)});
