import math
from ansfigs import INK,G,sb,T,W,dot,resH,indH,src,SV
from figs2t import RED,BLU,GRN,AH,AR

def arc(cx,cy,r,a1,a2,c,w=1.4,d=''):
    x1,y1=cx+r*math.cos(math.radians(a1)),cy-r*math.sin(math.radians(a1))
    x2,y2=cx+r*math.cos(math.radians(a2)),cy-r*math.sin(math.radians(a2))
    large=1 if abs(a2-a1)>180 else 0
    sweep=0 if a2>a1 else 1
    return '<path d="M%.1f %.1f A %.1f %.1f 0 %d %d %.1f %.1f" fill="none" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,r,r,large,sweep,x2,y2,c,w,(' stroke-dasharray="%s"'%d) if d else '')

# ① 단면 구조도
def fig_cross():
    s=SV%(300,'동기발전기 단면 구조')+AH('ah-7r',RED)+AH('ah-7g',GRN)
    cx,cy=150,140
    s+='<circle cx="%d" cy="%d" r="112" fill="#eef1f5" stroke="%s" stroke-width="1.6"/>'%(cx,cy,INK)
    s+='<circle cx="%d" cy="%d" r="80" fill="#fff" stroke="%s" stroke-width="1.4"/>'%(cx,cy,INK)
    labs=[(90,'a','⊙',BLU),(30,"c′",'⊗',GRN),(-30,'b','⊙',RED),(-90,"a′",'⊗',BLU),(-150,'c','⊙',GRN),(150,"b′",'⊗',RED)]
    for ang,lab,sym,c in labs:
        x,y=cx+92*math.cos(math.radians(ang)),cy-92*math.sin(math.radians(ang))
        s+='<circle cx="%.1f" cy="%.1f" r="8" fill="#fff" stroke="%s" stroke-width="1.4"/>'%(x,y,c)+T(x,y+4,sym,10,c,700)
        lx,ly=cx+126*math.cos(math.radians(ang)),cy-126*math.sin(math.radians(ang))
        s+=T(lx,ly+4,lab,11,c,700)
    # rotor (2-pole cylindrical)
    s+='<circle cx="%d" cy="%d" r="52" fill="#f6efe6" stroke="%s" stroke-width="1.6"/>'%(cx,cy,INK)
    s+=T(cx,cy-30,'N',14,RED,700)+T(cx,cy+40,'S',14,BLU,700)
    s+='<circle cx="%d" cy="%d" r="6" fill="#fff" stroke="%s"/>'%(cx-38,cy,INK)+T(cx-38,cy+4,'⊙',9,INK,700)
    s+='<circle cx="%d" cy="%d" r="6" fill="#fff" stroke="%s"/>'%(cx+38,cy,INK)+T(cx+38,cy+4,'⊗',9,INK,700)
    s+=AR(cx,cy+22,cx,cy-20,'ah-7r',RED,2)
    s+=arc(cx,cy,66,60,120,GRN,2)+'<path d="M%.1f %.1f l -7 -2 l 3 7 z" fill="%s"/>'%(cx-33,cy-57,GRN)
    s+=T(cx,cy-70+2,'',1)+T(cx+40,cy-66,'ω',12,GRN,700,'middle',True)
    # flux lines across air gap to stator
    for dx in [-18,0,18]:
        s+=W([(cx+dx,cy-52),(cx+dx*1.4,cy-112)],RED,1,'3 3')
        s+=W([(cx+dx,cy+52),(cx+dx*1.4,cy+112)],RED,1,'3 3')
    # labels
    s+=T(300,40,'고정자(전기자)',10.5,INK,700,'start')+W([(298,36),(250,62)],G,1)
    s+=T(300,140,'회전자(계자)',10.5,INK,700,'start')+W([(298,136),(200,140)],G,1)
    s+=T(300,156,'직류 I'+sb('f')+' → 자속 Φ',10,RED,700,'start')
    s+=T(300,230,'공극',10.5,INK,700,'start')+W([(298,226),(222,196)],G,1)
    s+=T(190,288,'자석(계자)이 돌면 둘레의 코일(전기자) a·b·c에 120°씩 늦은 전압이 생긴다',10,G,600)
    return s+'</svg>'

