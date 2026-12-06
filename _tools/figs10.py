import math
from ansfigs import INK,G,sb,T,W,dot,SV
from figs2t import RED,BLU,GRN,AH,AR

def _axes(s,x0,y0,w,h,xl,yl):
    s+=W([(x0,y0-h-4),(x0,y0),(x0+w+6,y0)],INK,1.3)
    s+=T(x0+w,y0+28,xl,10,G,400,'end')+T(x0-4,y0-h-8,yl,10,G,400,'start')
    return s

# CORE02 손실·효율 vs 부하율 (Pi=110, Pc=225, pf=1, 15kVA)
def fig_eff():
    s=SV%(262,'부하율에 따른 손실과 효율')
    x0,y0,w,h=44,200,290,160
    s=_axes(s,x0,y0,w,h,'부하율 x','손실 [W]')
    Pi,Pc,P=110,225,15000
    X=lambda x:x0+w*x/1.3; Y=lambda v:y0-h*v/400
    for v in [100,200,300,400]: s+=W([(x0,Y(v)),(x0+w,Y(v))],'#e7e0d3',0.8)+T(x0-5,Y(v)+4,str(v),9.5,G,400,'end')
    for xv in [0,0.5,0.7,1.0,1.3]: s+=T(X(xv),y0+14,'%g'%xv,9.5,G)
    s+=W([(X(0),Y(Pi)),(X(1.3),Y(Pi))],BLU,2.2)+T(X(1.28),Y(Pi)-6,'철손 P'+sb('i')+' (월세)',10,BLU,700,'end')
    s+=W([(X(t/100),Y((t/100)**2*Pc)) for t in range(0,131)],RED,2.2)+T(X(1.12),Y(1.12**2*Pc)+2,'동손 x²P'+sb('c'),10,RED,700,'end')
    xm=math.sqrt(Pi/Pc); s+=W([(X(xm),y0),(X(xm),Y(Pi))],INK,1,'3 3')+dot(X(xm),Y(Pi),INK)
    # efficiency on right axis 96~98.2%
    E=lambda x: x*P/(x*P+Pi+x*x*Pc)*100
    Ye=lambda e:y0-h*(e-95)/3.4
    pts=[(X(t/100),Ye(E(t/100))) for t in range(16,131)]
    s+=W(pts,GRN,2.4,'6 3')+T(X(0.24),Ye(E(0.24))+4,'효율 η',10.5,GRN,700,'start')
    s+=W([(x0+w,y0),(x0+w,y0-h)],GRN,1)+T(x0+w+4,Ye(98)+4,'98%',9.5,GRN,700,'start')+T(x0+w+4,Ye(96)+4,'96%',9.5,GRN,700,'start')
    s+=dot(X(xm),Ye(E(xm)),GRN)+T(X(xm),Ye(E(xm))-8,'최고효율',10,GRN,700)
    s+=T(190,254,'교점 x = √(P'+sb('i')+'/P'+sb('c')+') ≈ 0.70에서 효율 최대(15 kVA, P'+sb('i')+' 110 W, P'+sb('c')+' 225 W)',9.6,INK,700)
    return s+'</svg>'

# CORE02 뱅크 대수 제어
def fig_bank():
    s=SV%(262,'뱅크 대수 제어 임계부하')
    x0,y0,w,h=44,190,300,150
    s=_axes(s,x0,y0,w,h,'부하 P'+sb('L')+' / 1대 정격','총손실 (P'+sb('i')+' 단위)')
    k=0.5  # Pi/Pc
    X=lambda p:x0+w*p/2.0; Y=lambda v:y0-h*v/8
    L1=lambda p:1+p*p/k; L2=lambda p:2+p*p/(2*k)
    s+=W([(X(t/100),Y(L1(t/100))) for t in range(0,200) if L1(t/100)<=8],RED,2.2)+T(X(1.75),Y(7.4),'1대 운전',10,RED,700,'end')
    s+=W([(X(t/100),Y(L2(t/100))) for t in range(0,201)],BLU,2.2)+T(X(1.98),Y(L2(1.98))+16,'2대 운전',10,BLU,700,'end')
    pc=math.sqrt(2*k); s+=W([(X(pc),y0),(X(pc),Y(L1(pc)))],INK,1,'3 3')+dot(X(pc),Y(L1(pc)),INK)
    s+=T(X(pc)+6,y0-6,'임계부하',10,INK,700,'start')
    for p in [0,0.5,1,1.5,2]: s+=T(X(p),y0+14,'%g'%p,9.5,G)
    s+=T(190,238,'임계부하보다 가벼우면 1대, 무거우면 2대가 손실이 작다',10,INK,700)
    s+=T(190,254,'P'+sb('L')+' = P'+sb('n')+'√(N(N−1)P'+sb('i')+'/P'+sb('c')+')  (그림은 P'+sb('i')+'/P'+sb('c')+' = 0.5, N = 2)',9.6,G,700)
    return s+'</svg>'

# CORE03 부하 분담: 강하 = 부하율 × %Z
def fig_share():
    s=SV%(268,'병렬 변압기 부하 분담 전압강하 동일')
    x0,y0,w,h=44,196,290,160
    s=_axes(s,x0,y0,w,h,'부하율 (정격의 몇 배)','내부 전압강하 [%]')
    X=lambda r:x0+w*r/1.2; Y=lambda v:y0-h*v/6
    s+='<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fbe3d6" opacity=".6"/>'%(X(1.0),y0-h,X(1.2)-X(1.0),h)+T(X(1.1),y0-h+14,'과부하',10,RED,700)
    for v in [2,4,6]: s+=T(x0-5,Y(v)+4,str(v),9.5,G,400,'end')
    for r in [0,0.5,0.8,1.0,1.2]: s+=T(X(r),y0+14,'%g'%r,9.5,G)
    s+=W([(X(0),Y(0)),(X(1.2),Y(6))],BLU,2.2)+T(X(1.17),Y(5.85)-6,'A: 1,000 kVA, 5%',10,BLU,700,'end')
    s+=W([(X(0),Y(0)),(X(1.2),Y(4.8))],RED,2.2)+T(X(0.62),Y(2.48)+18,'B: 500 kVA, 4%',10,RED,700,'start')
    s+=W([(x0,Y(4.15)),(X(1.038),Y(4.15))],INK,1,'4 3')+T(x0+4,Y(4.15)-5,'공통 강하 4.15%',9.5,INK,700,'start')
    s+=dot(X(0.831),Y(4.15),BLU)+dot(X(1.038),Y(4.15),RED)
    s+=W([(X(0.831),Y(4.15)),(X(0.831),y0)],BLU,1,'2 3')+W([(X(1.038),Y(4.15)),(X(1.038),y0)],RED,1,'2 3')
    s+=T(190,246,'부하 1,350 kVA: 같은 강하를 내려고 %Z 작은 B가 104%로 과부하',9.8,INK,700)
    s+=T(190,262,'B가 정격(강하 4%)에 닿을 때 A는 80% → 최대 1,300 kVA',9.8,G,700)
    return s+'</svg>'
