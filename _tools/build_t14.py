import sys,re;sys.path.insert(0,'.')
import b14,b24
h=open('t4/r11.html',encoding='utf-8').read()
desc='2026-11-25 · 신규 작성. 최근 10회 보호·변전·지중 문항을 CORE A(보호계전: 거리계전기 원리·리치·정정·Mho 대책·Z_r 계산, 345 kV 2계열·후비·단상 재폐로·50BF, 발전기 보호 번호·87G vs 87T, CT 부담·과전류정수·강도·C200, 전동기 보호), CORE B(변전설비: 1.5 차단방식·전압별 모선, GIS·SF6, 냉각 IEC 4문자, 기계적 보호, 절연 진단 DGA·OLTC, 용도별 피뢰기·정격·보호거리, 콘덴서 부속기기, 철공진, 서지흡수기), CORE C(지중케이블: 열화 원인·활선 진단, VLF 3시험, 펄스 레이더, 전식·전기방식, 스네이크·잼 레이쇼, 손실) 5단계 형식으로 정리. 기출 상자 18개와 연결 기출 15개(33문항). 그림 3장(Mho 구간, 1.5CB, 피뢰기 이격). 계산: 135-4-2 Z_r = 0.255 Ω, 132-1-4 C200(150 V ≤ 200 V), 139-1-5 J = 1.05×200/63.8 = 3.29 → 재밍 없음(Polywater·IEEE 기준 2.7~3.1).'
cfg=dict(b24.CFG_PROT)
out=b14.build_ext(h,cfg,desc)
out=re.sub(r'href="index\.html(#[^"]*)?">트래커[^<]*<','href="00_학습계획.html#W6">학습계획 W6<',out)
out=out.replace('href="index.html">← 트래커<','href="00_학습계획.html">← 학습계획<').replace('href="index.html">120일 합격 트래커<','href="00_학습계획.html">학습계획(00)<')
out=re.sub(r'href="index\.html(#[^"]*)?"','href="00_학습계획.html"',out)
open('t14/r1.html','w',encoding='utf-8').write(out)
print(len(out),out.count('<details'),out.count('</details>'),out.count('index.html'))
