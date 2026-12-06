import math
from ansfigs import INK,G,sb,T,W,dot,SV
from figs2t import RED,BLU,GRN,AH,AR

def fig_droop():
    s=SV%(212,'조속기 속도조정률 직선')+AH('ah-5d',INK)
    x0,y0,xw,yh=50,165,290,140
    s+=AR(x0,y0,x0+xw+15,y0,'ah-5d',INK,1.2)+AR(x0,y0,x0,y0-yh-10,'ah-5d',INK,1.2)
    s+=T(x0+xw+15,y0-6,'P [MW]',10,INK,700,'end')+T(x0+4,y0-yh-12,'f [Hz]',10,INK,700,'start')
    yf0,yfn=y0-125,y0-60
    s+=W([(x0,yf0),(x0+xw-20,yfn)],BLU,2.2)
    s+=W([(x0,yfn),(x0+xw-20,yfn)],'#bbb',1,'4 3')+W([(x0+xw-20,yfn),(x0+xw-20,y0)],'#bbb',1,'4 3')
    s+=T(x0-4,yf0+4,'f'+sb('0'),11,INK,700,'end',True)+T(x0-4,yfn+4,'f'+sb('n'),11,INK,700,'end',True)+T(x0+xw-20,y0+14,'P'+sb('n'),11,INK,700,'middle',True)
    s+=T(x0+8,yf0-8,'무부하',9.5,G,400,'start')
    p1=0.55; y1=yf0+(yfn-yf0)*p1; x1=x0+(xw-20)*p1
    p2=0.75; y2=yf0+(yfn-yf0)*p2; x2=x0+(xw-20)*p2
    s+=dot(x1,y1,RED)+dot(x2,y2,RED)+W([(x1,y1),(x2,y1),(x2,y2)],RED,1.2,'3 2')
    s+=T((x1+x2)/2,y1-6,'ΔP',10,RED,700,'middle',True)+T(x2+6,(y1+y2)/2+4,'Δf',10,RED,700,'start',True)
    s+=T(190,206,'δ = [(f'+sb('0')+' − f'+sb('n')+')/f'+sb('n')+'] × 100 %, 기울기가 완만(δ 작음)할수록 분담이 크다',9.5,G,600)
    return s+'</svg>'

def fig_freqresp():
    s=SV%(228,'발전기 탈락 후 주파수 응답')
    x0,y0,xw=40,40,320
    s+=W([(x0,y0),(x0+xw,y0)],'#bbb',1,'4 3')+T(x0-4,y0+4,'60',9.5,G,400,'end')
    pts=[]
    for i in range(0,xw+1):
        t=i/xw*60
        if t<1: f=0
        else:
            tt=t-1
            f=-(0.55*(1-math.exp(-tt/1.6))*math.exp(-tt/9)+0.3*(1-math.exp(-tt/3))*math.exp(-tt/25)) if tt<60 else 0
        pts.append((x0+i,y0-f*160))
    s+=W(pts,RED,2.2)+W([(x0,y0+140),(x0+xw,y0+140)],INK,1.2)
    lo=max(pts,key=lambda p:p[1])
    s+=dot(lo[0],lo[1],RED)+T(lo[0]+6,lo[1]+14,'최저점(nadir)',9.5,RED,700,'start')
    for x,lab,c in [(x0,'① 관성',INK),(x0+62,'② 1차(GF)',BLU),(x0+150,'③ 2차(AGC)',GRN),(x0+245,'④ 3차·ELD',G)]:
        s+=T(x,y0+158,lab,10,c,700,'start')
    s+=T(x0+6,y0+18,'탈락',9.5,G,700,'start')+W([(x0+5,y0-6),(x0+5,y0+140)],G,1,'2 2')
    s+=T(x0+xw,y0+134,'시간 →',9.5,G,400,'end')
    s+=T(190,220,'관성이 기울기(RoCoF)를, 1차가 최저점을, 2차가 회복을 정한다',10,G,600)
    return s+'</svg>'

def fig_tie():
    s=SV%(130,'연계 계통 A·B')+AH('ah-5t',RED)
    s+='<rect x="25" y="25" width="120" height="70" rx="8" fill="#f4f7fb" stroke="%s" stroke-width="1.6"/>'%BLU
    s+='<rect x="235" y="25" width="120" height="70" rx="8" fill="#f4f7fb" stroke="%s" stroke-width="1.6"/>'%BLU
    s+=T(85,48,'계통 A',11,BLU,700)+T(85,68,'K'+sb('A')+', ΔL'+sb('A')+', ΔG'+sb('A'),10,INK,400,'middle',True)
    s+=T(295,48,'계통 B',11,BLU,700)+T(295,68,'K'+sb('B')+', ΔL'+sb('B')+', ΔG'+sb('B'),10,INK,400,'middle',True)
    s+=W([(145,60),(235,60)],INK,2)+AR(215,78,165,78,'ah-5t',RED,1.8)+T(190,96,'ΔP'+sb('T')+' (B → A를 +)',10,RED,700,'middle',True)
    s+=T(190,122,'주파수 변화 Δf는 연계된 두 계통에서 같다',10,G,600)
    return s+'</svg>'

