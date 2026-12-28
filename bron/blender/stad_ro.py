# Rotterdam: Erasmusbrug, Euromast, De Rotterdam, kubuswoningen, Markthal, De Hef en de koopgoot
FS=182.0; ZS=2.2; staal=mat('staal',0xbfd2de,.35,noise_amt=.05); wt=witst
obj('kade',[(-260,FS,-1.5),(260,FS,-1.5),(260,FS,ZS),(-260,FS,ZS)],[(0,1,2,3)],beton); grond(FS,ZS)
r=random.Random(12)
def toren(px,wpx,y,top,mi,d=12,step=None,mast=0,m=None):
    x0,x1=PX(px-wpx/2,y),PX(px+wpx/2,y); h=H(top,y); quad(x0,x1,y,y+d,0,h,m or TM[mi%14],'tor'); quad(x0-.1,x1+.1,y-.1,y+d+.1,h,h+.5,beton)
    if step: q=(x1-x0)*step[0]; h2=H(step[1],y); quad(x0+q,x1-(0 if step[2] else q),y+1,y+d-1,h,h2,TM[(mi+1)%14],'tor'); quad(x0+q-.1,x1-(0 if step[2] else q)+.1,y+.9,y+d-.9,h2,h2+.4,beton); h=h2
    if mast: quad((x0+x1)/2-.12,(x0+x1)/2+.12,y+4,y+4.24,h,h+mast,wt); bol(((x0+x1)/2,y+4.1,h+mast),.35,emis('rood',0xff2a1a,14*L) if L else wt)
for px,w,y,top,mi,st,ma in((22,46,205,352,0,None,0),(70,40,225,322,4,None,0),(112,34,238,300,2,None,4),(150,44,230,336,1,None,0),(196,38,215,350,6,None,0),(238,36,240,308,3,None,0),(284,36,216,345,5,None,0),(322,34,240,320,7,None,0),(366,40,222,300,8,(.18,282,0),0),(404,34,240,330,3,None,0),
 (712,38,214,306,11,None,0),(748,34,232,270,5,None,4),(786,46,222,248,0,(.3,222,0),7),(832,34,206,318,12,None,0),(866,40,234,270,8,None,0),(906,44,216,292,13,(.2,278,1),0),(948,36,228,316,6,None,0),(984,42,208,304,2,None,0),(1018,40,226,328,1,None,0)): toren(px,w,y,top,mi,step=st,mast=ma)
