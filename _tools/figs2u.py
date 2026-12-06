import math
from ansfigs import INK,G,sb,T,W,dot,oterm,resH,resV,indH,src,SV
from figs2t import RED,BLU,GRN,AH,AR,gnd,gen,leads,xfmr

def it(t): return '<tspan font-style="italic">%s</tspan>'%t

# 125-4-2: 중성점 R_n, a상 R_F 지락
def fig_1lg_rf():
    s=SV%(230,'중성점 저항접지 발전기 a상 고장점 저항 지락')+AH('ah-lr',RED)
    cx,cy=120,92
    s+=gen(cx,cy,'imp','R'+sb('n'))
    l,ya,yb,yc=leads(cx,cy,320); s+=l
    s+=dot(282,ya,RED)+W([(282,ya),(282,ya+6)],RED,2)+resV(282,ya+6,ya+40,RED)+gnd(282,ya+40,RED)
    s+=T(296,ya+28,'R'+sb('F'),12,RED,700,'start',True)
    s+=AR(206,ya,246,ya,'ah-lr',RED)+T(226,ya-7,'I'+sb('a')+' = I'+sb('g'),12,RED,700,'middle',True)
    s+=T(236,yb-7,it('I')+sb('b')+'= 0',11.5,INK,700,'middle')
    s+=T(236,yc-7,it('I')+sb('c')+'= 0',11.5,INK,700,'middle')
    s+=T(50,cy+82,'중성점 접지저항',10.5,G,400)
    s+=T(190,222,'I'+sb('a')+'가 R'+sb('F')+' → 대지 → R'+sb('n')+' → 중성점으로 돌아온다',11,G,400)
    return s+'</svg>'

def fig_seq_rf():
    s=SV%(215,'대칭분 회로와 3Rn·3RF 직렬 연결')+AH('ah-sr',BLU)
    yt,yb=48,150
    s+=src(40,99,INK)+W([(40,86),(40,yt),(70,yt)])+resH(70,130,yt)+W([(130,yt),(165,yt)])+resH(165,225,yt,RED)+W([(225,yt),(330,yt),(330,60)])
    s+=resV(330,60,96,GRN)+W([(330,96),(330,102)])+resV(330,102,138,GRN)+W([(330,138),(330,yb),(260,yb)])
    s+=resH(200,260,yb,RED)+W([(200,yb),(40,yb),(40,112)])
    s+=T(18,103,'E'+sb('a'),12,INK,700,'middle',True)
    s+=T(100,yt-12,'Z'+sb('1'),12.5,INK,700,'middle',True)+T(195,yt-12,'Z'+sb('2'),12.5,RED,700,'middle',True)
    s+=T(318,82,'Z'+sb('0'),12.5,GRN,700,'end',True)+T(318,124,'3R'+sb('n'),12.5,GRN,700,'end',True)
    s+=T(230,yb+20,'3R'+sb('F'),12.5,RED,700,'middle',True)
    s+=AR(245,yt,285,yt,'ah-sr',BLU)+T(265,yt-10,'I'+sb('0')+' = I'+sb('1')+' = I'+sb('2'),11.5,BLU,700,'middle',True)
    s+=T(100,yt+22,'정상분',11,G,700)+T(195,yt+22,'역상분',11,RED,700)+T(270,104,'영상분',11,GRN,700)
    s+=T(190,192,'같은 I'+sb('0')+'가 세 회로와 3R'+sb('n')+'·3R'+sb('F')+'를 차례로 흐른다 (직렬)',11,G,600)
    s+=T(190,210,'V'+sb('0')+' + V'+sb('1')+' + V'+sb('2')+' = V'+sb('a')+' = 3R'+sb('F')+'I'+sb('0')+' → 하나의 고리',11,G,400)
    return s+'</svg>'

