import re,json,math,subprocess,sys
sys.path.insert(0,'.')
from ansfigs import fig_L,fig_test,fig_ph
SRC,DST=sys.argv[1],sys.argv[2]
h=open(SRC,encoding='utf-8').read()
BID='123-4-6'
a=h.find('<details class="bk" open id="bk-%s"'%BID); b=h.find('<details class="bk"',a+10)
blk=h[a:b]
s0=blk.find('<div class="bkr s">'); w0=blk.find('<div class="bkr w">')
m0=blk.find('<div class="bkr m">'); m1=blk.find('</div>',m0)
memo=blk[m0+len('<div class="bkr m">'):m1].replace('<span class="tag">외우는 법</span>','')
assert 0<s0<m0<w0
# ---------- math
MATH=[]
def M(tex):
    MATH.append(tex); return '@@M%d@@'%(len(MATH)-1)
def v(x,sub='',sup=''):
    return '<i>%s</i>'%x+('<sub>%s</sub>'%sub if sub else '')+('<sup>%s</sup>'%sup if sup else '')
# ---------- sheet rows
ROWS=[]
def nt(n): return ' <a class="sh-n" href="#nt-%s-%d">주%d</a>'%(BID,n,n)
def row(c1='',c2='',c3='',txt='',lines=None): ROWS.append(('row',c1,c2,c3,txt,lines))
def fig(svg,lines): ROWS.append(('fig',svg,lines))
def eq(tex,lines=2): ROWS.append(('eq',M(tex),lines))
row('6','','','<b>변압기 무부하·단락시험, 정수와 전압변동률</b>'+nt(0))
row('','1.','','<b>개요</b>'+nt(1))
row('','','1)','변압기의 손실·효율·전압변동률은 등가회로 정수로 산출하며, 정수는 무부하시험과 단락시험으로 구한다.')
row('','','2)','간이 등가회로(병렬 '+v('g','0')+'·'+v('b','0')+' ← 무부하시험, 직렬 '+v('R')+'·'+v('X')+' ← 단락시험)')
fig(fig_L(),5)
row('','','','여기서, '+v('g','0')+'·'+v('b','0')+': 여자 컨덕턴스·서셉턴스, '+v('R')+'·'+v('X')+': 1·2차 합성 저항·리액턴스')
row('','2.','','<b>시험 방법</b>')
row('','','1)','무부하(개방)시험')
fig(fig_test('nl'),5)
row('','','','① 방법: 고압측을 개방하고 저압측에 정격주파수의 정격전압 '+v('V','n')+'을 인가하여 여자전류 '+v('I','0')+'와 전력 '+v('W','0')+'를 측정한다.'+nt(2))
row('','','','② 원리: '+v('I','0')+'는 정격전류의 수 % 이하이므로 동손 '+v('I','0','2')+v('R','1')+'은 무시할 수 있어 전력계 지시값은 철손 '+v('P','i')+'이다.'+nt(3))
eq(r'P_i=W_0-I_0^{2}R_1\approx W_0',1)
row('','','','여기서, '+v('R','1')+': 1차 권선 저항')
row('','','2)','단락시험')
fig(fig_test('sc'),5)
row('','','','① 방법: 저압측을 단락하고 고압측 인가전압을 0부터 서서히 올려, 정격전류 '+v('I','n')+'가 흐를 때의 전압 '+v('V','s')+'(임피던스 전압)와 전력 '+v('P','s')+'(임피던스 와트)를 측정한다.'+nt(4))
row('','','','② 원리: '+v('V','s')+'는 정격전압의 수 %로 낮고 철손은 전압의 제곱에 비례하므로 무시할 수 있어 전력계 지시값은 전부하 동손 '+v('P','c')+'이다.')
eq(r'P_s \approx P_c',1)
row('','3.','','<b>변압기 정수</b>')
row('','','1)','무부하시험 → 여자 어드미턴스 '+v('Y','0')+'(저압측 기준)'+nt(5))
eq(r'\begin{gathered} Y_0=\dfrac{I_0}{V_n},\quad g_0=\dfrac{P_i}{V_n^{2}} \\[4pt] b_0=\sqrt{Y_0^{2}-g_0^{2}} \\[4pt] =\sqrt{\left(\dfrac{I_0}{V_n}\right)^{2}-\left(\dfrac{P_i}{V_n^{2}}\right)^{2}} \end{gathered}',5)
row('','','','여기서, '+v('V','n')+': 저압측 정격전압')
row('','','2)','단락시험 → 권선 임피던스 '+v('Z')+'(고압측 기준 합성값)'+nt(6))
eq(r'\begin{gathered} Z=\dfrac{V_s}{I_n},\quad R=\dfrac{P_s}{I_n^{2}} \\[4pt] X=\sqrt{Z^{2}-R^{2}} \\[4pt] =\sqrt{\left(\dfrac{V_s}{I_n}\right)^{2}-\left(\dfrac{P_s}{I_n^{2}}\right)^{2}} \end{gathered}',5)
row('','','','여기서, '+v('I','n')+': 고압측 정격전류')
row('','','3)','%값(%임피던스 %Z, %저항강하 '+v('p')+', %리액턴스강하 '+v('q')+')')
eq(r'\begin{gathered} \%Z=\dfrac{V_s}{V_n}\times100 \\[4pt] p=\dfrac{P_s}{P_n}\times100,\quad q=\sqrt{\%Z^{2}-p^{2}} \end{gathered}',3)
row('','','','여기서, '+v('V','n')+': 고압측 정격전압, '+v('P','n')+': 정격용량')
row('','4.','','<b>효율</b>'+nt(7))
eq(r'\eta=\dfrac{V_2I_2\cos\theta}{V_2I_2\cos\theta+P_i+I_2^{2}R}\times100\ [\%]',2)
row('','','','여기서 '+v('R')+'은 2차로 환산한 합성 저항이며, 철손 '+v('P','i')+'는 무부하시험, 동손 '+v('I','2','2')+v('R')+'은 단락시험 값으로 계산하며, 철손 = 동손일 때 효율이 최대이다.')
row('','5.','','<b>전압변동률</b>')
row('','','1)','정의: 무부하 2차전압과 정격 2차전압의 차를 정격 2차전압에 대한 %로 나타낸 값')
eq(r'\varepsilon=\dfrac{V_{20}-V_{2n}}{V_{2n}}\times100\ [\%]',2)
row('','','','여기서, '+v('V','20')+': 2차 무부하 전압, '+v('V','2n')+': 2차 정격전압')
row('','','2)','근사식: 벡터도의 '+v('V','20')+' ≈ '+v('V','2')+' + '+v('IR')+'cos'+v('θ')+' + '+v('IX')+'sin'+v('θ')+'를 '+v('V','2')+'로 나누면(정격전류에서 '+v('IR')+'/'+v('V','2')+' = '+v('p')+', '+v('IX')+'/'+v('V','2')+' = '+v('q')+')')
fig(fig_ph(),5)
eq(r'\varepsilon \approx p\cos\theta \pm q\sin\theta',1)
row('','','','(+ 지상 부하, − 진상 부하)'+nt(8))
row('','','3)','최대 전압변동률: '+v('ε')+'를 '+v('θ')+'로 미분하여 0으로 두면')
eq(r'\begin{gathered} \dfrac{d\varepsilon}{d\theta}=-p\sin\theta+q\cos\theta=0 \\[4pt] \therefore\ \tan\theta=\dfrac{q}{p} \end{gathered}',3)
eq(r'\begin{gathered} \cos\theta=\dfrac{p}{\%Z},\quad \sin\theta=\dfrac{q}{\%Z} \\[4pt] \therefore\ \varepsilon_{\max}=p\cdot\dfrac{p}{\%Z}+q\cdot\dfrac{q}{\%Z} \\[4pt] =\dfrac{p^{2}+q^{2}}{\%Z}=\%Z \end{gathered}',4)
row('','','','즉 역률 cos'+v('θ')+' = '+v('p')+'/%Z에서 최대이며 그 값은 %Z이다.')
row('','6.','','<b>결론(실무 적용)</b>')
row('','','1)','시험성적서의 무부하손·여자전류, 기준온도 환산 부하손, %Z를 설계값과 대조한다.'+nt(9))
row('','','2)','%Z가 크면 단락전류는 줄지만 전압변동률이 커지므로 두 요구를 절충하여 선정한다. <b class="sh-end">끝</b>'+nt(10))
BAD=lambda tex:'<span class="nt-bad">해설집</span> '+M(tex)
GOOD=lambda tex:'<span class="nt-ok">바른 식</span> '+M(tex)
NT=[
 ('구성 이유','해설집(기술계산 해설집 9번 파일 PDF 103~105쪽, 책 쪽번호 904~906)이 푼 순서 <b>시험 방법 → 정수 → 효율 → 전압변동률</b>을 그대로 따랐습니다. 문제가 요구한 세 가지(두 시험 설명 → 정수 → 전압변동률)와도 순서가 같습니다. 개요에 등가회로를 먼저 그린 것은 두 시험이 회로의 어느 부분(병렬 쪽·직렬 쪽)을 재는지 처음부터 보여 주기 위해서입니다. 채점표 ★ 등가회로 그림(4점)입니다.'),
 ('놓치면 안 되는 곳 · 인가 측','"무부하시험은 저압측에서"는 <b>저압측에 전원을 건다</b>는 뜻이고 고압측은 개방입니다. 고압측 정격전압은 시험 전원과 계기를 마련하기 어렵고 위험한 반면, 저압측에 정격전압을 걸어도 권선 1회당 전압(V/N)이 같아 철심 자속과 철손이 같기 때문입니다. 해설집은 시험하는 쪽을 그냥 "1차"라고 써서 이 구분이 드러나지 않습니다. 채점표 ★ 무부하시험(6점)입니다.'),
 ('해설집과 다른 곳 · 103쪽 철손 식','무부하시험에서 권선에 흐르는 전류는 정격전류가 아니라 여자전류 '+v('I','0')+'입니다. 그래서 빼야 할 동손은 '+v('I','0','2')+v('R','1')+'이고, 아주 작아 '+v('P','i')+' ≈ '+v('W','0')+'입니다.<div class="nt-eq">'+BAD(r'P_i=W_0-I_{1N}^{2}R_1')+'</div><div class="nt-eq">'+GOOD(r'P_i=W_0-I_0^{2}R_1\approx W_0')+'</div>'),
 ('놓치면 안 되는 곳 · 0부터 올리는 이유','고압측에서 하는 이유는 고압측 정격전류가 작아 전원·계기 용량이 작아도 되기 때문입니다. 전압을 0부터 올리는 이유는, 처음부터 정격전압을 걸면 정격전류의 100/%Z배(%Z 5%면 20배) 단락전류가 흘러 권선이 손상되기 때문입니다. "저압측을 단락하면 위험해서"는 틀린 이유입니다. 채점표 ★ 단락시험(6점)입니다.'),
 ('해설집과 다른 곳 · 104쪽 서셉턴스 식 / 환산','둘째 항은 컨덕턴스 '+v('g','0')+' = '+v('P','i')+'/'+v('V','','2')+'이므로 분모가 전압의 <b>제곱</b>이어야 단위(S)가 맞습니다. 앞의 − 부호는 유도성 서셉턴스를 나타내는 표기이고, 크기만 쓸 때는 빼도 됩니다.<div class="nt-eq">'+BAD(r'b_0=-\sqrt{\left(\dfrac{I_0}{V_{1N}}\right)^{2}-\left(\dfrac{P_i}{V_{1N}}\right)^{2}}')+'</div><div class="nt-eq">'+GOOD(r'b_0=\sqrt{\left(\dfrac{I_0}{V_n}\right)^{2}-\left(\dfrac{P_i}{V_n^{2}}\right)^{2}}')+'</div>측정한 쪽의 값은 그 쪽 기준 정수입니다. 고압측 기준 등가회로에 쓰려면 저압측에서 잰 어드미턴스를 '+v('a','','2')+'로 나눕니다('+v('a')+' = 고압측 정격전압 ÷ 저압측 정격전압, 임피던스는 '+v('a','','2')+'배·어드미턴스는 1/'+v('a','','2')+'배). 문제가 고압측 기준 정수를 요구하면 답안 3절 1)에 이 한 줄을 더 씁니다.'),
 ('해설집과 다른 곳 · 104쪽 리액턴스 식 / 표기','임피던스 '+v('Z')+'가 직각삼각형의 빗변이고 '+v('R')+'·'+v('X')+'는 나머지 두 변이므로 빼야 합니다. 해설집처럼 더하면 '+v('X')+'가 '+v('Z')+'보다 커지는 모순이 생깁니다.<div class="nt-eq">'+BAD(r'X_{21}=\sqrt{\left(\dfrac{V_s}{I_{1N}}\right)^{2}+\left(\dfrac{P_s}{I_{1N}^{2}}\right)^{2}}')+'</div><div class="nt-eq">'+GOOD(r'X=\sqrt{\left(\dfrac{V_s}{I_n}\right)^{2}-\left(\dfrac{P_s}{I_n^{2}}\right)^{2}}')+'</div><b>해설집 기호 → 이 답안 기호</b>: '+v('V','1N')+' → '+v('V','n')+', '+v('I','1N')+' → '+v('I','n')+' (시험한 쪽의 정격전압·정격전류), '+v('Z','21')+'·'+v('R','21')+'·'+v('X','21')+' → '+v('Z')+'·'+v('R')+'·'+v('X')+' (1·2차 합성값, '+v('R')+' = '+v('R','1')+' + '+v('R','2')+'′), %Z 식의 '+v('E')+' → '+v('V','n')+', %'+v('r')+' → '+v('p')+'. 답안에는 오른쪽 기호만 씁니다.'),
 ('효율 · 문제에 없어도 쓰는 이유','문제는 효율을 직접 묻지 않지만, 해설집처럼 "정수로 무엇을 계산하나"를 보여 주는 한 절로 쓰면 정수 산출의 목적이 드러납니다. 시간이 부족하면 이 절을 빼도 요구 사항은 모두 충족됩니다(약 5줄). 효율식의 '+v('R')+'은 2차로 환산한 1·2차 합성 저항입니다(전류를 2차 전류 '+v('I','2')+'로 썼기 때문).'),
 ('근거 · 근사 조건','근사식은 %Z가 작아 2차 이상의 작은 항을 버린 결과입니다. 진상 부하에서는 '+v('q')+' 항의 부호가 −가 되어 '+v('ε')+'가 음수(부하 시 전압이 오히려 높음)가 될 수 있습니다. 해설집은 '+v('ε','m')+' = √('+v('p','','2')+' + '+v('q','','2')+')로 정리했는데 이 답안의 결과와 같습니다. 채점표의 근사식(4점)과 최대 전압변동률(2점)이 이 절입니다.'),
 ('차별화 · 현장 견해','동손은 권선 저항에 비례하고 저항은 온도에 따라 변하므로, 시험성적서의 부하손은 측정 온도에서 기준온도로 환산한 값으로 비교합니다. 유입변압기는 75℃가 일반적이고, 건식(몰드)변압기는 절연 종류에 따라 기준온도가 따로 정해집니다(확인 필요). 채점표의 현장 견해(3점)입니다.'),
 ('형식 · 답안지 규칙','번호 칸에 문제 번호를 쓰고, 첫 줄에 문제 요지를 적은 뒤 답안을 씁니다. 문항이 끝나면 바로 옆에 "끝", 마지막 문항이면 줄을 바꾸어 가운데에 "이하여백"을 씁니다(답안지 유의사항 6·11번). 검은색 필기구 한 가지만 쓰고, 그림은 자를 써도 됩니다(유의사항 3·5번). 줄 수는 제1교시 답안지(한 쪽 22줄) 기준 추정입니다.'),
]
ntl=''.join('<li id="nt-%s-%d"><b>주%d · %s</b> %s</li>'%(BID,i+1,i+1,t,d) for i,(t,d) in enumerate(NT))
Z0='''<div class="nt0" id="nt-123-4-6-0"><b>주0 · 기호 읽기</b> 소리 내어 읽을 때 쓰는 표입니다. 첨자 규칙: <b>0</b> 무부하 · <b>s</b> 단락 · <b>i / c</b> 철 / 동 · <b>n</b> 정격 · <b>1 / 2</b> 1차 / 2차 · <b>′</b> 환산. 시험한 쪽(저압·고압)은 첨자가 아니라 문장으로 씁니다. 그래서 <i>V</i><sub>n</sub>은 3절 1)에서는 저압측, 3절 2)·3)에서는 고압측 정격전압입니다.<div class="nt0-t"><table class="sh-t"><tr><th>기호</th><th>읽기</th><th>뜻</th><th>처음</th></tr><tr><td>g₀ · b₀</td><td>지 제로 · 비 제로</td><td>여자 컨덕턴스(철손 몫) · 여자 서셉턴스(자화 몫)</td><td>1절</td></tr><tr><td>R · X</td><td>알 · 엑스</td><td>1·2차 합성 저항 · 리액턴스</td><td>1절</td></tr><tr><td>V₂′</td><td>브이 투 프라임</td><td>1차로 환산한 2차전압</td><td>1절 그림</td></tr><tr><td>I₀</td><td>아이 제로</td><td>무부하 때 흐르는 여자전류</td><td>2절 1)</td></tr><tr><td>W₀</td><td>더블유 제로</td><td>무부하시험 전력계 지시값</td><td>2절 1)</td></tr><tr><td>P<sub>i</sub></td><td>피 아이</td><td>철손(iron)</td><td>2절 1)</td></tr><tr><td>R₁</td><td>알 원</td><td>1차 권선 저항</td><td>2절 1)</td></tr><tr><td>V<sub>n</sub> · I<sub>n</sub></td><td>브이 엔 · 아이 엔</td><td>시험한 쪽의 정격전압 · 정격전류</td><td>2절</td></tr><tr><td>V<sub>s</sub></td><td>브이 에스</td><td>정격전류를 흘리는 데 필요한 전압(임피던스 전압)</td><td>2절 2)</td></tr><tr><td>P<sub>s</sub></td><td>피 에스</td><td>단락시험 전력계 지시값(임피던스 와트)</td><td>2절 2)</td></tr><tr><td>P<sub>c</sub></td><td>피 씨</td><td>동손(copper)</td><td>2절 2)</td></tr><tr><td>Y₀</td><td>와이 제로</td><td>여자 어드미턴스</td><td>3절 1)</td></tr><tr><td>Z</td><td>제트</td><td>합성 임피던스</td><td>3절 2)</td></tr><tr><td>%Z · p · q</td><td>퍼센트 제트 · 피 · 큐</td><td>%임피던스 · %저항강하 · %리액턴스강하</td><td>3절 3)</td></tr><tr><td>P<sub>n</sub></td><td>피 엔</td><td>정격용량</td><td>3절 3)</td></tr><tr><td>V₂ · I₂</td><td>브이 투 · 아이 투</td><td>2차 전압 · 전류</td><td>4절</td></tr><tr><td>η</td><td>에타</td><td>효율</td><td>4절</td></tr><tr><td>V₂₀</td><td>브이 투 제로</td><td>2차 무부하 전압</td><td>5절</td></tr><tr><td>V<sub>2n</sub></td><td>브이 투 엔</td><td>2차 정격전압</td><td>5절</td></tr><tr><td>ε</td><td>입실론</td><td>전압변동률</td><td>5절</td></tr><tr><td>θ</td><td>세타</td><td>부하 역률각</td><td>5절</td></tr></table></div></div>'''
nts=('<div class="bkr nt"><span class="tag">답안 해설 — 기호 읽기 · 왜 이렇게 썼나 · 놓치면 안 되는 곳 · 해설집과 다른 곳</span>'+Z0+'<ol class="nt-l">'+ntl+'</ol>'
 '<p class="sh-how"><b>채점표와 맞추기</b> · ★ 등가회로(4점) = 1절 · ★ 무부하시험(6점) = 2절 1)·3절 1) · ★ 단락시험(6점) = 2절 2)·3절 2)·3) · 근사식(4점) = 5절 2) · 최대 전압변동률(2점) = 5절 3) · 현장 견해(3점) = 6절</p></div>')
