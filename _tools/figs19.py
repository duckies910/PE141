from ansfigs import INK,G,sb,T,W,dot,SV
from figs2t import RED,BLU,GRN,AH,AR
from figs4 import box

def fig_essmap():
    s=SV%(252,'에너지 저장 기술 출력 대 방전시간')
    x0,y0=46,200
    s+=W([(x0,y0),(360,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)
    for i,l in enumerate(['초','분','시간','일']):
        x=x0+20+i*90; s+=T(x,y0+14,l,9,G,700)
    for i,l in enumerate(['kW','MW','GW']):
        y=y0-25-i*70; s+=T(x0-4,y+4,l,9,G,700,'end')
    s+=T(203,y0+28,'방전 시간',9,INK,700)
    def blob(x,y,w,h,t,c):
        return '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s" fill-opacity="0.14" stroke="%s" stroke-width="1.4"/>'%(x,y,w,h,c,c)+T(x+w/2,y+h/2+4,t,8.8,c,700)
    s+=blob(52,120,80,36,'슈퍼커패시터',BLU)+blob(60,80,90,32,'SMES·플라이휠',BLU)
    s+=blob(150,100,110,40,'리튬이온 BESS',RED)+blob(220,145,110,34,'흐름전지·NaS',RED)
    s+=blob(240,40,110,40,'양수·CAES',GRN)+blob(280,92,72,34,'수소',GRN)
    s+=T(92,64,'단주기(주파수)',9,BLU,700)+T(200,90,'중주기(이동)',9,RED,700)+T(300,32,'장주기',9,GRN,700)
    s+=T(190,246,'오른쪽 위로 갈수록 대용량·장시간 = 재생에너지 시간 이동',9.2,INK,700)
    return s+'</svg>'

def fig_pvstring():
    s=SV%(220,'태양광 스트링 직렬 수 결정')
    x0,y0=40,180
    s+=W([(x0,y0),(350,y0)],INK,1.2)+W([(x0,y0),(x0,20)],INK,1.2)+T(352,y0+4,'V',10,INK,700,'start',True)
    s+='<rect x="120" y="40" width="160" height="140" fill="%s" fill-opacity="0.12"/>'%GRN+T(200,56,'인버터 MPPT 범위',9.5,GRN,700)
    s+=W([(330,30),(330,180)],RED,1.8)+T(326,26,'V'+sb('dc,max'),9.5,RED,700,'end')
    s+=W([(300,80),(300,180)],INK,1.4,'4 2')+T(298,96,'N·V'+sb('oc')+'(−10 °C)',9,INK,700,'end')
    s+=W([(140,110),(140,180)],BLU,1.4,'4 2')+T(144,126,'N·V'+sb('mp')+'(70 °C)',9,BLU,700,'start')
    s+=T(190,206,'N'+sb('max')+' = V'+sb('dc,max')+'/V'+sb('oc')+'(저온),  N'+sb('min')+' = V'+sb('MPPT,min')+'/V'+sb('mp')+'(고온)',9.2,INK,700)
    return s+'</svg>'

def fig_vpp():
    s=SV%(200,'VPP 통합 구조')+AH('ah-19v',BLU)
    s+=box(120,20,120,32,'VPP 운영자',INK,10)
    for i,(l,c) in enumerate([('태양광',GRN),('풍력',GRN),('ESS',RED),('EV·DR',BLU),('CHP',INK)]):
        x=20+i*72; s+=box(x,120,60,26,l,c,9)+W([(x+30,120),(190,52)],G,1,'3 2')
    s+=box(272,23,96,26,'전력시장·계통',BLU,9)+AR(240,36,272,36,'ah-19v',BLU,1.4)
    s+=T(190,170,'예측·입찰·제어(EMS)로 흩어진 자원을 하나의 발전소처럼',9.2,INK,700)
    s+=T(190,188,'공급형(발전 자원) · 수요형(DR) · 융합형(둘 다)',9.2,G,700)
    return s+'</svg>'
