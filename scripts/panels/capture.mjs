// node capture.mjs <panel> <outdir> [m] [still:frame,frame]
import fs from 'fs';import {chromium} from 'playwright-core';
const [,,id,out,...o]=process.argv;const mob=o.includes('m');const st=o.find(x=>x.startsWith('still:'));
const b=await chromium.launch({executablePath:process.env.CHROME ?? '/usr/bin/chromium',args:['--no-sandbox','--use-angle=gl','--enable-gpu','--ignore-gpu-blocklist']});
const half=['emergent','prga'].includes(id), third=['phishguard','medikiosk','shoal','kalaisol','gesturecanvas','safelobby'].includes(id);
const dsf=mob?1.5:1.322;
const ctx=await b.newContext({viewport:{width:1280,height:900},deviceScaleFactor:1});const p=await ctx.newPage();
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log('LOG',m.text()));
await p.goto(`${process.env.SITE ?? 'http://127.0.0.1:5173'}/panels.html?dpr=${dsf}&panel=${id}${mob?'&m':''}`);
await p.waitForFunction(()=>window.__info||window.__fail,null,{timeout:90000});
const info=await p.evaluate(()=>window.__info);if(!info){console.log(await p.evaluate(()=>window.__fail));process.exit(1)}
fs.mkdirSync(out,{recursive:true});const clip={x:0,y:0,width:info.w,height:info.h};
const X=12;const list=st?st.slice(6).split(',').map(Number):[...Array(info.frames+X).keys()];
const cdp=await ctx.newCDPSession(p);const w=[];const t0=Date.now();
for(const i of list){await p.evaluate(i=>new Promise(r=>{window.__frame(i);requestAnimationFrame(()=>r())}),i);const r=await cdp.send('Page.captureScreenshot',{format:'png',optimizeForSpeed:true,clip:{...clip,scale:dsf}});w.push(fs.promises.writeFile(`${out}/${String(i).padStart(4,'0')}.png`,Buffer.from(r.data,'base64')));if(w.length>8)await w.shift();}
await Promise.all(w);fs.writeFileSync(`${out}/info.json`,JSON.stringify({...info,fade:X}));
console.log(id,mob?'m':'',list.length,'frames',((Date.now()-t0)/1000).toFixed(1)+'s');await b.close();