TBR=[['구분','무부하시험','단락시험'],['결선·인가','고압측 개방, 저압측 정격전압','저압측 단락, 고압측 0부터 상승'],['전압계','정격전압 '+v('V','n'),'임피던스 전압 '+v('V','s')],['전류계','여자전류 '+v('I','0'),'정격전류 '+v('I','n')],['전력계','철손 '+v('P','i'),'동손 '+v('P','s')],['무시','동손','철손'],['정수',v('Y','0')+', '+v('g','0')+', '+v('b','0'),v('Z')+', '+v('R')+', '+v('X')+', %Z']]
TBL='<table class="sh-t">'+''.join('<tr>'+''.join(('<th>%s</th>' if i==0 or j==0 else '<td>%s</td>')%c for j,c in enumerate(r))+'</tr>' for i,r in enumerate(TBR))+'</table>'
# ---------- render math
json.dump([[t,1] for t in MATH],open('m8.json','w'))
subprocess.run(['node','tex2svg.js','m8.json','m8.out'],check=True)
SVGS=json.load(open('m8.out'))
def mfill(x): return re.sub(r'@@M(\d+)@@',lambda m:SVGS[int(m.group(1))],x)
# ---------- line estimate & assemble
CPL=28; PG=22
out=[]; used=0; page=1
def addlines(n):
    global used,page
    used+=n
    while used>=PG*page:
        out.append('<div class="sh-pg">— 여기까지 약 %d쪽 (추정) —</div>'%page); page+=1
