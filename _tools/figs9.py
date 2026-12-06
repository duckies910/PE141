import math
from ansfigs import INK,G,sb,T,W,dot,SV
from figs2t import RED,BLU,GRN,AH,AR
from figs4 import box

# CORE09 단독운전 불검출 영역(NDZ)
def fig_ndz():
    s=SV%(270,'단독운전 전력 불일치와 불검출 영역')+AH('ah-9a',INK)
    cx,cy=200,120
    s+=AR(40,cy,360,cy,'ah-9a',INK,1.3)+AR(cx,236,cx,14,'ah-9a',INK,1.3)
    s+=T(356,cy+18,'ΔP',11,INK,700,'end',True)+T(cx+8,22,'ΔQ',11,INK,700,'start',True)
    s+='<rect x="%d" y="%d" width="84" height="64" fill="#fbe3d6" stroke="%s" stroke-width="1.5" stroke-dasharray="4 3"/>'%(cx-42,cy-32,RED)
    s+=T(cx,cy-38,'불검출 영역(NDZ)',10.5,RED,700)
    s+=T(330,cy-12,'P 남음',10,INK,700)+T(330,cy-26,'V ↑ → OVR',10,BLU,700)
    s+=T(70,cy-12,'P 모자람',10,INK,700)+T(70,cy-26,'V ↓ → UVR',10,BLU,700)
    s+=T(cx,cy+86,'Q 불일치 → f 이동 → OFR·UFR',10,BLU,700)
    s+=dot(cx+14,cy-6,RED)+T(cx,cy+14,'부하 2.7 MW',9.5,RED,700)+T(cx,cy+27,'(V 105%)',9.5,RED,700)
    s+=dot(318,cy+4,INK)+T(312,cy+36,'부하 1 MW(V 173%)',9.5,G,700)
    s+=dot(82,cy+4,INK)+T(86,cy+36,'부하 9 MW(V 58%)',9.5,G,700)
    s+=T(190,252,'가운데(전력이 거의 맞음)는 V·f가 정상 범위라 수동 계전기가 놓친다',9.8,INK,700)
    s+=T(190,267,'→ 능동 검출(일부러 흔들기)·직접전송차단으로 0.5 s 안에 분리',9.8,GRN,700)
    return s+'</svg>'

# CORE10 리클로저 동작책무 2F2D
def fig_recl():
    s=SV%(230,'리클로저 동작책무와 퓨즈 보존')
    y0,hi=130,70
    seq=[('F',14),('open',40),('F',14),('open',40),('D',40),('open',40),('D',40)]
    x=24; pts=[(x,y0)]
    s+=W([(18,y0),(366,y0)],'#bbb',1)
    k=0
    for typ,w in seq:
        if typ=='open':
            pts+=[(x,y0),(x+w,y0)]
            s+=T(x+w/2,y0+16,'재폐로',9,G)
            k+=1
        else:
            c=RED if typ=='F' else BLU
            s+='<rect x="%.1f" y="%d" width="%d" height="%d" fill="%s" opacity=".85"/>'%(x,y0-hi,w,hi,c)
            s+=T(x+w/2,y0-hi-6,typ,11,c,700)
        x+=w
    s+=T(x+8,y0-24,'잠금',10.5,INK,700,'start')+T(x+8,y0-10,'(lockout)',9,G,400,'start')
    s+=T(24,30,'고장전류',10,INK,700,'start')
    s+=T(70,y0+38,'F = 빠른곡선(퓨즈보다 먼저)',10,RED,700,'start')
    s+=T(70,y0+54,'D = 지연곡선(퓨즈가 먼저 끊을 시간)',10,BLU,700,'start')
    s+=T(190,y0+78,'일시고장: 첫 F 뒤 재폐로로 끝 · 영구고장: D 동안 퓨즈 용단',10,INK,700)
    s+=T(190,y0+94,'섹셔널라이저 계수 설정 < 잠금까지 트립 수(여기서는 4)',10,GRN,700)
    return s+'</svg>'

# CORE11 절연 회복 vs TRV 경쟁
def fig_race():
    s=SV%(240,'극간 절연 회복과 과도회복전압의 경쟁')
    x0,y0,w,h=44,190,300,160
    s+=W([(x0,y0-h-4),(x0,y0),(x0+w+6,y0)],INK,1.3)
    s+=T(x0+w,y0+16,'전류 영점 이후 시간 →',10,G,400,'end')+T(x0-6,y0-h+6,'전압',10,G,400,'end')
    strength=[(x0+w*t/100,y0-h*min(1,(t/100)**0.6*1.0)) for t in range(0,101)]
    s+=W(strength,GRN,2.4)+T(x0+w-4,y0-h-6,'극간 절연 회복',10.5,GRN,700,'end')
    slow=[(x0+w*t/100,y0-h*0.35*(1-math.cos(math.pi*t/70))) for t in range(0,71)]
    s+=W(slow,BLU,2)+T(x0+w*0.72,y0-h*0.52,'TRV 완만',10,BLU,700,'start')+T(x0+w*0.72,y0-h*0.52+14,'→ 차단 성공',10,BLU,700,'start')
    fast=[(x0+w*t/100,y0-h*0.5*(1-math.cos(math.pi*t/14))) for t in range(0,15)]
    s+=W(fast,RED,2.2)
    # crossing approx
    s+=dot(x0+w*0.033,y0-h*0.13,RED)
    s+=T(x0+w*0.15+6,y0-h*0.98,'TRV 가파름(RRRV 큼)',10,RED,700,'start')+T(x0+w*0.15+6,y0-h*0.98+14,'→ 회복보다 빨라 재발호',10,RED,700,'start')
    s+=T(190,226,'차단 = 영점에서 놓은 뒤, 극간이 다시 걸리는 전압을 견디는 경주',10,INK,700)
    return s+'</svg>'