# 58회: 상전류 벡터도
def fig_ph58():
    s=SV%(250,'58회 상전류 벡터도')+AH('ah-5a',INK)+AH('ah-5b',RED)+AH('ah-5c',BLU)+AH('ah-5g','#aaa')
    ox,oy,R=175,120,86
    def P(deg,r=R): return ox+r*math.cos(math.radians(deg)),oy-r*math.sin(math.radians(deg))
    for d,lab in [(240,'정상 상순의 b 자리'),(120,'정상 상순의 c 자리')]:
        x,y=P(d,R*1.08); s+=AR(ox,oy,x,y,'ah-5g','#aaa',1.2,'4 3')
    xa,ya=P(0); xb,yb=P(128); xc,yc=P(-120)
    s+=AR(ox,oy,xa,ya,'ah-5a',INK,2.2)+AR(ox,oy,xb,yb,'ah-5b',RED,2.2)+AR(ox,oy,xc,yc,'ah-5c',BLU,2.2)+dot(ox,oy)
    s+=T(xa+4,ya-8,'I'+sb('a')+' = 10∠0°',11.5,INK,700,'end',True)
    s+=T(xb-8,yb+4,'I'+sb('b')+' = 10∠128°',11.5,RED,700,'end',True)
    s+=T(xc+8,yc+10,'I'+sb('c')+' = 10∠−120°',11.5,BLU,700,'start',True)
    x,y=P(120,R*1.08); s+=T(x+8,y-2,'(c 자리)',10,G,400,'start')
    x,y=P(240,R*1.08); s+=T(x-8,y+2,'(b 자리)',10,G,400,'end')
    s+=T(190,234,'b상 전류가 c상 자리 가까이(128°), c상 전류가 b상 자리(−120°)에 있다',10.5,G,400)
    s+=T(190,248,'→ 실제 상순 a → c → b (역상) → 역상분이 거의 전부',10.5,RED,700)
    return s+'</svg>'

# 112-2-1: 3상 단락 등가회로(정상분만)
def fig_3ph():
    s=SV%(150,'3상 단락 정상분 회로')+AH('ah-3p',BLU)
    yt,yb=45,120
    s+=src(45,82,INK)+W([(45,69),(45,yt),(95,yt)])+resH(95,165,yt)+W([(165,yt),(260,yt),(260,yb),(45,yb),(45,95)],INK)
    s+=W([(260,yt),(260,yb)],RED,3)+dot(260,yt,RED)+dot(260,yb,RED)
    s+=T(22,86,'E'+sb('a'),12,INK,700,'middle',True)+T(130,yt-12,'Z'+sb('1'),12.5,INK,700,'middle',True)
    s+=T(272,86,'F 단락 (V'+sb('1')+' = 0)',11,RED,700,'start')
    s+=AR(180,yt,220,yt,'ah-3p',BLU)+T(200,yt-10,'I'+sb('1')+' = E'+sb('a')+'/Z'+sb('1'),11.5,BLU,700,'middle',True)
    s+=T(190,143,'평형 고장 → 정상분 회로 하나만 (I'+sb('0')+' = I'+sb('2')+' = 0)',11,G,600)
    return s+'</svg>'

# 115-3-5
def fig_sys115():
    s=SV%(132,'115-3-5 배전계통도')
    y=52
    s+=W([(18,y-20),(18,y+20)],INK,3)+T(30,y+40,'154 kV',10,G,700)
    s+=W([(18,y),(66,y)])+xfmr(80,y,'d','y')+W([(97,y),(330,y)])
    s+=W([(86,y+11),(86,y+26)])+gnd(86,y+26)
    s+=dot(330,y,RED)+T(330,y-10,'A',12.5,RED,700)
    s+=W([(120,y+8),(330,y+8)],'#999',1.2,'5 3')
    for x in [150,200,250,300]: s+=W([(x,y+8),(x,y+20)],'#999',1.2)+gnd(x,y+20,'#999')
    s+=T(80,y-32,'Δ-Y 30 MVA, 9.5 %',10,G,700)
    s+=T(225,y-10,'ACSR 95 mm², 9 km',10,G,700)
    s+=T(225,y+50,'중성선 다중접지',10,G,400)
    s+=T(190,124,'전원측 j11 %(100 MVA 기준) · 22.9 kV Y 중성점 직접접지',10,G,400)
    return s+'</svg>'

