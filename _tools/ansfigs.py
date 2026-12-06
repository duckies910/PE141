import math
INK='#3b2a1a';HV='#b5542e';LV='#2f6690';G='#555'
def sb(t): return '<tspan font-size="8.5" dy="3">%s</tspan><tspan dy="-3"> </tspan>'%t
def T(x,y,t,s=11.5,c=INK,w=400,a='middle',it=False):
    return '<text x="%.1f" y="%.1f" font-size="%s" font-weight="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,s,w,c,a,' font-style="italic"' if it else '',t)
def W(pts,c=INK,w=1.6,d=''):
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(' '.join('%.1f,%.1f'%p for p in pts),c,w,(' stroke-dasharray="%s"'%d) if d else '')
def dot(x,y,c=INK): return '<circle cx="%.1f" cy="%.1f" r="2.6" fill="%s"/>'%(x,y,c)
def oterm(x,y,c=INK): return '<circle cx="%.1f" cy="%.1f" r="3.6" fill="#fff" stroke="%s" stroke-width="1.5"/>'%(x,y,c)
def meter(x,y,l,c=INK): return '<circle cx="%.1f" cy="%.1f" r="11" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x,y,c)+T(x,y+4.5,l,12.5,c,700)
def resH(x1,x2,y,c=INK):  # horizontal resistor box
    return W([(x1,y),(x1+6,y)],c)+'<rect x="%.1f" y="%.1f" width="%.1f" height="10" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x1+6,y-5,x2-x1-12,c)+W([(x2-6,y),(x2,y)],c)
def resV(x,y1,y2,c=INK):
    return W([(x,y1),(x,y1+6)],c)+'<rect x="%.1f" y="%.1f" width="10" height="%.1f" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x-5,y1+6,y2-y1-12,c)+W([(x,y2-6),(x,y2)],c)
def indH(x1,x2,y,c=INK,n=4):
    r=(x2-x1-8)/(2*n); p='M%.1f %.1f h4 '%(x1,y)+''.join('a%.1f %.1f 0 0 1 %.1f 0 '%(r,r,2*r) for _ in range(n))+'h4'
    return '<path d="%s" fill="none" stroke="%s" stroke-width="1.6"/>'%(p,c)
def indV(x,y1,y2,c=INK,n=4,d=1):
    r=(y2-y1-8)/(2*n); p='M%.1f %.1f v4 '%(x,y1)+''.join('a%.1f %.1f 0 0 %d 0 %.1f '%(r,r,1 if d>0 else 0,2*r) for _ in range(n))+'v4'
    return '<path d="%s" fill="none" stroke="%s" stroke-width="1.6"/>'%(p,c)
def src(x,y,c=INK,lab=''):
    s='<circle cx="%.1f" cy="%.1f" r="13" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x,y,c)
    s+='<path d="M%.1f %.1f q4 -7 8 0 t8 0" fill="none" stroke="%s" stroke-width="1.5"/>'%(x-8,y,c)
    return s
SV='<svg viewBox="0 0 380 %d" style="width:100%%;max-width:460px;height:auto;display:block;margin:8px auto 4px" role="img" aria-label="%s">'
def fig_L():
    s=SV%(190,'변압기 간이 등가회로')
    y1,y2=48,138
    s+=oterm(30,y1)+oterm(30,y2)+T(18,96,'V₁',12.5,INK,700,'middle',True)
    s+=W([(34,y1),(110,y1)])+W([(34,y2),(340,y2)])
    s+=dot(80,y1)+dot(130,y1)+dot(80,y2)+dot(130,y2)
    s+=W([(80,y1),(80,70)])+resV(80,70,118)+W([(80,118),(80,y2)])
    s+=W([(110,y1),(130,y1),(130,70)])+indV(130,70,118)+W([(130,118),(130,y2)])
    s+=T(64,98,'g₀',12.5,G,700,'middle',True)+T(150,98,'b₀',12.5,G,700,'middle',True)
    s+=W([(130,y1),(180,y1)])+resH(180,232,y1)+W([(232,y1),(250,y1)])+indH(250,310,y1)+W([(310,y1),(336,y1)])
    s+=T(206,34,'R',12.5,G,700,'middle',True)+T(280,30,'X',12.5,G,700,'middle',True)
    s+=oterm(340,y1)+oterm(340,y2)+T(356,96,"V₂′",12.5,INK,700,'middle',True)
    s+=T(105,172,'여자 어드미턴스 (병렬)',11,G)+T(260,172,'누설 임피던스 (직렬)',11,G)
    s+=W([(60,158),(150,158)],'#999',1,'3 3')+W([(180,158),(330,158)],'#999',1,'3 3')
    return s+'</svg>'
