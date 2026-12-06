import re,json
Q={}
for e in range(131,141):
    t=open('t%d.txt'%e).read()
    parts=re.split(r'\[\[교시(\d)\]\]',t)
    for i in range(1,len(parts),2):
        s=int(parts[i]); body=parts[i+1]
        lines=body.split('\n'); cur=None
        for ln in lines:
            m=re.match(r'^\s{0,3}(\d{1,2})\.\s+(.*)',ln)
            if m and int(m.group(1))<=13:
                cur='%d-%d-%d'%(e,s,int(m.group(1))); Q.setdefault(cur,''); Q[cur]+=m.group(2).strip()+' '
            elif cur and ln.strip() and not re.search(r'국가기술자격|시험시간|채점기준|^\s*\d-\d\s*$|수험|▶|분 전기|^야',ln):
                Q[cur]+=ln.strip()+' '
json.dump(Q,open('/tmp/Q.json','w'),ensure_ascii=False)
print(len(Q))
import collections
c=collections.Counter(k.rsplit('-',1)[0] for k in Q); print(sorted(c.items())[:12])
