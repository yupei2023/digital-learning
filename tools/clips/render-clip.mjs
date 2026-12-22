// node render-clip.mjs <chrome> <html> <outDir> <fps> <from> <to> [t1,t2,...]   renders frames of the clip with headless Chrome
import {spawn} from 'node:child_process';import {mkdirSync,writeFileSync,mkdtempSync,rmSync} from 'node:fs';import {tmpdir} from 'node:os';import {join,resolve} from 'node:path';import {pathToFileURL} from 'node:url';
const [,,chrome,html,out,fps,from,to,list]=process.argv,port=9400+(+from%500),prof=mkdtempSync(join(tmpdir(),'clip-')),sleep=ms=>new Promise(r=>setTimeout(r,ms));
mkdirSync(out,{recursive:true});
const p=spawn(chrome,['--headless=new',`--remote-debugging-port=${port}`,`--user-data-dir=${prof}`,'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1','about:blank'],{stdio:'ignore'});
let t;for(let i=0;i<60&&!t;i++){await sleep(250);try{t=await(await fetch(`http://127.0.0.1:${port}/json/new?about:blank`,{method:'PUT'})).json()}catch{}}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const pend=new Map();ws.onmessage=e=>{const m=JSON.parse(e.data);pend.get(m.id)?.(m);pend.delete(m.id)};
const send=(method,params={})=>new Promise(r=>{pend.set(++id,r);ws.send(JSON.stringify({id,method,params}))});
await send('Page.enable');await send('Emulation.setDeviceMetricsOverride',{width:1280,height:720,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:pathToFileURL(resolve(html)).href});await sleep(900);
const shot=async(sec,name)=>{const r=await send('Runtime.evaluate',{expression:`setT(${sec})`});if(r.result.exceptionDetails)throw Error(JSON.stringify(r.result.exceptionDetails).slice(0,300));const s=await send('Page.captureScreenshot',{format:'png'});writeFileSync(join(out,name),Buffer.from(s.result.data,'base64'))};
try{if(list)for(const s of list.split(','))await shot(+s,`t${s.padStart(5,'0')}.png`);else for(let f=+from;f<+to;f++)await shot((f/fps).toFixed(4),`f${String(f).padStart(5,'0')}.png`)}
finally{await send('Browser.close');await sleep(600);try{rmSync(prof,{recursive:true,force:true})}catch{}}
process.exit(0);
