import math
from ansfigs import INK,G,sb,T,W,dot,SV,indH,indV,resV
from figs2t import RED,BLU,GRN,AH,AR,gnd,capV
from figs4 import box

def _tr(x,y,c=INK):  # 변압기 두 원
    return '<circle cx="%.1f" cy="%.1f" r="8" fill="none" stroke="%s" stroke-width="1.5"/><circle cx="%.1f" cy="%.1f" r="8" fill="none" stroke="%s" stroke-width="1.5"/>'%(x-5,y,c,x+5,y,c)
def _valve(x,y,w,h,c,lab):
    s='<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="3" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x,y,w,h,c)
    cx=x+w/2; cy=y+h/2
    s+='<path d="M%.1f %.1f l-7 -10 h14 z" fill="%s"/>'%(cx,cy+5,c)+W([(cx-8,cy+5),(cx+8,cy+5)],c,1.8)+W([(cx+4,cy+5),(cx+9,cy+11)],c,1.4)
    return s+T(cx,y+h+12,lab,9.5,c,700)

# A① LCC HVDC 구성도
def fig_lcc_sys():
    s=SV%(262,'전류형 HVDC 구성도')+AH('ah-11p',RED)
    y=70
    s+='<circle cx="18" cy="%d" r="11" fill="#fff" stroke="%s" stroke-width="1.4"/>'%(y,INK)+T(18,y+4,'AC',9,INK,700)
    s+=W([(29,y),(48,y)])+_tr(58,y)+W([(71,y),(84,y)])
    s+=_valve(84,y-16,36,32,BLU,'밸브')
    s+=W([(120,y-10),(130,y-10)])+indH(130,154,y-10,INK,3)+W([(154,y-10),(166,y-10)])
    s+=W([(166,y-10),(214,y-10)],RED,2.6)+T(190,y-22,'직류 선로',9.5,RED,700)
    s+=W([(214,y-10),(226,y-10)])+indH(226,250,y-10,INK,3)+W([(250,y-10),(260,y-10)])
    s+=_valve(260,y-16,36,32,BLU,'밸브')
    s+=W([(296,y),(309,y)])+_tr(322,y)+W([(335,y),(351,y)])
    s+='<circle cx="362" cy="%d" r="11" fill="#fff" stroke="%s" stroke-width="1.4"/>'%(y,INK)+T(362,y+4,'AC',9,INK,700)
    s+=T(142,y-24,'평활 리액터',9,G,700)+T(238,y-24,'평활 리액터',9,G,700)
    s+=T(58,y-16,'변환용 Tr',9,G,700)+T(322,y-16,'변환용 Tr',9,G,700)
    # filters
    for x in [38,342]:
        s+=dot(x,y)+W([(x,y),(x,y+36)])+capV(x,y+36,y+52)+W([(x,y+52),(x,y+60)])+gnd(x,y+60)
    s+=T(46,y+90,'AC 필터·조상설비',9,GRN,700)
    s+=T(334,y+90,'AC 필터·조상설비',9,GRN,700)
    # neutral / electrode
    s+=W([(102,y+30),(102,y+40),(278,y+40),(278,y+30)],INK,1.2,'4 3')
    s+=W([(190,y+40),(190,y+52)])+gnd(190,y+52)+T(190,y+76,'귀로(대지 접지극 또는 금속 귀로)',9,G,700)
    s+=AR(172,y-44,204,y-44,'ah-11p',RED,1.8)+T(210,y-40,'P',11,RED,700,'start',True)
    s+=T(70,y+114,'정류소',11,INK,700)+T(70,y+130,'α 제어 · 정전류',9.5,BLU,700)
    s+=T(310,y+114,'역변환소',11,INK,700)+T(310,y+130,'γ 제어 · 정소호각',9.5,BLU,700)
    s+=T(190,y+160,'교류 → 직류 → 교류 · 전류 방향은 한쪽(밸브), 조류 반전은 전압 극성 반전',9.6,INK,700)
    s+=T(190,y+176,'밸브가 무효전력(P의 50~60%)을 먹고 고조파를 내므로 필터·조상설비가 필수',9.6,G,700)
    return s+'</svg>'

