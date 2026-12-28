# Nijmegen en Arnhem: de Waalbrug met zijn grote stalen boog, de Stevenskerk op de heuvel, de kade en een binnenschip
R3=random.Random(45); y0=192.0; quad(-300,300,y0,y0+1,-1.5,3.4,mat('kademuur',0x6f6355,.92,scale=.8,noise_amt=.3,bump=.2)); quad(-300,300,y0-.15,y0+.6,3.4,3.7,stone); ZK=3.6
def hg(x,y): t=max(0,min(1,(y-204)/70)); p=x/y*996+512; k=1/(1+math.exp((p-640)/60)); return ZK+t*t*(3-2*t)*(4+15*k*(1/(1+math.exp((120-p)/60))))+max(0,(y-420)/600)*22*(1+.5*noise.noise(Vector((x*.004,y*.003,2))))
vs=[];fs=[]; NX_,NY_=140,44
for j in range(NY_):
    y=y0+.5+(1500-y0)*(j/(NY_-1))**2.3
    for i in range(NX_): x=(i/(NX_-1)-.5)*(y*1.6+40); vs.append((x,y,hg(x,y)))
for j in range(NY_-1):
    for i in range(NX_-1): a=j*NX_+i; fs.append((a,a+1,a+NX_+1,a+NX_))
obj('grond',vs,fs,grass,smooth=True); quad(-300,300,y0+.4,y0+11,3.0,ZK+.12,straat)
NM=[mat('nm%d'%i,c,.9,scale=1,noise_amt=.22) for i,c in enumerate((0x7a3f2e,0xd8ccb4,0x8f5a40,0xb98f62,0x5e332a,0xe6dcc6,0x9c4a34,0xa89a84))]
ZS=ZK; panden(-112,PX(330,206),206,8.5,12.5,91,NM,('lijst','klok','tuit','lijst','trap'),.58,5.8,8.4); panden(PX(420,206),PX(612,206),206,8,12,93,NM,('lijst','tuit','trap','lijst'),.58,5.6,8)
for k in range(130):      # huizen tegen de heuvel op
    y=R3.uniform(222,300); px=R3.uniform(60,640); x=PX(px,y); z=hg(x,y); w_=R3.uniform(4,6); h=R3.uniform(5.5,8.5); quad(x-w_,x+w_,y,y+10,z-3,z+h,NM[k%8]); zadel(x-w_-.3,x+w_+.3,y-.3,y+10.3,z+h,R3.uniform(3,4.8),pan if k%3 else lei,'x' if k%2 else 'y'); [raam(x-w_+1.3+i*2.1,y,z+h-2.0-q*2.9,.95,1.5,R3.choice(glows) if L and R3.random()<.55 else glass,0,white) for i in range(int(w_)) for q in(0,1)]
# ---------- Stevenskerk
ty=300.0; tx=PX(500,ty); zg=hg(tx,ty); Z=lambda py:H(py,ty); ts=mat('steven',0x9a7a5e,.88,scale=.6,noise_amt=.24); tl=snowcap(mat('stevenl',0xc2ab88,.85,scale=.5,noise_amt=.16),.6); fg=lit('sgloed',0xffa94e,.8)
for w_,p0,p1 in((7.0,330,236),(6.2,236,196)): 
    quad(tx-w_,tx+w_,ty-w_,ty+w_,Z(p0)-6,Z(p1),ts); quad(tx-w_-.5,tx+w_+.5,ty-w_-.6,ty+w_+.5,Z(p1)-.6,Z(p1),tl); [quad(tx+s*w_-.7,tx+s*w_+.7,ty-w_-.7,ty-w_+.6,Z(p0)-6,Z(p1)-.6,tl) for s in(-1,1)]; [raam(tx+q*w_*.42,ty-w_,(Z(p0)+Z(p1))/2+1,w_*.42,(Z(p1)-Z(p0))*.5,fg if L else glass,1.1,tl) for q in(-1,1)]
