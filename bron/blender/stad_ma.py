# Maastricht: de Sint Servaasbrug over de Maas, de rode Sint-Janstoren, de Servaas, de heuvels
R3=random.Random(25); mg_=snowcap(mat('mergel',0xc9b07e,.9,scale=1,noise_amt=.18,bump=.1),.55); br=mat('brugsteen',0x8f7f68,.92,scale=.8,noise_amt=.28,bump=.2); fg=lit('mgloed',0xffa94e,.8)
y0=250.0; quad(-300,300,y0,y0+1,-1.5,4.2,mat('kademuur',0x7d6d5a,.92,scale=.8,noise_amt=.3,bump=.2)); quad(-300,300,y0-.15,y0+.5,4.2,4.5,stone); ZS=4.4; grond(y0+.5,ZS)
# heuvels
hv=[];hf=[]; NX_,NY_=120,24
for j in range(NY_):
    y=420+j*60
    for i in range(NX_): x=(i/(NX_-1)-.5)*y*1.5; k=noise.fractal(Vector((x*.0035+2,y*.002,4)),1,2,4); hv.append((x,y,max(0,min(1,j/5))*(34+30*k+14*math.sin(x*.006))))
for j in range(NY_-1):
    for i in range(NX_-1): a=j*NX_+i; hf.append((a,a+1,a+NX_+1,a+NX_))
obj('heuvel',hv,hf,grass,smooth=True)
for k in range(900): i=R3.randrange(NX_*4,NX_*(NY_-2)); p=hv[i]; o=bpy.data.objects.new('b',R3.choice(BOOM)); o.location=(p[0]+R3.uniform(-9,9),p[1]+R3.uniform(-20,20),p[2]-1.5); q=R3.uniform(.9,1.7); o.scale=(q,q,q); o.rotation_euler[2]=R3.uniform(0,6); S.collection.objects.link(o)
# huizen aan de Maas, mergel en baksteen, op de kade
LM=[mat('lm%d'%i,c,.9,scale=1,noise_amt=.2) for i,c in enumerate((0xc9b07e,0x8a4a36,0xe2d4b4,0xb58a5a,0x74402f,0xd8c49a,0xa8866a,0xefe6d2))]
panden(-150,PX(640,268),268,11,16.5,81,LM,('lijst','lijst','tuit','klok','lijst','trap'),.58,7.5,11); panden(PX(660,268),150,268,11,16,83,LM,('lijst','tuit','lijst','klok'),.58,7.5,11)
for q in range(40): xx=-230+q*12; hh=R3.uniform(17,23); quad(xx-6,xx+6,310,330,0,hh,LM[q%8]); zadel(xx-6,xx+6,310,330,hh,R3.uniform(4,6.5),pan if q%4==0 else lei,'y')
# ---------- Sint-Jan: de rode toren
ty=330.0; tx=PX(566,ty); Z=lambda py:H(py,ty); rd=mat('janrood',0xb23a2a,.8,scale=.8,noise_amt=.14)
def laag(w_,z0,z1,nr): 
    quad(tx-w_,tx+w_,ty-w_,ty+w_,z0,z1,rd); quad(tx-w_-.5,tx+w_+.5,ty-w_-.6,ty+w_+.5,z1-.6,z1,mg_)
    for s in(-1,1): quad(tx+s*w_-.7,tx+s*w_+.7,ty-w_-.7,ty-w_+.6,z0,z1-.6,rd); spits(tx+s*w_,ty-w_,1.0,z1,5,mg_)
    [raam(tx-w_*.6+(i+.5)*w_*1.2/nr,ty-w_,(z0+z1)/2-(z1-z0)*.06,w_*1.2/nr*.52,(z1-z0)*.56,fg if L else glass,1.1,mg_) for i in range(nr)]