# ② 등가회로 + 벡터도
def fig_eqv():
    s=SV%(110,'동기발전기 1상 등가회로')+AH('ah-7i',BLU)
    y=40; yb=95
    s+=src(40,67,INK)+W([(40,54),(40,y),(90,y)])+indH(90,160,y)+W([(160,y),(300,y)])+'<circle cx="300" cy="%d" r="3.6" fill="#fff" stroke="%s" stroke-width="1.5"/>'%(y,INK)
    s+=W([(40,80),(40,yb),(300,yb)])+'<circle cx="300" cy="%d" r="3.6" fill="#fff" stroke="%s" stroke-width="1.5"/>'%(yb,INK)
    s+=T(18,71,'E',13,INK,700,'middle',True)+T(125,y-12,'jX'+sb('s'),12,INK,700,'middle',True)
    s+=AR(190,y,240,y,'ah-7i',BLU,1.8)+T(215,y-10,'I',12,BLU,700,'middle',True)
    s+=W([(320,y+6),(320,yb-6)],G,1)+T(330,72,'V',13,INK,700,'start',True)+T(306,y-8,'+',11,G,700)+T(306,yb+14,'−',11,G,700)
    s+=T(190,108,'E: 계자가 만든 기전력 · jX'+sb('s')+': 전기자 반작용 + 누설 · V: 단자전압',9.5,G,600)
    return s+'</svg>'

def fig_phasor():
    s=SV%(245,'동기발전기 벡터도')+AH('ah-7k',INK)+AH('ah-7b',BLU)+AH('ah-7d',RED)+AH('ah-7e',GRN)
    ox,oy,k=40,150,140
    V=1.0; I=0.8; th=-30; Xs=0.8
    Iv=(I*math.cos(math.radians(th)),I*math.sin(math.radians(th)))
    jXI=(-Xs*Iv[1],Xs*Iv[0])
    E=(V+jXI[0],jXI[1]); d=math.degrees(math.atan2(E[1],E[0]))
    P=lambda x,y:(ox+k*x,oy-k*y)
    s+=AR(*P(0,0),*P(V,0),'ah-7k',INK,2.4)+T(P(V,0)[0]-4,P(V,0)[1]+18,'V',13,INK,700,'end',True)
    s+=AR(*P(0,0),*P(*Iv),'ah-7b',BLU,2)+T(P(*Iv)[0]+6,P(*Iv)[1]+4,'I',13,BLU,700,'start',True)
    s+=AR(*P(V,0),*P(*E),'ah-7d',RED,2)+T(P(V+jXI[0]/2,jXI[1]/2)[0]-8,P(V+jXI[0]/2,jXI[1]/2)[1]-2,'jX'+sb('s')+'I',12,RED,700,'end',True)
    s+=AR(*P(0,0),*P(*E),'ah-7e',GRN,2.4)+T(P(*E)[0]+4,P(*E)[1]-6,'E',13,GRN,700,'start',True)
    s+=T(ox+62,oy-10,'δ',12,GRN,700,'middle',True)+T(ox+60,oy+22,'θ',12,BLU,700,'middle',True)
    hx,hy=P(*E); s+=W([(hx,hy),(hx,oy)],'#999',1,'3 3')+T(hx+6,(hy+oy)/2+14,'E sin δ',10.5,G,700,'start',True)
    s+=T(190,238,'jX'+sb('s')+'I는 I보다 90° 앞서고, E는 V보다 δ만큼 앞선다',10,G,600)
    return s+'</svg>'

