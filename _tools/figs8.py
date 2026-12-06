import math
from ansfigs import INK,G,sb,T,W,dot,resH,resV,indH,indV,src,SV
from figs2t import RED,BLU,GRN,AH,AR,gnd,capV
from figs4 import box

def P(cx,cy,r,deg): return cx+r*math.cos(math.radians(deg)),cy-r*math.sin(math.radians(deg))

# CORE05 ① a 연산자: 단위원 + 머리-꼬리 삼각형
def fig_aop():
    s=SV%(220,'a 연산자 1 a a제곱과 합 0')+AH('ah-8a',INK)+AH('ah-8r',RED)+AH('ah-8b',BLU)
    cx,cy,r=100,112,70
    s+='<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#bbb" stroke-dasharray="3 3"/>'%(cx,cy,r)
    s+=W([(cx-88,cy),(cx+88,cy)],'#ccc',1)+W([(cx,cy-88),(cx,cy+88)],'#ccc',1)
    for deg,lab,c,i in [(0,'1',INK,'ah-8a'),(120,'a',RED,'ah-8r'),(240,'a²',BLU,'ah-8b')]:
        x,y=P(cx,cy,r,deg); s+=AR(cx,cy,x,y,i,c,2)
        lx,ly=P(cx,cy,r+15,deg); s+=T(lx,ly+4,lab,13,c,700,'middle',True)
    s+=T(cx,206,'곱할 때마다 120° 반시계 회전',10.5,G)
    # head-to-tail
    ox,oy=228,150; L=70
    x1,y1=ox+L,oy
    x2,y2=x1+L*math.cos(math.radians(120)),y1-L*math.sin(math.radians(120))
    s+=AR(ox,oy,x1,y1,'ah-8a',INK,2)+AR(x1,y1,x2,y2,'ah-8r',RED,2)+AR(x2,y2,ox+2,oy-3,'ah-8b',BLU,2)
    s+=T((ox+x1)/2,oy+16,'1',12,INK,700,'middle',True)+T((x1+x2)/2+14,(y1+y2)/2,'a',12,RED,700,'middle',True)+T((x2+ox)/2-14,(y2+oy)/2,'a²',12,BLU,700,'middle',True)
    s+=T(ox+35,206,'이어 붙이면 제자리 → 합 0',10.5,G)
    return s+'</svg>'

# CORE05 ② %Z 단선도
def fig_pz():
    s=SV%(170,'%Z 합산과 단락전류')+AH('ah-8f',RED)
    y=70
    s+=src(34,y)+W([(47,y),(70,y)])
    s+=box(70,y-16,82,32,'전원 %Z'+sb('s'),INK,11)+W([(152,y),(178,y)])
    s+=box(178,y-16,92,32,'변압기 %Z'+sb('t'),INK,11)+W([(270,y),(330,y)])
    s+='<path d="M330 %d l-8 14 h10 l-8 14" fill="none" stroke="%s" stroke-width="2"/>'%(y-12,RED)+T(346,y+4,'F',13,RED,700)
    s+=T(111,y-26,'같은 기준용량',9.5,G)+T(224,y-26,'P'+sb('b')+'로 환산',9.5,G)
    s+=AR(290,y+28,190,y+28,'ah-8f',RED,1.8)+T(240,y+46,'고장전류는 합성 %Z에 반비례',10.5,RED,700)
    s+=T(190,140,'%Z 합 = %Z'+sb('s')+' + %Z'+sb('t')+'  →  I'+sb('s')+' = (100/%Z) × I'+sb('n'),11,INK,700)
    s+=T(190,160,'%Z = 10%이면 정격의 10배가 흐른다',10,G)
    return s+'</svg>'

