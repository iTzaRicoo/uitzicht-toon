# Den Haag: de Hofvijver met Mauritshuis, Torentje, Binnenhof en Ridderzaal, daarachter de torens van de ministeries
y0=128.0; R3=random.Random(5); hs=mat('hofsteen',0x7a4a38,.9,scale=1.3,noise_amt=.28); zd=snowcap(mat('zand',0xd2c19a,.8,scale=1,noise_amt=.14),.6); lk=mat('luik',0x9c2f2a,.5,noise_amt=.06); wr=white
quad(-200,200,y0,y0+1,-1.5,ZS+1.0,mat('vijvermuur',0x6f5a4c,.92,scale=1.2,noise_amt=.35,bump=.25)); quad(-200,200,y0-.15,y0+.6,ZS+1.0,ZS+1.2,stone); ZS=ZS+1.2; grond(y0+.6,ZS)
def ramen(x0,x1,y,z0,nx,nz,dx,dz,ww,wh,luik=0,kans=.6,boog=0):
    for j in range(nz):
        for i in range(nx): cx=x0+(i+.5)*(x1-x0)/nx; cz=z0+j*dz; raam(cx,y,cz,ww,wh,R3.choice(glows) if L and R3.random()<kans else glass,boog,wr); staaf((cx,y-.1,cz-wh/2),(cx,y-.1,cz+wh/2),.03,wr); (([quad(cx+s*(ww/2+.34)-.25,cx+s*(ww/2+.34)+.25,y-.12,y-.02,cz-wh/2,cz+wh/2,lk) for s in(-1,1)]) if luik else None)
