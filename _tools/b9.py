import sys,re;sys.path.insert(0,'.')
from sheetlib import Sheet,v
from b4 import tbh
from figs7 import fig_cross,fig_eqv,fig_phasor,fig_laglead,fig_occscc

CSS='''<style id="core5-css">
.hook{font-family:var(--sans);font-size:19px;font-weight:800;line-height:1.55;color:var(--ink);background:#fff7ec;border:2px solid #e8b980;border-radius:10px;padding:16px 18px;margin:16px 0 22px}
.hook small{display:block;font-size:12px;font-weight:700;letter-spacing:.12em;color:var(--accent);margin-bottom:6px}
.stp{font-family:var(--sans);font-size:17px;font-weight:800;color:var(--accent);margin:34px 0 10px;border-bottom:2px solid #f0dcc6;padding-bottom:6px}
.stp .n{display:inline-block;background:var(--accent);color:#fff;border-radius:12px;font-size:12px;padding:2px 9px;margin-right:8px;vertical-align:2px}
.term{border-left:4px solid #9cc3a8;background:#f3f8f4;border-radius:0 6px 6px 0;padding:9px 13px;margin:10px 0;font-family:var(--sans);font-size:15px;line-height:1.75}
.term b.t{color:#1f5135}.term .an{display:block;color:#5c574f}.term .df{display:block;color:var(--ink)}
.term .an::before{content:"비유 · ";font-weight:700;color:#8a7f70}.term .df::before{content:"정의 · ";font-weight:700;color:#1f5135}
.eqm{font-family:var(--sans);font-size:14.5px;line-height:1.7;color:#24392F;background:#eef4f0;border-radius:6px;padding:7px 12px;margin:-4px 0 14px}
.eqm::before{content:"물리적 의미 · ";font-weight:700}
.chain{font-family:var(--sans);font-size:15px;line-height:1.8;margin:12px 0;padding:0;list-style:none}
.chain li{position:relative;padding:8px 12px 8px 40px;margin:0 0 8px;background:#fbfaf6;border:1px solid #ece4d6;border-radius:8px}
.chain li::before{content:attr(data-n);position:absolute;left:10px;top:8px;width:22px;height:22px;border-radius:11px;background:#c9692f;color:#fff;font-size:12px;font-weight:700;text-align:center;line-height:22px}
.chain li .k{font-weight:800;color:#8a3a1e}
.keyline{border-left:4px solid #c9692f;background:#fff4ea;border-radius:0 6px 6px 0;padding:10px 14px;margin:14px 0;font-family:var(--sans);font-size:15px;line-height:1.8}
.card10{border:1px solid #d9cfbf;border-radius:8px;margin:10px 0;background:#fff;font-family:var(--sans)}
.card10 summary{cursor:pointer;padding:9px 13px;font-weight:700;color:#5b4a36}
.card10 summary::before{content:"10초 카드 · ";color:var(--accent)}
.card10 div{padding:0 13px 11px;font-size:14.8px;line-height:1.75}
.feyn{border:2px solid #9cc3a8;border-radius:10px;padding:14px 15px;margin:18px 0;background:#f7fbf8;font-family:var(--sans)}
.feyn h4{margin:0 0 8px;font-size:16px;color:#1f5135}
.feyn .fq{font-weight:700;font-size:15.5px;margin:14px 0 6px;line-height:1.6}
.feyn textarea{width:100%;box-sizing:border-box;min-height:92px;font:15px/1.6 var(--sans);padding:9px 10px;border:1px solid #b9cfc0;border-radius:6px;background:#fff;resize:vertical}
.feyn details{margin:6px 0 4px}
.feyn details summary{display:inline-block;cursor:pointer;background:#2f6b4a;color:#fff;border-radius:16px;padding:5px 14px;font-size:13.5px;font-weight:700}
.feyn details div{margin-top:8px;padding:10px 12px;background:#fff;border:1px dashed #9cc3a8;border-radius:6px;font-size:15px;line-height:1.8}
.feyn .gap{font-size:13px;color:#6b665e;margin-top:6px}
table.cmp{border-collapse:collapse;width:100%;font-family:var(--sans);font-size:14px;line-height:1.55}
table.cmp th{background:#f1e6d8;padding:7px 6px;text-align:left;border:1px solid #e0d3c0}
table.cmp td{padding:7px 6px;border:1px solid #e9dfd0;vertical-align:top}
</style>'''
JS='''<script>(function(){var P='pe141-feyn::';document.querySelectorAll('.feyn textarea[data-k]').forEach(function(t){try{var v=localStorage.getItem(P+t.dataset.k);if(v)t.value=v;}catch(e){}t.addEventListener('input',function(){try{localStorage.setItem(P+t.dataset.k,t.value)}catch(e){}});});})();</script>'''

