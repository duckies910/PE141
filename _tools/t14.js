const {chromium}=require('playwright-core');(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'});
const ids=process.argv[2].split(',');
for(const w of [390,1024]){const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:w==390?2:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/'+process.argv[3]);await p.waitForTimeout(400);
const r=await p.evaluate((ids)=>ids.map(id=>{const d=document.querySelector('#bk-'+id);const lk=getComputedStyle(d.querySelector('.bkr.ans')).display;d.removeAttribute('data-hs');d.open=true;
 const o=[];d.querySelectorAll('.sh-eq,.nt-eq,.sh-fig').forEach((e,i)=>{const m=e.querySelector('svg');if(m){const x=Math.round(m.getBoundingClientRect().right-e.getBoundingClientRect().right);if(x>0)o.push([e.className,i,x])} if(e.scrollWidth>e.clientWidth+1)o.push(['scroll',e.className,i,e.scrollWidth-e.clientWidth])});
 return [id,lk,o,document.documentElement.scrollWidth]}),ids);
console.log(w,JSON.stringify(r),errs);
if(w==390)for(const id of ids){for(const c of (process.argv[4]||'ans,nt').split(',')){const e=await p.$('#bk-'+id+' .bkr.'+c);await e.screenshot({timeout:60000,path:'s'+id+'_'+c+'.png'})}}
await p.close()}await b.close()})();