def xfmr(x,y1,y2,cl,cr):
    s=indV(x-12,y1,y2,cl,4,-1)+indV(x+12,y1,y2,cr,4,1)
    s+=W([(x-3,y1-4),(x-3,y2+4)],'#888',2)+W([(x+3,y1-4),(x+3,y2+4)],'#888',2)
    return s
def fig_test(kind):
    s=SV%(210,'무부하시험 회로' if kind=='nl' else '단락시험 회로')
    yt,yb=52,150; xs=30; xA=88; xW=140; xV=196; xT=258
    pc=LV if kind=='nl' else HV; sc=HV if kind=='nl' else LV
    s+=src(xs,101,pc)+W([(xs,88),(xs,yt),(xA-11,yt)],pc)+W([(xs,114),(xs,yb),(xT-12,yb),(xT-12,132)],pc)
    s+=meter(xA,yt,'A',pc)+W([(xA+11,yt),(xW-11,yt)],pc)+meter(xW,yt,'W',pc)+W([(xW+11,yt),(xT-12,yt),(xT-12,70)],pc)
    s+=W([(xW,yt+11),(xW,yb)],pc,1.2,'3 3')+dot(xW,yb,pc)
    s+=dot(xV,yt,pc)+dot(xV,yb,pc)+W([(xV,yt),(xV,90)],pc)+meter(xV,101,'V',pc)+W([(xV,112),(xV,yb)],pc)
    s+=xfmr(xT,70,132,pc,sc)
    s+=W([(xT+12,70),(xT+12,yt),(330,yt)],sc)+W([(xT+12,132),(xT+12,yb),(330,yb)],sc)
    if kind=='nl':
        s+=oterm(334,yt,sc)+oterm(334,yb,sc)+T(352,104,'개방',12,sc,700)
        s+=T(xs,30,'저압측에 정격전압',11.5,pc,700,'start')+T(330,30,'고압측',11.5,sc,700,'end')
        cap1='A: 여자전류 I'+sb('0')+' · W: 철손 P'+sb('i')+' · V: 정격전압 V'+sb('n')
    else:
        s+=W([(330,yt),(330,yb)],sc,3)+T(352,104,'단락',12,sc,700)
        s+=T(xs,30,'고압측 전압을 0부터 서서히',11.5,pc,700,'start')+T(340,30,'저압측',11.5,sc,700,'end')
        cap1='A: 정격전류 I'+sb('n')+' · W: 동손 P'+sb('s')+' · V: 임피던스 전압 V'+sb('s')
    s+=T(190,182,cap1,11.5,INK,600)
    s+=T(190,200,'W의 점선은 전압코일(병렬) · 전류코일은 A와 직렬',10.5,G)
    return s+'</svg>'