for k in range(48): px=-10+k*23+r.uniform(-4,4); y=r.uniform(196,204); (None if 440<px<500 else toren(px,r.uniform(20,30),y,r.uniform(372,385),r.randrange(14),d=8))
for k in range(60): px=-20+k*18; y=r.uniform(300,520); toren(px+r.uniform(-6,6),r.uniform(12,24),y,r.uniform(342,376),r.randrange(14),d=14)
# De Rotterdam: drie torens die halverwege verspringen
gl=tower_mat(40,0x9aa7b4,0x3a5670,1.15,1.35,.42,0xffd8a0); y=206
for i,(a,b) in enumerate(((556,578),(580,602),(604,624))): x0,x1=PX(a,y),PX(b,y); s=PX(512+(6,-5,7)[i],y); quad(x0,x1,y,y+12,0,H(330,y),gl,'dr'); q=.5+i*.45; quad(x0+s,x1+s,y-q,y+11,H(330,y),H(268-i*3,y),gl,'dr'); quad(x0+s,x1+s,y-q,y+11,H(268-i*3,y),H(266-i*3,y),beton)
quad(PX(552,y),PX(628,y),y-1,y+13,0,H(378,y),gl,'dr')
# Euromast: slanke betonnen koker, kraaiennest, restaurant en de dunne top
ex,ey=PX(478,240),240.0; bt=snowcap(mat('eurobeton',0xc9ccce,.75,scale=.6,noise_amt=.12),.6); rd=mat('eurorood',0xb8412f,.5,noise_amt=.05)
ze=lambda py:H(py,ey); lathe([(2.5,0),(1.75,8),(1.42,ze(262))],bt,(ex,ey,0),32); lathe([(1.5,ze(300)),(2.35,ze(298)),(2.35,ze(294)),(1.5,ze(292))],lit('nest',0xffc070,1.6),(ex,ey,0),32)
lathe([(1.5,ze(276)),(4.2,ze(268)),(5.5,ze(265.5))],bt,(ex,ey,0),40); lathe([(5.45,ze(265.5)),(5.45,ze(261))],lit('rest',0xffc478,2.6),(ex,ey,0),40); lathe([(5.8,ze(261)),(5.8,ze(259.6)),(5.2,ze(259.4))],bt,(ex,ey,0),40); lathe([(4.7,ze(259.4)),(4.7,ze(255.4))],lit('rest2',0xffd8a0,2.0),(ex,ey,0),40); lathe([(5.0,ze(255.4)),(4.9,ze(254.2)),(1.0,ze(253.6))],bt,(ex,ey,0),40)
lathe([(.95,ze(254)),(.62,ze(170)),(.3,ze(166))],wt,(ex,ey,0),16); quad(ex-.09,ex+.09,ey-.09,ey+.09,ze(166),ze(142),wt)
for q in(248,226,204,182): lathe([(.98,ze(q)),(.98,ze(q-3))],rd,(ex,ey,0),16)
lathe([(1.35,ze(232)),(1.35,ze(228.5))],lit('cabine',0xfff0c8,3),(ex,ey,0),16); bol((ex,ey,ze(142)),.55,emis('top',0xff2a1a,26*L) if L else rd)
# de Hef: twee groene heftorens met de brug omhoog
hef=mat('hef',0x4c7a6c,.5,noise_amt=.1); hy=232
for px in(300,352):
    a=PX(px,hy)
    for s in(-1.1,1.1): quad(a+s-.16,a+s+.16,hy-.2,hy+.2,0,H(296,hy),hef)
    for q in range(9): z0=H(388-q*10.2,hy); staaf((a-1.1,hy,z0),(a+1.1,hy,z0+2.3),.09,hef); staaf((a+1.1,hy,z0),(a-1.1,hy,z0+2.3),.09,hef)
    quad(a-1.9,a+1.9,hy-.8,hy+.8,H(296,hy),H(293,hy),hef)
quad(PX(296,hy),PX(356,hy),hy-.7,hy+.7,H(316,hy),H(312,hy),hef)
# Markthal: de grote hoefijzerboog, met binnenin de bonte hoorn des overvloeds
my=214; mx=PX(128,my); n=22; ro_,ri=11.4,7.9; ZS=6.6; am=tower_mat(41,0xa9a49b,0x3a4a58,1.0,1.1,.3,0xffd0a0)
arc=lambda q,k=1.0:[(mx+math.cos(math.pi*i/n)*q*.95,ZS+math.sin(math.pi*i/n)*q*k+ (1.6 if 0<i<n else 0)) for i in range(n+1)]
O_,I_=arc(ro_,1.05),arc(ri,1.02); obj('mh',[(x,my,z) for x,z in O_]+[(x,my,z) for x,z in I_]+[(x,my+16,z) for x,z in O_],[(i,i+1,n+2+i,n+1+i) for i in range(n)]+[(i+1,i,2*n+2+i,2*n+3+i) for i in range(n)],am)
kl=(0xe8452f,0xf2a51e,0x7ab33a,0xd83a7a,0x3a8ad0,0xf4d03a,0x8a4ab8)
for k in range(150): a=r.uniform(.08,math.pi-.08); q=ri*r.uniform(.2,.97); bol((mx+math.cos(a)*q*.93,my+3+r.uniform(0,2),ZS+1.2+math.sin(a)*q),r.uniform(.25,.6),emis('mk%d'%(k%7),kl[k%7],1.1*L) if L else mat('mk%d'%(k%7),kl[k%7],.5,noise_amt=.1),7)
obj('mw',[(x*.99+mx*.01,my+6,z) for x,z in I_],[tuple(range(n+1))],mat('mw',0x7a5a4a,.8)) ; licht((mx,my+1,ZS+3),5200,(1,.86,.62),1)
# kubuswoningen: gele kubussen op hun punt
kg=snowcap(mat('kubus',0xe9b928,.55,noise_amt=.08),.45); kw=mat('kubwit',0xc9c6bd,.7,noise_amt=.08)
for i in range(7):
    ky=192; kx=PX(236+i*21,ky)-0; s=1.72; c=Vector((kx,ky,ZS+4.7)); M_=Matrix.Rotation(math.atan(math.sqrt(2)),4,Vector((1,0,0)))@Matrix.Rotation(math.pi/4,4,'Z'); vs=[tuple(c+(Matrix.Rotation(.35*(1 if i%2 else -1),4,'Z')@M_)@Vector((a*s,b*s,d*s))) for d in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    obj('kub',vs,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],kg); lathe([(.62,ZS),(.62,ZS+2.4)],kw,(kx,ky,0),6); bol((kx,ky-2.05,ZS+4.5),.42,lit('kr%d'%(i%3),0xffc070,(2.2,1.2,3)[i%3]),6); bol((kx+.95,ky-1.75,ZS+5.3),.3,lit('kr%d'%((i+1)%3),0xffc070,(2.2,1.2,3)[(i+1)%3]),6)