# A② Vd-α
def fig_vd_alpha():
    s=SV%(236,'점호각에 따른 직류전압')
    x0,ym,w,h=48,110,290,80
    s+=W([(x0,ym-h-12),(x0,ym+h+12)],INK,1.3)+W([(x0,ym),(x0+w+6,ym)],INK,1.3)
    X=lambda a:x0+w*a/180; Y=lambda v:ym-h*v
    for a in [0,30,60,90,120,150,180]: s+=T(X(a),ym+14 if a not in (0,) else ym+14,str(a)+'°',9.5,G)
    s+=T(x0-6,Y(1)+4,'+V'+sb('d0'),9.5,G,400,'end')+T(x0-6,Y(-1)+4,'−V'+sb('d0'),9.5,G,400,'end')
    s+='<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="#e6efe6" opacity=".5"/>'%(X(5),Y(1)-4,X(90)-X(5),h+4)
    s+='<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="#fbe3d6" opacity=".5"/>'%(X(90),ym,X(162)-X(90),h+4)
    s+=W([(X(a),Y(math.cos(math.radians(a)))) for a in range(0,181,2)],BLU,2.4)
    s+=T(X(45),Y(0.35),'정류기',10.5,GRN,700)+T(X(45),Y(0.35)+14,'(α 15~20°)',9.5,GRN,700)
    s+=T(X(126),Y(-0.62),'인버터',10.5,RED,700)+T(X(126),Y(-0.62)+14,'(γ 15~18° 확보)',9.5,RED,700)
    s+=dot(X(15),Y(math.cos(math.radians(15))),GRN)+dot(X(160),Y(math.cos(math.radians(160))),RED)
    s+=T(x0+w,ym-6,'α',11,INK,700,'end',True)
    s+=T(190,224,'V'+sb('d')+' = V'+sb('d0')+' cos α − (3/π)X'+sb('c')+'I'+sb('d')+'  ·  α &gt; 90°이면 같은 밸브가 인버터',9.8,INK,700)
    return s+'</svg>'

# A③ V-I 제어 특성
def fig_vi_char():
    s=SV%(250,'전류형 HVDC 정류기와 인버터 제어 특성')
    x0,y0,w,h=46,200,300,170
    s+=W([(x0,y0-h-4),(x0,y0),(x0+w+6,y0)],INK,1.3)
    s+=T(x0+w,y0+16,'직류전류 I'+sb('d'),10,G,400,'end')+T(x0+4,y0-h-6,'직류전압 V'+sb('d'),10,G,400,'start')
    Io=0.62; m=0.1
    X=lambda i:x0+w*i; Y=lambda v:y0-h*v
    s+=W([(X(0),Y(1.0)),(X(Io),Y(0.95)),(X(Io),Y(0.05))],BLU,2.4)
    s+=T(X(0.03),Y(1.0)+16,'정류기 최소 α(CIA)',9.5,BLU,700,'start')
    s+=T(X(Io)+5,Y(0.3),'정류기 정전류',9.5,BLU,700,'start')
    s+=W([(X(0),Y(0.88)),(X(0.95),Y(0.80))],RED,2.4)+W([(X(Io-m),Y(0.88-0.08*(Io-m)/0.95)),(X(Io-m),Y(0.05))],RED,2.4)
    s+=T(X(0.95),Y(0.80)+16,'인버터 정소호각(CEA)',9.5,RED,700,'end')
    s+=T(X(Io-m)-5,Y(0.45),'인버터 정전류',9.5,RED,700,'end')
    yo=0.88-0.08*Io/0.95
    s+=dot(X(Io),Y(yo),INK)+T(X(Io)+6,Y(yo)-8,'운전점',10,INK,700,'start')
    s+=W([(X(Io-m),y0+4),(X(Io),y0+4)],GRN,2)+T(X(Io-m/2),y0+16,'전류 여유 ΔI',9.5,GRN,700)
    s+=T(190,236,'정류기가 전류를, 인버터가 전압(γ)을 쥔다 · 전류 여유로 두 정전류선이 겹치지 않게',9.6,INK,700)
    return s+'</svg>'

