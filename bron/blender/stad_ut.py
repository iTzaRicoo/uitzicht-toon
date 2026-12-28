# Utrecht: de Oudegracht met werven en kelders, terrassen, een boogbrug en de Domtoren
y0=128.0; ZW=.85; ZT=4.9; ZS=ZT; R3=random.Random(8); werf=snowcap(mat('werf',0x7a6a5c,.85,scale=3,noise_amt=.25),.55); mst=mat('werfmuur',0x6a4636,.92,scale=1.2,noise_amt=.35,bump=.25)
quad(-200,200,y0-8,y0,-1.5,ZW,werf); quad(-200,200,y0-8.12,y0-8,-1.5,ZW+.1,stone); quad(-200,200,y0,y0+.8,ZW,ZT,mst); quad(-200,200,y0-.12,y0+.5,ZT-.05,ZT+.1,stone); grond(y0+.5,ZT)
for k in range(66):       # kelderbogen
    x=-88+k*2.75; on=L>0 and R3.random()<.7; c=R3.choice(glows) if L else glass; raam(x,y0-.02,ZW+1.15,1.55,1.9,c if on or not L else glass,.75,stone if k%3 else white)
    if k%4==1: raam(x,y0-.1,ZW+.95,1.0,1.9,R3.choice(doors),.6)
for k in range(24): x=PX(6+k*43,y0); staaf((x,y0+.2,ZT+.1),(x,y0+.2,ZT+1.0),.05,ijzer); staaf((x,y0+.2,ZT+.95),(PX(49+k*43,y0),y0+.2,ZT+.95),.035,ijzer); staaf((x,y0+.2,ZT+.5),(PX(49+k*43,y0),y0+.2,ZT+.5),.025,ijzer)
ZS=ZT; UM=[mat('u%d'%i,c,.9,scale=1.3,noise_amt=.25) for i,c in enumerate((0x7c4230,0xcfc4ae,0x8f5a44,0xe0d8c6,0x5f3b30,0xa8876a,0xb8b4a8,0x94503a,0xd9c9a4,0x6a6460))]
panden(-84,PX(596,140)-4,140,7.6,10.8,31,UM,('trap','klok','lijst','lijst','tuit','hals')); panden(PX(596,140)+3.4,88,140,7.8,11,37,UM,('lijst','trap','klok','tuit','lijst'))
# ---------- Domtoren: twee vierkante lagen en de open lantaarn
ty=300.0; tx=PX(560,ty); zs=mat('domsteen',0x8f7a66,.88,scale=.6,noise_amt=.24); zl=snowcap(mat('domlicht',0xb8a98f,.85,scale=.5,noise_amt=.18),.6); Z=lambda py:H(py,ty); dg=lit('domgloed',0xffa94e,.75)
def laag(w_,z0,z1,m,nr,boog,bh): 
    quad(tx-w_,tx+w_,ty-w_,ty+w_,z0,z1,m)
    for s in(-1,1): quad(tx+s*w_-.8,tx+s*w_+.8,ty-w_-.9,ty-w_+.7,z0,z1-.6,m)
    for i in range(nr): cx=tx-w_*.62+(i+.5)*w_*1.24/nr; raam(cx,ty-w_,(z0+z1)/2-bh*.06,w_*1.24/nr*.62,(z1-z0)*bh,dg if L else glass,1.1,zl)
    quad(tx-w_-.7,tx+w_+.7,ty-w_-.9,ty+w_+.7,z1-.7,z1,zl); [quad(tx-w_-.5+k*(2*w_+1)/11-.3,tx-w_-.5+k*(2*w_+1)/11+.3,ty-w_-.85,ty-w_-.55,z1,z1+1.0,zl) for k in range(12)]
laag(9.4,0,Z(250),zs,3,1,.5); laag(8.2,Z(250),Z(156),zs,2,1,.62); wijzer(tx,ty-9.2,Z(176),2.7,1.2)
for zz0,zz1,rr in((Z(156),Z(76),6.3),): 
    for k in range(8): a=2*math.pi*(k+.5)/8; px_,py_=tx+math.cos(a)*rr,ty+math.sin(a)*rr; quad(px_-.85,px_+.85,py_-.85,py_+.85,zz0,zz1,zl); spits(px_,py_,1.1,zz1,5.5,zl)
    lathe([(3.2,zz0),(3.2,zz1)],dg if L else zs,(tx,ty,0),8); lathe([(6.9,zz1-2.4),(6.9,zz1-.6),(6.2,zz1)],zl,(tx,ty,0),8); lathe([(6.7,(zz0+zz1)/2-.4),(6.7,(zz0+zz1)/2+.5)],zl,(tx,ty,0),8)