for r in ROWS:
    if r[0]=='row':
        _,c1,c2,c3,txt,_l=r
        plain=re.sub('<[^>]+>','',txt); plain=re.sub(r'주\d','',plain)
        indent=0 if c1 else (0 if c2 else 1)
        n=max(1,math.ceil(len(plain)/(CPL-indent*2)))
        out.append('<div class="sh-r"><span>%s</span><span>%s</span><span>%s</span><div>%s</div></div>'%(c1,c2,c3,txt)); addlines(n)
    elif r[0]=='fig':
        out.append('<div class="sh-fig">%s</div>'%r[1]); addlines(r[2])
    elif r[0]=='eq':
        out.append('<div class="sh-eq">%s</div>'%r[1]); addlines(r[2])
    else:
        out.append('<div class="sh-fig">%s</div>'%r[1]); addlines(r[2])
total=used
sheet='<div class="sheet">'+''.join(out)+'</div>'
ans=('<div class="bkr ans"><span class="tag">모범답안 · 25점형 · 답안지 양식 그대로</span>'
 '<p class="sh-how">시험 답안지처럼 왼쪽부터 <b>번호 칸 → 1. 칸 → 1) 칸 → 본문</b>입니다. 줄 친 칸은 답안지의 한 줄이고, 그림과 식은 본문 칸에 직접 그립니다. 분홍색 <span class="sh-n">주1</span>은 학습용 표시라 답안지에는 쓰지 않으며, 누르면 아래 해설로 갑니다. 분량은 약 %d줄, 답안지 %.1f쪽 정도입니다(한 쪽 22줄, 한 줄 약 %d자로 잡은 추정치입니다). 시간이 부족하면 4절 효율을 빼도 됩니다(약 5줄). 해설집 풀이에서 틀린 세 곳은 바른 식으로 고쳐 답안에 넣었고, 어디가 틀렸는지는 아래 해설의 "해설집과 다른 곳"에 있습니다.</p>'%(total,total/22,CPL)+
 '<p class="sh-how"><b>10점형으로 쓸 때</b> · 136-1-12(두 시험 설명): 1절의 그림 + 2·3절, 약 1.5쪽 · 130-1-9(최대 전압변동률 = %Z 증명): 5절을 벡터도부터 자세히, 약 1쪽</p>'+
 mfill(sheet)+'</div>')
