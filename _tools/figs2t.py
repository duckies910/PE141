import math
from ansfigs import INK,HV,LV,G,sb,T,W,dot,oterm,resH,resV,indV,src,SV
RED='#b5542e';BLU='#2f6690';GRN='#3f7d5c'
def AH(i,c):
    return '<defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="%s"/></marker></defs>'%(i,c)
def AR(x1,y1,x2,y2,i,c=INK,w=1.8,d=''):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" marker-end="url(#%s)"%s/>'%(x1,y1,x2,y2,c,w,i,(' stroke-dasharray="%s"'%d) if d else '')
def gnd(x,y,c=INK):
    return W([(x,y),(x,y+6)],c)+W([(x-9,y+6),(x+9,y+6)],c)+W([(x-6,y+10),(x+6,y+10)],c)+W([(x-3,y+14),(x+3,y+14)],c)
def coil(cx,cy,ang,c=INK):
    return '<g transform="rotate(%d %.1f %.1f)">'%(ang,cx,cy)+indV(cx,cy-42,cy-6,c,3,1)+W([(cx,cy-6),(cx,cy)],c)+'</g>'
def gen(cx,cy,neutral='gnd',nlab=''):
    s='<circle cx="%.1f" cy="%.1f" r="54" fill="none" stroke="#999" stroke-width="1.3"/>'%(cx,cy)
    s+=coil(cx,cy,0)+coil(cx,cy,120)+coil(cx,cy,240)+dot(cx,cy)
    s+=T(cx+20,cy-24,'E'+sb('a'),12,INK,700,'middle',True)
    s+=T(cx+30,cy+40,'E'+sb('b'),12,INK,700,'middle',True)
    s+=T(cx-34,cy+40,'E'+sb('c'),12,INK,700,'middle',True)
    if neutral=='gnd':
        s+=W([(cx,cy),(cx-70,cy)])+gnd(cx-70,cy)
    elif neutral=='imp':
        s+=W([(cx,cy),(cx-70,cy),(cx-70,cy+8)])+resV(cx-70,cy+8,cy+52)+gnd(cx-70,cy+52)+T(cx-92,cy+34,nlab,12,INK,700,'middle',True)
    return s
def leads(cx,cy,xt):
    ya,yb,yc=cy-42,cy+21,cy+70
    s=W([(cx,ya),(xt,ya)])+W([(cx+36.4,yb),(xt,yb)])+W([(cx-36.4,cy+21),(cx-36.4,yc),(xt,yc)])
    s+=oterm(xt+4,ya)+oterm(xt+4,yb)+oterm(xt+4,yc)
    s+=T(xt+20,ya+4,'V'+sb('a'),12,INK,700,'start',True)+T(xt+20,yb+4,'V'+sb('b'),12,INK,700,'start',True)+T(xt+20,yc+4,'V'+sb('c'),12,INK,700,'start',True)
    return s,ya,yb,yc
def fig_llfault():
    s=SV%(190,'b·c상 단락 회로')+AH('ah-ll',RED)
    cx,cy=110,92
    s+=gen(cx,cy)
    l,ya,yb,yc=leads(cx,cy,320); s+=l
    s+=dot(282,yb,RED)+dot(282,yc,RED)+W([(282,yb),(282,yc)],RED,3)
    s+=T(296,(yb+yc)/2+4,'단락',11.5,RED,700,'start')
    s+=AR(196,yb,236,yb,'ah-ll',RED)+T(216,yb-7,'I'+sb('b'),12,RED,700,'middle',True)
    s+=AR(196,yc,236,yc,'ah-ll',RED)+T(216,yc-7,'I'+sb('c'),12,RED,700,'middle',True)
    s+=T(236,ya-8,'<tspan font-style="italic">I</tspan>'+sb('a')+'= 0 (개방)',11.5,INK,700,'middle')
    return s+'</svg>'
def fig_seq_ll():
    s=SV%(200,'정상·역상 회로 병렬 연결')+AH('ah-sq',BLU)
    yt,yb=50,140
    s+=src(45,95,INK)+W([(45,82),(45,yt),(95,yt)])+resH(95,165,yt)+W([(165,yt),(300,yt),(300,72)])
    s+=resV(300,72,118,RED)+W([(300,118),(300,yb),(45,yb),(45,108)])
    s+=T(22,99,'E'+sb('a'),12,INK,700,'middle',True)+T(130,yt-12,'Z'+sb('1'),12.5,INK,700,'middle',True)+T(290,99,'Z'+sb('2'),12.5,RED,700,'end',True)
    s+=dot(240,yt)+dot(240,yb)+T(240,yt-10,'F',11,G,700)+T(240,yb+16,'N',11,G,700)
    s+=AR(240,yb-6,240,yt+8,'ah-sq',BLU,1.4)+T(230,99,'V'+sb('1')+' = V'+sb('2'),11.5,BLU,700,'end',True)
    s+=AR(180,yt,215,yt,'ah-sq',BLU)+T(197,yt+16,'I'+sb('1'),12,BLU,700,'middle',True)
    s+=AR(322,80,322,112,'ah-sq',RED,1.4)+T(344,128,'−I'+sb('2'),11.5,RED,700,'middle',True)
    s+='<rect x="12" y="24" width="218" height="134" fill="none" stroke="#999" stroke-dasharray="4 3"/>'
    s+='<rect x="268" y="24" width="98" height="134" fill="none" stroke="#999" stroke-dasharray="4 3"/>'
    s+=T(121,174,'정상분 회로',11.5,G,700)+T(317,174,'역상분 회로',11.5,G,700)
    s+=T(190,194,'영상분 회로는 개방 (I'+sb('0')+' = 0)',11,G,400)
    return s+'</svg>'
def fig_ph_ll():
    s=SV%(225,'b·c상 단락 전압 벡터도')+AH('ah-pd',INK)+AH('ah-pr',RED)+AH('ah-pg',G)
    ox,oy,R=170,112,78
    def P(deg,r=R): return ox+r*math.cos(math.radians(deg)),oy-r*math.sin(math.radians(deg))
    xa,ya=P(90); xb,yb=P(-30); xc,yc=P(210)
    s+=AR(ox,oy,xb,yb,'ah-pg',G,1.4,'4 3')+AR(ox,oy,xc,yc,'ah-pg',G,1.4,'4 3')
    s+=W([(xb,yb),(xc,yc)],'#aaa',1,'2 3')
    s+=AR(ox,oy,xa,ya,'ah-pd',INK,2.2)
    s+=AR(ox,oy,ox,oy+R/2,'ah-pr',RED,2.6)
    s+=dot(ox,oy)+dot(ox,oy+R/2,RED)
    s+=T(ox+10,ya+6,'V'+sb('a')+' = E'+sb('a'),12,INK,700,'start',True)
    s+=T(xb+6,yb+14,'E'+sb('b'),12,G,700,'start',True)+T(xc-6,yc+14,'E'+sb('c'),12,G,700,'end',True)
    s+=T(ox,oy+R/2+22,'V'+sb('b')+' = V'+sb('c')+' = −E'+sb('a')+'/2',12,RED,700,'middle',True)
    s+=T(190,218,'Z'+sb('1')+' = Z'+sb('2')+'일 때: b·c 두 꼭짓점이 E'+sb('b')+'·E'+sb('c')+' 끝의 한가운데로 모인다',11,G,400)
    return s+'</svg>'
def fig_1lg(nlab='3Z'):
    s=SV%(225,'a상 1선 지락 회로')+AH('ah-lg',RED)
    cx,cy=120,92
    s+=gen(cx,cy,'imp',nlab)
    l,ya,yb,yc=leads(cx,cy,320); s+=l
    s+=dot(282,ya,RED)+W([(282,ya),(282,ya+22)],RED,2.4)+gnd(282,ya+22,RED)
    s+=T(296,ya+30,'지락',11.5,RED,700,'start')
    s+=AR(206,ya,246,ya,'ah-lg',RED)+T(226,ya-7,'I'+sb('a')+' = I'+sb('g'),12,RED,700,'middle',True)
    s+=T(236,yb-7,'<tspan font-style="italic">I</tspan>'+sb('b')+'= 0',11.5,INK,700,'middle')
    s+=T(236,yc-7,'<tspan font-style="italic">I</tspan>'+sb('c')+'= 0',11.5,INK,700,'middle')
    s+=T(50,cy+82,'중성점 임피던스',10.5,G,400)
    s+=T(190,218,'중성선에는 세 상 전류의 합 I'+sb('a')+' + I'+sb('b')+' + I'+sb('c')+' = 3I'+sb('0')+'가 흐른다',11,G,400)
    return s+'</svg>'
def fig_seq_1lg():
    s=SV%(205,'1선 지락 대칭분 회로 직렬 연결')+AH('ah-sl',BLU)
    yt,yb=48,150
    s+=src(40,99,INK)+W([(40,86),(40,yt),(70,yt)])+resH(70,130,yt)+W([(130,yt),(170,yt)])+resH(170,230,yt,RED)+W([(230,yt),(330,yt),(330,62)])
    s+=resV(330,62,98,GRN)+W([(330,98),(330,104)])+resV(330,104,140,GRN)+W([(330,140),(330,yb),(40,yb),(40,112)])
    s+=T(18,103,'E'+sb('a'),12,INK,700,'middle',True)
    s+=T(100,yt-12,'Z'+sb('1'),12.5,INK,700,'middle',True)+T(200,yt-12,'Z'+sb('2'),12.5,RED,700,'middle',True)
    s+=T(318,84,'Z'+sb('0'),12.5,GRN,700,'end',True)+T(318,126,'3Z'+sb('n'),12.5,GRN,700,'end',True)
    s+=AR(250,yt,290,yt,'ah-sl',BLU)+T(270,yt-10,'I'+sb('0')+' = I'+sb('1')+' = I'+sb('2'),11.5,BLU,700,'middle',True)
    s+=T(100,yt+22,'정상분',11,G,700)+T(200,yt+22,'역상분',11,RED,700)+T(270,99,'영상분',11,GRN,700)
    s+=T(185,178,'같은 전류가 세 회로를 차례로 흐른다 (직렬)',11.5,G,600)
    s+=T(185,197,'V'+sb('0')+' + V'+sb('1')+' + V'+sb('2')+' = V'+sb('a')+' = 0 → 하나의 고리',11,G,400)
    return s+'</svg>'
def fig_k():
    s=SV%(250,'X0/X1에 따른 지락전류 비와 중성점 전위')
    x0,y0,xw,yh=48,190,300,150
    X=lambda k:x0+k/12*xw; Y=lambda v:y0-v*yh
    s+=W([(x0,y0),(x0+xw,y0)],INK,1.2)+W([(x0,y0),(x0,y0-yh-8)],INK,1.2)
    for v in [0.6,0.85,1.0]:
        s+=W([(x0,Y(v)),(x0+xw,Y(v))],'#ccc',1,'3 3')+T(x0-5,Y(v)+4,('%.2f'%v).rstrip('0').rstrip('.'),10,G,400,'end')
    for k in [0,3,6,9,12]:
        s+=T(X(k),y0+14,str(k),10,G,400)
    s+=T(x0+xw/2,y0+32,'k = X'+sb('0')+' / X'+sb('1'),11,INK,700,'middle',True)
    def curve(f,c):
        pts=[(X(k/10),Y(f(k/10))) for k in range(0,121) if f(k/10)<=1.0001]
        return W(pts,c,2)
    s+=curve(lambda k:3/(2+k),RED)+curve(lambda k:k/(k+2),BLU)
    s+=W([(X(3),Y(0)),(X(3),Y(0.6))],RED,1,'2 2')+dot(X(3),Y(0.6),RED)
    s+=W([(X(11.33),Y(0)),(X(11.33),Y(0.85))],BLU,1,'2 2')+dot(X(11.33),Y(0.85),BLU)
    s+=T(X(3)-6,Y(0.6)+18,'k = 3',10.5,RED,700,'end')+T(X(11.33)-4,Y(0.85)-8,'k ≈ 11.3',10.5,BLU,700,'end')
    s+=T(X(4.5),Y(0.33)+16,'I'+sb('1LG')+' / I'+sb('3φ')+' = 3/(2+k)',11,RED,700,'start',True)
    s+=T(X(4.2),Y(0.93),'V'+sb('N')+' / E = k/(k+2)',11,BLU,700,'start',True)
    s+=T(190,244,'60% 조건 ⇔ k ≤ 3,  85% 조건 ⇔ k ≤ 11.3',11,G,600)
    return s+'</svg>'
def capV(x,y1,y2,c=INK):
    m=(y1+y2)/2
    return W([(x,y1),(x,m-4)],c)+W([(x-11,m-4),(x+11,m-4)],c,2.2)+W([(x-11,m+4),(x+11,m+4)],c,2.2)+W([(x,m+4),(x,y2)],c)
def fig_sgr_eq():
    s=SV%(215,'비접지 1선 지락 등가회로')+AH('ah-sg',RED)+AH('ah-sv',BLU)
    yt,yb=50,160
    s+=src(40,105,INK)+W([(40,92),(40,yt),(80,yt)])+resH(80,140,yt,RED)+W([(140,yt),(300,yt)])
    s+=dot(220,yt)+dot(300,yt)+W([(220,yt),(220,80)])+resV(220,80,130)+W([(220,130),(220,yb)])
    s+=W([(300,yt),(300,80)])+capV(300,80,130)+W([(300,130),(300,yb),(40,yb),(40,118)])+dot(220,yb)
    s+=T(18,109,'E'+sb('a'),12,INK,700,'middle',True)+T(110,yt-12,'R'+sb('g'),12.5,RED,700,'middle',True)
    s+=T(238,109,'R'+sb('N'),12,INK,700,'start',True)+T(318,109,'3C'+sb('s'),12,INK,700,'start',True)
    s+=AR(150,yt,190,yt,'ah-sg',RED)+T(170,yt-10,'I'+sb('g'),12,RED,700,'middle',True)
    s+=AR(208,86,208,118,'ah-sg',RED,1.3)+T(200,104,'I'+sb('N'),11,RED,700,'end',True)
    s+=AR(288,86,288,118,'ah-sg',RED,1.3)+T(282,128,'I'+sb('C'),11,RED,700,'end',True)
    s+=AR(352,yb-6,352,yt+6,'ah-sv',BLU,1.3)+T(362,40,'V'+sb('0'),12,BLU,700,'middle',True)
    s+='<rect x="190" y="30" width="150" height="142" fill="none" stroke="#999" stroke-dasharray="4 3"/>'
    s+=T(265,188,'대지 쪽 임피던스 Z'+sb('0')+' (R'+sb('N')+' ∥ 3C'+sb('s')+')',11,G,600)
    s+=T(190,208,'지락점 저항 R'+sb('g')+'와 Z'+sb('0')+'가 E'+sb('a')+'를 나눠 갖는다 (전압 분배)',11,G,400)
    return s+'</svg>'
def fig_v0():
    s=SV%(240,'지락점 저항과 GPT 대수에 따른 영상전압')
    x0,y0,xw,yh=52,180,255,150
    E=3810.0;RN=4000.0;IC=1.0
    X=lambda r:x0+r/3000*xw; Y=lambda v:y0-v/4000*yh
    s+=W([(x0,y0),(x0+xw,y0)],INK,1.2)+W([(x0,y0),(x0,y0-yh-6)],INK,1.2)
    for v in [1000,2000,3000,3810]:
        s+=W([(x0,Y(v)),(x0+xw,Y(v))],'#ddd',1,'3 3')+T(x0-5,Y(v)+4,'{:,}'.format(v),9.5,G,400,'end')
    for r in [0,1000,2000,3000]:
        s+=T(X(r),y0+14,'{:,}'.format(r),9.5,G,400)
    s+=T(x0+xw/2,y0+32,'지락점 저항 R'+sb('g')+' [Ω]',11,INK,700)
    for nG,c in [(1,BLU),(2,GRN),(3,RED)]:
        pts=[]
        for i in range(0,61):
            rg=i*50.0; d=complex(1+rg*nG/RN, IC*rg/E); pts.append((X(rg),Y(E/abs(d))))
        s+=W(pts,c,2)+T(x0+xw+2,pts[-1][1]+4,'GPT %d대'%nG,10,c,700,'start')
    s+=T(x0+6,y0-yh-10,'V'+sb('0')+' [V] (1차 상 기준)',10.5,INK,700,'start')
    s+=T(190,236,'예시: 6.6 kV, R'+sb('N')+' = 4 kΩ(1대), I'+sb('C')+' = 1 A로 계산',10.5,G,400)
    return s+'</svg>'
def xfmr(x,y,left='d',right='y'):
    s='<circle cx="%.1f" cy="%.1f" r="11" fill="none" stroke="%s" stroke-width="1.6"/><circle cx="%.1f" cy="%.1f" r="11" fill="none" stroke="%s" stroke-width="1.6"/>'%(x-6,y,INK,x+6,y,INK)
    s+=T(x-6,y-16,'Δ' if left=='d' else 'Y',10,G,700)+T(x+6,y-16,'Δ' if right=='d' else 'Y',10,G,700)
    return s
def fig_sys108():
    s=SV%(120,'108-2-4 계통도')
    y=55
    s+='<circle cx="30" cy="%d" r="13" fill="none" stroke="%s" stroke-width="1.6"/>'%(y,INK)+T(30,y+5,'~',16,INK,700)
    s+=W([(43,y),(77,y)])+xfmr(90,y,'d','y')+W([(107,y),(283,y)])+xfmr(300,y,'y','d')+W([(317,y),(347,y)])
    s+='<circle cx="360" cy="%d" r="13" fill="none" stroke="%s" stroke-width="1.6"/>'%(y,INK)+T(360,y+5,'~',16,INK,700)
    s+=W([(96,y+11),(96,y+28)])+gnd(96,y+28)+W([(294,y+11),(294,y+28)])+gnd(294,y+28)
    s+=dot(195,y,RED)+W([(195,y),(190,y+12),(200,y+16),(195,y+28)],RED,2)+gnd(195,y+28,RED)
    s+=T(195,y-10,'F',12,RED,700)+T(30,y-20,'A',11.5,G,700)+T(360,y-20,'B',11.5,G,700)
    s+=T(145,y-8,'Z'+sb('LA'),11,INK,700,'middle',True)+T(245,y-8,'Z'+sb('LB'),11,INK,700,'middle',True)
    s+=T(195,112,'발전기측 Δ, 선로측 Y(중성점 접지) 변압기',10.5,G,400)
    return s+'</svg>'
def fig_dz():
    s=SV%(175,'정상분 회로에 매단 등가 고장임피던스')+AH('ah-dz',BLU)
    yt,yb=45,135
    s+=src(40,90,INK)+W([(40,77),(40,yt),(80,yt)])+resH(80,150,yt)+W([(150,yt),(260,yt),(260,62)])
    s+=resV(260,62,118,RED)+W([(260,118),(260,yb),(40,yb),(40,103)])+dot(260,yt)+T(272,yt+4,'F',12,RED,700,'start')
    s+=T(18,94,'E'+sb('a'),12,INK,700,'middle',True)+T(115,yt-12,'Z'+sb('1'),12.5,INK,700,'middle',True)
    s+=T(278,94,'ΔZ',13,RED,700,'start',True)
    s+=AR(170,yt,210,yt,'ah-dz',BLU)+T(190,yt-10,'I'+sb('1')+' = E'+sb('a')+'/(Z'+sb('1')+' + ΔZ)',11,BLU,700,'middle',True)
    s+=T(190,158,'역상·영상 회로가 고장점에 매달린 몫 = ΔZ',11.5,G,600)
    return s+'</svg>'