# A④ MMC 구조
def fig_mmc():
    s=SV%(250,'전압형 MMC 변환기 구조')
    xs=[110,190,270]; top=40; bot=220; mid=130
    s+=W([(60,top),(320,top)],RED,2.4)+T(330,top+4,'+',13,RED,700,'start')
    s+=W([(60,bot),(320,bot)],BLU,2.4)+T(330,bot+4,'−',13,BLU,700,'start')
    for j,x in enumerate(xs):
        for (ya,yb) in [(top,mid-14),(mid+14,bot)]:
            s+=W([(x,ya),(x,ya+8)])
            yy=ya+8
            for k in range(3):
                s+='<rect x="%d" y="%.1f" width="22" height="14" rx="2" fill="#eef3f8" stroke="%s" stroke-width="1.2"/>'%(x-11,yy,BLU)
                yy+=17
            s+=W([(x,yy),(x,yy+3)])+indV(x,yy+3,yb,INK,2)
        s+=dot(x,mid)+W([(x,mid),(x+26,mid)],INK,1.6)+T(x+30,mid+4,'abc'[j],11,INK,700,'start',True)
    s+=T(60,mid-24,'상부 암',9.5,G,700,'end' if False else 'middle')+T(60,mid+32,'하부 암',9.5,G,700)
    s+='<rect x="322" y="70" width="52" height="54" rx="4" fill="#fff" stroke="%s" stroke-width="1.2"/>'%BLU
    s+=T(348,84,'서브모듈',9,BLU,700)+T(348,98,'IGBT 2 +',9,G,700)+T(348,112,'콘덴서',9,G,700)
    s+=T(190,244,'서브모듈 수백 개를 차례로 넣고 빼 계단형 정현파 → 필터 거의 불필요',9.6,INK,700)
    return s+'</svg>'

# B① 손익분기 거리
def fig_breakeven():
    s=SV%(236,'교류와 직류 송전 비용 손익분기 거리')
    x0,y0,w,h=46,190,300,160
    s+=W([(x0,y0-h-4),(x0,y0),(x0+w+6,y0)],INK,1.3)
    s+=T(x0+w,y0+16,'송전 거리 →',10,G,400,'end')+T(x0+4,y0-h-6,'총비용',10,G,400,'start')
    X=lambda d:x0+w*d; Y=lambda c:y0-h*c
    s+=W([(X(0),Y(0.12)),(X(1),Y(0.98))],RED,2.4)+T(X(0.66),Y(0.69)-10,'교류(HVAC)',10,RED,700,'end')
    s+=W([(X(0),Y(0.42)),(X(1),Y(0.72))],BLU,2.4)+T(X(0.9),Y(0.70)+18,'직류(HVDC)',10,BLU,700)
    d=0.30/0.56; s+=dot(X(d),Y(0.12+0.86*d),INK)+W([(X(d),Y(0.12+0.86*d)),(X(d),y0)],INK,1,'3 3')
    s+=T(X(d),y0+16,'손익분기 거리',10,INK,700)
    s+=T(X(0.03),Y(0.52)-4,'변환소 비용(고정)',9.5,BLU,700,'start')
    s+=T(X(0.06),Y(0.04),'변전소 비용',9.5,RED,700,'start')
    s+=T(190,220,'가공선 약 600~800 km · 해저·지중 케이블 약 50~100 km',10,INK,700)
    return s+'</svg>'

