import math
from ansfigs import INK,G,sb,T,W,dot,SV,src
from figs2t import RED,BLU,GRN,AH,AR,gnd
from figs4 import box

def fig_wave():
    s=SV%(210,'진행파 변이점 반사와 투과')+AH('ah-16a',INK)+AH('ah-16b',RED)+AH('ah-16c',GRN)
    s+=W([(20,110),(190,110)],INK,3)+W([(190,110),(360,110)],BLU,3)+W([(190,60),(190,160)],G,1,'3 3')
    s+=T(40,100,'Z'+sb('1'),12,INK,700,'middle',True)+T(280,130,'Z'+sb('2'),12,BLU,700,'middle',True)+T(190,176,'변이점',10,G,700)
    s+='<path d="M60 110 L60 70 L130 70 L150 110" fill="#f1e7d6" stroke="%s" stroke-width="1.8"/>'%INK+AR(120,60,170,60,'ah-16a',INK,1.6)+T(95,54,'입사파 e',10,INK,700)
    s+='<path d="M230 110 L230 60 L290 60 L310 110" fill="#dbe9f2" stroke="%s" stroke-width="1.8"/>'%BLU+AR(260,50,310,50,'ah-16c',GRN,1.6)+T(270,44,'투과파 γe',10,GRN,700)
    s+='<path d="M70 110 L90 145 L150 145 L150 110" fill="#f6dcd0" stroke="%s" stroke-width="1.6"/>'%RED+AR(140,156,90,156,'ah-16b',RED,1.6)+T(115,170,'반사파 βe',10,RED,700)
    s+=T(190,198,'β = (Z'+sb('2')+' − Z'+sb('1')+')/(Z'+sb('2')+' + Z'+sb('1')+'),  γ = 2Z'+sb('2')+'/(Z'+sb('2')+' + Z'+sb('1')+') = 1 + β',9.8,INK,700)
    return s+'</svg>'