def fig_imp115(kind):
    if kind=='1':
        s=SV%(110,'정상분 임피던스도')
        y=40
        s+=W([(14,y),(30,y)])+resH(30,110,y)+W([(110,y),(135,y)])+resH(135,215,y)+W([(215,y),(240,y)])+resH(240,340,y,RED)+W([(340,y),(360,y)])+dot(360,y,RED)
        s+=T(70,y-12,'Z'+sb('s'),11.5,INK,700,'middle',True)+T(175,y-12,'Z'+sb('tr'),11.5,INK,700,'middle',True)+T(290,y-12,'Z'+sb('L1'),11.5,RED,700,'middle',True)+T(368,y+4,'A',11.5,RED,700,'start')
        s+=T(70,y+24,'j11',11,G,700)+T(175,y+24,'j31.7',11,G,700)+T(290,y+24,'52.2 + j75.7',11,G,700)
        s+=T(190,y+52,'정상(= 역상) %Z'+sb('1')+' = 52.2 + j118.4 [%]',11,BLU,700)
        return s+'</svg>'
    s=SV%(125,'영상분 임피던스도')
    y=40
    s+=W([(14,y-14),(14,y+14)],'#999',2)+T(14,y+30,'Δ: 끊김',9.5,G,700)
    s+=W([(24,y),(40,y)],'#999',1.4,'3 3')+resH(40,120,y)+W([(120,y),(140,y)])+resH(140,250,y,GRN)+W([(250,y),(265,y)])+resH(265,345,y,RED)+W([(345,y),(360,y)])+dot(360,y,RED)
    s+=T(80,y-12,'Z'+sb('tr0'),11.5,INK,700,'middle',True)+T(195,y-12,'Z'+sb('L0'),11.5,GRN,700,'middle',True)+T(305,y-12,'3R'+sb('F'),11.5,RED,700,'middle',True)+T(368,y+4,'A',11.5,RED,700,'start')
    s+=T(80,y+24,'j31.7',11,G,700)+T(195,y+24,'126.2 + j291.2',11,G,700)+T(305,y+24,'429.0',11,G,700)
    s+=T(190,y+52,'%Z'+sb('0')+' + 3%R'+sb('F')+' = 555.2 + j322.9 [%]',11,BLU,700)
    s+=T(190,y+72,'전원측 Z'+sb('s')+'는 주변압기 Δ권선 뒤라 영상분 회로에 없다',10.5,G,400)
    return s+'</svg>'

# 75-4-3
def fig_sys75():
    s=SV%(172,'75-4-3 2회선 계통')
    y1,y2=45,105
    s+='<circle cx="22" cy="75" r="14" fill="none" stroke="%s" stroke-width="1.6"/>'%INK+T(22,80,'G₁',11,INK,700)
    s+='<circle cx="358" cy="75" r="14" fill="none" stroke="%s" stroke-width="1.6"/>'%INK+T(358,80,'G₂',11,INK,700)
    s+=W([(36,75),(55,75)])+W([(55,y1-8),(55,y2+8)],INK,3)+W([(325,75),(344,75)])+W([(325,y1-8),(325,y2+8)],INK,3)
    s+=W([(55,y1),(150,y1)])+resH(150,230,y1)+W([(230,y1),(325,y1)])
    s+=W([(55,y2),(90,y2)])+resH(90,160,y2)+W([(160,y2),(220,y2)])+resH(220,290,y2)+W([(290,y2),(325,y2)])
    s+=dot(190,y2,RED)+W([(190,y2),(190,y2+6)],RED)+resV(190,y2+6,y2+38,RED)+gnd(190,y2+38,RED)
    s+=T(190,y1-12,'#1: Z'+sb('1')+' + Z'+sb('2')+' = 0.8',11,INK,700,'middle',True)
    s+=T(125,y2-10,'Z'+sb('1')+' = 0.4',11,INK,700,'middle',True)+T(255,y2-10,'Z'+sb('2')+' = 0.4',11,INK,700,'middle',True)
    s+=T(178,y2-6,'F',12,RED,700,'end')+T(202,y2+28,'Z'+sb('f')+' = 0.2',11,RED,700,'start',True)
    s+=T(42,y2+30,'#2',11,G,700)+T(42,y1-4,'#1',11,G,700)
    s+=T(60,22,'E'+sb('1')+'∠δ'+sb('1'),11,INK,700,'start',True)+T(320,22,'E'+sb('2')+'∠δ'+sb('2'),11,INK,700,'end',True)
    s+=T(330,166,'[pu], 저항 무시',10,G,400,'end')
    return s+'</svg>'

