const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
(async()=>{const lang=process.argv[2]||'th';const D=`./f-${lang}`;fs.rmSync(D,{recursive:true,force:true});fs.mkdirSync(D);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(`file://./scene.html?lang=${lang}`);await p.waitForFunction(()=>window.ready);
const FPS=30,T=11;for(let i=0;i<FPS*T;i++){await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${D}/${String(i).padStart(4,'0')}.png`});}
await b.close();console.log('errs',errs);
execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(FPS),'-i',`${D}/%04d.png`,'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart',`./otm-grid-sample-${lang}.mp4`]);
for(const [n,f] of [['a',40],['b',150],['c',230],['d',320]]) fs.copyFileSync(`${D}/${String(f).padStart(4,'0')}.png`,`./still-${lang}-${n}.png`);
})();
