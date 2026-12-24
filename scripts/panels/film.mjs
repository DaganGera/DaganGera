// Film the running Roll Call demo, one exact frame at a time: node film.mjs <outdir> [still]
import fs from 'fs';import {chromium} from 'playwright-core';
const [,,out,still]=process.argv;const [w,h,FPS,N,X]=[1692,846,24,192,12];
const b=await chromium.launch({executablePath:process.env.CHROME ?? '/usr/bin/chromium',args:['--no-sandbox','--use-angle=gl','--enable-gpu','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:w,height:h}});
// once __hold() is called the page's clock only moves when we say so
await p.addInitScript(()=>{
  const now=performance.now.bind(performance),raf=window.requestAnimationFrame.bind(window),D=Date.now;let held=false,t=0,base=0,q=[];
  performance.now=()=>held?t:now();Date.now=()=>held?base+t:D();
  window.requestAnimationFrame=f=>held?(q.push(f),q.length):raf(s=>held?q.push(f):f(s));
  window.__hold=()=>{t=now();base=D()-t;held=true;};
  window.__step=ms=>{t+=ms;const r=q;q=[];r.forEach(f=>f(t));return r.length;};
});
await p.goto('https://marcbenjames007--rollcall.us-east.modal.run',{waitUntil:'load',timeout:80000});
await p.addStyleTag({content:'#rail,#menu,.row,.lead{visibility:hidden!important}'});
await p.waitForTimeout(16000);await p.evaluate(()=>window.__hold());await p.waitForTimeout(200);
fs.mkdirSync(out,{recursive:true});const cdp=await p.context().newCDPSession(p);const t0=Date.now();
for(let i=0;i<(still?3:N+X);i++){
  const ran=await p.evaluate(ms=>window.__step(ms),still?800:1000/FPS);if(!i)console.log('callbacks a frame:',ran);
  const r=await cdp.send('Page.captureScreenshot',{format:'png',optimizeForSpeed:true});
  await fs.promises.writeFile(`${out}/${String(i).padStart(4,'0')}.png`,Buffer.from(r.data,'base64'));
}
fs.writeFileSync(`${out}/info.json`,JSON.stringify({w,h,frames:N,start:0,fps:FPS,fade:X}));
console.log('filmed in',(Date.now()-t0)/1000,'s');await b.close();
