import json,html
D=json.load(open('/tmp/plan.json'))
WEEKS=[
 ('W1','2026-11-23','2026-11-29','테마 1 · 변압기',['테마 1 CORE 01~04 읽고 STEP 4 내 말로 설명','테마 1 상자 8개 중 4개 손답안','일: 이번 주 상자 목차 백지 인출']),
 ('W2','2026-11-30','2026-12-06','테마 2 · 고장계산·중성점 접지 + 테마 8 · 접지',['CORE 05·06, 테마 8 CORE A·B 읽기','테마 2 계산 상자(대칭좌표·1선 지락) 3개 손으로 풀기','테마 8 상자 3개 손답안','일: 테마 1~2 누적 백지 인출']),
 ('W3','2026-12-07','2026-12-13','테마 3 · 동기발전기 + 테마 4 · 계통연계·보호·차단기',['CORE 07~11 읽기','테마 3 상자 4개, 테마 4 상자 4개 손답안','토: 25점형 2편 실전 시간(각 25분)']),
 ('W4','2026-12-14','2026-12-20','테마 5 · 주파수·조류 + 테마 6 · HVDC',['테마 5·6 CORE 4개 읽기','10점형 상자 6개를 10분씩 손답안','토: 실전 1교시 100분(최근 회차 1교시)']),
 ('W5','2026-12-21','2026-12-27','테마 7 · 풍력·신재생 연계 + 테마 9 · 계통 안정도·전압·무효전력',['테마 7 CORE A·B 읽기, 상자 4개 손답안','테마 9 CORE A(안정도)·B(전압·무효전력) 읽기, 상자 5개 손답안','일: 테마 1~9 누적 백지 인출']),
 ('W6','2026-12-28','2027-01-03','테마 9 CORE C + 테마 10 송전선로 + 테마 11 배전 + 자료 동결',['테마 9 CORE C(운용·신뢰도) 읽기, 상자 5개 손답안','테마 10 CORE A~C 읽기, 상자 6개 손답안(137-4-3 계산 필수)','테마 11 CORE A~C 읽기, 상자 6개 손답안(131-3-6·136-2-1 계산 필수)','12/31 자료 동결: 이후 새 자료 없이 손답안만','토: 실전 2교시 100분']),
 ('W7','2027-01-04','2027-01-10','테마 12 · 발전공학 + 테마 13 · 신재생·ESS·미래 계통',['테마 12 CORE A~D 읽기(실무 영역이라 빠르게), 상자 10개 손답안(131-4-1 유도·131-1-4 계산 필수)','테마 13 CORE A~C 읽기, 상자 7개 손답안(137-4-2 직렬 수 계산 필수)','토: 실전 3교시 100분']),
 ('W8','2027-01-11','2027-01-17','테마 14 · 보호계전·변전·지중 + 2회독 테마 1~4',['테마 14 CORE A~C 읽기, 상자 9개 손답안(135-4-2 Z<sub>r</sub> 계산 필수)','테마 1~4 상자 목차만 보고 백지 재생 → 빠진 곳 빨간 펜','토: 실전 4교시 100분']),
 ('W9','2027-01-18','2027-01-24','2회독 · 테마 5~14 + 1교시 골격',['테마 5~14 상자 목차 재생(하루 2테마)','1교시형 짧은 주제 골격(정의·그림·특징 3줄) 반복','토: 실전 1·2교시 연속']),
 ('W10','2027-01-25','2027-01-31','실전 주간',['교시별 100분 2회 이상','틀린 목차만 모아 백지 인출','채점표 ★ 항목만 다시 보기']),
 ('W11','2027-02-01','2027-02-07','마무리',['채점표 ★만 훑기','컨디션·시간 배분(10점형 10분·25점형 25분) 점검','시험'])]