def vleugel(px0,px1,y,h,rh,m,dak,nx,nz,luik=1,as_='x',d=9):
    x0,x1=PX(px0,y),PX(px1,y); quad(x0,x1,y,y+d,0,ZS+h,m); quad(x0-.2,x1+.2,y-.25,y+d,ZS+h-.2,ZS+h+.15,wr); schild(x0-.3,x1+.3,y-.3,y+d,ZS+h+.15,rh,dak,.12); ramen(x0,x1,y,ZS+1.9,nx,nz,0,2.9,.95,1.65,luik)
    for k in range(max(1,nx//4)): cx=x0+(k+.6)*(x1-x0)/max(1,nx//4); quad(cx-.35,cx+.35,y+d*.35,y+d*.45,ZS+h,ZS+h+rh+1.2,brick); quad(cx-1.0+2.2,cx+.2+2.2,y+.4,y+2.2,ZS+h+.2,ZS+h+1.7,wr); raam(cx+1.8,y+.38,ZS+h+.95,.6,.9,R3.choice(glows) if L else glass)
vleugel(-20,96,136,8.4,3.6,hs,lei,13,3); vleugel(98,214,134.5,7.4,3.8,mat('hof2',0x8a5c44,.9,scale=1.3,noise_amt=.25),lei,12,2); vleugel(216,300,137,9.6,3.8,mat('hof3',0xc8b48e,.85,scale=1,noise_amt=.15),lei,9,3,0); vleugel(302,404,134,7.6,4.0,hs,lei,11,2); vleugel(406,470,135.5,8.6,3.6,mat('hof4',0x7e5442,.9,scale=1.2,noise_amt=.25),lei,7,3)
# Ridderzaal: de gotische kap met twee torentjes, achter de vleugels
ry=176.0; rx=PX(436,ry); rw=8.2; rt=ZS+13; quad(rx-rw,rx+rw,ry,ry+26,0,rt,hs); plaat([(rx-rw,rt),(rx+rw,rt),(rx,rt+13.5)],ry,.8,hs); zadel(rx-rw-.3,rx+rw+.3,ry+.5,ry+26,rt,13.5,lei,'y')
lathe([(2.7,rt+4.4),(2.7,rt+4.4)],white,(rx,ry-.1,0)); n=28; obj('roos',[(rx+math.cos(2*math.pi*i/n)*2.3,ry-.12,rt+5.6+math.sin(2*math.pi*i/n)*2.3) for i in range(n)],[tuple(range(n))],emis('roosl',0xffb050,1.5*L) if L else glass)
for s in(-1,1): lathe([(1.55,0),(1.55,rt+5.5),(1.95,rt+5.8),(1.95,rt+6.4)],hs,(rx+s*(rw+.4),ry-.4,0),8,False); lathe([(2.1,rt+6.4),(.05,rt+15)],lei,(rx+s*(rw+.4),ry-.4,0),8,False)
for s in(-1,1): licht((rx+s*7,ry-7,ZS+9),9000,(1,.76,.46),1)
# het Torentje
tx,ty=PX(498,129),130.5; lathe([(3.0,0),(3.0,ZS+6.4)],hs,(tx,ty,0),8,False); lathe([(3.35,ZS+6.3),(3.35,ZS+6.6)],white,(tx,ty,0),8,False); lathe([(3.45,ZS+6.6),(2.6,ZS+8.1),(.06,ZS+13.6)],lei,(tx,ty,0),8,False); bol((tx,ty,ZS+13.8),.22,mat('goud',0xd8a83a,.3),8)
for q in(-.95,.95): raam(tx+q*.0+(q*.62),ty-2.86,ZS+2.3,.75,1.6,glows[2] if L else glass,0,wr); raam(tx+q*.62,ty-2.86,ZS+4.9,.75,1.4,glows[1] if L else glass,0,wr)
# Mauritshuis: geel zandsteen, pilasters, fronton, schilddak
my=133.0; mx=PX(582,my); mw=6.9; mh=9.0; quad(mx-mw,mx+mw,my,my+13,0,ZS+mh,hs); ramen(mx-mw+.6,mx+mw-.6,my,ZS+2.4,7,2,0,3.9,1.05,2.3,0,.8)
for i in range(8): cx=mx-mw+.28+i*(2*mw-.56)/7; quad(cx-.27,cx+.27,my-.32,my,ZS+.7,ZS+mh-.5,zd)
for z0,z1,e in((0,ZS+.8,.25),(ZS+mh-.7,ZS+mh+.25,.55),(ZS+4.3,ZS+4.6,.2)): quad(mx-mw-e,mx+mw+e,my-e-.1,my+13+e,z0,z1,zd)
plaat([(mx-2.8,ZS+mh+.2),(mx+2.8,ZS+mh+.2),(mx,ZS+mh+2.0)],my-.45,1.0,zd); schild(mx-mw-.6,mx+mw+.6,my-.6,my+13.6,ZS+mh+.25,4.2,lei,.32); [quad(mx+s*3-.4,mx+s*3+.4,my+5.5,my+6.5,ZS+mh+2,ZS+mh+6,zd) for s in(-1,1)]
for s in(-1,1): licht((mx+s*5,my-9,ZS+2),2600,(1,.80,.52),1)
vleugel(652,760,136,8.0,3.6,mat('hof5',0x6d4030,.9,scale=1.3,noise_amt=.28),lei,11,3,0); vleugel(762,850,134,9.6,3.4,mat('hof6',0xd9d2c0,.8,noise_amt=.1),lei,9,3,0); vleugel(852,1050,136,8.6,3.8,hs,lei,17,3)
# ---------- de torens erachter
yb=330.0; g1=tower_mat(30,0x9fb0ba,0x2f4a60,1.4,1.9,.40,0xffe0b0); g2=tower_mat(31,0x7a4434,0x26323e,1.7,2.3,.36,0xffc98a); g3=tower_mat(32,0xd8dcdc,0x34506a,1.3,2.0,.38,0xfff0d0); g4=tower_mat(33,0x4a525c,0x26384a,1.5,2.0,.42,0xffc080)
def tor(px,w_,top,y,m,d=16): x0,x1=PX(px-w_/2,y),PX(px+w_/2,y); quad(x0,x1,y,y+d,0,H(top,y),m,'tor'); return x0,x1,H(top,y)
x0,x1,h=tor(640,46,216,yb,g1); obj('hof',[(x0,yb,h),(x1,yb,h),(x1,yb+16,h),(x0,yb+16,h),(x1,yb,h+15),(x1,yb+16,h+15)],[(0,1,4),(1,2,5,4),(3,0,4,5),(2,3,5)],g1)      # Hoftoren met schuin dak
for px in(520,560):       # Castalia: rode torens met puntdak
    x0,x1,h=tor(px,34,268,yb-10,g2); zadel(x0-.2,x1+.2,yb-10.2,yb+6.2,h,14,snowcap(mat('cast',0x8a4a38,.7),.4),'y')
x0,x1,h=tor(318,42,238,yb+20,g4); x0,x1,h=tor(366,42,226,yb+30,g3); tor(262,34,300,yb,g2); tor(206,40,286,yb+40,g3); tor(150,30,322,yb,g1); tor(96,40,300,yb+20,g4); tor(40,34,318,yb,g2); tor(700,34,280,yb+30,g4); tor(744,40,246,yb+10,g3); tor(800,34,292,yb,g1); tor(856,44,262,yb+30,g2); tor(916,36,300,yb,g4); tor(972,40,276,yb+20,g1)
for q in range(40): xx=-170+q*9; hh=R3.uniform(13,16.5); quad(xx-4.6,xx+4.6,200,214,0,hh,brick); zadel(xx-4.6,xx+4.6,200,214,hh,R3.uniform(3,5),pan if q%3 else lei,'y')
# eilandje met boom, fontein, bomen en lantaarns
ix,iy=PX(330,108),108.0; lathe([(5.2,-.6),(4.9,.35),(4.0,.62),(0.1,.75)],grass,(ix,iy,0),24); [boom(330+q,iy+R3.uniform(-1.5,1.5),R3.uniform(.42,.62),.55) for q in(-22,4,24)]
fx,fy=PX(552,104),104.0; fw=emis('fontein',0xe8f2ff,.5+.4*L); fr=random.Random(3)
for k in range(150): a=fr.uniform(0,6.28); t=fr.random(); q=fr.uniform(.05,1.9); bol((fx+math.cos(a)*q*t,fy+math.sin(a)*q*t,7.4*(t*2.2-t*t*2.2)*fr.uniform(.8,1)+.1 if t<1 else 0),.035+.05*t,fw,5)
lathe([(.10,0),(.04,3.7)],fw,(fx,fy,0),6)
for k,px in enumerate((8,120,300,470,650,760,870,1010)): boom(px,y0+2.2,R.uniform(.7,.95),ZS)
for px in range(30,1020,76): lantaarn(px,y0+.9,ZS,3.4,150)
