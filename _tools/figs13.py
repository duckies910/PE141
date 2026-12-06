import math
from ansfigs import INK,G,sb,T,W,dot,SV,resV
from figs2t import RED,BLU,GRN,AH,AR,gnd
from figs4 import box

def _man(x,y,c=INK,arm=None):
    s='<circle cx="%d" cy="%d" r="5" fill="none" stroke="%s" stroke-width="1.6"/>'%(x,y-34,c)
    s+=W([(x,y-29),(x,y-12)],c,1.8)
    if arm: s+=W([(x,y-24),arm],c,1.8)
    return s

# 접촉·보폭 전압과 대지 전위
def fig_touchstep():
    s=SV%(250,'접촉전압과 보폭전압 그리고 대지전위상승')+AH('ah-13a',RED)
    yg=150
    s+=W([(10,yg),(370,yg)],INK,1.6)
    s+='<rect x="10" y="%d" width="360" height="40" fill="#efe7da"/>'%yg
    s+=W([(40,yg+18),(200,yg+18)],BLU,2.4,'6 3')+T(120,yg+34,'접지 메쉬(묻힌 도체)',9.5,BLU,700)
    # potential profile
    X=lambda d:d; P=lambda x: 60 if x<=200 else 60+ (150-60)*(1-math.exp(-(x-200)/50))
    pts=[(x,P(x)-20+ (6*math.sin(x/20) if x<200 else 0)) for x in range(20,371,4)]
    s+=W(pts,RED,2.2)+T(28,32,'대지 표면 전위',10,RED,700,'start')
    s+=W([(10,40),(380,40)],'#ccc',1,'3 3')+T(372,36,'GPR',10,RED,700,'end')
    s+=W([(10,130),(380,130)],'#ccc',1,'3 3')+T(14,126,'원격 대지 0',9.5,G,700,'start')
    # equipment frame
    s+=box(70,98,34,52,'설비',INK,9)
    s+=_man(122,yg,INK,(104,118))
    s+=T(132,yg-6,'접촉전압',10,GRN,700,'start')
    # step man near edge
    x=260
    s+=W([(x,yg-12),(x-10,yg)],INK,1.8)+W([(x,yg-12),(x+10,yg)],INK,1.8)+_man(x,yg)
    s+=T(x+16,yg-6,'보폭전압',10,GRN,700,'start')+T(x,yg+52,'두 발 사이 1 m 전위차',9.5,G,700)
    s+=T(122,yg+52,'손(설비)과 발 사이 전위차',9.5,G,700)
    s+=T(190,246,'GPR = I'+sb('G')+'R'+sb('g')+' · 메쉬 안은 완만, 가장자리 밖은 가파르게 떨어진다',9.6,INK,700)
    return s+'</svg>'

# 인체 등가회로
def fig_bodyeq():
    s=SV%(210,'접촉전압과 보폭전압의 인체 등가회로')
    for x0,title,ft,par in [(20,'접촉: 손 → 두 발(병렬)','R'+sb('f')+'/2',True),(200,'보폭: 한 발 → 다른 발(직렬)','2R'+sb('f'),False)]:
        s+=T(x0+80,20,title,10,INK,700)
        s+='<circle cx="%d" cy="105" r="14" fill="#fff" stroke="%s" stroke-width="1.6"/>'%(x0+20,RED)+T(x0+20,109,'E',11,RED,700,'middle',True)
        s+=W([(x0+20,91),(x0+20,50),(x0+90,50),(x0+90,62)])+resV(x0+90,62,92)+T(x0+100,80,'R'+sb('B'),10,INK,700,'start',True)
        s+=W([(x0+90,92),(x0+90,110)])+resV(x0+90,110,140)+T(x0+100,128,ft,10,INK,700,'start',True)
        s+=W([(x0+90,140),(x0+90,160),(x0+20,160),(x0+20,119)])
        s+=T(x0+80,184,'I'+sb('B')+' = E/(R'+sb('B')+' + '+('R'+sb('f')+'/2' if par else '2R'+sb('f'))+')',9.8,INK,700)
    s+=T(190,204,'R'+sb('B')+' = 1,000 Ω, 한 발 R'+sb('f')+' ≈ 3C'+sb('s')+'ρ'+sb('s'),9.8,G,700)
    return s+'</svg>'

