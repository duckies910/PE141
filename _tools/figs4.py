import math
from ansfigs import INK,G,sb,T,W,dot,resH,resV,indH,SV
from figs2t import RED,BLU,GRN,AH,AR,gnd

def box(x,y,w,h,t,c=INK,fs=10.5):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fff" stroke="%s" stroke-width="1.4" rx="3"/>'%(x,y,w,h,c)+T(x+w/2,y+h/2+4,t,fs,c,700)

# 116-3-1: 배전선과 DG, 부호 규약
def fig_dgline():
    s=SV%(150,'분산전원 연계 배전선 부호 규약')+AH('ah-4d',BLU)+AH('ah-4r',RED)
    y=55
    s+=W([(20,y-22),(20,y+22)],INK,3)+T(20,y-28,'S 계통',10,G,700)
    s+=W([(20,y),(80,y)])+resH(80,140,y)+indH(140,200,y)+W([(200,y),(300,y)])+dot(300,y)
    s+=T(140,y-14,'R + jX',11,INK,700,'middle',True)+T(305,y-10,'R 수전단',10,G,700,'start')
    s+=W([(300,y),(300,y+30)])+box(270,y+30,30,22,'부하')+W([(300,y),(340,y),(340,y+30)])+box(325,y+30,32,22,'DG',GRN)
    s+=AR(40,y+16,90,y+16,'ah-4d',BLU,1.8)+T(65,y+30,'P'+sb('k')+', Q'+sb('k')+' (+ 방향)',10,BLU,700,'start',True)
    s+=AR(250,y-18,200,y-18,'ah-4r',RED,1.6)+T(262,y-22,'역조류면 P'+sb('k')+' &lt; 0',10,RED,700,'start',True)
    s+=T(190,138,'P'+sb('k')+' = P'+sb('부하')+' − P'+sb('G')+',  Q'+sb('k')+' = Q'+sb('부하')+' − Q'+sb('G')+'  (DG 무효 흡수면 Q'+sb('G')+' &lt; 0)',10,G,600)
    return s+'</svg>'

# 137-2-6 / 136-3-4: 운전지속(하한)·분리(상한)
def fig_frt():
    s=SV%(215,'운전지속시간과 분리시간')
    rows=[('V &lt; 50%',0.15,0.5),('50~70%',1.8,2.0),('70~90%',1.8,2.0),('110~120%',0.9,1.0),('≥ 120%',0,0.16)]
    x0,xw=110,240; tmax=2.2; y=34
    X=lambda t:x0+t/tmax*xw
    s+=T(x0,22,'0',9.5,G,400)+T(X(1),22,'1 s',9.5,G,400)+T(X(2),22,'2 s',9.5,G,400)
    for lab,keep,trip in rows:
        s+=T(x0-6,y+12,lab,10,INK,700,'end')
        if keep>0: s+='<rect x="%.1f" y="%.1f" width="%.1f" height="16" fill="#cfe3d6"/>'%(x0,y,X(keep)-x0)
        s+='<rect x="%.1f" y="%.1f" width="%.1f" height="16" fill="#f3d9cf"/>'%(X(keep),y,max(2,X(trip)-X(keep)))
        s+=W([(X(trip),y-2),(X(trip),y+18)],RED,2)+T(X(trip)+4,y+12,'%g s'%trip,9.5,RED,700,'start')
        y+=28
    s+='<rect x="60" y="182" width="12" height="10" fill="#cfe3d6"/>'+T(76,191,'버텨야 하는 시간(운전지속, 하한)',10,GRN,700,'start')
    s+='<rect x="60" y="198" width="12" height="10" fill="#f3d9cf"/>'+T(76,207,'이 안에 끊어야 하는 시간(분리, 상한)',10,RED,700,'start')
    return s+'</svg>'

