import re,json,math,subprocess
class Sheet:
    def __init__(s,bid): s.bid=bid; s.MATH=[]; s.ROWS=[]
    def M(s,tex): s.MATH.append(tex); return '@@M%d@@'%(len(s.MATH)-1)
    def nt(s,n): return ' <a class="sh-n" href="#nt-%s-%d">주%d</a>'%(s.bid,n,n)
    def row(s,c1='',c2='',c3='',txt=''): s.ROWS.append(('row',c1,c2,c3,txt))
    def fig(s,svg,lines): s.ROWS.append(('fig',svg,lines))
    def tbl(s,html,lines): s.ROWS.append(('fig',html,lines))
    def eq(s,tex,lines=2): s.ROWS.append(('eq',s.M(tex),lines))
    def render(s,*htmls):
        json.dump([[t,1] for t in s.MATH],open('m_%s.json'%s.bid,'w'))
        subprocess.run(['node','tex2svg.js','m_%s.json'%s.bid,'m_%s.out'%s.bid],check=True)
        S=json.load(open('m_%s.out'%s.bid))
        return [re.sub(r'@@M(\d+)@@',lambda m:S[int(m.group(1))],x) for x in htmls]
    def sheet(s,CPL=28,PG=22):
        out=[];used=0;page=1
        for r in s.ROWS:
            if r[0]=='row':
                _,c1,c2,c3,txt=r
                plain=re.sub(r'주\d','',re.sub('<[^>]+>','',txt))
                n=max(1,math.ceil(len(plain)/CPL))
                out.append('<div class="sh-r"><span>%s</span><span>%s</span><span>%s</span><div>%s</div></div>'%(c1,c2,c3,txt))
            elif r[0]=='fig': out.append('<div class="sh-fig">%s</div>'%r[1]); n=r[2]
            else: out.append('<div class="sh-eq">%s</div>'%r[1]); n=r[2]
            used+=n
            while used>=PG*page:
                out.append('<div class="sh-pg">— 여기까지 약 %d쪽 (추정) —</div>'%page); page+=1
        return '<div class="sheet">'+''.join(out)+'</div>',used
def blkend(h,a):
    depth=0
    for m in re.finditer(r'<details\b|</details>',h[a:]):
        depth+= 1 if m.group(0)=='<details' else -1
        if depth==0: return a+m.end()
def v(x,sub='',sup=''):
    return '<i>%s</i>'%x+('<sub>%s</sub>'%sub if sub else '')+('<sup>%s</sup>'%sup if sup else '')
def build_block(h,bid,S,head,notes,z0intro,z0rows,map_text,more_extra='',keep_more=('그림으로 보기','최근 기출에 적용','외우는 법','숫자로 확인'),points=10,ext=()):
    a=h.find('<details class="bk" open id="bk-%s"'%bid); assert a>0
    b=blkend(h,a)
    blk=h[a:b]
    s0=blk.find('<div class="bkr s">'); assert s0>0
    tail=blk.rstrip().rfind('</div></details>')
    # collect old divs to keep in 더 보기
    body=blk[s0:tail]
    starts=[m.start() for m in re.finditer(r'<div class="bkr [a-z]+">',body)]+[len(body)]
    kept=[]
    for i in range(len(starts)-1):
        seg=body[starts[i]:starts[i+1]]
        m=re.match(r'<div class="bkr [a-z]+">\s*<span class="tag">(.*?)</span>',seg,flags=re.S)
        if m and re.sub('<[^>]+>','',m.group(1)).strip() in keep_more:
            t=re.sub('<[^>]+>','',m.group(1)).strip()
            inner=seg[m.end():]; inner=inner[:inner.rfind('</div>')]
            kept.append('<div class="mv"><p><b>%s</b></p>%s</div>'%(t,inner))
    for m in re.finditer(r'<details[^>]*>\s*<summary[^>]*>[^<]*말로 답해 보세요.*?</details>',body,flags=re.S):
        kept.append('<div class="mv">'+m.group(0)+'</div>')
    sheet,used=S.sheet()
    ans=('<div class="bkr ans"><span class="tag">모범답안 · %d점형 · 답안지 양식 그대로</span>'%points+
      '<p class="sh-how">답안지처럼 <b>번호 칸 → 1. 칸 → 1) 칸 → 본문</b> 순서입니다. 분홍 <span class="sh-n">주1</span>은 학습용 표시라 답안지에 쓰지 않으며, 누르면 아래 해설로 갑니다. 분량은 약 %d줄, 답안지 %.1f쪽 정도입니다(한 쪽 22줄 기준 추정).</p>'%(used,used/22)+head+sheet+'</div>')
    z0=('<div class="nt0" id="nt-%s-0"><b>주0 · 기호 읽기</b> %s'%(bid,z0intro)+
        '<div class="nt0-t"><table class="sh-t"><tr><th>기호</th><th>읽기</th><th>뜻</th><th>처음</th></tr>'+''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'%r for r in z0rows)+'</table></div></div>')
    ntl=''.join('<li id="nt-%s-%d"><b>주%d · %s</b> %s</li>'%(bid,i+1,i+1,t,d) for i,(t,d) in enumerate(notes))
    nts=('<div class="bkr nt"><span class="tag">답안 해설 — 기호 읽기 · 왜 이렇게 썼나 · 놓치면 안 되는 곳 · 해설집과 다른 곳</span>'+z0+'<ol class="nt-l">'+ntl+'</ol>'+
         '<p class="sh-how"><b>채점표와 맞추기</b> · %s</p></div>'%map_text)
    more=('<div class="bkr more"><details><summary>더 보기 — '+' · '.join(re.findall(r'<p><b>(.*?)</b></p>',''.join(kept))+(['말로 답해 보세요'] if '말로 답해 보세요' in ''.join(kept) else [])+(['소리 내어 30초'] if more_extra else []))+'</summary>'+''.join(kept)+more_extra+'</details></div>')
    exth=''
    for k,(qid,qtext,ES,why) in enumerate(ext):
        sh,u=ES.sheet()
        x=('<div class="ext"><p class="ext-h"><b>%s</b> %s</p><p class="sh-how"><b>이 상자 답안에 더할 부분</b> · %s (약 %d줄 추가)</p>'%(qid,qtext,why,u))+sh+'</div>'
        exth+=ES.render(x)[0]
    if exth: exth='<div class="bkr ext-w"><span class="tag">연결 기출 — 공통 부분은 위 답안 그대로, 다른 부분만 답안지 양식으로</span>'+exth+'</div>'
    ans,nts=S.render(ans,nts)
    ans=ans+exth
    newblk=blk[:s0]+ans+nts+more+blk[tail:]
    return h[:a]+newblk+h[b:],used
