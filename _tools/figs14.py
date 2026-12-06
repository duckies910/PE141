import math
from ansfigs import INK,G,sb,T,W,dot,SV,indH,src
from figs2t import RED,BLU,GRN,AH,AR,gnd,capV
from figs4 import box

def _axes(x0,y0,w,h,xl,yl):
    return W([(x0,y0),(x0+w,y0)],INK,1.3)+W([(x0,y0),(x0,y0-h)],INK,1.3)+T(x0+w+2,y0+4,xl,10,INK,700,'start',True)+T(x0+4,y0-h-4,yl,10,INK,700,'start',True)

# 등면적법
def fig_eqarea():
    s=SV%(250,'등면적법 P-delta 곡선')
    x0,y0,w,h=30,200,320,170
    s+=_axes(x0,y0,w,h,'δ','P')
    X=lambda d:x0+d/180*w
    def Y(p): return y0-p*h/1.15
    c=lambda k:[(X(d),Y(k*math.sin(math.radians(d)))) for d in range(0,181,3)]
    s+=W(c(1.0),BLU,2)+W(c(0.35),RED,2,'5 3')+W(c(0.75),GRN,2)
    Pm=0.55
    s+=W([(x0,Y(Pm)),(x0+w,Y(Pm))],INK,1.2,'3 3')+T(x0+w-2,Y(Pm)-4,'P'+sb('m'),10,INK,700,'end',True)
    d0=math.degrees(math.asin(Pm/1.0)); dc=70;
    # dmax: post-fault curve 0.75; find where area balance; approximate
    dmax=math.degrees(math.pi-math.asin(Pm/0.75))-12
    # A1 accelerating area (between Pm and fault curve from d0 to dc)
    a1=[(X(d0),Y(Pm))]+[(X(d),Y(0.35*math.sin(math.radians(d)))) for d in range(int(d0),dc+1,2)]+[(X(dc),Y(Pm))]
    s+='<polygon points="%s" fill="#f3c9b8" opacity=".85"/>'%' '.join('%.1f,%.1f'%p for p in a1)
    a2=[(X(dc),Y(Pm))]+[(X(d),Y(0.75*math.sin(math.radians(d)))) for d in range(dc,int(dmax)+1,2)]+[(X(dmax),Y(Pm))]
    s+='<polygon points="%s" fill="#cfe6d8" opacity=".9"/>'%' '.join('%.1f,%.1f'%p for p in a2)
    s+=T(X((d0+dc)/2),Y(Pm)+20,'A'+sb('1'),11,RED,700)+T(X((dc+dmax)/2),Y(Pm)-12,'A'+sb('2'),11,GRN,700)
    for d,l in [(d0,'δ'+sb('0')),(dc,'δ'+sb('c')),(dmax,'δ'+sb('max'))]:
        s+=W([(X(d),y0),(X(d),Y(Pm))],G,1,'2 2')+T(X(d),y0+14,l,10,INK,700,'middle',True)
    s+=T(X(92),Y(1.0)-6,'고장 전',9.5,BLU,700)+T(X(122),Y(0.35*math.sin(math.radians(122)))-6,'고장 중',9.5,RED,700)+T(X(150),Y(0.75*math.sin(math.radians(150)))-8,'고장 제거 후',9.5,GRN,700)
    s+=T(190,240,'가속 면적 A'+sb('1')+' ≤ 감속 가능 면적 A'+sb('2')+'이면 안정',9.8,INK,700)
    return s+'</svg>'

# P-V 노즈 곡선
def fig_pv():
    s=SV%(250,'P-V 곡선 노즈 커브')
    x0,y0,w,h=36,200,300,170
    s+=_axes(x0,y0,w,h,'P'+sb('r'),'V'+sb('r'))
    def curve(th):
        pts=[]
        for dd in range(0,90,1):
            d=math.radians(dd); t=math.radians(th)
            if math.cos(d+t)<=0: break
            pts.append((math.cos(d+t)/math.cos(t),(math.sin(2*d+t)-math.sin(t))/(2*math.cos(t))))
        return pts
    for th,c,lab,dy in [(-25,GRN,'진상 역률',-8),(0,BLU,'역률 1',-8),(25,RED,'지상 역률',14)]:
        pts=curve(th); P=[(x0+p*w/0.85,y0-v*h/1.15) for v,p in pts if p>=0 and v<=1.12]
        s+=W(P,c,2)
        k=max(range(len(P)),key=lambda i:P[i][0]); s+=dot(P[k][0],P[k][1],c)
        s+=T(P[k][0]-4,P[k][1]+dy,lab,9.5,c,700,'end')
    s+=T(x0+6,y0-h/1.15+14,'V'+sb('s'),9.5,INK,700,'start',True)
    s+=T(190,226,'코 끝 = 최대 전송전력 · 윗가지 안정(V'+sb('H')+') · 아랫가지 불안정(V'+sb('L')+')',9.4,INK,700)
    s+=T(190,243,'역률 1이면 P'+sb('max')+' = V'+sb('s')+'²/2X, 이때 V'+sb('r')+' = 0.707V'+sb('s'),9.4,G,700)
    return s+'</svg>'

