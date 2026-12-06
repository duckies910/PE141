import json,re,sys
exec(open('/tmp/cov.py').read())
Q=json.load(open('/tmp/Q.json'))
base=dict(M)
new=set()
for f in ['t9/r2.html','t10/r1.html','t11/r2.html','t12/r1.html','t13/r1.html','t14/r1.html']:
    h=open(f,encoding='utf-8').read()
    new|=set(re.findall(r'id="qx-(\d+-\d+-\d+)"',h))
    new|=set(re.findall(r'<p class="ext-h"><b>(\d+-\d+-\d+)</b>',h))
M2=dict(M)
for q in new: M2[q]='A'
for q in '139-4-4 131-3-3 134-4-1'.split(): M2.setdefault(q,'B')
def score(M,unk=0.0):
    tot=0;per=[]
    for e in range(131,141):
        s=0
        for ses in range(1,5):
            ids=[k for k in Q if k.startswith('%d-%d-'%(e,ses))]
            pts=10 if ses==1 else 25; pick=10 if ses==1 else 4
            v=sorted([{'A':.7,'B':.35}.get(M.get(k),unk)*pts for k in ids],reverse=True)[:pick]
            s+=sum(v)
        per.append(round(s/4,1)); tot+=s
    return round(tot/10,1),per
print('new ids',len(new))
for name,m in [('T1-8',base),('T1-11',M2)]:
    for u in (0,0.3):
        t,p=score(m,u); print(name,u,t,'avg/100=',round(t/4,1),p)
cnt=lambda m:sum(1 for k in Q if m.get(k)=='A'),sum(1 for k in Q if m.get(k)=='B')

json.dump(M2,open('/tmp/M2.json','w'))
