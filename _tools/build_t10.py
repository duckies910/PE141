import sys,re;sys.path.insert(0,'.')
import b14,b20
h=open('t4/r11.html',encoding='utf-8').read()
desc='2026-11-25 · 신규 작성. 최근 10회(131~140회) 송전선로 문항을 CORE A(선로정수·진행파·SIL: 인덕턴스, 실효저항·표피효과, 반사·투과계수, 고유부하), CORE B(송전용량·전력원선도: 열적·전압강하·안정도 한계, SIL 배수·Rudenberg·송전용량계수법·스틸 식, 원선도 조상용량, 4단자 정수 조상 계산), CORE C(선로 설비·장해: 코로나 Peek 식, 전선 진동 6종, 이도·사이도·수평이도, 정전·전자유도와 차폐계수, 전선 굵기, 철탑기초, 매설지선, 부식) 5단계 형식으로 정리. 기출 상자 12개(138-4-3, 137-3-2, 140-1-1, 140-2-2, 131-4-5, 137-4-3, 132-2-6, 138-2-3, 140-3-3, 132-1-5, 138-1-5, 134-1-6)와 연결 기출 8개(135-1-7, 138-1-2, 131-2-5, 136-4-4, 138-3-3, 131-1-8, 133-1-6, 135-2-6, 133-1-5, 134-1-12 중 상자별). 그림 6장(진행파, SIL 전압분포, 전력원선도, 길이별 한계, 유도장해, 이도). 식·수치는 기본서 상권 송전 편, 유도전압 제한치는 전기통신설비 기술기준(650·60·15 V)과 대조. 137-4-3은 4단자 방정식으로 풀어 분로리액터 33.3 MVar, 송전단 154.0 kV 검산.'
cfg=dict(b20.CFG_TL)
out=b14.build_ext(h,cfg,desc)
out=re.sub(r'href="index\.html(#[^"]*)?">트래커[^<]*<','href="00_학습계획.html#W6">학습계획 W6<',out)
out=out.replace('href="index.html">← 트래커<','href="00_학습계획.html">← 학습계획<').replace('href="index.html">120일 합격 트래커<','href="00_학습계획.html">학습계획(00)<')
out=re.sub(r'href="index\.html(#[^"]*)?"','href="00_학습계획.html"',out)
open('t10/r1.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'),out.count('index.html'))
