import math
from ansfigs import INK,G,sb,T,W,dot,SV
from figs2t import RED,BLU,GRN,AH,AR
from figs4 import box

def fig_mho():
    s=SV%(250,'거리계전기 Mho 특성과 보호 구간')+AH('ah-20a',INK)
    ox,oy=120,200
    s+=W([(30,oy),(360,oy)],INK,1.2)+W([(ox,230),(ox,16)],INK,1.2)+T(362,oy+4,'R',10,INK,700,'start',True)+T(ox+5,18,'X',10,INK,700,'start',True)
    ang=math.radians(75)
    for L,c,l in [(90,RED,'Zone 1 (80~90%)'),(140,BLU,'Zone 2 (120~150%)'),(190,GRN,'Zone 3')]:
        cx=ox+L/2*math.cos(ang); cy=oy-L/2*math.sin(ang)
        s+='<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.8"/>'%(cx,cy,L/2,c)
    s+=AR(ox,oy,ox+170*math.cos(ang),oy-170*math.sin(ang),'ah-20a',INK,2)+T(ox+180*math.cos(ang)+4,oy-170*math.sin(ang),'선로 Z'+sb('L'),9.5,INK,700,'start')
    s+=T(250,70,'Zone 3 (원격 후비)',9,GRN,700,'start')+T(250,110,'Zone 2 (0.3~0.5 s)',9,BLU,700,'start')+T(250,150,'Zone 1 (순시)',9,RED,700,'start')
    s+=dot(ox+60*math.cos(ang)+30,oy-60*math.sin(ang),RED)+T(ox+60*math.cos(ang)+36,oy-60*math.sin(ang)+4,'아크저항 R'+sb('f'),8.6,RED,700,'start')
    s+=T(190,244,'Z'+sb('r')+' = Z'+sb('1')+' × CT비/PT비, 원 안이면 동작',9.2,INK,700)
    return s+'</svg>'

def fig_15cb():
    s=SV%(220,'1.5 차단방식 모선 구성')
    s+=W([(40,30),(340,30)],INK,4)+T(30,34,'모선 A',9.5,INK,700,'end')
    s+=W([(40,190),(340,190)],INK,4)+T(30,194,'모선 B',9.5,INK,700,'end')
    for x in (120,260):
        s+=W([(x,30),(x,190)],INK,1.8)
        for y,c in [(62,INK),(110,RED),(158,INK)]:
            s+='<rect x="%d" y="%d" width="16" height="16" fill="%s" stroke="%s" stroke-width="1.4"/>'%(x-8,y-8,'#fff' if c==INK else '#f6dcd0',c)
        s+=W([(x,86),(x+44,86)],BLU,1.6)+T(x+48,90,'회선',9,BLU,700,'start')
        s+=W([(x,134),(x+44,134)],BLU,1.6)+T(x+48,138,'회선',9,BLU,700,'start')
    s+=T(120,112,'',9,RED,700)+T(190,112,'중앙 CB',9,RED,700)
    s+=T(190,212,'3대 차단기에 2회선 → 회선당 1.5대, 모선·차단기 하나 빠져도 무정전',9.2,INK,700)
    return s+'</svg>'

def fig_lagap():
    s=SV%(216,'피뢰기와 피보호기기 이격거리')+AH('ah-20b',RED)
    s+=W([(20,80),(300,80)],INK,2.2)+AR(30,60,90,60,'ah-20b',RED,1.6)+T(60,52,'서지 (준도 S)',9,RED,700)
    s+=W([(140,80),(140,120)],INK,1.6)+box(126,120,28,30,'LA',BLU,9)+W([(140,150),(140,165)],INK,1.4)
    s+=box(290,64,60,34,'변압기',INK,9.5)+W([(140,100),(290,100)],G,1,'3 2')+T(215,114,'이격 l',9.5,G,700)
    s+=T(140,180,'V'+sb('a')+'(제한전압)',9,BLU,700)+T(320,120,'V'+sb('t'),10,RED,700)
    s+=T(190,26,'V'+sb('t')+' = V'+sb('a')+' + 2Sl/v',11,RED,700)
    s+=T(190,208,'멀수록 반사로 기기 전압이 제한전압보다 커짐 → 근접 설치',9.2,INK,700)
    return s+'</svg>'
