import sys;sys.path.insert(0,'.')
import b17
h=open('t3/r24.html',encoding='utf-8').read()
# 136-3-1 머리 정리
for a,b in [('발전기 비정상 운전 4종 (이 CORE는 1)만)','발전기 비정상 운전 4종 — 계자상실·역전력·주파수·불평형'),
            ('<b>부분 학습만으로 답변 불가</b> — 기본서 발전기 보호 단원으로 보강해야 한다.','아래 모범답안에서 2)~4)를 발전기 보호(계전기 32·81·24·46) 내용으로 보강했다.')]:
    assert h.count(a)==1,a; h=h.replace(a,b)
for fn in ['q132_3_3','q134_2_1','q136_2_3','q136_3_1']:
    h,u=getattr(b17,fn)(h); print(fn,u)
rv='rev.25'; summ='2026-11-24 · 기출 4개 답안지 양식'
desc='손답안 안내만 있던 기출 4개(132-3-3 가능출력곡선, 134-2-1, 136-2-3 진상운전, 136-3-1 비정상 운전 4종)를 답안지 양식 모범답안(번호 칸·주 해설·기호 읽기 표)으로 바꿨습니다. 134-2-1은 132-3-3과 다른 부분(개요·소제목)만 따로 쓰고 연결 기출로도 붙였습니다. 136-3-1은 그동안 CORE 범위 밖이던 2)~4)(역전력·비정상 주파수·불평형 부하)를 현상 → 영향 → 보호(계전기 32·81·24·46, 역상 I<sub>2</sub>·I<sub>2</sub>²t) 틀로 채웠고, 계자상실 R-X 특성 그림을 새로 그렸습니다. 가능출력곡선·벡터도는 CORE 08 그림을 재사용했습니다.'
import re
h,n=re.subn(r'지금 보는 판은 (테마 3 )?rev\.\d+ \([^)]*\)',lambda m:'지금 보는 판은 %s%s (%s)'%(m.group(1) or '',rv,summ),h,count=1); assert n==1
i=h.find('<details class="revlog"'); j=h.find('<ol>',i)+4
h=h[:j]+'<li><b>%s</b>%s</li>'%(rv,desc)+h[j:]
open('t3/r25.html','w',encoding='utf-8').write(h)
print(h.count('<details'),h.count('</details>'))