def fig_tank():
    s=SV%(210,'수조 비유')+AH('ah-5w',BLU)+AH('ah-5x',RED)
    s+='<rect x="120" y="40" width="140" height="120" fill="#fff" stroke="%s" stroke-width="1.8"/>'%INK
    s+='<rect x="121" y="88" width="138" height="71" fill="#d6e6f5"/>'
    s+=W([(121,88),(259,88)],BLU,2)+T(190,82,'수위 = 주파수',10.5,BLU,700)
    s+=AR(40,60,118,60,'ah-5w',BLU,3)+T(70,52,'유입 = 발전',10.5,BLU,700)
    s+=AR(262,140,340,140,'ah-5x',RED,3)+T(310,162,'유출 = 부하',10.5,RED,700)
    s+=T(190,125,'물의 양 = 회전 에너지(관성)',9.5,INK,700)
    s+=T(18,84,'밸브 = 조속기·AGC',10,G,700,'start')
    s+=T(190,186,'유입 = 유출이면 수위 일정, 유출이 늘면 수위가 내려간다',10,G,600)
    s+=T(190,203,'물이 많을수록(관성 큼) 천천히 내려간다',10,G,600)
    return s+'</svg>'

def fig_pf():
    s=SV%(215,'발전기·부하 P-f 특성')+AH('ah-5p',INK)
    x0,y0,xw,yh=50,175,290,150
    s+=AR(x0,y0,x0+xw+12,y0,'ah-5p',INK,1.2)+AR(x0,y0,x0,y0-yh-10,'ah-5p',INK,1.2)
    s+=T(x0+xw+12,y0+16,'P',11,INK,700,'end',True)+T(x0+6,y0-yh-12,'f',11,INK,700,'start',True)
    g=lambda P:y0-140+P*0.25
    s+=W([(x0+20,g(20)),(x0+280,g(280))],BLU,2.4)+T(x0+282,g(280)+14,'발전기(드룹)',10,BLU,700,'end')
    L=lambda P,sh:y0-60-(P-sh)*0.35
    s+=W([(x0+60,L(60,0)),(x0+250,L(250,0))],GRN,2.2)+T(x0+62,L(60,0)+16,'부하',10,GRN,700,'start')
    s+=W([(x0+110,L(110,60)),(x0+290,L(290,60))],GRN,1.6,'5 3')+T(x0+250,L(250,60)-6,'부하 증가',10,GRN,700,'end')
    def cross(sh):
        P=(y0-60+sh*0.35-(y0-140))/(0.25+0.35); return P,g(P)
    P1,f1=cross(0); P2,f2=cross(60)
    s+=dot(x0+P1,f1,RED)+dot(x0+P2,f2,RED)
    s+=W([(x0,f1),(x0+P1,f1)],RED,1,'3 3')+W([(x0,f2),(x0+P2,f2)],RED,1,'3 3')
    s+=T(x0-4,f1+4,'f₁',10,RED,700,'end')+T(x0-4,f2+4,'f₂',10,RED,700,'end')
    s+=T(190,205,'교점이 운전점. 부하가 늘면 교점이 오른쪽 아래로 → 주파수 하락',10,G,600)
    return s+'</svg>'

def fig_bus3():
    s=SV%(222,'3모선 계통의 모선 종류')
    def bus(x,y,lab,typ,kn,uk,c):
        return W([(x-30,y),(x+30,y)],INK,4)+(T(x-36,y+4,lab,11,INK,700,'end') if x<300 else T(x+36,y+4,lab,11,INK,700,'start'))+T(x,y+18,typ,10.5,c,700)+T(x,y+33,'지정 '+kn,9.5,G,700)+T(x,y+46,'계산 '+uk,9.5,RED,700)
    s+=W([(100,60),(160,150)],INK,1.4)+W([(280,60),(220,150)],INK,1.4)+W([(100,60),(280,60)],INK,1.4)
    s+='<circle cx="70" cy="20" r="11" fill="#fff" stroke="%s"/>'%INK+T(70,24,'G',10,INK,700)+W([(70,31),(70,60)])
    s+='<circle cx="310" cy="20" r="11" fill="#fff" stroke="%s"/>'%INK+T(310,24,'G',10,INK,700)+W([(310,31),(310,60)])
    s+=bus(70,60,'1','Slack(기준)','V, δ','P, Q',BLU)+bus(310,60,'2','PV(발전기)','P, V','Q, δ',GRN)+bus(190,150,'3','PQ(부하)','P, Q','V, δ',RED)
    s+=T(190,216,'모선마다 P·Q·V·δ 넷 중 둘을 알고 둘을 구한다',10,G,600)
    return s+'</svg>'