def fig_sil():
    s=SV%(210,'SIL 기준 선로 전압 분포')
    x0,y0=40,170
    s+=W([(x0,y0),(350,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)+T(352,y0+4,'거리',9.5,INK,700,'start')+T(x0+4,18,'V',10,INK,700,'start',True)
    ys=95
    s+=T(x0-4,ys+4,'V'+sb('s'),9.5,INK,700,'end',True)
    s+=W([(x0,ys),(340,ys)],GRN,2.2)+T(344,ys+4,'P = SIL',9.5,GRN,700,'start')
    s+='<path d="M%d %d Q %d %d 340 %d" fill="none" stroke="%s" stroke-width="2.2"/>'%(x0,ys,190,ys-30,ys-40,BLU)+T(344,ys-36,'P < SIL',9.5,BLU,700,'start')
    s+='<path d="M%d %d Q %d %d 340 %d" fill="none" stroke="%s" stroke-width="2.2"/>'%(x0,ys,190,ys+30,ys+45,RED)+T(344,ys+49,'P > SIL',9.5,RED,700,'start')
    s+=T(190,196,'경부하: 충전 Q가 남아 수전단 상승(페란티) · 중부하: 리액턴스 Q 소비로 하강',9.2,INK,700)
    return s+'</svg>'

def fig_circle():
    s=SV%(270,'수전단 전력원선도')+AH('ah-16r',INK)
    ox,oy=110,90; cx,cy,R=70,225,200
    s+=W([(20,oy),(370,oy)],INK,1.2)+W([(ox,15),(ox,200)],INK,1.2)+T(372,oy-6,'P'+sb('r'),10,INK,700,'end',True)+T(ox+5,20,'Q'+sb('r')+' (지상 +)',9.5,INK,700,'start')
    s+='<path d="M 60 25.3 A %d %d 0 0 1 262 169" fill="none" stroke="%s" stroke-width="2.2"/>'%(R,R,BLU)+T(264,152,'V'+sb('s')+'·V'+sb('r')+' 고정 원',9,BLU,700,'start')
    s+=dot(cx,cy,INK)+T(cx+6,cy+15,'중심 (−V'+sb('r')+'²cosθ/Z, −V'+sb('r')+'²sinθ/Z)',8.8,INK,700,'start')
    s+=AR(cx,cy,186,62,'ah-16r',INK,1.2)+T(150,150,'ρ = V'+sb('s')+'V'+sb('r')+'/Z',9.5,INK,700,'start')
    s+=W([(ox,oy),(225,8)],RED,1.8,'5 3')+T(232,14,'부하선 Q'+sb('L')+' = P tanθ',9,RED,700,'start')
    px=180
    s+=W([(px,oy),(px,40)],G,1,'2 2')+dot(px,40,RED)+dot(px,58,GRN)
    s+=W([(px+6,40),(px+12,40),(px+12,58),(px+6,58)],INK,1.2)+T(px+16,53,'Q'+sb('c')+' = Q'+sb('L')+' − Q'+sb('r'),9,INK,700,'start')
    s+=T(px-6,72,'Q'+sb('r'),9,GRN,700,'end')
    s+=T(190,262,'같은 P에서 부하 Q'+sb('L')+'와 원선도 Q'+sb('r')+'의 차이 = 필요한 조상 용량',9.4,INK,700)
    return s+'</svg>'

def fig_cap():
    s=SV%(210,'선로 길이에 따른 송전용량 한계')
    x0,y0=40,170
    s+=W([(x0,y0),(350,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)+T(352,y0+4,'길이',9.5,INK,700,'start')+T(x0+4,18,'P'+sb('max'),10,INK,700,'start',True)
    s+=W([(x0,50),(120,50)],RED,2.4)+T(70,44,'열적 한계',9.5,RED,700)
    s+='<path d="M120 50 Q 170 70 220 100" fill="none" stroke="%s" stroke-width="2.4"/>'%BLU+T(170,64,'전압강하 한계',9.5,BLU,700,'start')
    s+='<path d="M220 100 Q 280 125 340 135" fill="none" stroke="%s" stroke-width="2.4"/>'%GRN+T(270,118,'안정도 한계',9.5,GRN,700,'start')
    for x,l in [(120,'~80 km'),(220,'~300 km')]:
        s+=W([(x,y0),(x,y0-4)],INK,1.2)+T(x,y0+14,l,9,G,700)
    s+=T(190,200,'짧으면 전선 온도, 중거리는 전압강하, 장거리는 안정도(상차각)가 막는다',9.4,INK,700)
    return s+'</svg>'

def fig_induct():
    s=SV%(230,'전력선과 통신선 정전유도 전자유도')
    s+=T(95,18,'정전유도(평상시)',10.5,INK,700)
    s+='<circle cx="60" cy="50" r="7" fill="#fff" stroke="%s" stroke-width="1.8"/>'%RED+T(60,36,'전력선 E',9,RED,700)
    s+='<circle cx="130" cy="90" r="5" fill="#fff" stroke="%s" stroke-width="1.8"/>'%BLU+T(150,86,'통신선',9,BLU,700,'start')
    s+=W([(65,55),(126,86)],G,1.2,'3 2')+T(96,64,'C'+sb('m'),9.5,G,700,'start')
    s+=W([(130,95),(130,150)],G,1.2,'3 2')+gnd(130,150)+T(136,124,'C'+sb('s'),9.5,G,700,'start')
    s+=T(95,190,'E'+sb('s')+' = C'+sb('m')+'E/(C'+sb('m')+' + C'+sb('s')+')',10,INK,700)
    s+=T(285,18,'전자유도(지락 시)',10.5,INK,700)
    s+=W([(210,60),(360,60)],RED,2.4)+T(215,52,'전력선 3I'+sb('0'),9,RED,700,'start')
    s+=W([(210,110),(360,110)],BLU,1.8)+T(215,104,'통신선',9,BLU,700,'start')
    s+=W([(240,62),(240,108)],G,1,'2 2')+W([(330,62),(330,108)],G,1,'2 2')+T(285,90,'M [H/km] · l',9.5,G,700)
    s+=T(285,150,'E'+sb('m')+' = jωMl · 3I'+sb('0'),10,INK,700)
    s+=T(190,214,'정전유도는 길이와 무관(전압·배치), 전자유도는 길이·지락전류에 비례',9.4,INK,700)
    return s+'</svg>'

def fig_sag():
    s=SV%(240,'이도와 사이도 수평이도')
    s+=T(95,18,'수평 경간',10,INK,700)
    s+=W([(20,40),(20,120)],INK,2)+W([(170,40),(170,120)],INK,2)
    s+='<path d="M20 45 Q 95 135 170 45" fill="none" stroke="%s" stroke-width="2"/>'%BLU
    s+=W([(20,45),(170,45)],G,1,'3 3')+W([(95,45),(95,90)],RED,1.6)+T(95,108,'D = wS²/8T',9.5,RED,700)
    s+=T(285,18,'고저차 경간',10,INK,700)
    s+=W([(210,30),(210,130)],INK,2)+W([(360,70),(360,130)],INK,2)
    s+='<path d="M210 34 Q 300 150 360 74" fill="none" stroke="%s" stroke-width="2"/>'%BLU
    s+=W([(210,34),(360,74)],G,1,'3 3')+W([(285,54),(285,101)],RED,1.6)+T(258,124,'사이도',9.5,RED,700)
    s+=W([(250,74),(360,74)],GRN,1,'2 2')+W([(308,74),(308,104)],GRN,1.6)+T(336,124,'수평이도',9.5,GRN,700)
    s+=T(190,170,'사이도: 경간 중앙에서 두 지지점을 이은 직선 아래 수직 거리(≈ wS²/8T)',9.4,INK,700)
    s+=T(190,188,'수평이도: 낮은 지지점 높이에서 전선 최저점까지 D'+sb('L')+' = D(1 − h/4D)²',9.4,G,700)
    s+=T(190,214,'S: 경간, w: 전선 단위중량, T: 수평장력, h: 고저차',9.2,G,700)
    return s+'</svg>'
