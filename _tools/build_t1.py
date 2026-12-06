import sys,re;sys.path.insert(0,'/home/claude/p01')
import os;os.chdir('/home/claude/p01')
import b4,b5,b6,b7,b12,b13
src,dst=sys.argv[1],sys.argv[2]
h=open(src,encoding='utf-8').read()
if 'id="sheet-css"' not in h:
    css=open('t2/sheetcss.html',encoding='utf-8').read().replace('</style>','.bkr.ans{background:#fff}.bkr.ext-w{background:#fbfaf6}.bkr.more .mv{margin:8px 0 14px;padding-top:6px;border-top:1px dashed #e0d6c6}.bkr.more .sh-t{margin:4px 0 10px}.bkr.more summary{cursor:pointer;font-weight:600;color:var(--accent)}.bkr.nt .nt-l li:target{background:#fdebe3}.bkr.nt .nt-l li{margin:0 0 10px;padding:8px 10px;border-left:3px solid #e2b9a8;background:#fbf7f2}.bkr.nt .nt-l{padding-left:0;list-style:none;margin:6px 0}</style>',1)
    h=h.replace('</head>',css+'</head>',1)
for fn in sys.argv[3].split(','):
    h,used=getattr(next(m for m in (b13,b12,b7,b6,b5,b4) if hasattr(m,fn)),fn)(h); print(fn,'lines',used)
# 더 보기 summary: include titles from more_extra
def fixsum(m):
    blk=m.group(0)
    t=[x.split(' — ')[0] for x in re.findall(r'<div class="mv"><p><b>(.*?)</b></p>',blk)]
    t+=['말로 답해 보세요'] if '말로 답해 보세요' in blk else []
    seen=[];[seen.append(x) for x in t if x not in seen]
    return re.sub(r'<summary>더 보기 — [^<]*</summary>','<summary>더 보기 — '+' · '.join(seen)+'</summary>',blk,count=1)
from sheetlib import blkend
BIDMAP={'blk_116':'116-3-1','blk_71':'71-1-4','blk_93':'93-1-6','blk_125b':'125-2-2','blk_125':'125-4-2','blk_58':'58','blk_112':'112-2-1','blk_115':'115-3-5','blk_75b':'75-4-3'}
for fn in sys.argv[3].split(','):
    if fn not in BIDMAP: continue
    a=h.find('<details class="bk" open id="bk-%s"'%BIDMAP[fn]); b=blkend(h,a)
    h=h[:a]+re.sub(r'<div class="bkr more"><details>.*?</details></div>',fixsum,h[a:b],flags=re.S)+h[b:]
if len(sys.argv)>4:
    rv,summ,desc=sys.argv[4],sys.argv[5],sys.argv[6]
    h,n=re.subn(r'지금 보는 판은 (테마 3 )?rev\.\d+ \([^)]*\)',lambda m:'지금 보는 판은 %s%s (%s)'%(m.group(1) or '',rv,summ),h,count=1); assert n==1
    i=h.find('<details class="revlog"'); j=h.find('<ol>',i)+4
    h=h[:j]+'<li><b>%s</b>%s</li>'%(rv,desc)+h[j:]
open(dst,'w',encoding='utf-8').write(h)
print(h.count('<details'),h.count('</details>'))