# 접지 비교 곡선: X0/X1 에 따른 I1LG/I3φ 와 |Vb|/E
def fig_ratio(both=True):
    H=250
    s=SV%(H,'X0 X1 비에 따른 지락전류와 건전상 전압')
    x0,y0,w,h=46,190,300,160
    km=8.0
    def X(k): return x0+w*k/km
    def Y(v): return y0-h*v/2.0
    s+=W([(x0,y0-h-6),(x0,y0),(x0+w+6,y0)],INK,1.3)
    for v in [0.5,1.0,1.5,2.0]:
        s+=W([(x0,Y(v)),(x0+w,Y(v))],'#e3dccf',0.8)+T(x0-6,Y(v)+4,'%.1f'%v,9.5,G,400,'end')
    for k in [0,1,2,3,4,6,8]:
        s+=T(X(k),y0+14,'%g'%k,9.5,G)
    s+=T(x0+w/2,y0+30,'X'+sb('0')+'/X'+sb('1')+'  (영상 ÷ 정상 리액턴스)',10.5,INK,700)
    s+=W([(X(3),y0),(X(3),y0-h)],GRN,1.2,'4 3')+T(X(3)+4,y0-h+10,'유효접지 한계 3',9.5,GRN,700,'start')
    pts=[(X(k/10),Y(3/(2+k/10))) for k in range(0,81)]
    s+=W(pts,RED,2.2)
    s+=dot(X(3),Y(0.6),RED)+T(X(3)+6,Y(0.6)+14,'0.6',10,RED,700,'start')
    s+=T(X(7.2),Y(3/9.2)-8,'I'+sb('1LG')+'/I'+sb('3φ'),11,RED,700)
    s+=dot(X(1),Y(1),RED)
    if both:
        def vb(k):
            m=(k-1)/(k+2); re=-0.5-m; im=-math.sqrt(3)/2; return math.hypot(re,im)
        pts=[(X(k/10),Y(vb(k/10))) for k in range(0,81)]
        s+=W(pts,BLU,2.2)
        s+=dot(X(3),Y(vb(3)),BLU)+T(X(3)-6,Y(vb(3))-8,'1.25',10,BLU,700,'end')
        s+=W([(x0,Y(math.sqrt(3))),(x0+w,Y(math.sqrt(3)))],BLU,1,'2 3')+T(x0+w,Y(math.sqrt(3))-5,'비접지 √3',9.5,BLU,700,'end')
        s+=T(X(7.2),Y(vb(7.2))+16,'|V'+sb('b')+'|/E',11,BLU,700)
        s+=T(190,236,'왼쪽(직접접지): 전류 ↑ 전압 ↓  ·  오른쪽(비접지 쪽): 전류 ↓ 전압 ↑',9.8,INK,700)
    else:
        s+=T(190,240,'X'+sb('0')+' < X'+sb('1')+'이면 1선 지락이 3상 단락보다 커진다(비 > 1)',9.8,INK,700)
    return s+'</svg>'

# CORE06 ① 네 가지 중성점 처리
def fig_4gnd():
    s=SV%(200,'중성점 접지방식 네 가지')
    xs=[48,142,236,330]; labs=['직접접지','비접지','저항접지','소호리액터']; subs=['Z'+sb('n')+' = 0','Z'+sb('n')+' = ∞','Z'+sb('n')+' = R','Z'+sb('n')+' = jωL']
    for i,cx in enumerate(xs):
        cy=48
        for deg in [90,210,330]:
            x,y=P(cx,cy,26,deg); s+=W([(cx,cy),(x,y)],INK,1.8)
        s+=dot(cx,cy)+T(cx+9,cy+14,'N',9.5,G,700,'start')
        if i==0: s+=W([(cx,cy),(cx,120)])+gnd(cx,120)
        elif i==1: s+=W([(cx,cy),(cx,80)])+T(cx,104,'(띄움)',10,G)+'<circle cx="%d" cy="%d" r="3" fill="#fff" stroke="%s"/>'%(cx,82,INK)
        elif i==2: s+=W([(cx,cy),(cx,70)])+resV(cx,70,118)+gnd(cx,118)
        else: s+=W([(cx,cy),(cx,70)])+indV(cx,70,118,INK,4)+gnd(cx,118)
        s+=T(cx,158,labs[i],11,INK,700)+T(cx,176,subs[i],10.5,G,700,'middle',True)
    s+=T(190,196,'← 지락전류 크고 전압상승 작음 · · · 지락전류 작고 전압상승 큼 →',9.5,RED,700)
    return s+'</svg>'