def fig_yd75():
    s=SV%(165,'고장점 Y를 Δ로 변환')+AH('ah-yd',G)
    # left Y
    y=45
    s+=dot(15,y)+W([(15,y),(25,y)])+resH(25,75,y)+W([(75,y),(90,y)])+resH(90,140,y)+W([(140,y),(150,y)])+dot(150,y)
    s+=dot(82,y,RED)+resV(82,y,y+50,RED)+W([(82,y+50),(82,y+58)],RED)+gnd(82,y+58,RED)
    s+=T(50,y-10,'Z'+sb('1'),11,INK,700,'middle',True)+T(115,y-10,'Z'+sb('2'),11,INK,700,'middle',True)+T(92,y+32,'Z'+sb('f'),11,RED,700,'start',True)
    s+=T(15,y-10,'1',10,G,700)+T(150,y-10,'2',10,G,700)+T(82,y-10,'F',10,RED,700)
    s+=AR(168,y+22,205,y+22,'ah-yd',G,1.6)+T(186,y+12,'Y→Δ',10,G,700)
    # right Δ
    s+=dot(225,y)+W([(225,y),(255,y)])+resH(255,330,y,BLU)+W([(330,y),(360,y)])+dot(360,y)
    s+=resV(232,y,y+50,'#999')+gnd(232,y+50,'#999')+resV(353,y,y+50,'#999')+gnd(353,y+50,'#999')
    s+=T(292,y-10,'Z'+sb('12')+' = 1.6',11,BLU,700,'middle',True)
    s+=T(292,y+40,'모선–대지 가지',10,G,400)
    s+=T(190,145,'Z'+sb('12')+' = (Z'+sb('1')+'Z'+sb('2')+' + Z'+sb('2')+'Z'+sb('f')+' + Z'+sb('f')+'Z'+sb('1')+') ÷ Z'+sb('f'),11,BLU,700)
    s+=T(190,162,'다리 = (두 가지씩 곱의 합) ÷ (마주 보는 가지)',10.5,G,400)
    return s+'</svg>'

def fig_pd75():
    s=SV%(220,'P-δ 곡선 고장 전·중·후')
    x0,y0,xw,yh=46,170,290,140
    X=lambda d:x0+d/180*xw; Y=lambda p:y0-p/2.6*yh
    s+=W([(x0,y0),(x0+xw+8,y0)],INK,1.2)+W([(x0,y0),(x0,y0-yh-10)],INK,1.2)
    for p in [1.25,1.875,2.5]:
        s+=W([(x0,Y(p)),(X(90),Y(p))],'#ddd',1,'3 3')+T(x0-4,Y(p)+4,str(p),9.5,G,400,'end')
    for d in [0,90,180]: s+=T(X(d),y0+14,'%d°'%d,9.5,G,400)
    s+=T(x0+xw+12,y0+4,'δ',11,INK,700,'start',True)+T(x0+4,y0-yh-12,'P [pu]',10.5,INK,700,'start')
    for pm,c,lab,dy in [(2.5,INK,'고장 전 2.5 sin δ',-6),(1.875,RED,'고장 중 1.875 sin δ',-6),(1.25,BLU,'#2 차단 후 1.25 sin δ',-6)]:
        pts=[(X(d),Y(pm*math.sin(math.radians(d)))) for d in range(0,181,3)]
        s+=W(pts,c,2)+T(X(90),{2.5:131,1.875:146,1.25:161}[pm],lab,10.5,c,700,'middle')
    s+=T(190,205,'고장 중·후 최대 전송전력이 줄어든다 → 발전기 가속 위험',10.5,G,400)
    return s+'</svg>'
