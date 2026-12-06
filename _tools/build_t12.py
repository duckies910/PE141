import sys,re;sys.path.insert(0,'.')
import b14,b22
h=open('t4/r11.html',encoding='utf-8').read()
desc='2026-11-25 · 신규 작성. 최근 10회(131~140회) 발전공학 문항을 CORE A(기력: 랭킨 T-s·η, 과열·재열·재생, 열효율 향상 기기, 증기터빈 분류, 환경설비 EP·FGD·SCR, 정지 방식), CORE B(가스터빈·복합·열병합: 브레이턴, η_CC = η_GT + η_ST(1 − η_GT), HRSG, 개방·밀폐, LNG vs 석탄), CORE C(원자력: PWR·BWR, 냉각재·감속재, 노형 비교, SMR, 해체), CORE D(수력·양수·발전기: 토리첼리, 비속도 유도·한계식, 캐비테이션·토마계수·흡출관, 무구속속도, 가변속 양수, 조력, 수차·터빈발전기) 5단계 형식으로 정리. 기출 상자 19개와 연결 기출 21개(40문항). 그림 5장(장치선도, T-s, 복합 구성, PWR·BWR, 수력 낙차·흡출관). 131-1-4 계산 v = 19.0 m/s, Q = 95.0 m³/s.'
cfg=dict(b22.CFG_GEN)
out=b14.build_ext(h,cfg,desc)
out=re.sub(r'href="index\.html(#[^"]*)?">트래커[^<]*<','href="00_학습계획.html#W6">학습계획 W6<',out)
out=out.replace('href="index.html">← 트래커<','href="00_학습계획.html">← 학습계획<').replace('href="index.html">120일 합격 트래커<','href="00_학습계획.html">학습계획(00)<')
out=re.sub(r'href="index\.html(#[^"]*)?"','href="00_학습계획.html"',out)
open('t12/r1.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'),out.count('index.html'))