# 전위강하법 61.8%
def fig_fop():
    s=SV%(236,'전위강하법과 61.8 퍼센트 법칙')
    yg=150
    s+=W([(10,yg),(370,yg)],INK,1.6)+'<rect x="10" y="%d" width="360" height="30" fill="#efe7da"/>'%yg
    xE,xC=40,340; D=xC-xE; xP=xE+0.618*D
    for x,l,c in [(xE,'E(측정 대상)',INK),(xP,'P(전위극)',GRN),(xC,'C(전류극)',BLU)]:
        s+=W([(x,yg-6),(x,yg+22)],c,3)+T(x,yg+44 if l[0]!='P' else yg+44,l,9.5,c,700)
    def V(x):
        r=4.0
        a=max(abs(x-xE),r); b=max(abs(xC-x),r)
        return 1/a-1/b
    vmax=V(xE+4); vmin=V(xC-4)
    Y=lambda v:yg-12-110*(v-vmin)/(vmax-vmin)
    pts=[(x,Y(V(x))) for x in range(xE+4,xC-3,2)]
    s+=W(pts,RED,2.2)+T(xE+16,Y(V(xE+4))+4,'전위',10,RED,700,'start')
    s+=W([(xP,Y(V(xP))),(xP,yg-6)],GRN,1,'3 3')+dot(xP,Y(V(xP)),GRN)
    s+=T(xP,Y(V(xP))-10,'평탄부 → 실제 R',9.5,GRN,700)
    s+=T(190,212,'E–C 거리 D, P를 0.618D에 두면 C의 영향과 E의 자기 영향이 상쇄',9.6,INK,700)
    s+=T(190,228,'x² + Dx − D² = 0 → x = (√5 − 1)/2 · D ≈ 0.618D',9.6,G,700)
    return s+'</svg>'

# TN·TT·IT
def fig_tntt():
    s=SV%(300,'계통접지 TN-S TN-C TT IT')
    def panel(x,y,title,kind):
        o='<rect x="%d" y="%d" width="176" height="132" rx="6" fill="#fff" stroke="#ddd"/>'%(x,y)+T(x+88,y+16,title,10.5,INK,700)
        lines=['L1','L2','L3']+(['N','PE'] if kind=='TNS' else ['PEN'] if kind=='TNC' else ['N'] if kind in('TT',) else [])
        cols={'N':BLU,'PE':GRN,'PEN':GRN}
        for i,l in enumerate(lines):
            yy=y+30+i*12
            o+=W([(x+30,yy),(x+150,yy)],cols.get(l,INK),1.5)+T(x+154,yy+4,l,8.5,cols.get(l,INK),700,'start')
        # source earth
        ys=y+30+3*12
        if kind!='IT':
            o+=W([(x+30,y+30),(x+30,ys+30)],INK,1.2)+gnd(x+30,ys+30)+T(x+42,ys+44,'전원 접지',8.5,G,700,'start')
        else:
            o+=W([(x+30,y+30),(x+30,ys+20)],INK,1.2)+'<rect x="%d" y="%d" width="10" height="12" fill="#fff" stroke="%s"/>'%(x+25,ys+20,INK)+W([(x+30,ys+32),(x+30,ys+36)])+gnd(x+30,ys+36)+T(x+42,ys+30,'비접지·Z',8.5,G,700,'start')
        # load
        o+='<rect x="%d" y="%d" width="34" height="24" rx="3" fill="#f6f1e8" stroke="%s"/>'%(x+104,y+92,INK)+T(x+121,y+108,'기기',8.5,INK,700)
        if kind=='TNS': o+=W([(x+121,y+30+4*12),(x+121,y+92)],GRN,1.4,'4 2')
        elif kind=='TNC': o+=W([(x+121,y+30+3*12),(x+121,y+92)],GRN,1.4,'4 2')
        else: o+=W([(x+138,y+104),(x+156,y+104),(x+156,y+116)],GRN,1.4)+gnd(x+156,y+116)+T(x+142,y+130,'기기 단독 접지',8,G,700,'end')
        return o
    s+=panel(10,24,'TN-S (N·PE 분리)','TNS')+panel(196,24,'TN-C (PEN 겸용)','TNC')+panel(10,164,'TT (기기 별도 접지)','TT')+panel(196,164,'IT (전원 비접지)','IT')
    return s+'</svg>'