# 131-1-10: 전압 분포
def fig_vprof():
    s=SV%(188,'배전선 전압 분포와 DG 연계')
    x0,x1,yb=40,350,140
    s+=W([(x0,yb),(x1,yb)],INK,1.2)+W([(x0,yb),(x0,25)],INK,1.2)
    s+=T(x0,yb+14,'변전소',10,G,700)+T(x1,yb+14,'말단',10,G,700)+T(x0-4,30,'V',11,INK,700,'end',True)
    s+=W([(x0,55),(x1,55)],'#aaa',1,'4 3')+T(x1,50,'상한',9.5,G,400,'end')+W([(x0,118),(x1,118)],'#aaa',1,'4 3')+T(x1,113,'하한',9.5,G,400,'end')
    pts=[(x0+i*(x1-x0)/30, 70+48*(1-(1-i/30)**2)) for i in range(31)]
    s+=W(pts,INK,2)+T(95,133,'DG 없음: 말단으로 갈수록 강하',10,INK,700,'start')
    xd=260; pts2=[]
    for i in range(31):
        x=x0+i*(x1-x0)/30
        base=70+48*(1-(1-i/30)**2)
        rise=36*min(x-x0,xd-x0)/(xd-x0)
        pts2.append((x,base-rise))
    s+=W(pts2,RED,2)+dot(xd,pts2[int((xd-x0)/(x1-x0)*30)][1],RED)
    s+=T(xd,40,'DG 연계점',10,RED,700)+W([(xd,44),(xd,yb)],RED,1,'3 3')
    s+=T(190,180,'멀수록(R·X 누적), 출력이 클수록, Q 공급일수록 상승이 커진다',10,G,600)
    return s+'</svg>'

# 130-1-1 / 137-3-6: 단선도
def fig_feeder():
    s=SV%(140,'배전선로 보호기기 배치')
    y=45
    s+=W([(15,y-18),(15,y+18)],INK,3)+box(28,y-12,50,24,'CB',INK,10)+T(53,y+28,'OCR·OCGR·79',9.5,G,400)
    s+=W([(78,y),(120,y)])+box(120,y-12,44,24,'R₁',BLU,10)+W([(164,y),(205,y)])+box(205,y-12,44,24,'R₂',BLU,10)+W([(249,y),(290,y)])+box(290,y-12,44,24,'S',GRN,10)+W([(334,y),(366,y)])
    s+=W([(185,y),(185,y+40)])+box(172,y+40,26,20,'F',RED,10)
    s+=T(142,y-20,'리클로저',9.5,BLU,700)+T(227,y-20,'리클로저',9.5,BLU,700)+T(312,y-20,'섹셔널라이저',9.5,GRN,700)+T(210,y+56,'퓨즈(COS)',9.5,RED,700,'start')
    s+=T(190,134,'고장점에 가장 가까운 기기만 동작(선택차단), 위 기기는 후비',10,G,600)
    return s+'</svg>'

def fig_tcc():
    s=SV%(190,'SI와 VI 곡선 비교')
    x0,y0,xw,yh=50,150,300,125
    LX=lambda M:x0+math.log10(M)/math.log10(30)*xw
    LY=lambda t:y0-(math.log10(t)+1.3)/(math.log10(10)+1.3)*yh
    s+=W([(x0,y0),(x0+xw,y0)],INK,1.2)+W([(x0,y0),(x0,y0-yh)],INK,1.2)
    for M in [2,5,10,20]: s+=T(LX(M),y0+13,str(M),9.5,G,400)
    s+=T(x0+xw,y0+26,'M (배수)',10,INK,700,'end')+T(x0+6,y0-yh-6,'t [s]',10,INK,700,'start')
    for t in [0.1,1,10]: s+=T(x0-4,LY(t)+4,str(t),9.5,G,400,'end')
    def curve(f,c):
        return W([(LX(M),LY(f(M))) for M in [1.25+0.25*i for i in range(116)] if 0.05<f(M)<10],c,2)
    s+=curve(lambda M:0.14/(M**0.02-1)*0.3,BLU)+curve(lambda M:13.5/(M-1)*0.3,RED)
    s+=T(LX(6),LY(0.14/(6**0.02-1)*0.3)-8,'SI(보통 반한시)',10,BLU,700,'start')
    s+=T(LX(9),LY(13.5/8*0.3)+18,'VI(강반한시)',10,RED,700,'start')
    s+=T(200,182,'고장전류가 크면 VI가 더 빠르고, 작으면 더 느리다',10,G,600)
    return s+'</svg>'