# CORE06 ② 영상전류 귀로와 3Zn
def fig_zn3():
    s=SV%(220,'영상전류 3I0가 중성점으로 돌아오는 길')+AH('ah-8g',GRN)+AH('ah-8k',RED)
    ys=[40,62,84]; xn=60
    s+=T(30,24,'변압기 Y측',10.5,INK,700,'start')
    for j,y in enumerate(ys):
        s+=W([(xn,62),(xn+22,y)],INK,1.6)+W([(xn+22,y),(330,y)],INK,1.6)+T(338,y+4,'abc'[j],11,INK,700,'start',True)
        s+=AR(150,y-6,200,y-6,'ah-8g',GRN,1.6)
    s+=T(175,26,'세 상에 같은 I'+sb('0'),10.5,GRN,700)
    for j,y in enumerate(ys):
        s+=W([(290+j*14,y),(290+j*14,150)],INK,1.2,'3 2')
    s+=W([(286,150),(326,150)],INK,1.6)+T(306,170,'지락점 → 대지',10,G)
    s+=W([(xn,62),(xn,112)])+resV(xn,112,150)+W([(xn,150),(xn,156)])+gnd(xn,156)
    s+=W([(286,150),(xn,150)],'#999',1,'4 3')
    s+=AR(250,140,120,140,'ah-8k',RED,1.8)+T(185,132,'3I'+sb('0')+' 귀환',10.5,RED,700)
    s+=T(xn+12,134,'Z'+sb('n'),12,INK,700,'start',True)
    s+=T(190,198,'Z'+sb('n')+'의 전압강하 = 3I'+sb('0')+'Z'+sb('n')+' = I'+sb('0')+'(3Z'+sb('n')+')',11,INK,700)
    s+=T(190,214,'→ 한 상 영상회로에는 3Z'+sb('n')+'으로 그린다',10.5,G)
    return s+'</svg>'

# CORE06 ③ 소호리액터 병렬공진 페이저
def fig_peter():
    s=SV%(210,'소호리액터 병렬공진 페이저')+AH('ah-8p',INK)+AH('ah-8q',BLU)+AH('ah-8s',RED)
    cx,cy=120,105
    s+=AR(cx,cy,cx+110,cy,'ah-8p',INK,2)+T(cx+118,cy+4,'E',12,INK,700,'start',True)
    s+=AR(cx,cy,cx,cy-80,'ah-8q',BLU,2.2)+T(cx+8,cy-70,'I'+sb('C')+' = 3ωC'+sb('0')+'E (진상)',10.5,BLU,700,'start')
    s+=AR(cx,cy,cx,cy+80,'ah-8s',RED,2.2)+T(cx+8,cy+76,'I'+sb('L')+' = E/ωL (지상)',10.5,RED,700,'start')
    s+=T(cx-14,cy+4,'O',10,G,700,'end')
    s+=T(300,90,'크기가 같으면',10.5,INK,700)+T(300,108,'서로 지워져',10.5,INK,700)+T(300,126,'지락점 전류 ≈ 0',10.5,GRN,700)
    s+=T(190,202,'ωL = 1/(3ωC'+sb('0')+') 일 때 병렬공진 → 아크가 스스로 꺼진다',10,INK,700)
    return s+'</svg>'