laag(7.4,0,Z(268),2); laag(6.6,Z(268),Z(206),2); lathe([(4.9,Z(206)),(4.9,Z(164))],rd,(tx,ty,0),8,False); [raam(tx+q*2.0,ty-4.66,Z(188),1.2,8,fg if L else glass,1.1,mg_) for q in(-1,1)]; lathe([(5.4,Z(165)),(5.4,Z(162))],mg_,(tx,ty,0),8,False); lathe([(5.0,Z(162)),(3.6,Z(148)),(1.5,Z(134)),(.2,Z(112))],lei,(tx,ty,0),8,False); staaf((tx,ty,Z(113)),(tx,ty,Z(102)),.12,ijzer)
quad(tx+8,tx+34,ty+3,ty+17,0,24,mg_); zadel(tx+7.6,tx+35,ty+2.6,ty+17.4,24,11,lei); [raam(tx+11.5+i*5.4,ty+3,14,2.4,11,fg if L else glass,1.1,rd) for i in range(4)]
# ---------- Sint Servaas: twee westtorens en het oostwerk
sy=336.0; sx=PX(470,sy); quad(sx-16,sx+24,sy,sy+22,0,27,mg_); zadel(sx-16.4,sx+24.4,sy-.4,sy+22.4,27,12,lei)
for q in(-13,-1.5): quad(sx+q-4.4,sx+q+4.4,sy-3,sy+6,0,47,mg_); [raam(sx+q+s*1.9,sy-3,z,1.7,4.4,fg if L else glass,1,br) for s in(-1,1) for z in(24,33,41)]; quad(sx+q-4.8,sx+q+4.8,sy-3.4,sy+6.4,46.6,47.4,stone); spits(sx+q,sy+1.5,6.6,47.4,16,lei)
for q in(20,28): quad(sx+q-2.8,sx+q+2.8,sy-1,sy+5,0,36,mg_); [raam(sx+q,sy-1,z,1.4,3.6,fg if L else glass,1,br) for z in(20,29)]; spits(sx+q,sy+2,4.2,36,11,lei)
for a,e in((tx-6,16000),(tx+8,16000),(sx-8,14000),(sx+12,14000)): licht((a,ty-26,19),e,(1,.76,.46),2.5)
# ---------- de brug: zeven bogen, met het stalen vak voor de schepen rechts
by=150.0; n=14; zt=6.6; xs=[PX(-40+i*118,by) for i in range(8)]
for i in range(7):
    a,b=xs[i],xs[i+1]; w_=(b-a); c=(a+b)/2; rr=w_/2-1.5; arc=[(c+math.cos(math.pi*k/n)*rr,.2+math.sin(math.pi*k/n)*4.9) for k in range(n+1)]
    plaat([(a,-1.5),(a,zt),(b,zt),(b,-1.5)]+[(arc[0][0],-1.5)]+arc+[(arc[-1][0],-1.5)],by-3,8,br,'boog')
    ar=[(c+math.cos(math.pi*k/n)*(rr+.55),.2+math.sin(math.pi*k/n)*5.4) for k in range(n+1)]; obj('rnd',[(x,by-3.08,z) for x,z in arc]+[(x,by-3.08,z) for x,z in ar],[(k,k+1,n+2+k,n+1+k) for k in range(n)],mg_)
    lathe([(1.5,-1.5),(1.5,3.4),(.1,4.6)],br,(b,by-3.2,0),10); licht((c,by-5.5,1.0),2300,(1,.74,.44),.8)
quad(xs[0]-20,xs[-1],by-3.3,by+5.2,zt,zt+.3,stone); quad(xs[0]-20,xs[-1],by-3.3,by-3.0,zt+.3,zt+1.15,mg_)
st=mat('brugstaal',0x7e8f98,.4,noise_amt=.06); quad(xs[-1],xs[-1]+60,by-2.6,by+4.8,zt-.7,zt+.2,st); quad(xs[-1]-1.5,xs[-1]+1.8,by-3.6,by+5.6,-1.5,zt+1.2,br)
for k in range(17): x=xs[0]+3+k*7.6; quad(x-.06,x+.06,by-3.2,by-3.08,zt+1.1,zt+4.0,ijzer); bol((x,by-3.14,zt+4.2),.24,emis('blamp',0xffb868,20*L) if L else white,8)
for k,px in enumerate((22,118,206,300,392,700,770,850,930,1000)): boom(px,254,R.uniform(1.1,1.5),ZS)
dek=snowcap(mat('dek',0x7a5a4a,.8,scale=2,noise_amt=.3),.5); rv=PX(330,122); romp(rv,122,13,3.2,.9,mat('rv',0xe8e4da,.4,noise_amt=.05),dek); quad(rv-4.6,rv+3.8,121,123,.9,2.3,lit('salon',0xffc070,.6,0x35506a)); quad(rv-4.9,rv+4.2,120.8,123.2,2.3,2.5,white)