def term(t,an,df): return '<div class="term"><b class="t">%s</b><span class="an">%s</span><span class="df">%s</span></div>'%(t,an,df)
def fig(svg): return '<div class="sh-fig" style="margin:10px 0">%s</div>'%svg

def core07_body(S):
    M=S.M
    def EQ(tex,mean): return '<div class="eqn">%s</div><p class="eqm">%s</p>'%(M(tex),mean)
    x=''
    x+='<div class="hook"><small>핵심 질문</small>부하가 늘거나 역률이 바뀌면 발전기 단자전압은 왜 변하고, 무엇을 조정해 지키는가?</div>'
    # Step 1
    x+='<h3 class="stp"><span class="n">STEP 1</span>구조와 직관 — 돌아가는 자석과 둘러싼 코일</h3>'
    x+=fig(fig_cross())
    x+='<p>자전거 바퀴에 붙은 작은 발전기(다이나모)를 떠올리면 됩니다. 바퀴가 자석을 돌리면 옆 코일에 전기가 생기고, 빨리 돌수록·자석이 셀수록 전기가 셉니다. 발전소 발전기도 똑같습니다. 다만 자석을 <b>직류 전자석</b>으로 만들어 세기를 손잡이(계자전류)로 조절하고, 코일을 120°씩 세 벌 감아 3상 전기를 꺼냅니다.</p>'
    x+=term('계자(界磁)','회전하는 “자석” 역할.','회전자 권선에 직류 '+v('I','f')+'를 흘려 자속 Φ를 만드는 부분.')
    x+=term('전기자(電機子)','자석 둘레에서 전기를 “받아 내는” 코일.','고정자 슬롯에 감긴 3상 권선. 기전력이 유기되고 부하전류가 흐른다.')
    x+=term('동기(同期)','회전자가 계통 주파수와 “발맞춰” 도는 것.','회전수 '+v('N')+' = 120'+v('f')+'/'+v('p')+'로 주파수와 회전속도가 고정된 기계.')
    x+='<details class="card10"><summary>왜 계자는 돌고 전기자는 서 있나?</summary><div>큰 전류(수천 A)가 나오는 전기자를 고정해 두면 슬립링 없이 바로 꺼낼 수 있고 절연·냉각도 쉽습니다. 돌아가는 쪽에는 작은 직류(계자전류)만 넣으면 됩니다.</div></details>'
    # Step 2
    x+='<h3 class="stp"><span class="n">STEP 2</span>핵심 메커니즘 — 원인 → 현상 → 결과</h3>'
    x+='<ol class="chain">'
    x+='<li data-n="1"><span class="k">원인</span> 계자전류 '+v('I','f')+'가 자속 Φ를 만들고, 회전하는 Φ가 전기자 코일을 지나며 기전력 '+v('E')+'를 만든다.</li>'
    x+='<li data-n="2"><span class="k">현상</span> 부하전류 '+v('I')+'가 흐르면 전기자 코일도 자속을 만들어 계자 자속을 건드린다(전기자 반작용). 이 효과와 누설을 합쳐 리액턴스 '+v('X','s')+' 하나로 본다.</li>'
    x+='<li data-n="3"><span class="k">결과</span> 단자전압 '+v('V')+'는 '+v('E')+'에서 '+v('X','s')+'의 전압강하만큼 달라지고, 그 크기와 방향은 <b>전류의 위상(역률)</b>이 정한다.</li>'
    x+='</ol>'
    x+='<p><b>① 기전력은 어디서 오나</b></p>'
    x+=EQ(r'E=4.44\,f\,N\,\Phi\,k_w','자속이 셀수록(Φ), 빨리 돌수록(f), 많이 감을수록(N) 전압이 크다. 주파수는 계통이 정하므로 운전 중 손잡이는 Φ, 즉 계자전류뿐이다.')
    x+='<details class="card10"><summary>4.44는 어디서?</summary><div>반 주기 동안 자속이 +Φ에서 −Φ로 2Φ 변하므로 평균 기전력은 4'+v('f')+v('N')+'Φ, 정현파의 실효값/평균값 1.11을 곱해 4 × 1.11 = 4.44입니다.</div></details>'
    x+='<p><b>② 동기리액턴스 '+v('X','s')+' — 발전기 안의 “보이지 않는 코일”</b></p>'
    x+=term('전기자 반작용','짐을 많이 실을수록 엔진 소리가 달라지듯, 부하전류가 발전기 속 자속을 바꾸는 것.','전기자 전류가 만든 자속이 계자 자속을 줄이거나(감자) 늘리는(증자) 현상.')
    x+=fig(fig_eqv())
    x+=EQ(r'\dot V=\dot E-jX_s\dot I','단자전압은 기전력에서 내부 리액턴스 전압강하를 뺀 것이다. 저항은 작아 무시한다.')
    x+=fig(fig_phasor())
    x+='<p><b>③ 역률이 단자전압을 바꾸는 이유</b> — 같은 '+v('E')+'라도 전류가 늦으면(지상) <i>jX</i><sub>s</sub><i>I</i>가 '+v('V')+'를 거의 정면으로 깎고, 앞서면(진상) 오히려 '+v('V')+'를 밀어 올립니다.</p>'
    x+=fig(fig_laglead())
    x+='<div class="keyline">그래서 <b>지상 부하가 늘면 단자전압이 떨어지고</b>, AVR은 '+v('V')+'를 재어 계자전류를 늘려 '+v('E')+'를 키워 되돌린다. 이것이 핵심 질문의 앞부분 답이다.</div>'
    x+='<p><b>④ 내보내는 전력 — 벡터도에서 바로 읽기</b></p>'
    x+=EQ(r'P=\dfrac{EV}{X_s}\sin\delta','유효전력은 두 전압의 곱을 사이 리액턴스로 나누고, 두 전압이 벌어진 각 δ의 sin을 곱한 것이다. 원동기가 힘을 더 주면 δ가 커져 P가 늘고, δ = 90°가 한계다.')
    x+='<details class="card10"><summary>왜 sin δ인가?</summary><div>벡터도에서 '+v('E')+' sin δ(점선 높이)는 <i>X</i><sub>s</sub><i>I</i> cos θ와 같은 길이입니다. 양변에 '+v('V')+'/'+v('X','s')+'를 곱하면 '+v('V')+v('I')+' cos θ = '+v('E')+v('V')+' sin δ/'+v('X','s')+'.</div></details>'
    x+=EQ(r'Q=\dfrac{EV\cos\delta-V^2}{X_s}','무효전력은 '+v('E')+'의 크기가 정한다. '+v('E')+' cos δ &gt; '+v('V')+'(과여자)면 내보내고, 작으면(부족여자) 받아들인다.')
    x+='<p><b>⑤ 단락비 '+v('K','s')+' — 발전기의 “체격” 지표</b></p>'
    x+=fig(fig_occscc())
    x+=EQ(r'K_s=\dfrac{I_{f0}}{I_{fs}}=\dfrac{1}{X_s\,[\mathrm{pu}]}','단락비가 크다 = 동기리액턴스가 작다 = 부하가 변해도 전압이 덜 흔들리고 안정도가 좋다. 대신 같은 전압을 내려면 철심·계자가 커져 무겁고 비싸다.')
    x+='<details class="card10"><summary>왜 역수가 되나?</summary><div>3상 단락에서는 기전력 전부가 '+v('X','s')+'에 걸립니다. 정격전류 1 pu를 흘리는 '+v('I','fs')+'가 만드는 기전력은 '+v('X','s')+' × 1. 기전력이 계자전류에 비례하면 1 pu 기전력을 내는 '+v('I','f0')+'는 '+v('I','fs')+'의 1/'+v('X','s')+'배입니다.</div></details>'
    x+='<div class="tw"><table class="cmp"><tr><th></th><th>단락비 큼(철기계)</th><th>단락비 작음(동기계)</th></tr><tr><td>X<sub>s</sub></td><td>작음</td><td>큼</td></tr><tr><td>전압변동·안정도</td><td>작음·유리</td><td>큼·불리(AVR로 보완)</td></tr><tr><td>크기·효율</td><td>크고 무거움, 철손 큼</td><td>작고 가벼움</td></tr><tr><td>대표</td><td>수차발전기(저속)</td><td>터빈발전기(고속)</td></tr></table></div>'
    x+='<div class="warn"><h4>적용 조건</h4><p>'+v('P')+' = '+v('E')+v('V')+' sin δ/'+v('X','s')+'는 원통형 회전자·저항 무시·정상상태 식입니다. 돌극기(수차)는 '+v('X','d')+' ≠ '+v('X','q')+'라 릴럭턴스 전력이 더해집니다(아래 71-1-4 상자).</p></div>'
    # Step 3
    x+='<h3 class="stp"><span class="n">STEP 3</span>한눈에 끝내는 비교표 — 핵심 질문의 정답</h3>'
    x+='<div class="tw"><table class="cmp"><tr><th>무엇이 흔들릴 때</th><th>원인</th><th>담당 장치</th><th>조절 대상</th></tr>'
    x+='<tr><td>단자전압이 떨어짐</td><td>지상 부하 증가 → 전기자 반작용(감자) + X<sub>s</sub> 강하</td><td>AVR·여자기</td><td>계자전류 → E</td></tr>'
    x+='<tr><td>단자전압이 오름</td><td>진상 부하(경부하 선로 충전) → 증자</td><td>AVR(부족여자, UEL 한계)</td><td>계자전류 ↓</td></tr>'
    x+='<tr><td>주파수가 떨어짐</td><td>유효 부하 증가 → 원동기 입력 &lt; 전기 출력 → 감속</td><td>조속기</td><td>터빈 입력 → P, δ</td></tr>'
    x+='<tr><td>병렬 발전기 무효전력 불균형</td><td>E 크기 차 → 무효 순환전류</td><td>AVR</td><td>계자전류</td></tr>'
    x+='<tr><td>탈조 위험</td><td>P 과다·E 과소로 δ → 90°</td><td>여자(속응·PSS)·출력 제한</td><td>E, P</td></tr></table></div>'
    x+='<div class="keyline"><b>정답 한 줄</b> — 단자전압은 전기자 반작용과 '+v('X','s')+' 강하 때문에 부하의 크기와 역률에 따라 변하고, <b>전압·무효전력은 계자(AVR)</b>, <b>주파수·유효전력은 원동기(조속기)</b>로 지킨다.</div>'
    # Step 4
    x+='<h3 class="stp"><span class="n">STEP 4</span>진짜 파인만 체크 — 내 언어로 설명하기</h3>'
    qs=[('c07-q1','지상 부하가 늘면 단자전압은 왜 떨어지고, AVR은 무엇을 바꿔 되돌리나?','부하전류가 늦은 위상이면 전기자 전류가 만든 자속이 계자 자속을 깎습니다(감자). 등가회로로는 <i>jX</i><sub>s</sub><i>I</i>가 V와 거의 같은 방향으로 V를 깎는 꼴입니다. AVR은 단자전압을 재어 계자전류를 늘리고, 그러면 자속과 E가 커져 V가 돌아옵니다. <b>빈틈 점검</b>: “감자”와 “벡터도에서 jX<sub>s</sub>I 방향”을 둘 다 말했나요?'),
        ('c07-q2','P = EV sin δ / X<sub>s</sub>를 벡터도로 설명해 보라. 왜 sin δ인가?','벡터도에서 E 끝을 V 축으로 내린 높이 E sin δ는 X<sub>s</sub>I cos θ와 같은 길이입니다. 전류의 V 방향 성분 I cos θ가 유효전력을 나르므로, 양변에 V/X<sub>s</sub>를 곱하면 P = VI cos θ = EV sin δ/X<sub>s</sub>. 원동기가 더 밀면 E가 V보다 더 앞서(δ↑) 전력이 늘고, 90°에서 최대입니다. <b>빈틈 점검</b>: 적용 조건(원통형, R 무시)을 말했나요?'),
        ('c07-q3','단락비가 크다는 것은 무엇을 뜻하고, 장단점은?','단락비는 무부하 정격전압을 내는 계자전류 ÷ 3상 단락에서 정격전류를 흘리는 계자전류이고, 단위법 동기리액턴스의 역수입니다. 크면 X<sub>s</sub>가 작아 전압변동이 작고 안정도가 좋지만, 철심·계자가 커져 무겁고 비쌉니다. 수차발전기가 크고, 터빈발전기는 작습니다. <b>빈틈 점검</b>: OCC·SCC 그래프에서 I<sub>f0</sub>, I<sub>fs</sub>를 짚을 수 있나요?')]
    x+='<div class="feyn"><h4>먼저 아래 칸에 내 말로 쓰고(또는 소리 내어 말하고), 그다음 모범 해설을 펼쳐 빈틈을 찾으세요.</h4>'
    for k,q,a in qs:
        x+='<p class="fq">'+q+'</p><textarea data-k="%s" placeholder="기호 없이 내 말로 3~4문장"></textarea><details><summary>모범 직관 해설 보기</summary><div>%s</div></details>'%(k,a)
    x+='<p class="gap">적은 내용은 이 기기 브라우저에만 저장됩니다(다른 기기와 공유되지 않음).</p></div>'
    return x

def rebuild_core07(h):
    a=h.find('<section id="c-syngen">'); assert a>0
    i=h.find('<details class="bk"',a)
    sec=h[a:i]
    hstart=sec.find('<div class="hr"></div>')+len('<div class="hr"></div>')
    keep_tail=sec.rfind('<h3 class="step">해설집 원형')
    head=sec[:hstart].replace('<p class="sub">동기발전기 — 트래커 5주차와 함께 읽습니다</p>','<p class="sub">핵심 질문 → 구조 → 메커니즘 → 비교표 → 내 말로 설명 순서로 위에서 아래로 읽습니다</p>')
    S=Sheet('core07')
    body=core07_body(S)
    body=S.render(body)[0]
    new=head+body+sec[keep_tail:]
    h=h[:a]+new+h[i:]
    if 'id="core5-css"' not in h:
        j=h.find('</head>'); h=h[:j]+CSS+h[j:]
    if "pe141-feyn::" not in h:
        j=h.rfind('</body>'); h=h[:j]+JS+h[j:]
    return h,0