def fig_laglead():
    s=SV%(192,'같은 E에서 지상·진상 부하의 V')+AH('ah-7l',INK)+AH('ah-7m',RED)+AH('ah-7n',GRN)
    k=95
    def one(ox,oy,th,lab):
        out=''
        E=1.2; I=0.7; Xs=0.9
        # solve V (real) such that |V + jXs I| = E with I at angle th relative to V
        a=-Xs*I*math.sin(math.radians(th)); b=Xs*I*math.cos(math.radians(th))
        V=-a+math.sqrt(E*E-b*b)
        P=lambda x,y:(ox+k*x,oy-k*y)
        out+=AR(*P(0,0),*P(V,0),'ah-7l',INK,2.2)+T(P(V,0)[0],P(V,0)[1]+16,'V = %.2f'%V,10.5,INK,700,'middle')
        out+=AR(*P(V,0),*P(V+a,b),'ah-7m',RED,1.6)+AR(*P(0,0),*P(V+a,b),'ah-7n',GRN,2)
        out+=T(P(V+a,b)[0],P(V+a,b)[1]-6,'E = 1.2',10,GRN,700)
        out+=T(ox+55,oy+38,lab,11,INK,700)
        return out
    s+=one(20,120,-37,'지상 부하 → V 작음')+one(205,120,37,'진상 부하 → V 큼')
    s+=T(190,187,'기전력이 같아도 전류 위상에 따라 jX'+sb('s')+'I 방향이 바뀌어 V가 달라진다',10,G,600)
    return s+'</svg>'

# ③ OCC + SCC
def fig_occscc():
    s=SV%(250,'무부하 포화곡선과 단락곡선')+AH('ah-7o',INK)
    x0,y0,xw,yh=45,200,300,160
    X=lambda f:x0+f/2.0*xw; Y=lambda p:y0-p/1.4*yh
    s+=AR(x0,y0,x0+xw+10,y0,'ah-7o',INK,1.2)+AR(x0,y0,x0,y0-yh-12,'ah-7o',INK,1.2)
    s+=T(x0+xw+10,y0+16,'계자전류 I'+sb('f'),10,INK,700,'end')+T(x0+4,y0-yh-14,'E, I [pu]',10,INK,700,'start')
    occ=lambda f:1.3*math.tanh(f/0.85)
    s+=W([(X(f/50),Y(occ(f/50))) for f in range(0,101)],GRN,2.4)
    s+=W([(X(0),Y(0)),(X(0.95),Y(0.95*1.3/0.85))],GRN,1,'4 3')+T(X(0.95)+4,Y(1.45),'공극선',9.5,GRN,400,'start')
    Ifs=1.65
    s+=W([(X(0),Y(0)),(X(2.0),Y(2.0/Ifs))],BLU,2.4)
    If0=0.85*math.atanh(1/1.3)
    s+=W([(x0,Y(1)),(X(Ifs),Y(1))],'#999',1,'3 3')+T(x0-4,Y(1)+4,'1.0',10,INK,700,'end')
    s+=W([(X(If0),Y(1)),(X(If0),y0)],GRN,1.2,'3 3')+W([(X(Ifs),Y(1)),(X(Ifs),y0)],BLU,1.2,'3 3')
    s+=T(X(If0),y0+16,'I'+sb('f0'),11,GRN,700,'middle',True)+T(X(Ifs),y0+16,'I'+sb('fs'),11,BLU,700,'middle',True)
    s+=T(X(1.98),Y(occ(1.98))-10,'무부하 포화곡선(OCC) E',10,GRN,700,'end')
    s+=T(X(1.0),Y(1.0/Ifs)+22,'3상 단락곡선(SCC) I',10,BLU,700,'start')
    s+=T(190,245,'K'+sb('s')+' = I'+sb('f0')+' / I'+sb('fs')+' : 정격전압을 내는 계자전류 ÷ 정격전류를 흘리는 계자전류',9.5,G,600)
    return s+'</svg>'