# V-Q 곡선
def fig_vq():
    s=SV%(220,'Q-V 곡선과 무효전력 여유')+AH('ah-14q',GRN)
    x0,y0,w=40,100,300
    s+=W([(x0,y0),(x0+w,y0)],INK,1.2)+W([(x0,190),(x0,20)],INK,1.2)+T(x0+w+2,y0+4,'V',10,INK,700,'start',True)+T(x0+6,24,'Q (모선에 넣어야 할 무효전력)',9.5,INK,700,'start')
    pts=[(x0+30+i*2.5,y0+60-((i-40)/60)**2*140 if i>=40 else y0+60-((i-40)/40)**2*140) for i in range(0,101)]
    s+=W(pts,BLU,2.2)
    mn=max(pts,key=lambda p:p[1]); s+=dot(*mn,RED)
    s+=AR(mn[0],y0,mn[0],mn[1]-3,'ah-14q',GRN,1.6)+T(mn[0]+6,(y0+mn[1])/2+4,'무효전력 여유',9.5,GRN,700,'start')
    s+=T(mn[0],mn[1]+16,'최저점 = 붕괴 임계',9.5,RED,700)
    s+=T(x0+8,y0+88,'← 왼쪽 dQ/dV < 0 불안정',9.5,RED,700,'start')+T(x0+w-2,y0+88,'오른쪽 dQ/dV > 0 안정 →',9.5,GRN,700,'end')
    s+=T(190,212,'최저점이 Q = 0 축보다 아래로 깊을수록 전압안정도 여유가 크다',9.4,INK,700)
    return s+'</svg>'

# 2기 계통
def fig_2m():
    s=SV%(150,'2기 계통 발전기-선로-전동기')
    s+=src(50,70,INK,'')+T(50,40,'G (H'+sb('1')+', δ'+sb('1')+')',10,INK,700)
    s+=W([(66,70),(150,70)])+indH(150,230,70)+W([(230,70),(314,70)])+T(190,56,'X',11,INK,700,'middle',True)
    s+='<circle cx="330" cy="70" r="16" fill="#fff" stroke="%s" stroke-width="1.8"/>'%INK+T(330,75,'M',12,INK,700)+T(330,40,'M (H'+sb('2')+', δ'+sb('2')+')',10,INK,700)
    s+=T(50,110,'P'+sb('m1')+' → P'+sb('e'),10,BLU,700)+T(330,110,'P'+sb('e')+' → P'+sb('m2'),10,BLU,700)
    s+=T(190,110,'P'+sb('e')+' = (E'+sb('1')+'E'+sb('2')+'/X) sin(δ'+sb('1')+' − δ'+sb('2')+')',10,INK,700)
    s+=T(190,138,'두 기계의 각차 δ'+sb('12')+' 하나로 묶어 등가 1기로 푼다',9.6,G,700)
    return s+'</svg>'