lathe([(5.4,Z(76)),(4.2,Z(66)),(1.6,Z(56)),(.3,Z(40))],lei,(tx,ty,0),8,False); staaf((tx,ty,Z(42)),(tx,ty,Z(28)),.16,ijzer); bol((tx,ty,Z(30)),.6,mat('goud',0xd8a83a,.3,noise_amt=.02),8)
for a,b in((-11,22),(11,22),(0,-26)): licht((tx+a,ty-24,14),24000,(1,.74,.44),2.5)
licht((tx,ty-13,Z(140)),12000,(1,.78,.48),2)
# Domkerk, los van de toren: het schip waaide weg in 1674
kx=PX(662,330); quad(kx-13,kx+30,330,350,0,30,zs); schild(kx-14,kx+31,329,351,30,15,lei,.18); [raam(kx-9+i*6.2,330,18,3.2,14,dg if L else glass,1,zl) for i in range(6)]; [quad(kx-12.4+i*6.2,kx-11.2+i*6.2,327,330,0,27,zs) for i in range(8)]
for q in range(30): xx=-150+q*10.4; hh=R3.uniform(17,20); quad(xx-5,xx+5,176,190,0,hh,brick); zadel(xx-5,xx+5,176,190,hh,R3.uniform(3,4.6),pan if q%2 else lei,'y')
# ---------- boogbrug links
bx0,bx1=PX(226,122),PX(322,122); by=120; n=20; cx=(bx0+bx1)/2; rr=4.4; pts=[(cx+math.cos(math.pi*i/n)*rr,-.4+math.sin(math.pi*i/n)*rr*.93) for i in range(n+1)]
plaat([(bx0,-1.5)]+[(bx0,ZT+.4),(cx,ZT+1.1),(bx1,ZT+.4)]+[(bx1,-1.5)]+[(x,z) for x,z in pts],by-1.5,9,mst,'brug'); obj('rand',[(bx0,by-1.75,ZT+.3),(cx,by-1.75,ZT+1.0),(bx1,by-1.75,ZT+.3),(bx1,by-1.75,ZT+.75),(cx,by-1.75,ZT+1.45),(bx0,by-1.75,ZT+.75)],[(0,1,4,5),(1,2,3,4)],stone); [raam(x,by-1.52,z,.1,.1,stone) for x,z in pts]
for px in(232,274,316): lantaarn(px,by,ZT+.7,3.0,170)
# ---------- terrassen, bomen op de werf, lampen, boten
for i,px in enumerate((26,58,92,128,160,352,388,424,460,498,640,676,712,748,860,900,940)): parasol(px,y0-3.2-(i%2)*1.4,ZW,(0xc8372c,0xf2ead8,0x2f6a4a,0xe8a52e)[i//3%4]); x=PX(px,y0-3.5); quad(x-.45,x+.45,y0-3.9,y0-3.1,ZW+.72,ZW+.78,white); [quad(x+s*.85-.2,x+s*.85+.2,y0-3.7,y0-3.3,ZW,ZW+.48,mat('stoel',0x3a2e26,.7)) for s in(-1,1)]; bol((x,y0-3.5,ZW+.95),.09,emis('kaars',0xffc070,26*L) if L else white,6)
for k,px in enumerate((12,196,340,530,600,786,830,990)): boom(px,y0-2.0,R.uniform(1.0,1.25),ZW)
for px in(75,180,405,555,690,800,925): lantaarn(px,y0+1.2,ZT,3.6,170); 
for px in(110,300,480,730,880): lantaarn(px,y0-6.6,ZW,2.7,90)
dek=snowcap(mat('dek',0x7a5a3c,.7,scale=3,noise_amt=.3),.5)
xb=PX(420,115); romp(xb,115.4,15,3.4,.7,mat('romp1',0xf0ece0,.4,noise_amt=.06),dek); quad(xb-5.4,xb+4.4,114.4,116.6,.7,1.9,lit('rond',0xffc070,.55,0x35506a)); quad(xb-5.7,xb+4.8,114.2,116.8,1.9,2.05,white)      # rondvaartboot
for px,c,ln in((60,0x7a2f28,5.6),(560,0x2f5d7a,5.2),(690,0x2c4a3a,5.8),(842,0xb8b0a0,6.4)): romp(PX(px,117),117.4,ln,1.9,.55,mat('sl%d'%px,c,.4,noise_amt=.1),dek)
