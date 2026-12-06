import re,hashlib
F=[('t1/r20.html','01_테마1_변압기_위치복원.html','W1'),('t2/r19.html','02_테마2_고장계산접지_위치복원.html','W2'),('t3/r25.html','03_테마3_동기발전기_위치복원.html','W3'),('t4/r11.html','04_테마4_계통연계보호차단기_위치복원.html','W3'),('t5/r1.html','06_테마5_주파수제어·조류.html','W4'),('t6/r1.html','07_테마6_HVDC직류송전.html','W4'),('t7/r1.html','08_테마7_풍력·신재생연계.html','W5'),('t8/r1.html','09_테마8_접지.html','W2')]
P='05_학습계획.html'
desc='링크 정리: 예전 트래커(index.html, 패키지에 없어 열리지 않던 링크)로 가던 “트래커”·“120일 합격 트래커” 링크를 새 05_학습계획.html(주간 계획·진도·손답안 기록)로 바꿨습니다. 본문은 바뀌지 않았습니다. 상자 머리의 “트래커 Wnn” 표시는 예전 트래커의 주차이며, 새 주차는 학습계획 파일을 따릅니다.'
for loc,fn,wk in F:
    h=open(loc,encoding='utf-8').read(); n0=h.count('href="index.html')
    h=re.sub(r'href="index\.html#w\d+">트래커 W\d+<','href="%s#%s">학습계획 %s<'%(P,wk,wk),h)
    h=h.replace('href="index.html">← 트래커<','href="%s">← 학습계획<'%P)
    h=h.replace('href="index.html">120일 합격 트래커<','href="%s">학습계획(05)<'%P)
    h=h.replace('href="index.html">트래커<','href="%s#%s">학습계획 %s<'%(P,wk,wk))
    h=re.sub(r'href="index\.html(#[^"]*)?"','href="%s"'%P,h)
    h=h.replace('120일 합격 트래커 열기','05 학습계획 열기').replace('<b>트래커(index.html)</b>','<b>학습계획(05)</b>')
    m=re.search(r'지금 보는 판은 (테마 \d )?rev\.(\d+) \([^)]*\)',h); r=int(m.group(2))+1
    h=h[:m.start()]+'지금 보는 판은 %srev.%d (2026-11-24 · 학습계획 링크 정리)'%(m.group(1) or '',r)+h[m.end():]
    i=h.find('<details class="revlog"'); j=h.find('<ol>',i)+4
    h=h[:j]+'<li><b>rev.%d</b>%s</li>'%(r,desc)+h[j:]
    out='linkfix/'+fn; open(out,'w',encoding='utf-8').write(h)
    print(fn,'links',n0,'left',h.count('index.html'),'rev',r,hashlib.md5(h.encode()).hexdigest())