# 138-1-12: 영점 없는 전류
def fig_zeromiss():
    s=SV%(140,'영점추이 파형')
    x0,y0,xw=30,90,330
    s+=W([(x0,y0),(x0+xw,y0)],INK,1.2)+T(x0+xw,y0+14,'t',11,INK,700,'end',True)
    pts=[];dc=[]
    for i in range(0,331):
        t=i/330*0.12
        idc=1.25*math.exp(-t/0.12); iac=1.0*math.exp(-t/0.03)+0.25
        y=-(idc-iac*math.cos(2*math.pi*60*t))
        pts.append((x0+i,y0+38*y)); dc.append((x0+i,y0-38*idc))
    s+=W(dc,GRN,1.4,'5 3')+W(pts,RED,1.8)
    s+=T(120,22,'직류분(T'+sb('a')+' 길어 천천히 감쇠)',10,GRN,700,'start')
    s+=T(200,132,'교류분(T'+sb('d')+'″·T'+sb('d')+'′로 빨리 감쇠) → 전류가 0을 지나지 않음',10,RED,700)
    return s+'</svg>'

# 128-4-4: 콘덴서 개방 재점호
def fig_restrike():
    s=SV%(190,'콘덴서 개방 시 재점호')
    x0,y0,xw=30,85,330; A=30
    s+=W([(x0,y0),(x0+xw,y0)],INK,1)
    src=[(x0+i,y0-A*math.cos(2*math.pi*i/220)) for i in range(331)]
    s+=W(src,'#999',1.4,'4 3')+T(x0+xw,y0-A-4,'전원 전압',9.5,G,400,'end')
    cap=[(x0+i,y0-A) for i in range(111)]+[(x0+110,y0-A),(x0+110,y0+3*A*0.9)]+[(x0+110+i,y0-A*(1-2*math.cos(2*math.pi*i/220*1.0))) for i in range(0,1)]
    s+=W([(x0,y0-A),(x0+110,y0-A)],BLU,2)+W([(x0+110,y0-A),(x0+118,y0+2.6*A)],BLU,2)
    s+=T(x0+52,y0-A-6,'+1 pu 갇힘',10,BLU,700)
    s+=W([(x0+110,y0-A),(x0+110,y0+A)],RED,1.2,'2 2')+T(x0+104,y0+40,'극간 2 pu',10,RED,700,'end')
    s+=T(x0+124,y0+2.6*A-4,'재점호 → 약 −3 pu',10,BLU,700,'start')
    s+=T(190,184,'반 사이클 뒤 극간 2 pu에서 재점호하면 과전압이 누적된다',10,G,600)
    return s+'</svg>'

# 140-4-5: 제어회로 개념
def fig_ctrl():
    s=SV%(230,'Trip-free와 Anti-pumping 개념 회로')
    yP,yN=22,200
    s+=W([(20,yP),(360,yP)],INK,1.6)+W([(20,yN),(360,yN)],INK,1.6)+T(14,yP+4,'+',12,INK,700,'end')+T(14,yN+4,'−',12,INK,700,'end')
    # closing branch
    x=80
    s+=W([(x,yP),(x,40)])+box(x-22,40,44,20,'CS-C',INK,9.5)+W([(x,60),(x,74)])+box(x-22,74,44,20,'52Y b',BLU,9.5)+W([(x,94),(x,108)])+box(x-22,108,44,20,'52 b',INK,9.5)+W([(x,128),(x,142)])+box(x-22,142,44,22,'CC',GRN,10)+W([(x,164),(x,yN)])
    s+=T(x,180,'투입 코일',9.5,GRN,700)
    # anti-pump relay branch
    x2=180
    s+=W([(x,67),(x2,67),(x2,74)])+box(x2-22,74,44,20,'52 a',INK,9.5)+W([(x2,94),(x2,142)])+box(x2-22,142,44,22,'52Y',BLU,10)+W([(x2,164),(x2,yN)])
    s+=T(x2+26,131,'52Y 자기유지',9.5,BLU,700,'start')
    # trip branch
    x3=300
    s+=W([(x3,yP),(x3,40)])+box(x3-22,40,44,20,'CS-T/86',INK,9)+W([(x3,60),(x3,92)])+box(x3-22,92,44,20,'52 a',INK,9.5)+W([(x3,112),(x3,142)])+box(x3-22,142,44,22,'TC',RED,10)+W([(x3,164),(x3,yN)])
    s+=T(x3,180,'트립 코일',9.5,RED,700)
    s+=T(190,220,'투입 중 트립 지령 → 기구가 트립 우선(Trip-free), 52Y b가 재투입 차단(Anti-pumping)',9.5,G,600)
    return s+'</svg>'