# 접지변압기 Y-Δ와 지그재그
def fig_gtr():
    s=SV%(230,'접지변압기 Y-델타와 지그재그')+AH('ah-13g',GRN)
    # Y-Δ
    s+=T(95,20,'Y-Δ 접지변압기',10.5,INK,700)
    for i,x in enumerate([50,95,140]):
        s+=W([(x,36),(x,48)])+'<path d="M%d 48 q6 4 0 8 q6 4 0 8 q6 4 0 8" fill="none" stroke="%s" stroke-width="1.6"/>'%(x,INK)+W([(x,72),(x,84),(95,84)])
        s+=T(x,32,'abc'[i],10,INK,700,'middle',True)
    s+=W([(95,84),(95,100)])+gnd(95,100)
    s+='<path d="M60 130 L130 130 L95 175 Z" fill="none" stroke="%s" stroke-width="1.8"/>'%BLU+T(95,192,'Δ: 영상전류 순환로',9.5,BLU,700)
    s+=AR(108,112,108,90,'ah-13g',GRN,1.6)+T(114,106,'3I'+sb('0'),10,GRN,700,'start')
    # zigzag
    s+=T(285,20,'지그재그 접지변압기',10.5,INK,700)
    for i,x in enumerate([240,285,330]):
        s+=W([(x,36),(x,46)])+'<path d="M%d 46 q6 4 0 8 q6 4 0 8 q6 4 0 8" fill="none" stroke="%s" stroke-width="1.6"/>'%(x,INK)
        nx=[285,330,240][i]
        s+=W([(x,70),(nx-10,92)],INK,1.2)+'<path d="M%d 92 q-6 4 0 8 q-6 4 0 8 q-6 4 0 8" fill="none" stroke="%s" stroke-width="1.6"/>'%(nx-10,RED)+W([(nx-10,116),(nx-10,128),(285,128)])
        s+=T(x,32,'abc'[i],10,INK,700,'middle',True)
    s+=W([(285,128),(285,140)])+gnd(285,140)
    s+=T(285,170,'한 다리에 두 상 권선을 반대 방향으로',9.5,G,700)+T(285,186,'→ 영상분 자속 상쇄, Z'+sb('0')+' 작음',9.5,RED,700)
    s+=T(190,218,'둘 다 정상분에는 큰 여자임피던스, 영상분에는 작은 임피던스',9.8,INK,700)
    return s+'</svg>'

# 크로스본드
def fig_xbond():
    s=SV%(220,'시스 크로스본드 접지')
    ys=[50,80,110]; xs=[30,140,250,360]; cols=[RED,GRN,BLU]
    for i,y in enumerate(ys):
        for j in range(3):
            s+=W([(xs[j]+6,y),(xs[j+1]-6,y)],cols[i],3)
        s+=T(16,y+4,'ABC'[i],10,cols[i],700,'middle',True)
    for j,x in enumerate(xs):
        lab='NJ' if j in(0,3) else 'IJ'
        s+='<rect x="%d" y="38" width="12" height="84" rx="3" fill="#fff" stroke="%s" stroke-dasharray="%s"/>'%(x-6,INK,'' if lab=='NJ' else '3 2')+T(x,32,lab,9.5,INK,700)
    # cross-bond wires at IJ: rotate a->b->c
    for x in xs[1:3]:
        for i in range(3):
            y1=ys[i]; y2=ys[(i+1)%3]
            s+=W([(x-4,y1+4),(x+4,y2-4 if y2>y1 else y2+4)],INK,1.6)
        s+=W([(x,122),(x,140)],INK,1)+'<rect x="%d" y="140" width="10" height="14" fill="#fff" stroke="%s"/>'%(x-5,RED)+T(x+9,151,'SVL',8.5,RED,700,'start')
    for x in (xs[0],xs[3]):
        s+=W([(x,122),(x,150)])+gnd(x,150)
    for j in range(3):
        s+=T((xs[j]+xs[j+1])/2,70+0*j,'',9)+T((xs[j]+xs[j+1])/2,132,'L'+sb(str(j+1)),10,INK,700,'middle',True)
    s+=T(190,186,'IJ에서 시스를 A→B→C로 엇갈려 이어 세 구간 유기전압이 상쇄',9.6,INK,700)
    s+=T(190,204,'양끝 NJ는 일괄 접지 → 순환전류 거의 0, 시스 전압은 IJ에서 최대',9.6,G,700)
    return s+'</svg>'
