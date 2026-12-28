# Groningen: Hoge der A met pakhuizen en zeilschepen, de Martinitoren, het Forum en het Groninger Museum
y0=126.0; R3=random.Random(15); quad(-200,200,y0,y0+1,-1.5,ZS-.1,kade); quad(-200,200,y0-.12,y0+.5,ZS-.1,ZS+.1,stone); grond(y0+.5,ZS)
GM=[mat('gm%d'%i,c,.9,scale=1.3,noise_amt=.25) for i,c in enumerate((0x7a3a28,0x8d4a34,0xb98a52,0x5a2f26,0xa8653e,0xd8ccb4,0x6d3528,0x9a5a3c))]
panden(-86,88,138,8.4,12.4,61,GM,('trap','tuit','lijst','klok','tuit'),.6,4.6,6.5)
# ---------- Martinitoren: grijsgeel, vier geledingen, open achtkant en het paard bovenop
ty=280.0; tx=PX(520,ty); Z=lambda py:H(py,ty); ms=mat('martini',0xa3937a,.88,scale=.6,noise_amt=.22); ml=snowcap(mat('martinil',0xc2b498,.85,scale=.5,noise_amt=.15),.6); mg=lit('mgloed',0xffa94e,.8); kop=snowcap(mat('koper',0x6a9486,.6,scale=2,noise_amt=.2),.4)
def laag(w_,z0,z1,nr,bh):
    quad(tx-w_,tx+w_,ty-w_,ty+w_,z0,z1,ms)
    for s in(-1,1): quad(tx+s*w_-.75,tx+s*w_+.75,ty-w_-.8,ty-w_+.7,z0,z1-.4,ml)
    for i in range(nr): cx=tx-w_*.66+(i+.5)*w_*1.32/nr; raam(cx,ty-w_,(z0+z1)/2-(z1-z0)*.08,w_*1.32/nr*.56,(z1-z0)*bh,mg if L else glass,1.1,ml)
    quad(tx-w_-.6,tx+w_+.6,ty-w_-.85,ty+w_+.6,z1-.6,z1,ml); [quad(tx-w_-.5+k*(2*w_+1)/9-.2,tx-w_-.5+k*(2*w_+1)/9+.2,ty-w_-.8,ty-w_-.55,z1,z1+.9,ml) for k in range(10)]