num=('<p><b>숫자로 확인</b> 단상 10 kVA, 2,200/220 V (권수비 '+v('a')+' = 10)</p><ol>'
 '<li>무부하시험(저압측 220 V): '+v('I','0')+' = 1.0 A(정격전류 45.5 A의 2.2%), '+v('P','i')+' = 80 W → '+v('Y','0')+' = 1.0/220 = 4.55×10<sup>−3</sup> S, '+v('g','0')+' = 80/220² = 1.65×10<sup>−3</sup> S, '+v('b','0')+' = 4.23×10<sup>−3</sup> S (저압측 기준). 고압측 기준은 100으로 나누어 4.55×10<sup>−5</sup>, 1.65×10<sup>−5</sup>, 4.23×10<sup>−5</sup> S.</li>'
 '<li>단락시험(고압측 2,200 V): '+v('V','s')+' = 110 V, '+v('P','s')+' = 300 W, '+v('I','n')+' = 10,000/2,200 = 4.545 A → '+v('Z')+' = 24.2 Ω, '+v('R')+' = 14.52 Ω, '+v('X')+' = 19.36 Ω, %Z = 5%, '+v('p')+' = 3%, '+v('q')+' = 4%.</li>'
 '<li>전압변동률: 지상 역률 0.8이면 3×0.8 + 4×0.6 = 4.8%, 진상 역률 0.8이면 3×0.8 − 4×0.6 = 0%. 최대값은 역률 '+v('p')+'/%Z = 0.6(지상)에서 5% = %Z.</li></ol>')