ZS=2.2
# ---------- de Erasmusbrug: de geknikte pyloon met tuien
by=152.0; dz=5.4; x0,x1=PX(318,by),PX(1090,by); quad(x0,x1,by-1.6,by+1.6,dz-.8,dz,staal,'dek'); quad(x0,x1,by-1.75,by-1.6,dz,dz+.55,wt); quad(x0-1.2,x0+1.5,by-2.2,FS+1,-1.5,dz-.1,beton)
bx=PX(622,by); TOPX,TOPZ=bx+7.4,H(178,by); KX,KZ=bx-2.0,H(284,by)
for s in(-1,1): staaf((bx+2.2,by+s*2.6,-1),(KX,by+s*1.2,KZ),.66,wt,1.15,.8); staaf((bx+7.4,by+s*2.6,-1),(KX+.7,by+s*1.1,KZ-.4),.52,wt,1.15,.8)
staaf((KX,by,KZ-.4),(TOPX,by,TOPZ),.86,wt,1.2,.72); quad(bx-1,bx+9,by-4,by+4,-1.5,.9,beton)
for i in range(16):
    t=i/15; a=Vector((KX,by,KZ)).lerp(Vector((TOPX,by,TOPZ)),.14+.82*t); e=PX(578-t*236,by); [staaf((a.x,by+s*.2,a.z),(e,by+s*1.3,dz),.05,wt) for s in(-1,1)]
for i in range(3): a=Vector((KX,by,KZ)).lerp(Vector((TOPX,by,TOPZ)),.70+.13*i); staaf((a.x,by,a.z),(PX(792+i*16,by),by,dz),.12,wt)
for px in(368,880,1030): xx=PX(px,by); quad(xx-.9,xx+.9,by-1.3,by+1.3,-1.5,dz-.7,beton)
for k in range(28): xx=x0+k*(x1-x0)/27; quad(xx-.05,xx+.05,by-1.62,by-1.52,dz,dz+2.3,donker); bol((xx,by-1.6,dz+2.35),.17,emis('lb',0xffd9a0,16*L) if L else wt,8)
for loc,en,c in(((bx-3,by-7,2.0),8300,(.80,.90,1)),((bx+10,by-6,2.0),5800,(.80,.90,1)),((bx+2,by-9,26),9000,(.82,.92,1))): licht(loc,en,c,.8)
for k in range(5): cx=x0+6+k*17.7; quad(cx-1.5,cx+1.5,by-.9,by+.1,dz+.1,dz+1.5,mat('au%d'%k,(0xb03a2e,0xd9d9d9,0x2f5d8a,0x23282f,0xc9a23a)[k],.3)); (quad(cx-1.62,cx-1.5,by-.8,by-.1,dz+.6,dz+.85,emis('kl',0xfff2d0,10*L)) if L else None)
# ---------- de koopgoot: winkels onder straatniveau, met de gewelfde luifel, trappen en vlaggen
ky=146.0; a0,a1=PX(-30,ky),PX(306,ky); lo=.85; hi=lo+4.6; teg=snowcap(mat('tegel',0xb7ab98,.6,scale=3,noise_amt=.12),.55); br=mat('brons',0x9a7a4e,.4,noise_amt=.1)
quad(a0,a1,ky-9,ky+2,-1.5,lo,teg); quad(a0,a1,ky-9.12,ky-9,-1.5,lo+.12,stone); quad(a0,a1,ky+2,ky+3,lo,hi,mat('gootmuur',0x8f8579,.8)); quad(a0,a1,ky+1.2,FS+1,hi,hi+.35,straat)
w_=5.6; n=int((a1-a0)/w_); W2=[0xffd9a0,0xfff0d8,0xffc27a,0xe8f0ff,0xffb0c8,0xffe0a0]; bn=[0xd8402f,0x2f7fd6,0xf0b91e,0x23282f,0x2fa870,0xc83a8a]
for i in range(n):
    x=a0+i*w_; em=emis('et%d'%(i%6),W2[i%6],(1.0,.85,1.15,.8,.85,1.05)[i%6]*max(L,.7)) if L else emis('et%d'%(i%6),W2[i%6],.62)
    quad(x+.35,x+w_-.35,ky+1.7,ky+1.95,lo+.25,lo+3.3,em); quad(x+w_/2-.05,x+w_/2+.05,ky+1.6,ky+1.7,lo+.25,lo+3.3,ijzer); quad(x+.3,x+w_-.3,ky+1.3,ky+2,lo+3.4,lo+4.2,emis('gv%d'%(i%6),bn[i%6],max(.8*L,.55))); quad(x-.16,x+.16,ky+.6,ky+2,lo,hi,br)
    for q in range(3): fx=x+1.1+q*1.7; quad(fx-.25,fx+.25,ky+1.45,ky+1.62,lo+.3,lo+1.9,mat('pop%d'%((i+q)%5),(0xd8c8b8,0xb03a3a,0x3a5a8a,0xe0d0a0,0x3a3a3a)[(i+q)%5],.8))