def fig_ph():
    s=SV%(205,'지상부하 전압변동률 벡터도')
    s+='<defs><marker id="ah123" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
    O=(30,80); V2=(230,80); th=math.radians(36.87)
    def ar(p,q,c,w=2.2): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" marker-end="url(#ah123)"/>'%(p[0],p[1],q[0],q[1],c,w)
    IR=42; IX=72
    A=(V2[0]+IR*math.cos(th),V2[1]+IR*math.sin(th))
    B=(A[0]+IX*math.sin(th),A[1]-IX*math.cos(th))
    s+=ar(O,V2,LV)+T(120,98,'V'+sb('2')+' (기준)',12,LV,700)
    Ie=(O[0]+90*math.cos(th),O[1]+90*math.sin(th))
    s+=ar(O,Ie,'#777',1.8)+T(Ie[0]+8,Ie[1]+4,'I',12,'#777',700,'start',True)
    s+='<path d="M%.1f %.1f A40 40 0 0 1 %.1f %.1f" fill="none" stroke="#999"/>'%(O[0]+40,O[1],O[0]+40*math.cos(th),O[1]+40*math.sin(th))+T(O[0]+48,O[1]+22,'θ',12,G,700,'start',True)
    s+=ar(V2,A,'#3f7d5c')+T((V2[0]+A[0])/2-12,(V2[1]+A[1])/2+16,'IR',12,'#3f7d5c',700,'middle',True)
    s+=ar(A,B,HV)+T(B[0]+8,(A[1]+B[1])/2+4,'jIX',12,HV,700,'start',True)
    s+=ar(O,B,INK,2)+T(150,52,'V'+sb('1')+' ≈ V'+sb('20'),12,INK,700,'middle')
    s+=W([(B[0],B[1]),(B[0],132)],'#aaa',1,'3 3')+W([(V2[0],80),(V2[0],132)],'#aaa',1,'3 3')+W([(V2[0],132),(B[0],132)],HV,1.6)
    s+=T((V2[0]+B[0])/2,150,'IR cosθ + IX sinθ',11.5,HV,700)
    s+=T(190,180,'V'+sb('1')+'의 V'+sb('2')+' 방향 성분 ≈ V'+sb('2')+' + IR cosθ + IX sinθ',11.5,G)
    s+=T(190,197,'(I는 V'+sb('2')+'보다 θ 늦은 지상 전류)',10.5,G)
    return s+'</svg>'
if __name__=='__main__':
    open('dA.html','w').write('<html><body style="width:420px;background:#fff;font-family:Pretendard,sans-serif">'+fig_L()+fig_test('nl')+fig_test('sc')+fig_ph()+'</body></html>')
def fig_eff():
    s=SV%(225,'철손·동손·효율 곡선')
    X0,Y0,SX=50,180,240/1.2
    s+=W([(X0,Y0),(X0+250,Y0)],INK,1.4)+W([(X0,Y0),(X0,30)],INK,1.4)
    s+=T(X0+252,Y0+16,'부하율 m',11,G,600,'end')+T(X0+4,26,'손실·효율',11,G,600,'start')
    Pi,Pc,sy=1.0,4.0,22
    s+=W([(X0,Y0-Pi*sy),(X0+1.2*SX,Y0-Pi*sy)],LV,2)+T(X0+1.2*SX,Y0-Pi*sy-6,'철손 P'+sb('i')+' (일정)',11,LV,700,'end')
    s+=W([(X0+m/100*SX,Y0-(m/100)**2*Pc*sy) for m in range(0,101,2)],HV,2)+T(X0+1.0*SX-4,Y0-Pc*sy+2,'동손 m²P'+sb('c'),11,HV,700,'end')
    W0=20
    eta=lambda m:(m*W0)/(m*W0+Pi+m*m*Pc) if m>0 else 0
    s+=W([(X0+m/100*SX,Y0-40-(eta(m/100)-0.0)*110) for m in range(2,121,2)],'#3f7d5c',2.2)
    s+=T(X0+1.2*SX-2,Y0-40-eta(1.2)*110-8,'효율 η',11,'#3f7d5c',700,'end')
    mm=math.sqrt(Pi/Pc); xm=X0+mm*SX
    s+=W([(xm,Y0),(xm,Y0-40-eta(mm)*110)],'#999',1,'3 3')+dot(xm,Y0-Pi*sy)+dot(xm,Y0-40-eta(mm)*110,'#3f7d5c')
    s+=T(xm,Y0+16,'m = √(P'+sb('i')+'/P'+sb('c')+')',11,INK,700)
    s+=T(190,214,'두 손실 곡선이 만나는 부하율에서 효율이 최대',11,G)
    return s+'</svg>'
def fig_auto():
    s=SV%(230,'승압용 단권변압기 결선도')
    x=200
    s+=W([(x,40),(x,58)])+indV(x,58,118,HV,4,1)+W([(x,118),(x,128)])+dot(x,128)
    s+=indV(x,128,188,LV,4,1)+W([(x,188),(x,200),(60,200)])+W([(330,200),(x,200)])
    s+=W([(x,128),(60,128)])+W([(x,40),(330,40)])
    s+=oterm(56,128)+oterm(56,200)+oterm(334,40)+oterm(334,200)
    s+=T(26,168,'V'+sb('l'),13,INK,700,'middle',True)+T(354,124,'V'+sb('h'),13,INK,700,'middle',True)
    s+=T(x+16,92,'직렬권선 n'+sb('2'),11.5,HV,700,'start')+T(x+16,162,'분로권선 n'+sb('1'),11.5,LV,700,'start')
    s+=T(x+16,106,'E'+sb('2')+' = V'+sb('h')+' − V'+sb('l'),11,HV,600,'start')+T(x+16,176,'E'+sb('1')+' = V'+sb('l'),11,LV,600,'start')
    s+=T(110,120,'I'+sb('l')+' →',12,INK,700)+T(280,32,'I'+sb('h')+' →',12,INK,700)+T(x-24,160,'I'+sb('s'),12,LV,700)+'<path d="M%d 140 v14" stroke="%s" stroke-width="1.6" marker-end="url(#ahA)"/>'%(x-10,LV)
    s+='<defs><marker id="ahA" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>'%LV
    s+=T(190,222,'저압(입력) V'+sb('l')+'·I'+sb('l')+'  →  고압(출력) V'+sb('h')+'·I'+sb('h')+',  I'+sb('s')+' = I'+sb('l')+' − I'+sb('h'),11,G)
    return s+'</svg>'
def fig_inrush():
    s=SV%(256,'여자돌입전류 발생 원리')
    X0,SX=40,300/720.
    yc=104; sy=22
    s+=T(6,16,'자속: 전압 0인 순간 투입하면 정상 자속(점선)보다 한쪽으로 밀림',11.5,INK,700,'start')
    s+=W([(X0,yc),(X0+300,yc)],'#bbb',1)
    s+=W([(X0+a*SX,yc-math.cos(math.radians(a+180))*sy*1.0) for a in range(0,721,6)],'#999',1.4,'4 3')
    s+=W([(X0+a*SX,yc-((1-math.cos(math.radians(a)))*sy+0.8*sy)) for a in range(0,721,6)],LV,2.2)
    sat=yc-1.35*sy*1.6
    s+=W([(X0,sat),(X0+300,sat)],HV,1.2,'5 3')+T(X0+302,sat+4,'포화',10.5,HV,700,'start')
    s+=T(X0+92,yc-2.8*sy+4,'최대 2Φ'+sb('m')+' + Φ'+sb('r'),11,LV,700,'start')
    yb=226
    s+=T(6,148,'전류: 포화를 넘는 동안만 한쪽 방향으로 크게 흐름',11.5,INK,700,'start')
    s+=W([(X0,yb),(X0+300,yb)],'#bbb',1)
    def cur(a):
        ph=(1-math.cos(math.radians(a)))+0.8
        return max(0,ph-2.16)**1.3*62
    s+=W([(X0+a*SX,yb-cur(a)) for a in range(0,721,3)],HV,2.2)
    s+=T(X0+232,yb-40,'직류분·제2고조파 큼',11,HV,700,'middle')
    s+=T(X0+150,yb+20,'전원측 CT에만 흐름 → 87T에는 차동전류로 보임',11,G,600,'middle')
    return s+'</svg>'
def fig_ct87():
    s=SV%(250,'Δ-Y 변압기 비율차동 CT 결선 개념도')
    s+=T(6,16,'Δ측 CT는 Y결선, Y측 CT는 Δ결선 (변압기와 반대)',11.5,INK,700,'start')
    ys=[40,56,72]
    for i,y in enumerate(ys):
        s+=W([(20,y),(140,y)],HV,1.8)+W([(240,y),(360,y)],LV,1.8)
        s+='<circle cx="70" cy="%d" r="6" fill="none" stroke="%s" stroke-width="1.5"/>'%(y,INK)
        s+='<circle cx="300" cy="%d" r="6" fill="none" stroke="%s" stroke-width="1.5"/>'%(y,INK)
    s+='<rect x="140" y="30" width="100" height="52" rx="4" fill="#fff" stroke="%s" stroke-width="1.6"/>'%INK
    s+=T(190,52,'변압기',12,INK,700)+T(190,70,'Δ - Y',12,INK,700)
    s+=T(30,98,'22.9 kV (Δ)',11,HV,700,'start')+T(350,98,'6.6 kV (Y)',11,LV,700,'end')
    s+=T(70,118,'CT (Y결선)',11,INK,700)+T(300,118,'CT (Δ결선)',11,INK,700)
    s+=W([(70,124),(70,150),(150,150)],INK,1.4)+W([(300,124),(300,150),(230,150)],INK,1.4)
    s+='<rect x="150" y="136" width="80" height="50" rx="4" fill="#fdf3ee" stroke="%s" stroke-width="1.6"/>'%HV
    s+=T(190,158,'87T',13,HV,700)+T(190,176,'억제·동작코일',10.5,G)
    s+=T(190,212,'① 30° 위상 보정  ② Y측 영상전류는 Δ CT 안에서 순환',11,G,600)
    s+=T(190,230,'③ CT비 차이와 √3배는 정정탭(디지털은 보정계수)으로 보정',11,G,600)
    return s+'</svg>'