say=('<p><b>소리 내어 30초</b> "변압기 특성은 등가회로 정수로 계산한다. 병렬 쪽은 무부하시험으로 잰다. 고압측을 열고 저압측에 정격전압을 걸면 여자전류만 흘러 동손이 무시되니 전력계가 철손을 가리킨다. 직렬 쪽은 단락시험으로 잰다. 저압측을 묶고 고압측 전압을 0부터 올려 정격전류를 흘리면 전압이 수 %뿐이라 철손이 무시되니 전력계가 동손을 가리킨다. 이렇게 얻은 %저항강하 '+v('p')+'와 %리액턴스강하 '+v('q')+'로 전압변동률은 '+v('p')+'cos'+v('θ')+' + '+v('q')+'sin'+v('θ')+'이고, 최대값은 %Z다."</p>')
more=('<div class="bkr more"><details><summary>더 보기 — 두 시험 비교표 · 외우는 법 · 숫자로 확인 · 소리 내어 30초</summary>'
 '<p><b>두 시험 비교표</b></p>'+TBL+'<p><b>외우는 법</b> '+memo+'</p>'+num+say+'</details></div>')
nts=mfill(nts)
tail=blk.rstrip().rfind('</div></details>')
newblk=blk[:s0]+ans+nts+more+blk[tail:]
h=h[:a]+newblk+h[b:]
# ---------- CSS once
CSS='''<style id="sheet-css">
.bkr.ans{background:#fff}
.sh-how{font-size:14px;line-height:1.75;color:var(--soft);margin:2px 0 8px}
.sheet{border:1.5px solid #333;background:#fff;margin:10px 0 6px;color:#1f1f1f;font-family:var(--sans)}
.sh-r{display:grid;grid-template-columns:28px 22px 24px minmax(0,1fr);font-size:15px;line-height:30px;background:repeating-linear-gradient(to bottom,transparent 0 29px,#d9d9d9 29px 30px)}
.sh-r>span{border-right:1px dotted #c8c8c8;text-align:center;font-weight:700;font-size:14px}
.sh-r>div{padding:0 6px 0 7px;word-break:keep-all;overflow-wrap:break-word}
.sh-r sub,.sh-r sup,.sh-t sub,.sh-t sup{line-height:0}
.sh-eq{padding:4px 6px 4px 74px;overflow-x:auto;border-bottom:1px solid #d9d9d9}
.sh-eq mjx-container[display="true"]{margin:4px 0!important;text-align:left!important}
.sh-fig{padding:6px 4px;border-bottom:1px solid #d9d9d9;overflow-x:auto}
.sh-t{border-collapse:collapse;width:100%;font-size:13.5px;line-height:1.5}
.sh-t th,.sh-t td{border:1px solid #bbb;padding:5px 6px;text-align:left;vertical-align:top}
.sh-t th{background:#f3f0ea;font-weight:700}
.sh-pg{text-align:center;font-size:11.5px;color:#8a8a8a;background:#f6f6f6;line-height:22px;border-bottom:1px solid #d9d9d9}
.sh-n{display:inline-block;font-size:11px;line-height:17px;padding:0 6px;border-radius:9px;background:#f6d9cf;color:#8a3a1e;font-weight:700;text-decoration:none;vertical-align:middle;margin-left:3px}
.sh-end{margin-left:8px}
.bkr.nt .nt-l{padding-left:0;list-style:none;margin:6px 0}
.bkr.nt .nt-l li{margin:0 0 10px;padding:8px 10px;border-left:3px solid #e2b9a8;background:#fbf7f2}
.bkr.nt .nt-l li:target{background:#fdebe3}
.bkr.more summary{cursor:pointer;font-weight:600;color:var(--accent)}
.bkr.more .sh-t{margin:4px 0 10px}
.nt-eq{margin:6px 0;overflow-x:auto}
.nt-eq mjx-container{margin:0!important;display:inline-block!important}
.nt-bad,.nt-ok{display:block;width:fit-content;margin-bottom:2px;font-size:11.5px;font-weight:700;padding:0 6px;border-radius:4px;margin-right:6px;vertical-align:middle}
.nt-bad{background:#f3d6d0;color:#9a2a17}
.nt0{margin:6px 0 12px;padding:8px 10px;border-left:3px solid #9cc3a8;background:#f3f8f4;font-size:14.5px;line-height:1.75}
.nt0:target{background:#e3f1e7}
.nt0-t{overflow-x:auto;margin-top:6px}
.nt0-t .sh-t td:first-child,.sym-box .sh-t td:first-child{white-space:nowrap;font-weight:700}\n.nt0-t .sh-t td:last-child{white-space:nowrap}
.nt-ok{background:#d9ecdf;color:#24603c}
@media (max-width:420px){.sh-r{grid-template-columns:24px 20px 22px minmax(0,1fr)}.sh-eq{padding-left:20px}}
</style>'''
if 'id="sheet-css"' not in h:
    h=h.replace('</head>',CSS+'</head>',1)
