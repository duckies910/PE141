const {chromium}=require('playwright-core');(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'});
const p=await b.newPage({viewport:{width:390,height:900}});await p.goto('file://'+process.cwd()+'/'+process.argv[2]);await p.waitForTimeout(300);
await p.evaluate((id)=>{const d=document.getElementById(id);d.querySelectorAll('details').forEach(x=>x.open=true);d.open=true;d.querySelectorAll('.bkr,.ans,.ext-w').forEach(x=>{x.style.display='block'});document.querySelectorAll('.mob-bar').forEach(x=>x.style.display='none')},process.argv[3]);
const e=await p.$('#'+process.argv[3]);await e.screenshot({path:process.argv[4]});await b.close()})();