# B② 케이블 충전전류
def fig_charging():
    s=SV%(242,'교류 케이블 길이에 따른 충전전류와 전송 가능 전류')
    x0,y0,w,h=46,186,300,150
    s+=W([(x0,y0-h-4),(x0,y0),(x0+w+6,y0)],INK,1.3)
    s+=T(x0+w,y0+16,'케이블 길이 →',10,G,400,'end')+T(x0+4,y0-h-12,'전류 (정격 = 1)',10,G,400,'start')
    X=lambda d:x0+w*d; Y=lambda c:y0-h*c
    s+=W([(X(0),Y(1)),(X(1),Y(1))],INK,1.2,'5 3')+T(X(0.99),Y(1)-6,'케이블 열적 정격',9.5,INK,700,'end')
    s+=W([(X(0),Y(0)),(X(1),Y(1))],RED,2.4)+T(X(0.55),Y(0.55)-10,'충전전류 I'+sb('c')+' ∝ 길이',10,RED,700,'end')
    s+=W([(X(t/100),Y(math.sqrt(max(0,1-(t/100)**2)))) for t in range(0,101)],BLU,2.4)+T(X(0.08),Y(0.82),'보낼 수 있는 유효전류',10,BLU,700,'start')
    s+=dot(X(1),Y(0),BLU)+T(X(1),y0+28,'임계 길이',10,BLU,700,'end')
    s+=T(190,234,'√(I'+sb('n')+'² − I'+sb('c')+'²)만 유효전력에 쓸 수 있다 · 직류는 충전전류 0',9.8,INK,700)
    return s+'</svg>'

# B③ 접속 방식
def fig_config():
    s=SV%(220,'HVDC 접속 방식 단극 양극 BTB')
    def conv(x,y,c=BLU): return '<rect x="%d" y="%d" width="26" height="22" rx="3" fill="#fff" stroke="%s" stroke-width="1.5"/>'%(x,y,c)+T(x+13,y+15,'C',10,c,700)
    # monopole
    s+=T(62,22,'단극(대지 귀로)',10.5,INK,700)
    s+=conv(14,40)+conv(84,40)+W([(40,51),(84,51)],RED,2.4)+W([(27,62),(27,80)])+gnd(27,80)+W([(97,62),(97,80)])+gnd(97,80)
    s+=T(62,112,'선 1가닥, 대지로 귀로',9.5,G,700)
    # bipole
    s+=T(190,22,'양극(바이폴)',10.5,INK,700)
    s+=conv(142,34)+conv(212,34)+conv(142,70)+conv(212,70)
    s+=W([(168,45),(212,45)],RED,2.4)+T(190,40,'+',11,RED,700)+W([(168,81),(212,81)],BLU,2.4)+T(190,96,'−',11,BLU,700)
    s+=W([(155,56),(155,70)],INK,1.2)+W([(225,56),(225,70)],INK,1.2)
    s+=T(190,112,'한 극 고장 시 절반 송전',9.5,G,700)
    # BTB
    s+=T(318,22,'BTB(같은 부지)',10.5,INK,700)
    s+=conv(280,40)+conv(330,40)+W([(306,51),(330,51)],RED,2.4)
    s+=W([(262,51),(280,51)])+W([(356,51),(374,51)])+T(266,72,'AC',9,G,700)+T(370,72,'AC',9,G,700)
    s+=T(318,112,'선로 없음, 계통끼리 연계',9.5,G,700)
    s+=T(190,148,'단극: 경제적이나 대지 귀로 전류(부식·자기장)',9.8,INK,700)
    s+=T(190,166,'양극: 대용량·신뢰도 표준 · BTB: 비동기 연계·고장전류 차단',9.8,INK,700)
    s+=T(190,184,'다단자(MTDC): 3개 이상 변환소 — DC 차단기·VSC가 유리',9.8,G,700)
    return s+'</svg>'
