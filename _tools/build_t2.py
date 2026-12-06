import sys,re;sys.path.insert(0,'/home/claude/p01')
import os;os.chdir('/home/claude/p01')
import b4,b5,b11
src,dst=sys.argv[1],sys.argv[2]
h=open(src,encoding='utf-8').read()
if 'id="sheet-css"' not in h:
    css=open('t2/sheetcss.html',encoding='utf-8').read()
    h=h.replace('</head>',css+'</head>',1)
for fn in sys.argv[3].split(','):
    h,used=getattr(next(m for m in (b11,b5,b4) if hasattr(m,fn)),fn)(h); print(fn,'lines',used)
# 더 보기 summary: include titles from more_extra
def fixsum(m):
    blk=m.group(0)
    t=[x.split(' — ')[0] for x in re.findall(r'<div class="mv"><p><b>(.*?)</b></p>',blk)]
    t+=['말로 답해 보세요'] if '말로 답해 보세요' in blk else []
    seen=[];[seen.append(x) for x in t if x not in seen]
    return re.sub(r'<summary>더 보기 — [^<]*</summary>','<summary>더 보기 — '+' · '.join(seen)+'</summary>',blk,count=1)
from sheetlib import blkend
BIDMAP={'blk_125':'125-4-2','blk_58':'58','blk_112':'112-2-1','blk_115':'115-3-5','blk_75b':'75-4-3'}
for fn in sys.argv[3].split(','):
    if fn not in BIDMAP: continue
    a=h.find('<details class="bk" open id="bk-%s"'%BIDMAP[fn]); b=blkend(h,a)
    h=h[:a]+re.sub(r'<div class="bkr more"><details>.*?</details></div>',fixsum,h[a:b],flags=re.S)+h[b:]
if len(sys.argv)>4:
    rv,summ,desc=sys.argv[4],sys.argv[5],sys.argv[6]
    h,n=re.subn(r'지금 보는 판은 rev\.\d+ \([^)]*\)','지금 보는 판은 %s (%s)'%(rv,summ),h,count=1); assert n==1
    i=h.find('<details class="revlog">'); j=h.find('<ol>',i)+4
    h=h[:j]+'<li><b>%s</b>%s</li>'%(rv,desc)+h[j:]
open(dst,'w',encoding='utf-8').write(h)
print(h.count('<details'),h.count('</details>'))
