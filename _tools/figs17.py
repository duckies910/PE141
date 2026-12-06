import math
from ansfigs import INK,G,sb,T,W,dot,SV,src
from figs2t import RED,BLU,GRN,AH,AR,gnd
from figs4 import box

def _sw(x,y,op,c=INK):
    return '<rect x="%d" y="%d" width="10" height="10" fill="%s" stroke="%s" stroke-width="1.4"/>'%(x-5,y-5,'#fff' if op else c,c)

def fig_dist():
    s=SV%(230,'배전계통 구성 방식')
    s+=T(65,16,'수지상(방사상)',10,INK,700)
    s+=box(45,26,40,16,'S/S',INK,9)+W([(65,42),(65,130)],INK,2)
    for y in (65,95,125):
        s+=W([(65,y),(100,y)],INK,1.4)+dot(100,y,BLU)
    s+=W([(65,80),(30,80)],INK,1.4)+dot(30,80,BLU)
    s+=T(65,150,'간단·경제적',9,G,700)+T(65,163,'고장 시 하류 정전',9,RED,700)
    s+=T(190,16,'상시개방 루프(OLS)',10,INK,700)
    s+=box(140,26,36,16,'S/S1',INK,8.5)+box(204,26,36,16,'S/S2',INK,8.5)
    s+=W([(158,42),(158,120),(185,120)],INK,2)+W([(222,42),(222,120),(195,120)],INK,2)+_sw(190,120,True,RED)
    for y in (70,100):
        s+=_sw(158,y,False)+_sw(222,y,False)
    s+=T(190,138,'□ 상시개방점',8.8,RED,700)+T(190,150,'구간 분리 후 역송',9,G,700)+T(190,163,'신뢰도↑',9,GRN,700)
    s+=T(320,16,'네트워크',10,INK,700)
    s+=box(270,26,34,16,'F1',INK,8.5)+box(336,26,34,16,'F2',INK,8.5)
    s+=W([(287,42),(287,90)],INK,2)+W([(353,42),(353,90)],INK,2)
    s+=box(275,90,24,14,'Tr',INK,8)+box(341,90,24,14,'Tr',INK,8)
    s+=W([(287,104),(287,118)],INK,1.6)+W([(353,104),(353,118)],INK,1.6)+W([(272,120),(368,120)],INK,3)
    s+=T(320,114,'NWP',8.5,BLU,700)+T(320,138,'2회선 이상 병렬',9,G,700)+T(320,150,'1회선 고장 무정전',9,GRN,700)+T(320,163,'설비비·보호 복잡',9,RED,700)
    s+=T(190,192,'수지상 → 루프(OLS → CLS) → 네트워크: 신뢰도↑, 비용·보호 복잡도↑',9.4,INK,700)
    s+=T(190,210,'NWP: 네트워크 프로텍터(역전력 차단)',9,G,700)
    return s+'</svg>'

def fig_loaddist():
    s=SV%(220,'부하 분포별 선로 전류 분포')
    x0,y0,L=50,170,280
    s+=W([(x0,y0),(x0+L+15,y0)],INK,1.2)+W([(x0,y0),(x0,25)],INK,1.2)
    s+=T(x0+L+16,y0+4,'x',10,INK,700,'start',True)+T(x0-4,40,'I'+sb('0'),9.5,INK,700,'end',True)+T(x0,y0+14,'송전단',9,G,700)+T(x0+L,y0+14,'말단',9,G,700)
    H=130
    def curve(f,c):
        pts=['%.1f %.1f'%(x0+L*u/40,y0-H*f(u/40)) for u in range(41)]
        return '<path d="M '+' L '.join(pts)+'" fill="none" stroke="%s" stroke-width="2.2"/>'%c
    s+=W([(x0,y0-H),(x0+L,y0-H)],INK,1.6,'5 3')
    s+=curve(lambda u:1-u*u,GRN)+curve(lambda u:1-u,BLU)+curve(lambda u:(1-u)**2,RED)
    s+=T(x0+L-5,y0-H-6,'말단 집중 (1, 1)',9,INK,700,'end')
    s+=T(x0+L,y0-104,'말단 증가 (2/3, 8/15)',9,GRN,700,'end')
    s+=T(x0+L,y0-88,'균등 (1/2, 1/3)',9,BLU,700,'end')
    s+=T(x0+L,y0-72,'송전단 증가 (1/3, 1/5)',9,RED,700,'end')
    s+=T(190,206,'(전압강하 계수 = 분산부하율, 분산손실계수) = (∫I/I'+sb('0')+' dx, ∫(I/I'+sb('0')+')² dx)',9.2,INK,700)
    return s+'</svg>'

