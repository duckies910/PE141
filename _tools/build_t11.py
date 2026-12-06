import sys,re;sys.path.insert(0,'.')
import b14,b21
h=open('t4/r11.html',encoding='utf-8').read()
desc='2026-11-25 · 신규 작성. 최근 10회(131~140회) 배전 문항을 CORE A(배전계통 구성·운영: 수지상·루프·네트워크, 22.9 kV-Y 분할·연계, 지중 5방식·OLS/CLS, 차단·개폐장치 CB·R/C·S/E·G/S·ASS·ALTS, DAS·ADMS), CORE B(부하 특성·손실·전압: 수용률·부등률·부하율, 손실계수 H = αF + (1 − α)F², 분산부하율·분산손실계수 5분포, 전압강하·LDC, 중성선 단선 밀만 정리), CORE C(전력품질: 플리커 ΔV ≈ ΔQ/P<sub>sc</sub>, 고조파 THD, 전압 불평형률, 전압 과·저 영향) 5단계 형식으로 정리. 기출 상자 12개(139-2-2, 134-4-6, 134-1-13, 138-3-2, 140-1-9, 131-3-6, 132-4-4, 136-2-1, 137-4-5, 134-3-5, 135-1-5, 139-1-13)와 연결 기출 9개(135-2-5, 133-4-4, 132-1-10, 135-3-3, 131-4-6, 135-2-4, 139-1-10, 137-1-13). 그림 4장(구성 방식, 부하 분포별 전류, LDC, 중성점 이동). 136-2-1은 문제지 그림 원본(a 100 kW, b·c 60 kW)을 읽어 풀이(불평형률 54.5%, V<sub>NN′</sub> = 40 V, a −18.2%·b·c +10.2%, 전류 합 0 검산). 불평형 기준은 전력계통 신뢰도 및 전기품질 유지기준 제7조 원문(송전 3%, 발전기 1%)과 대조.'
cfg=dict(b21.CFG_DIST)
out=b14.build_ext(h,cfg,desc)
out=re.sub(r'href="index\.html(#[^"]*)?">트래커[^<]*<','href="00_학습계획.html#W7">학습계획 W6<',out)
out=out.replace('href="index.html">← 트래커<','href="00_학습계획.html">← 학습계획<').replace('href="index.html">120일 합격 트래커<','href="00_학습계획.html">학습계획(00)<')
out=re.sub(r'href="index\.html(#[^"]*)?"','href="00_학습계획.html"',out)
import revfix
out=revfix.setrev(out,'2026-11-25 · 그림 테두리 수정',[(2,'2026-11-25 · 그림 3장(구성 방식, LDC, 3분할 3연계)에서 상자 테두리가 안 보이던 문제 수정(box() 색 인자 오류). 내용 변경 없음.'),(1,desc)])
open('t11/r2.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'),out.count('index.html'))
