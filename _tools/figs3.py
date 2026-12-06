import math
from ansfigs import INK,G,sb,T,W,dot,resH,src,SV
from figs2t import RED,BLU,GRN,AH,AR

def fig_salient():
    s=SV%(292,'돌극기 벡터도')+AH('ah-s3k',INK)+AH('ah-s3r',RED)+AH('ah-s3b',BLU)+AH('ah-s3g',GRN)
    k=120; ox,oy=40,150
    P=lambda m,d:(ox+k*m*math.cos(math.radians(d)),oy-k*m*math.sin(math.radians(d)))
    d=19.44; th=-36.87
    xv,yv=P(1,0); xi,yi=P(1,th); xe,ye=P(1.609,d); xe1,ye1=P(1.442,d)
    xq,yq=P(0.555,d); xd,yd=P(0.832,d-90)
    s+=W([(ox,oy),P(1.75,d)],'#bbb',1,'4 3')+T(P(1.75,d)[0]+2,P(1.75,d)[1]-4,'q축(E 방향)',10,G,400,'start')
    s+=AR(ox,oy,xv,yv,'ah-s3k',INK,2.2)+T(xv+2,yv+18,'V = 1∠0°',11,INK,700,'start',True)
    s+=AR(ox,oy,xi,yi,'ah-s3b',BLU,2)+T(xi+6,yi+4,'I',12,BLU,700,'start',True)
    s+=W([(xq,yq),(xi,yi)],BLU,1,'3 3')+W([(xd,yd),(xi,yi)],BLU,1,'3 3')
    s+=AR(ox,oy,xq,yq,'ah-s3b',BLU,1.4)+T(xq-4,yq-6,'I'+sb('q'),10.5,BLU,700,'end',True)
    s+=AR(ox,oy,xd,yd,'ah-s3b',BLU,1.4)+T(xd-4,yd+4,'I'+sb('d'),10.5,BLU,700,'end',True)
    s+=AR(xv,yv,xe1,ye1,'ah-s3r',RED,1.8)+T((xv+xe1)/2+6,(yv+ye1)/2+8,'jX'+sb('q')+'I',11,RED,700,'start',True)
    s+=AR(xe1,ye1,xe,ye,'ah-s3g',GRN,2.2)+T(xe+4,ye-6,'E'+sb('f'),12,GRN,700,'start',True)
    s+=T(xe1-4,ye1-10,"E′",11,RED,700,'end',True)
    s+=AR(ox,oy,xe,ye,'ah-s3g',GRN,1.4)
    s+=T(ox+70,oy-10,'δ',11,GRN,700,'middle',True)+T(ox+58,oy+22,'θ',11,BLU,700,'middle',True)
    s+=T(190,272,'E′ = V + jX'+sb('q')+'I 로 방향(δ)을 잡고, (X'+sb('d')+' − X'+sb('q')+')I'+sb('d')+'를 더해 E'+sb('f'),10.5,G,400)
    s+=T(190,288,'I'+sb('q')+': E와 같은 방향 성분, I'+sb('d')+': E에 직각인 성분',10.5,G,400)
    return s+'</svg>'

def fig_constP():
    s=SV%(270,'일정 유효전력 운전 벡터도')+AH('ah-cpk',INK)+AH('ah-cpg',GRN)+AH('ah-cpb',BLU)
    ox,oy=60,165; h=60
    s+=W([(30,oy-h),(365,oy-h)],GRN,1,'5 3')+T(365,oy-h+16,'E 끝이 움직이는 선',10,GRN,700,'end')
    s+=W([(90,40),(90,250)],BLU,1,'5 3')+T(96,48,'I 끝이 움직이는 선',10,BLU,700,'start')
    s+=AR(ox,oy,200,oy,'ah-cpk',INK,2.2)+T(204,oy+16,'V',12,INK,700,'start',True)
    for xe,lab,ix,iy,il in [(330,'E₁ 과여자',90,232,'I₁ 지상'),(200,'E₂ 정상여자',90,oy,'I₂ 동상'),(135,'E₃ 부족여자',90,128,'I₃ 진상')]:
        s+=AR(ox,oy,xe,oy-h,'ah-cpg',GRN,1.6)+T(xe,oy-h-8,lab,10,GRN,700,'middle')
        s+=AR(ox,oy,ix,iy,'ah-cpb',BLU,1.6)
    s+=T(98,236,'I₁',10,BLU,700,'start')+T(150,oy+16,'',10)+T(98,128,'I₃',10,BLU,700,'start')+T(96,oy-4,'I₂',10,BLU,700,'start')
    s+=AR(ox,oy,ox,oy-h,'ah-cpg',RED,1.4)+T(ox-6,oy-h+18,'E₄',10,RED,700,'end')
    s+=T(ox-6,oy-h+34,'δ = 90°',9.5,RED,700,'end')
    s+=T(190,262,'높이 E sin δ = PX'+sb('s')+'/V 일정, 폭 I cos θ = P/V 일정',10.5,G,600)
    return s+'</svg>'

def fig_syncdiff():
    s=SV%(190,'크기 차와 위상 차')+AH('ah-sdk',INK)+AH('ah-sdr',RED)+AH('ah-sdb',BLU)
    # left: 크기 차
    ox,oy=20,80
    s+=AR(ox,oy,150,oy,'ah-sdk',INK,2)+T(120,oy-8,'V',11,INK,700,'middle',True)
    s+=AR(ox,oy-6,175,oy-6,'ah-sdr',RED,1.6)+T(170,oy-14,'E',11,RED,700,'middle',True)
    s+=T(163,oy+14,'ΔE',10,RED,700,'middle',True)
    s+=AR(100,oy+6,100,oy+56,'ah-sdb',BLU,1.8)+T(106,oy+50,'I'+sb('c')+' (V보다 90° 늦음)',10,BLU,700,'start',True)
    s+=T(95,175,'크기 차 → 무효 순환전류',11,G,700)
    # right: 위상 차
    ox,oy=215,120
    s+=AR(ox,oy,345,oy,'ah-sdk',INK,2)+T(350,oy+4,'V',11,INK,700,'start',True)
    ex,ey=ox+130*math.cos(math.radians(25)),oy-130*math.sin(math.radians(25))
    s+=AR(ox,oy,ex,ey,'ah-sdr',RED,1.6)+T(ex+4,ey-2,'E',11,RED,700,'start',True)
    s+=W([(345,oy),(ex,ey)],RED,1.6,'3 2')+T(352,(oy+ey)/2,'ΔE',10,RED,700,'start',True)
    s+=T(ox+40,oy-6,'δ',10,INK,700,'middle',True)
    s+=AR(ox,oy+18,ox+90,oy+12,'ah-sdb',BLU,1.8)+T(ox+94,oy+20,'I'+sb('s'),10,BLU,700,'start',True)
    s+=T(285,175,'위상 차 → 유효 동기화전류',11,G,700)
    return s+'</svg>'