laag(8.6,0,Z(276),2,.5); laag(7.9,Z(276),Z(206),3,.56); laag(7.1,Z(206),Z(150),2,.6); wijzer(tx,ty-8.1,Z(214),2.5,1.2)
for k in range(8): a=2*math.pi*(k+.5)/8; quad(tx+math.cos(a)*4.6-.6,tx+math.cos(a)*4.6+.6,ty+math.sin(a)*4.6-.6,ty+math.sin(a)*4.6+.6,Z(150),Z(112),ml)
lathe([(2.5,Z(150)),(2.5,Z(112))],mg if L else ms,(tx,ty,0),8); lathe([(5.4,Z(112)),(5.6,Z(110)),(4.6,Z(106)),(3.4,Z(98)),(3.0,Z(92))],kop,(tx,ty,0),8,False); lathe([(2.2,Z(92)),(2.2,Z(76))],mg if L else ml,(tx,ty,0),8,False); lathe([(2.9,Z(76)),(1.2,Z(68)),(.25,Z(52))],kop,(tx,ty,0),8,False); staaf((tx,ty,Z(53)),(tx,ty,Z(42)),.12,ijzer)
gd=mat('goud',0xd8a83a,.3,noise_amt=.02); pz=Z(41); [staaf(p,q,t,gd) for p,q,t in(((tx-1.3,ty,pz+.9),(tx+1.0,ty,pz+1.0),.42),((tx+1.0,ty,pz+1.1),(tx+1.7,ty,pz+2.3),.28),((tx+1.7,ty,pz+2.3),(tx+2.4,ty,pz+2.0),.2),((tx-1.2,ty,pz+.7),(tx-1.5,ty,pz-.5),.13),((tx+.9,ty,pz+.7),(tx+1.4,ty,pz-.4),.13),((tx-1.4,ty,pz+1.2),(tx-2.2,ty,pz+.5),.14))]
for a,b,e in((-10,-22,20000),(12,-22,20000)): licht((tx+a,ty+b,16),e,(1,.76,.46),2.5)
licht((tx,ty-12,Z(132)),9000,(1,.78,.48),2)
# Martinikerk ernaast
quad(tx+9,tx+40,ty+4,ty+20,0,19,ms); zadel(tx+8.6,tx+41,ty+3,ty+21,19,13,lei); [raam(tx+13+i*5.6,ty+4,10,2.6,9,mg if L else glass,1,ml) for i in range(5)]
# ---------- Forum: het schuin gesneden blok
fy=236.0; fm=tower_mat(30,0xb9b3a6,0x3a4a58,.9,2.6,.40,0xffdca8); X=lambda p:PX(p,fy); ZF=lambda p:H(p,fy); plaat([(X(612),0),(X(690),0),(X(690),ZF(232)),(X(664),ZF(222)),(X(626),ZF(236)),(X(606),ZF(300))],fy,26,fm); obj('atr',[(X(640),fy-.15,ZF(372)),(X(662),fy-.15,ZF(372)),(X(674),fy-.15,ZF(262)),(X(650),fy-.15,ZF(262))],[(0,1,2,3)],lit('atrium',0xffc27a,.6,0x2a3c4e))
# ---------- Groninger Museum in het water: gele toren, blauwe en zilveren paviljoens, het bonte blok
gy=122.0; wt=witst; x=lambda p:PX(p,gy); gg=snowcap(mat('gmgeel',0xe3b83a,.4,noise_amt=.05),.55); bl=mat('gmblauw',0x4f9fd0,.4,noise_amt=.05); zi=mat('gmzilver',0xb8bec6,.25,noise_amt=.05); roz=mat('gmroze',0xd98aa8,.5,noise_amt=.05)
quad(x(272),x(408),gy-3,y0+.5,-1.5,.7,beton); quad(x(328),x(352),gy-1.6,gy+3,.7,13.6,gg); quad(x(327),x(353),gy-1.8,gy+3.2,13.6,14.0,wt); [raam(x(340),gy-1.62,3+i*2.6,1.0,1.0,lit('gmr',0xffe0a0,2,0x27384a),0,wt) for i in range(4)]
lathe([(4.3,.7),(4.3,4.6),(4.6,4.7),(4.6,5.1)],zi,(x(300),gy+.8,0),32); [raam(x(300)+q*1.3,gy-3.3,2.7,.7,1.5,lit('gmr',0xffe0a0,2,0x27384a)) for q in(-1.4,0,1.4)]; quad(x(284),x(326),gy-1.2,gy+3,5.1,7.4,bl); quad(x(283),x(327),gy-1.4,gy+3.2,7.4,7.7,wt)
quad(x(354),x(404),gy-2.0,gy+3,.7,4.4,mat('gmsteen',0xa4553a,.8,scale=2,noise_amt=.2)); kl=(0xe8452f,0x2f7fe8,0xf0c22a,0x2fa870,0xe88ab0)
for k in range(16): px_=356+R3.uniform(0,40); z=4.4+R3.uniform(0,3.6); a=R3.uniform(-.5,.5); q=R3.uniform(1.2,2.4); c=Vector((x(px_),gy-1.2+R3.uniform(0,2.6),z)); obj('dec',[tuple(c+Matrix.Rotation(a,3,'Y')@Vector((i*q,0,j*R3.uniform(.5,1.1)))) for i,j in((-.5,-.8),(.5,-.8),(.5,.8),(-.5,.8))],[(0,1,2,3)],snowcap(mat('gk%d'%(k%5),kl[k%5],.5,noise_amt=.06),.6))
quad(x(404),x(420),gy-.6,gy+.6,1.2,1.5,wt)
for q in range(34): xx=-160+q*9.6; hh=R3.uniform(14,17.5); quad(xx-4.8,xx+4.8,182,196,0,hh,brick); zadel(xx-4.8,xx+4.8,182,196,hh,R3.uniform(3,5),pan if q%3 else lei,'y')
# ---------- tjalken met mast en zeil opgedoekt
dek=snowcap(mat('dek',0x8a6844,.7,scale=3,noise_amt=.3),.5); mst=mat('mast',0xb98a52,.6,noise_amt=.1); zl=snowcap(mat('zeil',0xb5603a,.85,noise_amt=.1),.5)
for px,c,ln in((92,0x23303a,17),(212,0x2f5a44,13),(476,0x6a2a24,15),(566,0x1f3a5a,13),(760,0x23303a,16),(930,0x2f5a44,16)):
    xc=PX(px,119.5); romp(xc,119.6,ln,3.7,1.15,mat('tj%d'%px,c,.5,noise_amt=.1),dek); m0=xc-ln*.12; staaf((m0,119.6,1),(m0,119.6,ln*.98),.14,mst,1.1,.6); staaf((m0,119.6,2.3),(m0+ln*.46,119.6,2.7),.10,mst); staaf((m0+.3,119.5,2.7),(m0+ln*.42,119.5,3.05),.30,zl); staaf((m0,119.6,2.2),(m0+ln*.40,119.6,ln*.80),.07,mst)
    for e in((xc-ln*.5,1.7),(xc+ln*.47,1.6)): staaf((m0,119.6,ln*.9),(e[0],119.6,e[1]),.025,ijzer)
    quad(xc+ln*.18,xc+ln*.34,118.9,120.3,1.15,2.2,mat('roef',0xd8d0c0,.6)); raam(xc+ln*.26,118.86,1.7,ln*.09,.5,gloed(1))
for k,px in enumerate((30,160,250,440,560,640,720,840,985)): boom(px,y0+3.0,R.uniform(.72,.98),ZS)
for px in(66,190,455,535,618,700,800,900): lantaarn(px,y0+1.4,ZS,3.7,170)
licht((x(340),gy-6,1.6),2600,(1,.86,.6),1); licht((x(300),gy-7,1.6),1800,(.7,.85,1),1); licht((x(380),gy-6,1.6),1800,(1,.7,.8),1)
