const {chromium}=require('playwright-core');(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'});
const p=await b.newPage({viewport:{width:390,height:900}});await p.goto('file://'+process.cwd()+'/'+process.argv[2]);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const o=[];document.querySelectorAll('.eqn,.sh-eq,.tw,.sh-fig').forEach(e=>{if(e.scrollWidth>e.clientWidth+1){const s=e.closest('section,details');o.push([e.className,s?s.id:'',e.scrollWidth-e.clientWidth,(e.textContent||'').slice(0,30)])}});return o});
console.log(JSON.stringify(r));await b.close()})();