m_=16      # de luifel van glas en brons: golft mee boven de winkels
lf=mat('luifel',0x9fb8c4,.12,noise_amt=.05); vs=[];fs=[]
for i in range(n*4+1):
    x=a0+i*w_/4; z=hi+.35+1.1*abs(math.sin(i*math.pi/8))
    vs+=[(x,ky-1.6,z-.1),(x,ky+1.6,z)]
for i in range(n*4): fs.append((i*2,i*2+2,i*2+3,i*2+1))
obj('luif',vs,fs,snowcap(lf,.6))
for i in range(0,n+1,2): x=a0+i*w_; staaf((x,ky+.8,hi),(x,ky-1.5,hi+.45),.09,br)
for px in(150,): x=PX(px,ky); [quad(x+q*.42,x+q*.42+.5,ky-2.4,ky-.9,lo+q*.35-.12,lo+q*.35+.12,teg) for q in range(14)]; [staaf((x,yy,lo+1.0),(x+6,yy,hi+1.0),.05,br) for yy in(ky-2.4,ky-.9)]      # trappen omhoog
for i in range(n): licht((a0+(i+.5)*w_,ky-2.2,lo+3.4),1500,(1,.84,.62),.6)
for px in range(-10,300,46): lantaarn(px,ky-7.6,lo,3.0,60,0xffe0b0)
# bomen, lampen, boten
for k in range(44): px=8+k*24; (boom(px,186,R.uniform(.44,.62),ZS) if px>330 and not 455<px<500 else None)
for k in range(17): lantaarn(330+k*41,183,ZS,3.4,40)
dek=snowcap(mat('dek',0x7a5a4a,.8,scale=2,noise_amt=.3),.5); geel=mat('geel',0xf0b91e,.35,noise_amt=.05)
bo=PX(424,112); romp(bo,112,9.4,2.6,.9,mat('rz',0x1c2126,.4),geel); quad(bo-2.9,bo+2.1,111.1,112.9,.9,2.1,lit('kajuit',0xffc680,1.3)); quad(bo-3.2,bo+2.4,110.95,113.05,2.1,2.32,geel)
rv=PX(900,146); romp(rv,142,34,4.6,1.5,mat('rv',0x6a2a24,.6,noise_amt=.2),dek); quad(rv+10,rv+15,140.5,143.5,1.6,4.3,wt); quad(rv+10.4,rv+14.6,140.4,140.5,3.0,3.9,lit('brg',0xffc070,1.6)); [quad(rv-13+i*7.4,rv-7.2+i*7.4,140.4,143.6,1.5,3.3,snowcap(mat('ct%d'%i,c,.6,noise_amt=.1),.55)) for i,c in enumerate((0xc8553a,0x2f6a9a,0x4a8a5a))]