# CORE06 ⑥ 비접지 지락 검출 (GPT·ZCT·SGR)
def fig_sgr():
    s=SV%(290,'비접지 계통 GPT ZCT SGR 지락 검출')+AH('ah-8u',GRN)+AH('ah-8d',RED)
    s+=W([(14,40),(366,40)],INK,3)+T(14,30,'6.6 kV 비접지 모선',10.5,INK,700,'start')
    # GPT
    s+=W([(70,40),(70,62)])
    s+='<rect x="14" y="62" width="128" height="92" rx="5" fill="#f6f1e8" stroke="%s" stroke-width="1.3"/>'%INK
    s+=T(78,80,'GPT (Y-Y-개방Δ)',10.5,INK,700)+T(78,98,'평상시 개방Δ 0 V',10,G)+T(78,114,'지락 시 190 V',10,RED,700)+T(78,130,'+ CLR(철공진 억제)',9.5,G)+T(78,146,'→ 영상전압 V'+sb('0'),10,BLU,700)
    # feeders
    for x,lab,ok in [(214,'#1 건전',True),(316,'#2 지락',False)]:
        s+=W([(x,40),(x,214)],INK,1.8)
        s+='<ellipse cx="%d" cy="96" rx="17" ry="7" fill="none" stroke="%s" stroke-width="1.6"/>'%(x,INK)
        s+=T(x+22,88,'ZCT',9.5,G,700,'start')
        s+=T(x,250,lab,10.5,INK,700)
        if ok:
            s+=AR(x-24,160,x-24,112,'ah-8u',GRN,2)+T(x-30,146,'I'+sb('0'),10.5,GRN,700,'end')
            s+=T(x,266,'I'+sb('0')+' 모선 쪽 ↑',9.5,GRN,700)+T(x,281,'SGR 부동작',9.5,GRN,700)
        else:
            s+=AR(x-24,112,x-24,160,'ah-8d',RED,2)+T(x-30,146,'I'+sb('0'),10.5,RED,700,'end')
            s+='<path d="M%d 214 l10 8 h-8 l10 8" fill="none" stroke="%s" stroke-width="2"/>'%(x,RED)+T(x+18,220,'F',11,RED,700,'start')
            s+=T(x,266,'I'+sb('0')+' 고장점 쪽 ↓',9.5,RED,700)+T(x,281,'SGR 동작',9.5,RED,700)
    s+=T(78,186,'SGR: V'+sb('0')+'을 기준으로',10,INK,700)+T(78,202,'각 회선 I'+sb('0')+' 방향 비교',10,INK,700)
    return s+'</svg>'

# CORE08 ① 두 손잡이
def fig_knobs():
    s=SV%(230,'발전기의 두 손잡이 원동기와 여자')+AH('ah-8k1',RED)+AH('ah-8k2',BLU)
    s+=box(14,70,90,44,'터빈(원동기)',INK,11)+T(59,132,'증기·가스·물 양',9.5,G)
    s+=W([(104,92),(150,92)],INK,4)+T(127,84,'축',9.5,G)
    s+='<circle cx="190" cy="92" r="40" fill="#f6efe6" stroke="%s" stroke-width="1.6"/>'%INK+T(190,88,'발전기',11,INK,700)+T(190,104,'E∠δ',11,INK,700,'middle',True)
    s+=box(140,166,100,40,'여자기 + AVR',INK,10.5)+AR(190,166,190,134,'ah-8k2',BLU,2)+T(198,152,'I'+sb('f'),11,BLU,700,'start',True)
    s+=W([(230,92),(290,92)],INK,1.8)+'<rect x="290" y="58" width="76" height="68" rx="4" fill="#fff" stroke="%s" stroke-width="1.4"/>'%INK+T(328,88,'계통',11,INK,700)+T(328,104,'V (거의 일정)',9.5,G)
    s+=AR(236,72,286,72,'ah-8k1',RED,2)+T(261,64,'P',12,RED,700,'middle',True)
    s+=AR(236,114,286,114,'ah-8k2',BLU,2)+T(261,132,'±Q',12,BLU,700,'middle',True)
    s+=T(59,40,'손잡이 ① → 주로 P',10.5,RED,700)+T(298,190,'손잡이 ② → 주로 Q·전압',10.5,BLU,700)
    s+=T(190,224,'둘 사이를 잇는 것은 부하각 δ — 한쪽을 돌리면 δ가 같이 움직인다',9.8,INK,700)
    return s+'</svg>'
