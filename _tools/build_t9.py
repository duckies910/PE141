import sys,re;sys.path.insert(0,'.')
import b14,b18,b19
h=open('t4/r11.html',encoding='utf-8').read()
desc='2026-11-25 · CORE C(계통 운용·신뢰도: 사고파급·안전도제어·EMS·SAIFI/SAIDI·직병렬 신뢰도·부하 모델·경제 운용 협조 방정식)와 기출 상자 5개(131-4-3, 140-4-4, 133-3-4, 136-2-4, 131-2-6)·연결 기출 7개(132-4-6, 131-3-1, 135-4-1, 134-1-4, 138-2-5, 133-3-5)를 더하고 그림 5장(상태 천이, EMS 계층, 주파수 시간축, 등증분, ZIP)을 추가.'
d1='2026-11-25 · 신규 작성. 최근 10회에서 답안이 없던 가장 큰 묶음(계통 운용·안정도·전압·무효전력)을 CORE A(계통 안정도: 동요방정식, 등면적법, 2기 계통, 단단법, 저주파 진동·PSS·SSR, P-V·Q-V·I-V)와 CORE B(전압·무효전력: ΔV ≈ XQ/V, 무효전력 공급원, STATCOM, FACTS·TCSC, 리액터, 콘덴서 개폐·보호, 역률 개선) 5단계 형식으로 정리. 답안지 양식 기출 상자 11개(134-3-2, 139-2-6, 138-4-6, 135-3-5, 132-1-8, 131-1-13, 132-3-1, 137-2-5, 140-3-5, 137-4-6, 139-4-5)와 연결 기출 9개(137-4-1, 138-1-9, 135-1-4, 134-1-8, 131-1-12, 133-1-12, 134-1-5, 136-1-1, 136-3-6, 133-3-3 중 상자별). 그림 7장 새로 그림(등면적법, P-V, Q-V, 2기 계통, 벡터도, TCSC, 전력삼각형). PSS 적용 용량은 송·배전용전기설비 이용규정 별표 8 원문(20 MVA 이상)으로 확인, P-V 식은 기본서 하권 계통공학 4.6과 대조, 131-1-13은 기본서 상권 5장 전력원선도법으로 풀어 8.4 MVA(근사식 5.7 MVA는 과소평가, 정확식 검산 일치).'
cfg=dict(b18.CFG_STAB); cfg['cores']=b18.CFG_STAB['cores']+[b19.CORE_C]; cfg['h1']='테마 9 · 계통 안정도·전압·무효전력·운용'; cfg['howto']=cfg['howto'].replace('기출 상자 11개와 연결 기출 9개로 20문항을 다룹니다. 신뢰도 지표·EMS·사고파급·안전도제어 묶음은 다음 판에 CORE C로 더합니다.','CORE C는 계통 운용·신뢰도(사고파급, 안전도제어·EMS, SAIFI·SAIDI, 부하 모델, 경제 운용)입니다. 기출 상자 16개와 연결 기출 16개로 32문항을 다룹니다.').replace('(계통 운용·안정도·전압·무효전력, 약 35문항)','(계통 운용·안정도·전압·무효전력, 약 35문항)'); cfg['revsum']='2026-11-25 · CORE C 추가'
out=b14.build_ext(h,cfg,desc)
out=re.sub(r'href="index\.html(#[^"]*)?">트래커[^<]*<','href="00_학습계획.html#W5">학습계획 W5<',out)
out=out.replace('href="index.html">← 트래커<','href="00_학습계획.html">← 학습계획<').replace('href="index.html">120일 합격 트래커<','href="00_학습계획.html">학습계획(00)<')
out=re.sub(r'href="index\.html(#[^"]*)?"','href="00_학습계획.html"',out)
import revfix
out=revfix.setrev(out,'2026-11-25 · CORE C 추가',[(2,desc),(1,d1)])
open('t9/r2.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'),out.count('index.html'))
