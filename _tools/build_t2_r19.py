import re
h=open('t2/r18.html',encoding='utf-8').read()
I=lambda x,s: '<i>%s</i><sub>%s</sub>'%(x,s)
rows=[('0 · 1 · 2','영상 · 정상 · 역상분 (언제나 a상 기준)',I('I','0')+'·'+I('I','1')+'·'+I('I','2')+', '+I('Z','0')+'·'+I('Z','1')+'·'+I('Z','2')+', '+I('V','0')),
 ('a · b · c','상',I('E','a')+' a상 유기기전력, '+I('I','b')+', '+I('V','c')),
 ('<i>a</i> (연산자)','1∠120°, 곱하면 120° 앞섬','<i>a</i><sup>2</sup> + <i>a</i> + 1 = 0'),
 ('n · N','중성점(neutral)',I('Z','n')+', '+I('R','n')+' 중성점 저항, '+I('R','N')+' GPT 한류저항의 1차 환산값'),
 ('F · f','고장점(fault)',I('R','F')+' 고장점 저항, '+I('Z','f')),
 ('g','지락(ground)',I('I','g')+' = 3'+I('I','0')+' 지락전류, '+I('R','g')+' 지락점 저항'),
 ('s · tr · L','전원 · 변압기 · 선로',I('Z','s')+', '+I('Z','tr')+', '+I('Z','L1')+' 선로 정상분, '+I('Z','L0')),
 ('3φ · 1LG','3상 단락 · 1선 지락',I('I','3φ')+', '+I('I','1LG')),
 ('d · ′ · ″','직축 · 과도 · 차과도',I('X','d')+'″ 사고 직후, '+I('X','d')+'′'),
 ('%<i>Z</i> · pu','기준값에 대한 백분율 · 단위법',I('P','n')+' 기준용량, '+I('I','n')+' 기준전류, <i>k</i> = '+I('X','0')+'/'+I('X','1'))]
tab='<div style="overflow-x:auto"><table class="sh-t"><tr><th>첨자</th><th>뜻</th><th>예</th></tr>'+''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>'%r for r in rows)+'</table></div>'
map_='<div style="overflow-x:auto"><table class="sh-t"><tr><th>해설집 표기</th><th>이 자료 표기</th></tr><tr><td>'+I('Z','F')+' (등가 고장임피던스)</td><td>Δ<i>Z</i> (고장점 '+I('R','F')+'와 구분)</td></tr><tr><td>2선 단락</td><td>b·c상 단락(선간 단락)</td></tr></table></div>'
box=('<div class="sym-box" id="sym-rule" style="border:1px solid #d8cdb8;border-left:4px solid #3f7d5c;border-radius:0 8px 8px 0;background:#f6faf7;padding:12px 14px;margin:18px 0;font-family:var(--sans);font-size:15.5px;line-height:1.85">'
 '<p style="margin:0 0 8px;font-weight:700">기호 규칙 · 테마 2의 모든 답안이 이 규칙 하나만 씁니다</p>'+tab+
 '<p style="margin:8px 0">한 글자 첨자는 위 표의 뜻만 씁니다. 문제 그림이 같은 기호를 다른 뜻으로 쓰면(예: 병행 2회선 안정도 상자의 '+I('Z','1')+'·'+I('Z','2')+'는 정상·역상이 아니라 선로 구간) 그 상자의 주0 표에 먼저 밝힙니다. 답안에서는 식 바로 아래 “여기서,” 줄로 기호를 처음 한 번 정의합니다.</p>'+map_+
 '<p style="margin:6px 0 0;font-size:14px;color:#6b5a48">해설집 기호는 답안에 쓰지 않고, 각 답안 해설의 “해설집과 다른 곳”에서만 대응을 보여 줍니다.</p></div>\n')
k=h.find('<h2 class="ct">고장계산'); assert k>0 and 'id="sym-rule"' not in h
h=h[:k]+box+h[k:]
# 140-4-1 85% 원문 확인
old='<b>주7 · 확인 필요 · 규칙 원문</b> 2) “85%의 목적”은 중성점 절연과 중성점 피뢰기 보호라는 공학적 해석으로 썼습니다. 전력시장운영규칙의 해당 조항(유효접지 검토절차) 원문 표현은 이 자료에서 아직 대조하지 못했습니다(확인 필요). 원문 문구를 구하면 4절 3)을 그 표현에 맞추세요.'
new='<b>주7 · 원문 확인 · 규칙 원문</b> 전력시장운영규칙 별표 20(발·변전소 주변압기 탭 정정 및 유효접지 검토절차)은 8.2.1에서 판정 조건을 R<sub>0</sub>/X<sub>1</sub> ≤ 1·X<sub>0</sub>/X<sub>1</sub> ≤ 3, (3상 단락전류 × 60%) ≤ 1선 지락전류(8.2.1.3), 비접지 중성점 전위상승 ≤ 상전압 × 85%(8.2.1.4)로 둡니다. 85% 조항에는 따로 목적 문구가 없고, 절차 전체의 목적(1.0)은 1선 지락고장 시 건전상 전압 상승을 억제하고 적정한 고장전류를 확보하는 것입니다. 그래서 4절 3)은 이 전체 목적을 비접지로 운전하는 중성점에 적용한 해석(중성점 절연·중성점 피뢰기 보호)으로 쓰고, 첫 줄에 규칙 목적을 붙였습니다(2026-11-24 원문 대조).'
assert h.count(old)==1; h=h.replace(old,new)
old2='<span>3)</span><div>목적 <a class="sh-n" href="#nt-140-4-1-6">주6</a></div>'
new2='<span>3)</span><div>목적: 규칙 목적(1선 지락 시 건전상 전압 상승 억제·적정 고장전류 확보)을 비접지 운전 중성점에 적용 <a class="sh-n" href="#nt-140-4-1-6">주6</a> <a class="sh-n" href="#nt-140-4-1-7">주7</a></div>'
assert h.count(old2)==1; h=h.replace(old2,new2)
rv='rev.19'; summ='2026-11-24 · 기호 규칙 상자, 85% 원문 확인'
desc='테마 2 앞에 “기호 규칙” 상자(첨자 0·1·2, a·b·c, n, F, g, s·tr·L, 3φ·1LG, d·′·″, %Z 뜻 표와 해설집 기호 대응표)를 넣어 모든 답안의 기호를 한곳에서 확인하게 했습니다. 140-4-1의 “85%의 목적 확인 필요” 표시를 전력시장운영규칙 별표 20 원문 대조 결과(8.2.1.3·8.2.1.4 조건, 1.0 목적)로 바꾸고, 4절 3) 첫 줄에 규칙 목적을 붙였습니다. 테마 밖 새 파일 09 테마 8(접지)에서 접지망·계통접지·접지변압기·시스 접지를 다루므로 CORE 06과 나눠 읽으면 됩니다.'
h,n=re.subn(r'지금 보는 판은 rev\.\d+ \([^)]*\)','지금 보는 판은 %s (%s)'%(rv,summ),h,count=1); assert n==1
i=h.find('<details class="revlog"'); j=h.find('<ol>',i)+4
h=h[:j]+'<li><b>%s</b>%s</li>'%(rv,desc)+h[j:]
open('t2/r19.html','w',encoding='utf-8').write(h)
print(h.count('<details'),h.count('</details>'))