wijzer(tx,ty-6.9,Z(206),2.2,1.2); lathe([(4.9,Z(196)),(4.9,Z(170))],tl,(tx,ty,0),8,False); [raam(tx+q*1.9,ty-4.66,Z(185),1.2,4.6,fg if L else glass,1.1,ts) for q in(-1,1)]; kp=snowcap(mat('koper',0x5f8f80,.6,scale=2,noise_amt=.25),.4); lathe([(5.5,Z(170)),(5.3,Z(166)),(4.4,Z(158)),(2.4,Z(150)),(2.2,Z(144))],kp,(tx,ty,0),8); lathe([(1.9,Z(144)),(1.9,Z(134))],fg if L else tl,(tx,ty,0),8,False); lathe([(2.5,Z(134)),(1.2,Z(124)),(.15,Z(106))],kp,(tx,ty,0),8); staaf((tx,ty,Z(108)),(tx,ty,Z(98)),.1,ijzer)
quad(tx+7,tx+44,ty+2,ty+20,zg-3,zg+17,ts); zadel(tx+6.6,tx+45,ty+1.6,ty+20.4,zg+17,13,lei); [raam(tx+11+i*6,ty+2,zg+9,2.8,9,fg if L else glass,1.1,tl) for i in range(6)]
for a in(-9,10,34): licht((tx+a,ty-20,zg+6),13000,(1,.76,.46),2.5)
for k in range(150):      # het groen van de heuvel en het Valkhof
    y=R3.uniform(215,420); px=R3.uniform(-10,1034); x=PX(px,y)
    if y<300 and 60<px<640 and R3.random()<.72: continue
    if abs(px-505)<34 and y<330: continue
    boom(px,y,R3.uniform(.9,1.5),hg(x,y)-.3)
# Valkhof: de ronde burchtruine
vx,vy=PX(612,250),250.0; lathe([(4.2,hg(vx,vy)-2),(4.2,hg(vx,vy)+9)],ts,(vx,vy,0),16); spits(vx,vy,5.0,hg(vx,vy)+9,5,lei,16)
# ---------- de Waalbrug: boog met hangers en vakwerk
by=160.0; bg=mat('waal',0x5c6e64,.45,noise_amt=.08); dz=12.2; xa,xb=PX(300,by),PX(880,by); n=26; zt=H(196,by); f=lambda t,k=0:(xa+(xb-xa)*t,3.0+(zt-3.0-k)*(1-(2*t-1)**2))
quad(-260,300,by-1.8,by+1.8,dz-1.0,dz,bg); quad(-260,300,by-1.9,by-1.75,dz,dz+.9,bg)
for s in(-1.7,1.7):
    P=[f(i/n) for i in range(n+1)]; Q=[(x,z-(2.2+2.6*abs(2*i/n-1))) for i,(x,z) in enumerate(P)]
    for i in range(n): staaf((P[i][0],by+s,P[i][1]),(P[i+1][0],by+s,P[i+1][1]),.34,bg); staaf((Q[i][0],by+s,Q[i][1]),(Q[i+1][0],by+s,Q[i+1][1]),.28,bg); staaf((P[i][0],by+s,P[i][1]),(Q[i+1][0],by+s,Q[i+1][1]),.13,bg); staaf((Q[i][0],by+s,Q[i][1]),(P[i][0],by+s,P[i][1]),.13,bg)
    for i in range(1,n): (staaf((Q[i][0],by+s,Q[i][1]),(Q[i][0],by+s,dz),.09,bg) if Q[i][1]>dz+.8 else staaf((P[i][0],by+s,P[i][1]),(P[i][0],by+s,dz-1),.14,bg) if P[i][1]<dz-1.5 else None)
for x in(xa,xb): quad(x-2.6,x+2.6,by-3.6,by+3.6,-1.5,6.0,beton); quad(x-1.7,x+1.7,by-2.8,by+2.8,6.0,dz+4.4,mat('pijler',0x8a7a68,.9,scale=1,noise_amt=.2)); spits(x,by,2.6,dz+4.4,1.6,beton)
for px in(140,220,960,1040): x=PX(px,by); quad(x-1.1,x+1.1,by-2.2,by+2.2,-1.5,dz-.9,beton)
for k in range(38): x=-95+k*5.1; quad(x-.05,x+.05,by-1.95,by-1.85,dz,dz+2.6,ijzer); bol((x,by-1.9,dz+2.7),.18,emis('wlamp',0xffc880,18*L) if L else white,8)
if L:
    for i in range(2,n-1,2): x,z=f(i/n); licht((x,by-5,z-3),1500,(1,.84,.62),1)
# binnenschip en kade
dek=snowcap(mat('dek',0x7a5a4a,.8,scale=2,noise_amt=.3),.5); rv=PX(400,128); romp(rv,128,36,4.6,1.4,mat('rv',0x24323c,.6,noise_amt=.15),dek); quad(rv+11,rv+16.4,126.4,129.6,1.5,4.4,white); quad(rv+11.4,rv+16,126.3,126.4,3.0,3.9,lit('brg',0xffc070,1.4)); quad(rv-15,rv+9.4,126.5,129.5,1.4,2.5,snowcap(mat('luiken',0x8f3a2a,.6,noise_amt=.1),.55)); quad(rv+13.6,rv+13.7,127.9,128,4.4,6.8,ijzer)
for px in range(16,1020,58): lantaarn(px,y0+1.6,ZK,3.6,170)
for k,px in enumerate((44,150,262,356,690,760,836,902,980)): boom(px,y0+5,R.uniform(.8,1.1),ZK)
