import math
from ansfigs import INK,G,sb,T,W,dot,SV
from figs2t import RED,BLU,GRN,AH,AR
from figs4 import box

def fig_secstate():
    s=SV%(250,'안전도 제어 운전 상태와 제어')+AH('ah-15s',INK)+AH('ah-15r',RED)+AH('ah-15g',GRN)
    B=[(20,30,'정상(안전)',GRN),(140,30,'경계',BLU),(260,30,'비상',RED),(260,150,'극한(계통 분리)',RED),(80,150,'복구',GRN)]
    for x,y,t,c in B: s+=box(x,y,100,36,t,c,10.5)
    s+=AR(120,42,140,42,'ah-15s',INK,1.6)+T(130,30,'외란',8.5,G,700)
    s+=AR(240,42,260,42,'ah-15r',RED,1.6)
    s+=AR(310,66,310,150,'ah-15r',RED,1.6)+T(316,110,'대책 실패',9,RED,700,'start')
    s+=AR(260,168,180,168,'ah-15g',GRN,1.6)
    s+=AR(130,150,70,66,'ah-15g',GRN,1.6)
    s+=AR(190,58,120,58,'ah-15g',GRN,1.4,'4 2')+T(155,82,'예방제어',9.5,GRN,700)
    s+=W([(300,66),(300,78),(200,78)],GRN,1.4,'4 2')+AR(200,78,200,67,'ah-15g',GRN,1.4)+T(250,94,'긴급제어',9.5,GRN,700)
    s+=T(220,200,'복구제어',9.5,GRN,700)
    s+=T(190,230,'예방: 상정사고에 대비해 미리 조류 조정 · 긴급: 부하차단·발전기 차단',9.4,INK,700)
    s+=T(190,246,'복구: 정전 지역 재송전·재병입 (T. Dy Liacco 분류)',9.4,G,700)
    return s+'</svg>'

def fig_ems():
    s=SV%(230,'EMS 계층 구조')+AH('ah-15e',INK)
    s+=box(110,12,160,34,'중앙급전(NCC) · EMS',RED,10.5)
    for i,x in enumerate([40,150,260]):
        s+=box(x,84,90,30,'지역(RCC)',BLU,10)+AR(190,46,x+45,84,'ah-15e',INK,1.2)
    for i,x in enumerate([20,75,130,185,240,295]):
        s+=box(x,152,60,26,'RTU',G,9)+W([(x+30,152),(85+110*(i//2),114)],G,1)
    s+=T(190,196,'발전소 · 변전소 RTU → SCADA 계측 → 상태추정 → 해석·제어',9.5,INK,700)
    s+=T(190,214,'AGC·ELD (주파수·경제) / 조류·상정사고·OPF (안전도)',9.5,G,700)
    return s+'</svg>'

def fig_ftrip():
    s=SV%(210,'대용량 발전기 탈락 후 주파수 변화')
    x0,y0=36,170
    s+=W([(x0,y0),(360,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)+T(362,y0+4,'t',10,INK,700,'start',True)+T(x0+4,18,'f',10,INK,700,'start',True)
    f0=40
    s+=W([(x0,f0),(360,f0)],G,1,'3 3')+T(358,f0-4,'60 Hz',9,G,700,'end')
    pts=[(x0,f0),(x0+20,f0)]
    for i in range(0,300,3):
        t=i/300
        y=f0+95*(1-math.exp(-t*9))*math.exp(-t*2.2)*1.0+ (35*(1-math.exp(-t*4)))
        pts.append((x0+20+i,min(y,165)))
    s+=W(pts,RED,2.2)
    ny=max(p[1] for p in pts); nx=[p for p in pts if p[1]==ny][0][0]
    s+=dot(nx,ny,RED)+T(nx+6,ny+12,'최저점(nadir)',9.5,RED,700,'start')
    s+=T(x0+60,f0+18,'관성: RoCoF 결정',9.5,BLU,700,'start')+T(nx+40,ny-28,'조속기 응동',9.5,BLU,700,'start')+T(330,f0+66,'AGC 회복',9.5,GRN,700,'end')
    s+=T(190,196,'2H/f'+sb('0')+' · df/dt = −ΔP : 관성이 작을수록 더 빨리, 더 깊이 떨어진다',9.4,INK,700)
    return s+'</svg>'

def fig_lambda():
    s=SV%(220,'등증분 연료비 법칙')
    x0,y0=40,180
    s+=W([(x0,y0),(360,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)+T(362,y0+4,'P',10,INK,700,'start',True)+T(x0+4,18,'dF/dP',10,INK,700,'start',True)
    s+=W([(x0+20,150),(340,40)],RED,2.2)+T(340,36,'G'+sb('1'),10,RED,700,'end')
    s+=W([(x0+20,140),(340,95)],BLU,2.2)+T(340,91,'G'+sb('2'),10,BLU,700,'end')
    ly=100
    s+=W([(x0,ly),(360,ly)],GRN,1.6,'5 3')+T(x0+4,ly-6,'λ',12,GRN,700,'start',True)
    p1=x0+20+(150-ly)/(110/280); p2=x0+20+(140-ly)/(45/280)
    s+=W([(p1,ly),(p1,y0)],RED,1,'3 2')+W([(p2,ly),(p2,y0)],BLU,1,'3 2')+T(p1,y0+14,'P'+sb('1'),10,RED,700,'middle',True)+T(p2,y0+14,'P'+sb('2'),10,BLU,700,'middle',True)
    s+=T(190,210,'모든 발전기의 증분연료비가 같은 λ일 때 총 연료비 최소',9.6,INK,700)
    return s+'</svg>'

def fig_zip():
    s=SV%(200,'정임피던스 정전류 정전력 부하의 전압 특성')
    x0,y0=40,160
    s+=W([(x0,y0),(330,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)+T(332,y0+4,'V/V'+sb('0'),10,INK,700,'start',True)+T(x0+4,18,'P/P'+sb('0'),10,INK,700,'start',True)
    X=lambda v:x0+(v-0.5)/0.7*270; Y=lambda p:y0-p*100
    for k,c,l in [(2,RED,'Z (∝V²)'),(1,BLU,'I (∝V)'),(0,GRN,'P (일정)')]:
        pts=[(X(v/100),Y((v/100)**k)) for v in range(50,121,2)]
        s+=W(pts,c,2.2)+T(pts[-1][0]+4,pts[-1][1]+4,l,9.5,c,700,'start')
    s+=W([(X(1),y0),(X(1),Y(1))],G,1,'3 2')+T(X(1),y0+14,'1.0',9,G,700)
    s+=T(190,192,'P = P'+sb('0')+'[a(V/V'+sb('0')+')² + b(V/V'+sb('0')+') + c] (ZIP, a+b+c = 1)',9.6,INK,700)
    return s+'</svg>'