def fig_ldc():
    s=SV%(200,'LDC 선로전압강하 보상')
    s+=box(20,60,50,30,'OLTC',INK,9.5)+W([(70,75),(340,75)],INK,2.2)
    s+=T(45,108,'V'+sb('s'),10,INK,700,'middle',True)
    s+=dot(240,75,RED)+T(240,62,'부하 중심점 V'+sb('c'),9.5,RED,700)
    s+='<circle cx="110" cy="75" r="7" fill="#fff" stroke="%s" stroke-width="1.4"/>'%INK+T(122,98,'CT',9,INK,700,'start')
    s+=W([(110,82),(110,140),(150,140)],G,1.2)+box(150,128,60,24,'R'+sb('set')+'+jX'+sb('set'),8.5)
    s+=W([(95,75),(95,160),(230,160)],G,1.2)+T(88,150,'PT',9,INK,700,'end')
    s+=W([(210,140),(230,140)],G,1.2)+box(230,128,70,40,'90 계전기',INK,9)
    s+=W([(300,148),(330,148),(330,50),(45,50),(45,60)],BLU,1.2,'4 3')+T(190,44,'탭 지령',9,BLU,700)
    s+=T(190,182,'V'+sb('c')+' = V'+sb('s')+' − I(R'+sb('set')+'cosθ + X'+sb('set')+'sinθ) 일정 제어',9.2,INK,700)+T(190,196,'→ 중부하일수록 송출전압 자동 상승',9.2,G,700)
    return s+'</svg>'

def fig_nshift():
    s=SV%(240,'중성선 단선 시 중성점 이동')+AH('ah-17n',INK)
    ox,oy,k=118,118,0.48
    pa=(ox+220*k,oy); pb=(ox-110*k,oy+190.5*k); pc=(ox-110*k,oy-190.5*k)
    for p,l in [(pa,'V'+sb('a')+' 220∠0°'),(pb,'V'+sb('b')),(pc,'V'+sb('c'))]:
        s+=AR(ox,oy,p[0],p[1],'ah-17n',INK,1.4)
    s+=T(pa[0]+4,pa[1]-6,'a',10,INK,700,'start',True)+T(pb[0]-4,pb[1]+12,'b',10,INK,700,'end',True)+T(pc[0]-4,pc[1]-4,'c',10,INK,700,'end',True)
    n=(ox+40*k,oy)
    s+=dot(ox,oy,INK)+T(ox-8,oy+4,'N',9.5,INK,700,'end')+dot(n[0],n[1],RED)+T(n[0]+2,n[1]+14,"N'",9.5,RED,700,'start')
    for p,c in [(pa,RED),(pb,BLU),(pc,BLU)]:
        s+=W([n,p],c,1.8,'4 2')
    s+=T(246,40,'부하 a 100 kW',10,INK,700,'start')+T(246,58,'부하 b·c 60 kW',10,INK,700,'start')
    s+=T(246,92,"V"+sb('NN′')+" = 40 V",10.5,RED,700,'start')
    s+=T(246,120,'a상 180 V (−18.2%)',10,RED,700,'start')+T(246,138,'b·c상 242.5 V (+10.2%)',9.5,BLU,700,'start')
    s+=T(190,228,'중부하 상 쪽으로 중성점이 끌려가 경부하 상에 과전압',9.4,INK,700)
    return s+'</svg>'

def fig_33():
    s=SV%(170,'3분할 3연계 구성도')
    s+=box(8,40,36,20,'S/S',INK,9)+W([(44,50),(360,50)],INK,2.4)
    s+='<rect x="52" y="44" width="12" height="12" fill="#fff" stroke="%s" stroke-width="1.4"/>'%INK+T(58,36,'CB',8.5,INK,700)
    for x in (150,255):
        s+='<rect x="%d" y="44" width="12" height="12" fill="%s" stroke="%s"/>'%(x-6,INK,INK)
    for x,l,n in [(105,'1구간','A'),(205,'2구간','B'),(310,'3구간','C')]:
        s+=T(x,40,l,9.5,BLU,700)+W([(x,50),(x,110)],INK,1.6)+'<rect x="%d" y="74" width="12" height="12" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x-6,RED)
        s+=T(x,124,'D/L-'+n,9.5,INK,700)
    s+=T(190,146,'■ 구분개폐기(상시폐로) · □ 연계개폐기(상시개방)',9.2,INK,700)
    s+=T(190,162,'한 구간 고장 → 나머지 구간을 각각 다른 선로로 전환',9.2,G,700)
    return s+'</svg>'
