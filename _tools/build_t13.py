import sys,re;sys.path.insert(0,'.')
import b14,b23
h=open('t4/r11.html',encoding='utf-8').read()
desc='2026-11-25 · 신규 작성. 최근 10회 신재생·저장·제도 문항을 CORE A(에너지 저장: 단·중·장주기, SMES·BESS·CAES·플라이휠·양수·흐름전지·슈퍼커패시터, ESS 화재 원인·대책, 발전제약완화 ESS·Hybrid ESS 충전 조건), CORE B(신재생 발전원: 태양광 직렬 수 온도 보정, 연료전지 반응·4종, 지열 4방식, 열전 P_max·ZT, 초전도 LTS/HTS·한류기), CORE C(미래 계통·제도: VPP 유형, NWA 기술·제도 대안, 재생 입찰제도, 10차 수급계획, 전력망 특별법, DSM·DLC, AI 데이터센터·UPS) 5단계 형식으로 정리. 기출 상자 14개와 연결 기출 10개(24문항). 그림 3장(저장 기술 지도, 스트링 전압 창문, VPP 구조). 근거: 한전 분산형전원 연계 Guideline(2025.12.02) Hybrid ESS·선접속 후제어 원문, 산업부 보도자료(전력망 특별법 2025.9.26 시행, 총리 소속 위원회, 인허가 의제 18→35개).'
cfg=dict(b23.CFG_RE)
out=b14.build_ext(h,cfg,desc)
out=re.sub(r'href="index\.html(#[^"]*)?">트래커[^<]*<','href="00_학습계획.html#W6">학습계획 W6<',out)
out=out.replace('href="index.html">← 트래커<','href="00_학습계획.html">← 학습계획<').replace('href="index.html">120일 합격 트래커<','href="00_학습계획.html">학습계획(00)<')
out=re.sub(r'href="index\.html(#[^"]*)?"','href="00_학습계획.html"',out)
open('t13/r1.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'),out.count('index.html'))
