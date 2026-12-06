const {chromium}=require('playwright-core');(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'});
const p=await b.newPage({viewport:{width:390,height:900}});await p.goto('file://'+process.cwd()+'/'+process.argv[2]);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{document.querySelectorAll('details').forEach(x=>x.open=true);document.querySelectorAll('.bkr').forEach(x=>x.style.display='block');const o=[];
document.querySelectorAll('svg').forEach(s=>{const r=s.getBoundingClientRect();if(r.width==0)return;let a=s.parentElement;while(a&&getComputedStyle(a).display.startsWith('inline'))a=a.parentElement;const c=a.getBoundingClientRect();if(r.right>c.right+1||r.right>391){const d=s.closest('details[id],section');o.push([d?d.id:'',Math.round(r.right-c.right),Math.round(r.right)])}});return o});
console.log(JSON.stringify(r));await b.close()})();
