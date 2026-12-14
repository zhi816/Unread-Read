// node gen.js <prompt.md> <refs.txt(abs paths)> <out.png>
const fs=require('fs');
const { chromium } = require(process.env.HOME + '/.claude/skills/subagent-dispatch/scripts/gemini-web/node_modules/playwright-core');
const lease = require(process.env.HOME + '/.claude/skills/subagent-dispatch/scripts/lib/chrome-lease'); // 專用 Chrome 沒開就自動開、閒置自動關（2026-12-14）
(async()=>{const [pf,rf,out]=process.argv.slice(2);
await lease.acquire('http://127.0.0.1:9339');
const b=await chromium.connectOverCDP('http://127.0.0.1:9339');const ctx=b.contexts()[0];
const p=ctx.pages().find(p=>p.url().includes('chatgpt'))||ctx.pages()[0];
await p.goto('https://chatgpt.com/',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
const refs=fs.readFileSync(rf,'utf8').trim().split('\n');
const ins=p.locator('input[type=file]'); let idx=-1;
for(let i=0;i<await ins.count();i++){const a=(await ins.nth(i).getAttribute('accept'))||''; const m=await ins.nth(i).getAttribute('multiple'); const c=await ins.nth(i).getAttribute('capture'); if(m!==null && !c){idx=i;break;}}
if(idx<0) idx=0;
await ins.nth(idx).setInputFiles(refs); await p.waitForTimeout(8000+refs.length*1500);
const ed=p.locator('[contenteditable=true][role=textbox]').first(); await ed.focus(); await ed.evaluate(e=>{e.focus();const r=document.createRange();r.selectNodeContents(e);r.collapse(false);const s=getSelection();s.removeAllRanges();s.addRange(r);}); await p.keyboard.insertText(fs.readFileSync(pf,'utf8')); await p.waitForTimeout(2000);
const send=p.locator('button[aria-label="傳送"], [data-testid=send-button]').first(); for(let i=0;i<30 && !(await send.isEnabled().catch(()=>false));i++) await p.waitForTimeout(2000);
await send.click(); console.log('sent', refs.length, 'refs', p.url());
const sel='img[alt*="產生"], img[alt*="生成"], img[alt*="Generated"]';
let src=null, last=null, stable=0;
for(let i=0;i<120;i++){ await p.waitForTimeout(5000);
  const srcs=await p.$$eval(sel,es=>es.map(e=>e.src+'|'+e.naturalWidth));
  const busy=await p.locator('[data-testid=stop-button]').count();
  if(srcs.length){ const s=srcs[srcs.length-1]; if(s===last && !busy){ if(++stable>=3){src=s.split('|')[0];break;} } else {stable=0; last=s;} }
  if(i%12==0) { const t=await p.evaluate(()=>document.querySelector('main')?.innerText.slice(-200)); console.log('wait',i,busy,srcs.length,JSON.stringify(t)); }
}
if(!src){ console.log('NOIMG', p.url()); await p.screenshot({path:out+'.fail.png'}); await b.close(); return; }
const b64=await p.evaluate(async s=>{const r=await fetch(s);const bl=await r.blob();return await new Promise(res=>{const fr=new FileReader();fr.onload=()=>res(fr.result.split(',')[1]);fr.readAsDataURL(bl);});},src);
fs.writeFileSync(out,Buffer.from(b64,'base64')); console.log('OK',out,p.url()); await b.close();})();
