# Eindhoven: het Evoluon aan het water, de Lichttoren, de Witte Dame, de Blob, de torens en 's avonds gekleurd licht
y0=140.0; R3=random.Random(35); grond(y0+3,1.4,grass); obj('oever',[(-300,y0-.5,-.6),(300,y0-.5,-.6),(300,y0+4,1.42),(-300,y0+4,1.42)],[(0,1,2,3)],grass); ZS=1.4; wt=witst
# ---------- Evoluon: de vliegende schotel op twaalf schuine poten
ey=196.0; ex=PX(540,ey); bt=snowcap(mat('evo',0xd3d6d6,.55,scale=.5,noise_amt=.08),.62); R0=19.0; zc=12.5; gl_=lit('evoglas',0xffd9a0,1.0,0x2c4258)
lathe([(4.6,ZS),(4.4,zc-5)],lit('kern',0xffd0a0,.8,0x51636e),(ex,ey,0),32); lathe([(R0*.36,zc-5.6),(R0*.80,zc-2.6),(R0*.985,zc-.8),(R0,zc-.3)],bt,(ex,ey,0),72)
lathe([(R0*.995,zc-.3),(R0*.995,zc+.55)],gl_,(ex,ey,0),72); lathe([(R0*1.005,zc+.55),(R0*.95,zc+1.5),(R0*.74,zc+3.8),(R0*.45,zc+5.7),(R0*.2,zc+6.6),(.2,zc+6.8)],bt,(ex,ey,0),72)
for q,k in((.86,2.55),(.62,4.75),(.38,6.02)): lathe([(R0*q+.08,zc+k-.10),(R0*q-.25,zc+k+.24)],lit('evolijn',0xffffff,.45,0x8a9298),(ex,ey,0),72)
for i in range(12):
    a=2*math.pi*(i+.5)/12; c,s=math.cos(a),math.sin(a)
    for d in(-.13,.13): staaf((ex+math.cos(a)*7.2,ey+math.sin(a)*7.2,ZS-.4),(ex+math.cos(a+d)*R0*.72,ey+math.sin(a+d)*R0*.72,zc-2.9),.30,bt,1,.8)
if L:
    for i,(a,c) in enumerate(((-.9,(.95,.25,.65)),(-.35,(.30,.45,1)),(.35,(.25,.85,.95)),(.9,(.75,.35,1)))): licht((ex+math.sin(a)*24,ey-20*math.cos(a),1.8),4200,c,1.5)
# ---------- Lichttoren: wit, achthoekig, met de lichtkroon
ly=236.0; lx=PX(352,ly); lm=tower_mat(30,0xe2ddd0,0x33465a,1.5,2.5,.42,0xffd9a0); Z=lambda py:H(py,ly); lathe([(7.0,0),(7.0,Z(274))],lm,(lx,ly,0),7,False); lathe([(7.4,Z(274)),(7.4,Z(272))],wt,(lx,ly,0),7,False); lathe([(5.6,Z(272)),(5.6,Z(258))],lit('kroon',0xfff2d0,2.6,0x9fb6c4),(lx,ly,0),7,False); lathe([(6.0,Z(258)),(6.0,Z(256)),(3.4,Z(252)),(.2,Z(251))],wt,(lx,ly,0),7,False); staaf((lx,ly,Z(251)),(lx,ly,Z(230)),.14,ijzer)
quad(lx-34,lx-6,ly+2,ly+16,0,Z(318),lm); quad(lx-34.4,lx-5.6,ly+1.6,ly+16,Z(318),Z(316),wt)
# de Witte Dame: het lange witte fabrieksgebouw met de klokkentoren
wy=214.0; X=lambda p:PX(p,wy); wm=tower_mat(31,0xe9e6dc,0x3a4e60,2.1,2.3,.5,0xffd0a0); quad(X(70),X(232),wy,wy+14,0,H(326,wy),wm); quad(X(69),X(233),wy-.4,wy+14,H(326,wy),H(323.5,wy),wt); quad(X(132),X(158),wy-1.4,wy+10,0,H(286,wy),wm); quad(X(131),X(159),wy-1.8,wy+10,H(286,wy),H(283,wy),wt); wijzer(X(145),wy-1.9,H(297,wy),1.5,1.1)
# de Blob: groen glas, bol
bx,bY=PX(420,206),206.0; bm=tower_mat(32,0xaec9c0,0x3f6a66,1.0,1.0,.55,0xd8ffe8); lathe([(6.2,ZS),(7.8,ZS+3),(7.6,ZS+6.5),(6.0,ZS+9.8),(3.4,ZS+11.6),(.2,ZS+12.2)],bm,(bx,bY,0),36)
# torens
tm=[tower_mat(33+i,a,b,c,d,.42,e) for i,(a,b,c,d,e) in enumerate(((0x5b4a42,0x2a3a48,1.3,2.0,0xffc98a),(0x8a9aa6,0x34506a,1.5,2.0,0xfff0d0),(0x343a42,0x26384a,1.2,1.9,0xffc080),(0xb7a48c,0x2f4254,1.6,2.1,0xffd8a0)))]
for px,w_,top,y,m in((26,38,330,250,3),(268,30,272,300,2),(306,24,246,310,1),(640,20,214,300,2),(664,26,268,280,0),(700,38,300,250,3),(748,30,238,300,1),(790,40,296,250,0),(842,30,262,300,2),(890,42,310,240,3),(944,34,286,290,1),(996,40,320,240,0)): a,b=PX(px-w_/2,y),PX(px+w_/2,y); quad(a,b,y,y+13,0,H(top,y),tm[m],'tor'); quad(a-.2,b+.2,y-.2,y+13,H(top,y),H(top,y)+.6,beton)
a,b=PX(636,298),PX(646,298); obj('punt',[(PX(630,300),300,H(214,300)),(PX(650,300),300,H(214,300)),(PX(650,300),313,H(214,300)),(PX(630,300),313,H(214,300)),(PX(646,300),306,H(178,300))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],tm[2])
for k in range(50): px=-10+k*21; y=R3.uniform(262,330); quad(PX(px-10,y),PX(px+10,y),y,y+10,0,H(R3.uniform(356,376),y),tm[k%4])
# park: bomen, paden met lampen, fietsbrug-ring in de lucht (Hovenring)
for k in range(70):
    px=R3.uniform(-10,1034); y=R3.uniform(150,186)
    if 440<px<645 and y<200: continue
    boom(px,y,R3.uniform(.7,1.15),ZS)
for px in(24,96,190,290,410,470,612,690,790,880,980): boom(px,y0+4,R3.uniform(.5,.75),ZS)
for px in range(20,1020,62): lantaarn(px,y0+2.6,ZS,3.0,90,0xfff0d0)
for k,(px,c) in enumerate(((240,0xff3a7a),(410,0x3a7aff),(700,0x9a4aff),(840,0x2ad8c0))): (licht((PX(px,148),148,1.8),6000,[q for q in lin(c)[:3]],1) if L else None)