# 무효전력-전압 벡터도
def fig_qvph():
    s=SV%(230,'송전선 벡터도 무효전력과 전압강하')+AH('ah-14v',INK)+AH('ah-14r',RED)+AH('ah-14b',BLU)
    ox,oy=40,190
    Vr=200; I=110; ph=math.radians(-30)
    Ix,Iy=I*math.cos(ph),I*math.sin(ph)
    s+=AR(ox,oy,ox+Vr,oy,'ah-14v',INK,2.2)+T(ox+Vr/2,oy+16,'V'+sb('r'),11,INK,700,'middle',True)
    s+=AR(ox,oy,ox+Ix*0.8,oy-Iy*0.8,'ah-14b',BLU,1.8)+T(ox+Ix*0.8+4,oy-Iy*0.8+12,'I',11,BLU,700,'start',True)
    # RI small along I, jXI perpendicular
    rx,ry=Ix*0.12,Iy*0.12
    p1=(ox+Vr,oy); p2=(p1[0]+rx,p1[1]-ry)
    s+=AR(p1[0],p1[1],p2[0],p2[1],'ah-14r',RED,1.8)
    xl=1.2; jx,jy=-Iy*xl,Ix*xl
    p3=(p2[0]+jx,p2[1]-jy)
    s+=AR(p2[0],p2[1],p3[0],p3[1],'ah-14r',RED,1.8)+T(p3[0]+6,(p2[1]+p3[1])/2,'jXI',11,RED,700,'start',True)
    s+=AR(ox,oy,p3[0],p3[1],'ah-14v',GRN,2.2)+T((ox+p3[0])/2-8,(oy+p3[1])/2-6,'V'+sb('s'),11,GRN,700,'end',True)
    s+=W([(p3[0],p3[1]),(p3[0],oy)],G,1,'3 2')
    s+=T((p1[0]+p3[0])/2+6,oy+16,'ΔV',10,RED,700,'start')
    s+=T(190,24,'ΔV ≈ (RP + XQ)/V : X ≫ R이면 크기 차는 Q가 정한다',9.8,INK,700)
    s+=T(190,42,'XP/V 성분은 위상(δ)을 만든다 → P는 δ, Q는 전압',9.8,G,700)
    return s+'</svg>'

# TCSC
def fig_tcsc():
    s=SV%(170,'TCSC 구성')
    s+=W([(20,80),(120,80)])+W([(260,80),(360,80)])+T(30,70,'선로',10,INK,700,'start')
    s+=W([(120,80),(120,50),(175,50)])+W([(185,50),(260,50),(260,80)])+W([(175,38),(175,62)],INK,2.4)+W([(185,38),(185,62)],INK,2.4)+T(180,30,'C',11,INK,700,'middle',True)
    s+=W([(120,80),(120,120),(140,120)])+indH(140,200,120)+W([(200,120),(214,120)])
    s+='<path d="M214 110 L214 130 L232 120 Z" fill="none" stroke="%s" stroke-width="1.6"/>'%RED+W([(232,110),(232,130)],RED,1.6)
    s+='<path d="M246 130 L246 110 L228 120 Z" fill="none" stroke="%s" stroke-width="1.6" transform="translate(4,0)"/>'%RED
    s+=W([(250,120),(260,120),(260,80)])+T(170,140,'L',11,INK,700,'middle',True)+T(234,146,'역병렬 사이리스터',9.5,RED,700)
    s+=T(190,162,'점호각으로 L 전류를 바꿔 등가 리액턴스 X'+sb('TCSC')+'를 연속 조절',9.6,INK,700)
    return s+'</svg>'

# 역률 개선 전력삼각형
def fig_pf():
    s=SV%(200,'역률 개선 전력 삼각형')+AH('ah-14p',INK)+AH('ah-14c',GRN)
    ox,oy=50,170; P=240
    s+=AR(ox,oy,ox+P,oy,'ah-14p',INK,2.2)+T(ox+P/2,oy+16,'P',11,INK,700,'middle',True)
    q1=130; q2=50
    s+=W([(ox,oy),(ox+P,oy-q1)],RED,2)+W([(ox+P,oy),(ox+P,oy-q1)],RED,1.6,'4 2')+T(ox+P+6,oy-q1/2-20,'Q'+sb('1'),11,RED,700,'start',True)
    s+=W([(ox,oy),(ox+P,oy-q2)],BLU,2)+T(ox+P+6,oy-q2/2+6,'Q'+sb('2'),11,BLU,700,'start',True)
    s+=AR(ox+P+28,oy-q1,ox+P+28,oy-q2,'ah-14c',GRN,1.8)+T(ox+P+32,oy-(q1+q2)/2,'Q'+sb('c'),11,GRN,700,'start',True)
    s+=T(ox+60,oy-24,'θ'+sb('2'),10,BLU,700,'middle',True)+T(ox+56,oy-48,'θ'+sb('1'),10,RED,700,'middle',True)
    s+=T(150,20,'Q'+sb('c')+' = P(tanθ'+sb('1')+' − tanθ'+sb('2')+')',11,INK,700)
    return s+'</svg>'