data=dict(themes=D,weeks=[dict(id=a,s=b,e=c,t=d,items=e) for a,b,c,d,e in WEEKS])
CSS='''
:root{--bg:#f6f1e8;--card:#fffdf9;--ink:#3a2e22;--sub:#6b5a48;--line:#e2d7c5;--g:#3f7d5c;--r:#b5532f;--sans:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Noto Sans KR",sans-serif}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.65;-webkit-text-size-adjust:100%}
main{max-width:760px;margin:0 auto;padding:14px 14px 80px}
h1{font-size:22px;margin:6px 0 2px}h2{font-size:18px;margin:26px 0 10px;padding-bottom:6px;border-bottom:2px solid var(--line)}
.sub{color:var(--sub);font-size:14px;margin:0}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0}
.dday{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between}
.dday .n{font-size:30px;font-weight:800;color:var(--r)}
input[type=date],input[type=text],input[type=number],select,textarea{font:inherit;font-size:15px;border:1px solid var(--line);border-radius:8px;padding:6px 8px;background:#fff;color:var(--ink);max-width:100%}
.bar{height:10px;background:#ece3d4;border-radius:6px;overflow:hidden}.bar i{display:block;height:100%;background:var(--g);width:0}
.wk{border-left:4px solid var(--line)}.wk.now{border-left-color:var(--r);background:#fff7f0}.wk.done{opacity:.7}
.wk h3{font-size:16px;margin:0 0 2px}.wk .d{font-size:13px;color:var(--sub)}
label.ck{display:flex;gap:8px;align-items:flex-start;padding:4px 0;cursor:pointer}label.ck input{margin-top:5px;width:18px;height:18px;flex:none}
details.th{background:var(--card);border:1px solid var(--line);border-radius:12px;margin:10px 0}
details.th>summary{padding:12px 14px;cursor:pointer;font-weight:700;list-style:none}details.th>summary::-webkit-details-marker{display:none}
details.th>summary .p{float:right;font-weight:600;color:var(--g);font-size:14px}
.tb{padding:0 14px 12px}.row{display:grid;grid-template-columns:1fr auto auto;gap:6px;align-items:center;padding:6px 0;border-top:1px dashed var(--line);font-size:15px}
.row a{color:var(--ink)}.row .q{font-size:12px;color:var(--sub);display:block}.row input{width:20px;height:20px}
.hd{display:grid;grid-template-columns:1fr auto auto;gap:6px;font-size:12px;color:var(--sub);padding-top:4px}.hd span:nth-child(n+2){width:34px;text-align:center}.row input{margin:0 7px}
.btn{font:inherit;font-size:15px;border:1px solid var(--g);background:var(--g);color:#fff;border-radius:8px;padding:7px 12px;cursor:pointer}.btn.o{background:#fff;color:var(--g)}
table.log{width:100%;border-collapse:collapse;font-size:14px}table.log td,table.log th{border-bottom:1px solid var(--line);padding:5px 4px;text-align:left}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.grid2>*{min-width:0}
ul.pr{margin:6px 0;padding-left:20px}ul.pr li{margin:4px 0}
.note{font-size:13px;color:var(--sub)}
.kpi{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;text-align:center}.kpi b{display:block;font-size:20px}.kpi span{font-size:12px;color:var(--sub)}
'''
JS=r'''
const DATA=__DATA__;const KEY='pe141plan-v1';
let S;try{S=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){S={}}
S.ck=S.ck||{};S.log=S.log||[];
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
const $=s=>document.querySelector(s);
function esc(t){return String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function today(){const d=new Date();d.setHours(0,0,0,0);return d}
function pd(s){const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)}
function renderD(){const el=$('#examDate');el.value=S.exam||'';const n=$('#dn');
 if(S.exam){const diff=Math.round((pd(S.exam)-today())/864e5);n.textContent=diff>0?'D-'+diff:(diff==0?'D-DAY':'시험 끝');}else n.textContent='D-?';}
function renderWeeks(){const t=today();let h='';
 DATA.weeks.forEach(w=>{const s=pd(w.s),e=pd(w.e);const now=t>=s&&t<=e;const past=t>e;
  const items=w.items.map((it,i)=>{const k='w:'+w.id+':'+i;return `<label class="ck"><input type="checkbox" data-k="${k}" ${S.ck[k]?'checked':''}><span>${esc(it)}</span></label>`}).join('');
  h+=`<div class="card wk ${now?'now':''} ${past?'done':''}" id="${w.id}"><h3>${w.id} · ${esc(w.t)}${now?' <span style="color:var(--r);font-size:13px">← 이번 주</span>':''}</h3><div class="d">${w.s.slice(5).replace('-','/')} ~ ${w.e.slice(5).replace('-','/')}</div>${items}</div>`});
 $('#weeks').innerHTML=h;}
function renderThemes(){let h='';let tot=0,d1=0,d2=0,cr=0,crd=0;
 DATA.themes.forEach((th,ti)=>{let rows='';let a=0,b=0;
  th.cores.forEach(c=>{const k='c:'+th.file+'#'+c[0];cr++;if(S.ck[k])crd++;
   rows+=`<div class="row"><span><a href="${encodeURI(th.file)}#${c[0]}">${esc(c[1])}</a><span class="q">${esc(c[2].replace(/ · W\d+/,''))}</span></span><input type="checkbox" data-k="${k}" ${S.ck[k]?'checked':''} aria-label="읽음"><span style="width:34px"></span></div>`});
  rows+='<div class="hd"><span>기출 상자 (모범답안)</span><span>손①</span><span>손②</span></div>';
  th.boxes.forEach(bx=>{const k1='b1:'+bx[0],k2='b2:'+bx[0];tot++;if(S.ck[k1]){d1++;a++}if(S.ck[k2]){d2++;b++}
   const q=bx[0].replace(/^(bk|qx)-/,'');
   rows+=`<div class="row"><span><a href="${encodeURI(th.file)}#${bx[0]}">${esc(bx[1])}</a><span class="q">${q}${bx[2]?' · '+bx[2]+'점':''}</span></span><input type="checkbox" data-k="${k1}" ${S.ck[k1]?'checked':''} aria-label="손답안 1회"><input type="checkbox" data-k="${k2}" ${S.ck[k2]?'checked':''} aria-label="손답안 2회"></div>`});
  const open=S.open&&S.open[ti]?'open':'';
  h+=`<details class="th" data-ti="${ti}" ${open}><summary>${esc(th.name)}<span class="p">손① ${a}/${th.boxes.length} · 손② ${b}</span></summary><div class="tb"><div class="hd"><span>CORE 개념 페이지</span><span>읽음</span><span></span></div>${rows}<div class="note" style="margin-top:6px"><a href="${encodeURI(th.file)}">파일 열기 → ${esc(th.file)}</a></div></div></details>`});
 $('#themes').innerHTML=h;
 const p=tot?Math.round((d1+d2)/(2*tot)*100):0;$('#pbar').style.width=p+'%';
 $('#k1').textContent=crd+'/'+cr;$('#k2').textContent=d1+'/'+tot;$('#k3').textContent=d2+'/'+tot;$('#ptxt').textContent=p+'%';
 document.querySelectorAll('details.th').forEach(d=>d.addEventListener('toggle',()=>{S.open=S.open||{};S.open[d.dataset.ti]=d.open;save()}));}
function renderLog(){const L=S.log.slice().reverse();let h='';
 L.forEach((r,i)=>{h+=`<tr><td>${esc(r.d.slice(5))}</td><td>${esc(r.q)}</td><td>${esc(r.m)}분</td><td>${esc(r.s)}</td><td><button class="btn o" style="padding:2px 8px" data-del="${S.log.length-1-i}">×</button></td></tr>`});
 $('#logb').innerHTML=h||'<tr><td colspan="5" class="note">아직 기록이 없습니다.</td></tr>';
 const wk=S.log.filter(r=>{const d=pd(r.d);return (today()-d)/864e5<7}).length;$('#lw').textContent=wk;$('#la').textContent=S.log.length;}
function stats(){let tot=0,d1=0,d2=0,cr=0,crd=0;DATA.themes.forEach((th,ti)=>{let a=0,b=0;th.cores.forEach(c=>{cr++;if(S.ck['c:'+th.file+'#'+c[0]])crd++});th.boxes.forEach(bx=>{tot++;if(S.ck['b1:'+bx[0]]){d1++;a++}if(S.ck['b2:'+bx[0]]){d2++;b++}});const el=document.querySelector('details.th[data-ti="'+ti+'"] .p');if(el)el.textContent='손① '+a+'/'+th.boxes.length+' · 손② '+b});
 const p=tot?Math.round((d1+d2)/(2*tot)*100):0;$('#pbar').style.width=p+'%';$('#k1').textContent=crd+'/'+cr;$('#k2').textContent=d1+'/'+tot;$('#k3').textContent=d2+'/'+tot;$('#ptxt').textContent=p+'%';}
document.addEventListener('change',e=>{const k=e.target.dataset&&e.target.dataset.k;if(k){S.ck[k]=e.target.checked;save();stats()}});
document.addEventListener('click',e=>{const d=e.target.dataset&&e.target.dataset.del;if(d!==undefined){S.log.splice(+d,1);save();renderLog()}});
$('#examDate').addEventListener('change',e=>{S.exam=e.target.value;save();renderD()});
$('#addLog').addEventListener('click',()=>{const q=$('#lq').value.trim();if(!q)return;S.log.push({d:$('#ld').value||new Date().toISOString().slice(0,10),q,m:$('#lm').value||'',s:$('#ls').value});save();$('#lq').value='';renderLog()});
$('#exp').addEventListener('click',()=>{$('#io').value=JSON.stringify(S);$('#io').select();try{document.execCommand('copy');$('#iomsg').textContent='복사했습니다. 메모 앱 등에 붙여 두세요.'}catch(e){$('#iomsg').textContent='아래 글을 길게 눌러 복사하세요.'}});
$('#imp').addEventListener('click',()=>{try{const o=JSON.parse($('#io').value);if(!o||typeof o!=='object')throw 0;if(!confirm('이 기기의 기록을 붙여 넣은 기록으로 바꿀까요?'))return;S=o;S.ck=S.ck||{};S.log=S.log||[];save();init();$('#iomsg').textContent='불러왔습니다.'}catch(e){$('#iomsg').textContent='형식이 맞지 않습니다.'}});
function init(){$('#ld').value=new Date().toISOString().slice(0,10);renderD();renderWeeks();renderThemes();renderLog();const n=document.querySelector('.wk.now');if(n&&!location.hash)setTimeout(()=>{},0)}
init();
'''
body='''<main>
<h1>제141회 발송배전기술사 · 학습계획</h1>
<p class="sub">00번 · rev.6 (2026-11-25) · 이 파일 하나로 주간 계획·진도·손답안 기록을 관리합니다</p>
<div class="card dday"><div><div class="note">시험일 (큐넷 공고 후 입력)</div><input type="date" id="examDate"></div><div class="n" id="dn">D-?</div></div>
<div class="card"><div style="display:flex;justify-content:space-between"><b>손답안 진도</b><span id="ptxt">0%</span></div><div class="bar"><i id="pbar"></i></div>
<div class="kpi" style="margin-top:10px"><div><b id="k1">0</b><span>CORE 읽음</span></div><div><b id="k2">0</b><span>상자 손답안 1회</span></div><div><b id="k3">0</b><span>상자 손답안 2회</span></div></div></div>
<h2>원칙 네 가지</h2>
<div class="card"><ul class="pr">
<li><b>출력 우선</b> — 평일 손답안 1편. 읽기만 한 날은 공부하지 않은 날로 칩니다.</li>
<li><b>시간 재기</b> — 10점형 10분, 25점형 25분(1교시 100분 ÷ 10문, 2~4교시 100분 ÷ 4문). 처음 3주는 1.5배까지 허용.</li>
<li><b>목차 → 백지</b> — 상자의 소문항이 곧 목차. 목차만 보고 백지에 재생, 빠진 곳만 빨간 펜.</li>
<li><b>자료 동결 12/31</b> — 그 뒤로는 새 자료 없이 이미 있는 상자로만 반복합니다.</li></ul>
<p class="note">현재 상태(2026-11-24 분석): 테마 1~8의 모범답안을 다 외우면 최근 10회 기준 외운 문항만으로 평균 약 35점, 나머지를 일반 지식으로 30%씩 쓰면 약 48점. 60점까지는 쓸 수 있는 문항 수를 늘리는 것(신규 테마)과 외운 답안을 시간 안에 70~85%로 쓰는 것(손답안) 두 가지가 필요합니다.</p></div>
<h2>하루·한 주 리듬</h2>
<div class="card"><ul class="pr">
<li><b>평일 2시간</b> — 이동 중 15분: 그날 상자 목차 보기 → 저녁 40분: CORE 해당 부분 읽기 → 50분: 손답안 1편(시간 재기) → 15분: 모범답안 대조.</li>
<li><b>토요일</b> — 25점형 2편 또는 교시 하나 100분 실전.</li>
<li><b>일요일</b> — 지난 3주 상자 목차 백지 인출, 다음 주 상자 목차 미리 보기.</li></ul></div>
<h2>주간 계획</h2>
<div id="weeks"></div>
<h2>테마별 진도</h2>
<p class="note">제목을 누르면 해당 파일의 CORE·상자로 바로 갑니다. 손①·손②는 손답안 1회·2회입니다.</p>
<div id="themes"></div>
<h2>손답안 기록</h2>
<div class="card"><div class="grid2"><input type="date" id="ld"><input type="text" id="lq" placeholder="문항 (예: 134-2-4)"></div>
<div class="grid2" style="margin-top:8px"><input type="number" id="lm" placeholder="걸린 분" inputmode="numeric"><select id="ls"><option>A 목차·그림·식 다 씀</option><option>B 절반쯤</option><option>C 막힘</option></select></div>
<button class="btn" id="addLog" style="margin-top:8px;width:100%">기록 추가</button>
<p class="note" style="margin:8px 0 4px">최근 7일 <b id="lw">0</b>편 · 누적 <b id="la">0</b>편</p>
<div style="overflow-x:auto"><table class="log"><thead><tr><th>날짜</th><th>문항</th><th>시간</th><th>자기평가</th><th></th></tr></thead><tbody id="logb"></tbody></table></div></div>
<h2>기록 백업 · 옮기기</h2>
<div class="card"><p class="note" style="margin-top:0">체크와 기록은 이 파일을 연 기기·앱 안에만 저장됩니다. 아이폰과 맥을 같이 쓰려면 한쪽에서 [내보내기]로 복사해 메모 앱에 붙여 두고, 다른 쪽에서 붙여 넣은 뒤 [불러오기]를 누르세요.</p>
<div style="display:flex;gap:8px"><button class="btn o" id="exp">내보내기(복사)</button><button class="btn o" id="imp">불러오기</button></div>
<textarea id="io" rows="3" style="width:100%;margin-top:8px" placeholder="여기에 붙여 넣기"></textarea><p class="note" id="iomsg"></p></div>
<details class="card"><summary><b>개정 이력</b></summary><ol class="note"><li><b>rev.6</b> 2026-11-25 · 테마 13(신재생·ESS·미래 계통, CORE 3개·상자 14개)과 테마 14(보호계전·변전·지중, CORE 3개·상자 18개) 추가. W7 = 테마 12·13, W8 = 테마 14 + 2회독 1~4, W9 = 2회독 5~14로 재배치. 전체 CORE 38개·상자 160개.</li><li><b>rev.5</b> 2026-11-25 · 테마 12(발전공학, CORE 4개·상자 19개) 추가. W7에 테마 12 1회독을 넣고 2회독을 W7(테마 1~2)·W8(3~8)·W9(9~12)로 재배치. 전체 CORE 32개·상자 128개.</li><li><b>rev.4</b> 2026-11-25 · 테마 9에 CORE C(운용·신뢰도) 반영(CORE 3개·상자 16개), 테마 10(송전선로, CORE 3개·상자 12개)과 테마 11(배전계통·전기품질, CORE 3개·상자 12개) 추가. W6 계획을 세 테마로 구체화. 전체 CORE 28개·상자 109개.</li><li><b>rev.3</b> 2026-11-25 · 테마 9(계통 안정도·전압·무효전력) 추가: CORE 2개·기출 상자 11개 체크, W5 계획에 반영.</li><li><b>rev.2</b> 2026-11-25 · 파일명을 00_학습계획.html로 바꾸고, 테마 5~8 파일 번호(05~08)에 맞춰 링크 수정.</li><li><b>rev.1</b> 2026-11-24 · 새로 만듦. 예전 05_120일_합격트래커(시험판, 10월 기준, 기록이 실제로 남지 않음)를 대신합니다. 테마 1~8 CORE 19개·기출 상자 69개 체크리스트, 11주 주간 계획(12/31 자료 동결), 손답안 기록, 기록 내보내기·불러오기.</li></ol></details>
</main>'''
out='<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>제141회 발송배전기술사 · 학습계획</title><style>'+CSS+'</style></head><body>'+body+'<script>'+JS.replace('__DATA__',json.dumps(data,ensure_ascii=False))+'</script></body></html>'
open('/home/claude/p01/plan/00_학습계획.html','w',encoding='utf-8').write(out)
print(len(out))
