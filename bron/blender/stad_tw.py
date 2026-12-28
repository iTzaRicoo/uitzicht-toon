# Twente: Kasteel Twickel aan het water, Saksische boerderijen, de watermolen, de Plechelmus van Oldenzaal en de textielstad in de verte
exec(open('/w/bl/stadslib.py').read().split('leaf=snowcap(')[0].split('ZS=1.75\n')[0]); PXY=lambda px,y:(px-512)/996*y
LB=open('/w/bl/stadslib.py').read(); exec('def lit('+LB.split('def lit(')[1].split('leaf=snowcap(')[0]); 
def lathe(pr,m,loc,n=28,smooth=True):
    v=[];f=[]
    for r_,z in pr: v+=[(math.cos(2*math.pi*(i+.5)/n)*r_,math.sin(2*math.pi*(i+.5)/n)*r_,z) for i in range(n)]
    for j in range(len(pr)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('l',v,f,m,loc,0,smooth)
glows=[emis('gl%d'%i,c,s*A.get('glow',2.6)*L) for i,(c,s) in enumerate(((0xff8a2c,.42),(0xffa040,.30),(0xff9634,.55),(0xffb060,.20)))]; R3=random.Random(77); ijzer=mat('ijzer',0x1c2422,.5,noise_amt=.1); stone=snowcap(mat('hardsteen',0xa49c8c,.8,scale=2,noise_amt=.2),.5); lei=snowcap(mat('leib',0x3b4147,.6,scale=2.4,noise_amt=.3,bump=.2),.3); pan=red; zd=snowcap(mat('zand',0xd9caa6,.8,scale=1,noise_amt=.12),.6); wt=white
# ---------- Kasteel Twickel
cy=139.0; cx=PXY(505,cy); z0=1.55; ks=mat('twickel',0x8a4a36,.9,scale=1.1,noise_amt=.24); kr=snowcap(mat('twdak',0x4a4f57,.6,scale=2.2,noise_amt=.25,bump=.15),.3)
def rij(x0,x1,y,zs,n,ww,wh,k=.62):
    for z in zs:
        for i in range(n):
            x=x0+(i+.5)*(x1-x0)/n; raam(x,y,z,ww,wh,R3.choice(glows) if L and R3.random()<k else glass,0,wt); staaf((x,y-.1,z-wh/2),(x,y-.1,z+wh/2),.035,wt); staaf((x-ww/2,y-.1,z+wh*.14),(x+ww/2,y-.1,z+wh*.14),.035,wt); quad(x-ww/2-.2,x+ww/2+.2,y-.14,y,z-wh/2-.26,z-wh/2-.12,zd)
quad(cx-15.5,cx+15.5,126.2,cy+12,-1.4,z0,mat('gracht',0x6b4a3c,.92,scale=1.2,noise_amt=.3,bump=.2)); quad(cx-15.7,cx+15.7,126.0,cy+12,z0,z0+.22,stone)      # het kasteeleiland met zijn muur
w_=11.2; h=8.6; quad(cx-w_,cx+w_,cy,cy+9,z0,z0+h,ks); quad(cx-w_-.25,cx+w_+.25,cy-.3,cy+9.3,z0+h-.35,z0+h+.12,zd); quad(cx-w_-.1,cx+w_+.1,cy-.12,cy+9,z0+4.3,z0+4.55,zd); schild(cx-w_-.4,cx+w_+.4,cy-.4,cy+9.4,z0+h+.1,5.2,kr,.22)
rij(cx-w_+.4,cx-2.3,cy,(z0+2.6,z0+6.5),4,1.0,1.9); rij(cx+2.3,cx+w_-.4,cy,(z0+2.6,z0+6.5),4,1.0,1.9)
for q in(-7,-2.6,2.6,7): quad(cx+q-.55,cx+q+.55,cy+3.6,cy+4.7,z0+h+2.5,z0+h+7.4,ks); quad(cx+q-.7,cx+q+.7,cy+3.45,cy+4.85,z0+h+7.2,z0+h+7.5,zd)
for q in(-8.6,-5.4,5.4,8.6): quad(cx+q-.7,cx+q+.7,cy+.2,cy+2.4,z0+h,z0+h+2.1,zd); raam(cx+q,cy+.18,z0+h+1.15,.8,1.2,R3.choice(glows) if L else glass,0,wt); zadel(cx+q-.9,cx+q+.9,cy,cy+2.4,z0+h+2.1,.9,kr,'y')
# het beroemde zandstenen middenrisaliet met de poort
quad(cx-2.1,cx+2.1,cy-.8,cy+1,z0,z0+h+1.0,zd); [quad(cx+s*1.85-.2,cx+s*1.85+.2,cy-1.05,cy-.7,z0,z0+h+.7,stone) for s in(-1,1)]; quad(cx-2.4,cx+2.4,cy-1.0,cy+1,z0+h+.8,z0+h+1.15,stone)
plaat([(cx-2.1,z0+h+1.1),(cx-1.9,z0+h+2.3),(cx-1.0,z0+h+2.6),(cx-.8,z0+h+3.7),(cx,z0+h+4.4),(cx+.8,z0+h+3.7),(cx+1.0,z0+h+2.6),(cx+1.9,z0+h+2.3),(cx+2.1,z0+h+1.1)],cy-.7,.7,zd); raam(cx,cy-.82,z0+1.9,1.5,2.6,emis('poort',0xffb050,1.4*L) if L else green,.8,stone); raam(cx,cy-.82,z0+6.3,1.3,2.1,glows[2] if L else glass,0,wt); raam(cx,cy-.72,z0+h+2.7,.7,.8,glows[1] if L else glass,.8)
# hoektorens met uivormige spits
for s in(-1,1):
    tx,ty=cx+s*13.1,cy+.6; tw=2.9; th=12.6 if s<0 else 11.4; quad(tx-tw,tx+tw,ty-tw,ty+tw,z0-1,z0+th,ks); quad(tx-tw-.25,tx+tw+.25,ty-tw-.25,ty+tw+.25,z0+th-.3,z0+th+.2,zd); [quad(tx+q*tw-.28,tx+q*tw+.28,ty-tw-.1,ty-tw+.3,z0-1,z0+th-.3,zd) for q in(-1,1)]; rij(tx-tw+.4,tx+tw-.4,ty-tw,(z0+2.6,z0+6.5,z0+9.8 if s<0 else z0+9.4),2,.95,1.7)
    lathe([(tw*1.36,z0+th+.2),(tw*1.05,z0+th+2.2),(tw*1.02,z0+th+3.0),(tw*.62,z0+th+4.4),(.75,z0+th+5.4),(.7,z0+th+6.6)],kr,(tx,ty,0),4,False); lathe([(.95,z0+th+6.6),(1.05,z0+th+7.2),(.5,z0+th+8.0),(.06,z0+th+9.6)],kr,(tx,ty,0),8); bol((tx,ty,z0+th+9.8),.2,mat('goud',0xd8a83a,.3,noise_amt=.02),8)
# de Twentse vlag: rood met het witte steigerende ros
fx,fy=cx-13.1,cy+.6; fz=z0+12.6+9.8; staaf((fx,fy,fz),(fx,fy,fz+6.2),.07,wt); vr=mat('vlag',0xc4161c,.7,noise_amt=.04); vw=mat('ros',0xf4f4f0,.7,noise_amt=.03); n=10
zf=lambda t:math.sin(t*6.0)*.16*t; obj('vlag',[(fx+.05+t*4.6/n,fy-.05+zf(t/n)*2,fz+c+zf(t/n)) for t in range(n+1) for c in(3.0,6.0)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],vr)
HR=[((1.55,3.75),(2.35,4.55),.26),((2.35,4.55),(2.75,5.25),.17),((2.75,5.3),(3.15,5.12),.12),((2.2,4.5),(2.9,4.55),.08),((2.9,4.55),(3.05,4.25),.07),((2.3,4.3),(2.95,4.15),.08),((1.55,3.7),(1.75,3.2),.10),((1.45,3.8),(1.25,3.2),.10),((1.4,3.95),(.85,4.35),.09)]; [staaf((fx+a[0],fy-.28,fz+a[1]),(fx+b[0],fy-.28,fz+b[1]),k,vw) for a,b,k in HR]
for q,e in((-13,2600),(-6,2200),(0,3000),(6,2200),(13,2600)): licht((cx+q,cy-5.4,z0+.7),e,(1,.77,.47),1)
# brug naar de poort
quad(cx-1.6,cx+1.6,118,126.4,.95,1.45,stone); [quad(cx+s*1.6-.12,cx+s*1.6+.12,118,126.4,1.45,2.2,stone) for s in(-1,1)]; [quad(cx-1.6,cx+1.6,y-.35,y+.35,-1.4,.95,ks) for y in(119,122.5)]; [(quad(cx+s*1.6-.25,cx+s*1.6+.25,117.7,118.3,-1.4,2.7,stone),bol((cx+s*1.6,118,2.95),.28,emis('blamp',0xffb868,16*L) if L else stone,8)) for s in(-1,1)]
# ---------- Saksische boerderij: laag, breed, groot pannendak, houten topgevel met witte balken en het gevelteken
hout=mat('eik',0x3a2c22,.9,scale=3,noise_amt=.25); balk=mat('wbalk',0xe8e2d2,.7,noise_amt=.05); leem=mat('leem',0xe2d9c2,.85,scale=1,noise_amt=.1)
def losgat(px,y,b,d,h,rh,rot,sd):
    x=PXY(px,y); z=gz(x,y)-.1; T=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z'); r=random.Random(sd); a=b/2; add=lambda v,f,m:setattr(obj('sb',v,f,m),'matrix_world',T)
    add([(-a,0,0),(a,0,0),(a,d,0),(-a,d,0),(-a,0,h),(a,0,h),(a,d,h),(-a,d,h)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],leem if sd%2 else brick2); k=.72      # wolfseind boven
    add([(-a,-.12,h),(a,-.12,h),(a*(1-k),-.12,h+rh*k),(-a*(1-k),-.12,h+rh*k)],[(0,1,2,3)],hout); add([(-a,d,h),(a,d,h),(0,d,h+rh)],[(0,1,2)],brick2)
    e=.7; add([(-a-e,-.6,h-e*rh/a),(-a-e,d+.5,h-e*rh/a),(0,d-1.2,h+rh),(0,1.5,h+rh),(-a*(1-k),-.6,h+rh*k),(a+e,-.6,h-e*rh/a),(a+e,d+.5,h-e*rh/a),(a*(1-k),-.6,h+rh*k)],[(0,4,3,2,1),(5,6,2,3,7),(4,7,3)],red if sd%3 else straw)
    B=lambda x0,z0_,x1,z1,t=.13:add([(x0-t,-.2,z0_),(x0+t,-.2,z0_),(x1+t,-.2,z1),(x1-t,-.2,z1)],[(0,1,2,3)],balk); Hh=lambda x0,x1,z_,t=.13:add([(x0,-.2,z_-t),(x1,-.2,z_-t),(x1,-.2,z_+t),(x0,-.2,z_+t)],[(0,1,2,3)],balk)
    Hh(-a,a,h); Hh(-a*.62,a*.62,h+rh*.38); [B(q*a,0,q*a,h) for q in(-.97,-.62,-.31,.31,.62,.97)]; Hh(-a,a,h*.5,.09); [B(q*a*.9,h,q*a*.62,h+rh*.38,.09) for q in(-.8,-.4,.4,.8)]
    add([(-a*.27,-.22,0),(a*.27,-.22,0),(a*.27,-.22,h*.92),(-a*.27,-.22,h*.92)],[(0,1,2,3)],glows[0] if L and sd%2 else green); add([(-.04,-.25,0),(.04,-.25,0),(.04,-.25,h*.92),(-.04,-.25,h*.92)],[(0,1,2,3)],balk)
    for q in(-.8,-.46,.46,.8): add([(q*a-.42,-.23,h*.52),(q*a+.42,-.23,h*.52),(q*a+.42,-.23,h*.88),(q*a-.42,-.23,h*.88)],[(0,1,2,3)],r.choice(glows) if L and r.random()<.75 else glass)
    add([(-.45,-.24,h+rh*.48),(.45,-.24,h+rh*.48),(.45,-.24,h+rh*.62),(-.45,-.24,h+rh*.62)],[(0,1,2,3)],glows[1] if L else glass); gz_=h+rh*k; add([(-.09,-.62,gz_),(.09,-.62,gz_),(.09,-.62,gz_+2.0),(-.09,-.62,gz_+2.0)],[(0,1,2,3)],balk); add([(-.6,-.63,gz_+1.25),(.6,-.63,gz_+1.25),(.6,-.63,gz_+1.43),(-.6,-.63,gz_+1.43)],[(0,1,2,3)],balk)
    add([(x_+i*.45,d*.6+j*.45,q) for x_ in(0,) for q in(h+rh-.8,h+rh+1.1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],brick)
losgat(132,150,14.5,20,3.4,7.6,.16,1); losgat(236,146,12,18,3.2,6.6,-.10,2); losgat(66,176,14,18,3.3,7.2,-.2,5); losgat(842,196,14,18,3.3,7.2,.2,3); losgat(944,176,13,18,3.2,6.9,-.15,7)
# de put en de wagen op het erf
wx,wy=PXY(184,137),137.0; zz=gz(wx,wy); lathe([(1.0,zz-.2),(1.0,zz+.95)],stone,(wx,wy,0),14); staaf((wx+2.2,wy,zz),(wx+2.2,wy,zz+3.6),.12,hout); staaf((wx+4.6,wy,zz+2.5),(wx-.1,wy,zz+4.9),.10,hout); staaf((wx,wy,zz+4.8),(wx,wy,zz+1.4),.02,ijzer)
# ---------- watermolen met het grote rad en de stuw
my=133.0; mx=PXY(351,my); mz=.9; quad(mx-4.4,mx+4.4,my,my+8,-1.2,mz+5.0,brick2); quad(mx-4.5,mx+4.5,my-.1,my+.1,mz+3.2,mz+5.0,leem); [quad(mx+q*4.4-.13,mx+q*4.4+.13,my-.2,my,mz+3.1,mz+5.0,hout) for q in(-1,-.5,0,.5,1)]; quad(mx-4.5,mx+4.5,my-.2,my,mz+3.0,mz+3.25,hout); zadel(mx-4.9,mx+4.9,my-.6,my+8.6,mz+4.9,4.4,red); [raam(mx+q,my-.1,mz+z,.9,1.1,glows[k%3] if L else glass,0,wt) for k,(q,z) in enumerate(((-2.6,1.7),(0,1.7),(2.6,1.7),(-1.4,4.1),(1.4,4.1)))]
rx,ry_=mx-5.5,my-.6; rr=2.7; rz=1.5
for yy in(ry_-.55,ry_+.55):
    n=24; [staaf((rx+math.cos(2*math.pi*i/n)*rr,yy,rz+math.sin(2*math.pi*i/n)*rr),(rx+math.cos(2*math.pi*(i+1)/n)*rr,yy,rz+math.sin(2*math.pi*(i+1)/n)*rr),.12,hout) for i in range(n)]; [staaf((rx,yy,rz),(rx+math.cos(2*math.pi*i/8+.2)*rr,yy,rz+math.sin(2*math.pi*i/8+.2)*rr),.08,hout) for i in range(8)]
for i in range(16): a=2*math.pi*i/16; c,s=math.cos(a),math.sin(a); obj('sch',[(rx+c*(rr-.35),ry_-.6,rz+s*(rr-.35)),(rx+c*(rr+.2),ry_-.6,rz+s*(rr+.2)),(rx+c*(rr+.2),ry_+.6,rz+s*(rr+.2)),(rx+c*(rr-.35),ry_+.6,rz+s*(rr-.35))],[(0,1,2,3)],hout)
quad(rx-9,rx-2.7,my+.6,my+1.2,-1,1.9,hout); sw=emis('schuim',0xdfeaf4,.22+.3*L); [bol((rx-2.8-R3.uniform(0,6),my+.2+R3.uniform(-.6,.4),R3.uniform(0,.35)),R3.uniform(.10,.28),sw,6) for k in range(60)]
# ---------- Plechelmusbasiliek van Oldenzaal: zware romaanse toren met laag tentdak
py_=214.0; px_=PXY(646,py_); pz=gz(px_,py_)-1; bt=mat('bentheimer',0xb7a68a,.9,scale=.8,noise_amt=.22,bump=.1); pw=5.8; quad(px_-pw,px_+pw,py_-pw,py_+pw,pz,pz+33,bt); [quad(px_-pw-.2,px_+pw+.2,py_-pw-.25,py_+pw,pz+q,pz+q+.5,zd) for q in(11,21,32.6)]; lathe([(pw*1.5,pz+33),(.3,pz+41)],kr,(px_,py_,0),4,False); staaf((px_,py_,pz+41),(px_,py_,pz+44),.1,ijzer)
for z_,k in((26.4,3),(15.6,2)): [raam(px_-pw*.66+(i+.5)*pw*1.32/k,py_-pw-.02,pz+z_,pw*1.32/k*.55,4.2,lit('plech',0xffa94e,.9) if L else glass,1,zd) for i in range(k)]
wijzer(px_,py_-pw-.2,pz+30.4,1.5,1.0); quad(px_+pw,px_+pw+22,py_-5,py_+6,pz,pz+13,bt); zadel(px_+pw,px_+pw+22.6,py_-5.5,py_+6.5,pz+13,6,kr); [raam(px_+pw+3+i*4.4,py_-5.05,pz+7.6,1.5,4,glows[1] if L else glass,1,zd) for i in range(5)]
for a in(-6,8): licht((px_+a,py_-20,pz+4),9000,(1,.76,.46),2)
# textielstad in de verte: schoorstenen en een fabriek met zaagtanddaken
fy=330.0; X=lambda p:PXY(p,fy); fz=gz(X(770),fy)-1; fb=mat('fabriek',0x7a4233,.9,scale=1,noise_amt=.22); quad(X(716),X(826),fy,fy+20,fz,fz+11,fb); [obj('zt',[(X(716+i*11),fy-.1,fz+11),(X(727+i*11),fy-.1,fz+11),(X(716+i*11),fy-.1,fz+15),(X(716+i*11),fy+20,fz+11),(X(727+i*11),fy+20,fz+11),(X(716+i*11),fy+20,fz+15)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],kr) for i in range(10)]; [raam(X(722+i*8.2),fy-.05,fz+5.6,1.6,4.6,glows[i%4] if L else glass,0,wt) for i in range(13)]
for p,hh in((738,42),(806,36)): lathe([(2.3,fz),(1.3,fz+hh),(1.55,fz+hh+.3),(1.5,fz+hh+1.6)],fb,(X(p),fy+12,0),18)
# paarden en koeien in de wei: Twentse Landgans hoort er ook bij
def paard(px,y,c,k=1,li=1):
    x=PXY(px,y); z=gz(x,y); m=mat('pd%d'%c,c,.7,noise_amt=.1); mm=mat('pm',0x2a1f18,.8); q=lambda a,b:(x+li*a*k,y,z+b*k); staaf(q(-.8,1.35),q(.7,1.4),.36*k,m); staaf(q(.7,1.5),q(1.2,2.2),.20*k,m); staaf(q(1.2,2.25),q(1.75,1.95),.13*k,m); staaf(q(.62,1.75),q(1.12,2.42),.07*k,mm); staaf(q(-1.1,1.6),q(-1.35,.7),.07*k,mm); [staaf(q(a,1.15),q(a+d,0),.09*k,m) for a,d in((-.75,-.06),(-.55,.1),(.5,.05),(.68,-.08))]
for px,y,c,li in((104,137,0x6b3f26,1),(120,139,0xd8d2c6,-1),(212,136,0x8a5a34,1),(716,141,0xd8d2c6,-1),(742,144,0x6b3f26,-1),(772,140,0x3a2a22,1)): paard(px,y,c,1.15,li)
hk=mat('hek',0x8a7a64,.9,noise_amt=.2)
for a,b in((84,136),(196,262),(694,800)):
    P=[PXY(a+i*(b-a)/8,133.5) for i in range(9)]; [quad(x-.08,x+.08,133.4,133.6,gz(x,133.5)-.2,gz(x,133.5)+1.35,hk) for x in P]; [staaf((P[i],133.5,gz(P[i],133.5)+q),(P[i+1],133.5,gz(P[i+1],133.5)+q),.05,hk) for i in range(8) for q in(.6,1.1)]
# oude eiken bij kasteel en erven
for px,y,s in((404,150,2.0),(424,168,2.1),(600,152,1.9),(622,166,2.1),(196,160,1.8),(98,165,1.9),(306,158,1.9),(16,146,1.7),(700,152,1.7),(860,158,1.7),(1000,150,1.8)): put(R.choice(decid),PXY(px,y),y,s)
for px,yy in((226,134),(320,133),(664,136),(900,140)):
    xx=PXY(px,yy); zz=gz(xx,yy); staaf((xx,yy,zz),(xx,yy,zz+3.4),.06,ijzer); bol((xx,yy,zz+3.55),.2,emis('lamp',0xffb060,20*L) if L else white,8); licht((xx,yy-.5,zz+3.3),420)
# roeiboot