# ---------- global symbol rule box
SYM='''<div class="sym-box" id="sym-rule" style="border:1px solid #d8cdb8;border-left:4px solid #3f7d5c;border-radius:0 8px 8px 0;background:#f6faf7;padding:12px 14px;margin:18px 0;font-family:var(--sans);font-size:15.5px;line-height:1.85"><p style="margin:0 0 8px;font-weight:700">기호 규칙 · 테마 1의 모든 답안이 이 규칙 하나만 씁니다</p><div style="overflow-x:auto"><table class="sh-t"><tr><th>첨자</th><th>뜻</th><th>예</th></tr><tr><td>0</td><td>무부하(여자)</td><td><i>I</i><sub>0</sub> 여자전류, <i>Y</i><sub>0</sub>, <i>g</i><sub>0</sub>, <i>b</i><sub>0</sub>, <i>W</i><sub>0</sub>, <i>V</i><sub>20</sub> 2차 무부하 전압</td></tr><tr><td>s</td><td>단락(short)</td><td><i>V</i><sub>s</sub> 임피던스 전압, <i>P</i><sub>s</sub> 임피던스 와트</td></tr><tr><td>i / c</td><td>철(iron) / 동(copper)</td><td><i>P</i><sub>i</sub> 철손, <i>P</i><sub>c</sub> 동손</td></tr><tr><td>n</td><td>정격(rated)</td><td><i>V</i><sub>n</sub>, <i>I</i><sub>n</sub>, <i>P</i><sub>n</sub>, <i>V</i><sub>2n</sub> 2차 정격전압</td></tr><tr><td>1 / 2</td><td>1차 / 2차</td><td><i>V</i><sub>2</sub>, <i>R</i><sub>1</sub></td></tr><tr><td>′</td><td>다른 쪽으로 환산한 값</td><td><i>R</i><sub>2</sub>′ = <i>a</i><sup>2</sup><i>R</i><sub>2</sub> (자세한 규칙은 CORE 01 5단계 앞 “기호 교통정리” 상자)</td></tr></table></div><p style="margin:8px 0">시험한 쪽(저압측·고압측)은 첨자로 붙이지 않고 <b>문장으로</b> 씁니다. 예: “저압측 정격전압 <i>V</i><sub>n</sub>”. 답안에서는 식 바로 아래 “여기서,” 줄로 기호를 처음 한 번 정의합니다.</p><div style="overflow-x:auto"><table class="sh-t"><tr><th>해설집 기호</th><th>이 자료 기호</th></tr><tr><td><i>V</i><sub>1N</sub>, <i>I</i><sub>1N</sub>, <i>E</i></td><td><i>V</i><sub>n</sub>, <i>I</i><sub>n</sub> (시험한 쪽의 정격값)</td></tr><tr><td><i>Z</i><sub>21</sub>, <i>R</i><sub>21</sub>, <i>X</i><sub>21</sub></td><td><i>Z</i>, <i>R</i>, <i>X</i> (1·2차 합성값)</td></tr><tr><td>%<i>r</i>, %<i>x</i>, <i>ε</i><sub>m</sub></td><td><i>p</i>, <i>q</i>, <i>ε</i><sub>max</sub></td></tr></table></div><p style="margin:6px 0 0;font-size:14px;color:#6b5a48">해설집 기호는 답안에 쓰지 않고, 각 답안 해설의 “해설집과 다른 곳”에서만 대응을 보여 줍니다.</p></div>
'''
k=h.find('<h2 class="ct">변압기 등가회로'); assert k>0
if 'id="sym-rule"' not in h: h=h[:k]+SYM+h[k:]
# ---------- rev log
REV=('<li><b>rev.13</b>2026-11-22 · 기호 정리: 테마 1 앞에 “기호 규칙” 상자(첨자 뜻 표, 해설집 기호 대응표) 추가. 123-4-6 답안의 두 글자 첨자(V<sub>Ln</sub>, I<sub>Hn</sub> 등)를 없애고 시험한 쪽은 문장으로 표기, 식마다 “여기서,” 기호 정의 줄 추가, 답안 해설 맨 앞에 “주0 · 기호 읽기” 표 추가, 해설집과 다른 곳의 바른 식을 이 자료 기호로 통일</li>'+'<li><b>rev.12</b>2026-11-22 · 123-4-6 모범답안을 해설집 풀이와 하나로 통일: 해설집 순서(시험 방법 → 정수 → 효율 → 전압변동률)로 재배열하고 해설집의 틀린 식 세 곳을 바른 식으로 고쳐 답안에 반영, 따로 있던 “해설집 풀이 정정” 칸은 삭제하고 틀린 곳은 답안 해설 주3·주5·주6(해설집 식과 바른 식 나란히)으로 옮김. 효율 절 추가, 두 시험 비교표는 더 보기로 이동</li>'+'<li><b>rev.11</b>2026-11-22 · 해설집 원형 123-4-6을 시험 답안지 양식(번호·1.·1) 칸, 줄 수 추정) 모범답안으로 다시 씀(시범). 출발식·가정·유도 순서·답안 목차를 답안 본문에 녹이고, 구성 이유·놓치면 안 되는 곳은 “답안 해설(주1~주7)”로, 외우는 법·숫자 예시는 “더 보기”로 옮김. 숫자 예시는 저압측 무부하시험 기준으로 고침. 시험 회로·등가회로·벡터도 그림 4개 추가</li>'
 '<li><b>rev.10</b>2026-11-21 · CORE 01 8단계 전: 입체 스케치(Dyn11·Y-Y-Δ)와 몰드 코일 단면 그림 추가, 첨두파 설명을 “자속 → 특성 곡선 → 전류” 3단 그림으로 교체, 3고조파 크기 0.3 → 0.22로 정정, 자속 위상(전압보다 90° 늦음) 문구 보완</li>'
 '<li><b>rev.9</b>2026-11-20 · CORE 01~04를 이야기 구조로 연결(이 장의 줄거리, 1~4부 구분, 단계 끝 “다음 걸음”, 1부 마무리, 뼈대 “← n단계” 표시, 템플릿 연결표). CORE 01 8단계 전에 결선도(단상·Dyn11·Y-Y-Δ)와 고조파·영상 설명 상자 추가</li>'
 '<li><b>rev.8</b>2026-11-19 · CORE 01·02 연결 상자 보강: 7단계 앞 진상·지상 기준과 벡터도, 5단계 임피던스 전압, 7·8단계 앞 p·q와 ε<sub>max</sub>, 기호 교통정리(프라임 ′), 이해용·답안용 표현 표, CORE 02 3단계 앞 부하율 설명. 파일 이름 정리</li>')
i=h.find('<details class="revlog">'); j=h.find('<ol>',i)+4
h=h[:j]+REV+h[j:]
h=re.sub(r'(<details class="revlog"><summary>개정 이력 — 지금 보는 판은 )rev\.7 \([^)]*\)',r'\1rev.13 (2026-11-22 · 기호 규칙 통일 · 123-4-6 기호 정의 보강)',h,count=1)
open(DST,'w',encoding='utf-8').write(h)
print('lines',total,'pages',round(total/22,2),'math',len(MATH))
