# bol_huis.py: alles wat op de velden staat: grondzeiler, ophaalbrug, bollenschuur, boerderijen, kerk in de verte
if A['mode']!='blades':
    wood=snowcap(mat('hout',0x6b5a48,.9,scale=4,noise_amt=.35),.6); brick=mat('steen',0x7a4030,.9,scale=1.5,noise_amt=.35); brick2=mat('steen2',0x8a5140,.9,scale=1.2,noise_amt=.3); chalk=mat('wit',0xc9c2b4,.85,scale=1,noise_amt=.12)
    red=snowcap(mat('pan',0x8a4330,.8,scale=2.2,noise_amt=.35,bump=.2),.3); dark=snowcap(mat('pan2',0x3f4348,.7,scale=2.2,noise_amt=.3,bump=.2),.3); straw=snowcap(mat('riet2',0x5e4e3a,.95,scale=1.5,noise_amt=.35,bump=.3),.48)
    white=mat('kozijn',0xdedbd2,.6,noise_amt=.05); green=mat('deur',0x1f4a3a,.5,noise_amt=.1); glass=emis('glas',0xffffff,0); glow=emis('gloed',0xff9a3c,A.get('glow',2.6)*L)
    LB=open('/w/bl/stadslib.py').read(); exec('def lit('+LB.split('def lit(')[1].split('leaf=snowcap(')[0]); exec('def quad('+LB.split('def quad(')[1].split('PX=lambda')[0])
    def lathe(pr,m,loc,n=8,smooth=False):
        v=[];f=[]
        for r_,z in pr: v+=[(math.cos(2*math.pi*(i+.5)/n)*r_,math.sin(2*math.pi*(i+.5)/n)*r_,z) for i in range(n)]
        for j in range(len(pr)-1):
            for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('l',v,f,m,loc,0,smooth)
    glows=[emis('gl%d'%i,c,s*A.get('glow',2.6)*L) for i,(c,s) in enumerate(((0xff8a2c,.42),(0xffa040,.30),(0xff9634,.55),(0xffb060,.20)))]; R3=random.Random(31); ijzer=mat('ijzer',0x1c2422,.5,noise_amt=.1); wt=white; vk=lambda k:R3.choice(glows) if L and R3.random()<k else glass
    def venster(x,y,z,ww,wh,k): raam(x,y,z,ww,wh,vk(k),0,wt); staaf((x,y-.1,z-wh/2),(x,y-.1,z+wh/2),.035,wt); staaf((x-ww/2,y-.1,z+wh*.1),(x+ww/2,y-.1,z+wh*.1),.035,wt)
# ---------- de grondzeiler
MY=150.0; MX=(505-512)/996*MY; ZB=zz(MY)+.35 if A['mode']!='blades' else .9+SLP*(MY-131)+.35; HZ=15.5; YAW=math.radians(16); RB=10.0      # zo groot dat de wieken van het dorp (wiek_*.jpg) er precies op passen
if A['mode']!='blades':
    T_=HZ-ZB; o=lathe([(9.6,-1.9),(6.2,.05)],grass,(MX,MY,ZB-.1),20,True); lathe([(4.7,0),(4.5,1.7)],brick,(MX,MY,ZB)); lathe([(4.55,1.65),(3.7,5.2),(3.05,8.2),(2.5,T_-1.75)],straw,(MX,MY,ZB)); lathe([(2.62,T_-1.95),(2.66,T_-1.65)],white,(MX,MY,ZB),16)
    lathe([(2.55,T_-1.7),(2.72,T_-1.2),(2.4,T_+.2),(1.45,T_+1.35),(.3,T_+1.8)],straw,(MX,MY,ZB),16,True)
    s_,c_=math.sin(YAW),math.cos(YAW); F_=lambda a,b,z:(MX+a*c_+b*s_*-1,MY+a*s_+b*c_,z)      # b<0 is naar ons toe
    plaat([(MX-1.25,HZ-1.1),(MX+1.25,HZ-1.1),(MX+1.0,HZ+.9),(MX,HZ+1.5),(MX-1.0,HZ+.9)],MY-2.72,.3,green); plaat([(MX-1.45,HZ+.75),(MX,HZ+1.45),(MX+1.45,HZ+.75),(MX,HZ+1.8)],MY-2.8,.1,white)
    for a in(-1,1): staaf((MX+a*1.6,MY+1.2,HZ+.1),(MX+a*.35,MY+8.4,ZB+.9),.10,white)
    staaf((MX,MY+2,HZ-.4),(MX,MY+8.6,ZB+.7),.12,white)
    quad(MX-.75,MX+.75,MY-4.72,MY-4.3,ZB,ZB+2.3,green); quad(MX-.95,MX+.95,MY-4.7,MY-4.2,ZB,ZB+2.5,white)
    for x,z,y,k in((-2.35,2.7,-3.78,1),(2.35,2.7,-3.78,1),(0,5.0,-3.62,1),(0,7.9,-3.12,0)): raam(MX+x*.86,MY+y-.12,ZB+z,.95,1.25,glow if L and k else glass,0,wt)
    if L: licht((MX+2.4,MY-7.6,ZB+2.6),420,(1,.76,.46),.8); licht((MX-5,MY-8,ZB+2.4),420,(1,.76,.46),1)
    # zomerhuisje bij de molen
    hx=MX-10.6; quad(hx-2.6,hx+2.6,MY+1,MY+7,ZB-.3,ZB+2.5,brick2); zadel(hx-3,hx+3,MY+.5,MY+7.5,ZB+2.4,2.6,red); [venster(hx+q,MY+1,ZB+1.35,.85,1.15,.9) for q in(-1.6,1.6)]; quad(hx-.45,hx+.45,MY+.92,MY+1.05,ZB,ZB+2.05,green)
    # wilgen, geknot, langs de tocht
    kw=random.Random(4); wbast=snowcap(mat('wbast',0x6e6150,.95,scale=5,noise_amt=.4),.5)
    def wilg(x,y,s=1):
        z=zz(y)-.1; staaf((x,y,z),(x+.1,y,z+2.1*s),.27*s,wbast,1,1.35); bol((x+.1,y,z+2.2*s),.48*s,wbast,7); v=[];f=[]
        for k in range(46 if bare else 26):
            a=kw.uniform(0,6.28); e=kw.uniform(.5,1.45); q=kw.uniform(1.3,2.3)*s; d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*q; i=len(v); w_=.035; v+=[(x+.1-w_,y,z+2.3*s),(x+.1+w_,y,z+2.3*s),(x+.1+d.x,y+d.y,z+2.3*s+d.z)]; f.append((i,i+1,i+2))
        obj('tw',v,f,bark)
        if not bare:
            v=[];f=[]
            for k in range(1500): a=kw.uniform(0,6.28); q=kw.uniform(.15,1)**.45*2.15*s*(1+.22*math.sin(a*3+x)); e=kw.uniform(-.45,1.5); c=Vector((x+.1+math.cos(a)*math.cos(e)*q,y+math.sin(a)*math.cos(e)*q,z+3.25*s+math.sin(e)*q*1.1)); xx=Vector((kw.gauss(0,1),kw.gauss(0,1),kw.gauss(0,1))).normalized()*.16; yy=xx.cross(Vector((kw.gauss(0,1),kw.gauss(0,1),1))).normalized()*.10; i=len(v); v+=[tuple(c-xx),tuple(c+yy),tuple(c+xx),tuple(c-yy)]; f.append((i,i+1,i+2,i+3))
            obj('tb',v,f,leaf2 if season in('spring','autumn') else leaf)
    for y in(147,166,190,222,262,310): wilg(XU(TU-TW-1.6,y),y,.95)
    for px in(60,96,215,248,770,812,855): wilg(PX(px,134),134,1.1)
    wegm=mat('weg',0x6d6860 if not snow else 0xdfe6ee,.9,scale=1.2,noise_amt=.25)
    for x0_,x1_ in((-105,TU-TW-2.2),(TU+TW+2.9,105)):
        n_=60; obj('weg',[(x0_+(x1_-x0_)*i/n_,y,gz(x0_+(x1_-x0_)*i/n_,y)+.07) for i in range(n_+1) for y in(129.6,132.4)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n_)],wegm)
    # ---------- het witte ophaalbruggetje over de tocht, met de dijkweg
    by=128.6; bx=TU+.35; bz=1.35; brug=snowcap(mat('brugwit',0xe9e7e0,.55,noise_amt=.05),.5); gw=mat('bruggroen',0x1e5a40,.5,noise_amt=.08)
    quad(bx-5.2,bx+5.2,by-1.5,by+1.5,bz-.2,bz,wood); [quad(bx+s*4.6-.6,bx+s*4.6+.6,by-1.9,by+1.9,-1.2,bz+.02,brick2) for s in(-1,1)]
    for yy in(by-1.55,by+1.55):
        staaf((bx-4.4,yy,bz+.95),(bx+4.4,yy,bz+.95),.05,brug); staaf((bx-4.4,yy,bz+.5),(bx+4.4,yy,bz+.5),.035,brug); [staaf((bx+q*1.1,yy,bz),(bx+q*1.1,yy,bz+1.0),.05,brug) for q in range(-4,5)]
        xh=bx-3.0; staaf((xh,yy,bz),(xh,yy,bz+5.0),.15,brug); staaf((xh-3.9,yy,bz+4.35),(xh+4.9,yy,bz+5.75),.13,brug); staaf((xh+4.8,yy,bz+5.7),(bx+2.2,yy,bz+.1),.035,ijzer); staaf((xh-1.3,yy,bz),(xh,yy,bz+2.0),.07,brug)
    staaf((bx-3.0,by-1.55,bz+4.9),(bx-3.0,by+1.55,bz+4.9),.15,brug); quad(bx-7.2,bx-6.0,by-1.7,by+1.7,bz+4.0,bz+4.7,gw)
    # ---------- de bollenschuur: drie lagen, rijen luiken en ramen, plat zadeldak
    sy=196.0; sx=PX(660,sy); sz=zz(sy); bw,bd,bh=7.2,13.0,8.2; bs=mat('schuur',0x8a4a36,.9,scale=1.3,noise_amt=.28); quad(sx-bw,sx+bw,sy,sy+bd,sz-.5,sz+bh,bs); quad(sx-bw-.12,sx+bw+.12,sy-.1,sy+bd,sz+bh-.35,sz+bh+.02,white); zadel(sx-bw-.6,sx+bw+.6,sy-.7,sy+bd+.7,sz+bh,3.9,red); [quad(sx+q*bw-.22,sx+q*bw+.22,sy-.12,sy+.1,sz,sz+bh-.3,brick) for q in(-1,-.5,0,.5,1)]
    for f_ in range(3):
        for i in range(8):
            x=sx-bw+(i+.5)*bw/4
            if f_==0 and i in(3,4): continue
            venster(x,sy,sz+1.5+f_*2.55,.92,1.42,.60)
    quad(sx-2.0,sx+2.0,sy-.12,sy+.1,sz,sz+2.75,white); quad(sx-1.8,sx+1.8,sy-.18,sy+.1,sz,sz+2.6,lit('poort',0xffb050,1.0) if L else green)
    if L: licht((sx-4.4,sy-4.4,sz+3.4),800,s=.8); licht((sx+3.0,sy-4.4,sz+3.4),800,s=.8)
    kist=snowcap(mat('kist',0xb08a58,.9,scale=3,noise_amt=.25),.6)      # stapels bollenkisten
    for x,n_ in((-6.8,3),(-5.4,2),(5.6,3),(7.0,2)): [quad(sx+x-.6,sx+x+.6,sy-3.0,sy-1.9,sz+k*.62,sz+k*.62+.52,kist) for k in range(n_)]
    # woonhuis ernaast en boerderijen links en rechts
    def boerderij(px,y,b,d,h,rh,wall,dak,k=.7,rot=0):
        x=PX(px,y); z=zz(y) if y>131 else gz(x,y); quad(x-b/2,x+b/2,y,y+d,z-.4,z+h,wall); quad(x-b/2-.1,x+b/2+.1,y-.08,y,z+h-.22,z+h,white); schild(x-b/2-.6,x+b/2+.6,y-.6,y+d+.6,z+h-.1,rh,dak,.2) if b>9 else zadel(x-b/2-.6,x+b/2+.6,y-.6,y+d+.6,z+h-.1,rh,dak)
        n_=max(3,int(b/2.3)); dr=n_//2
        for i in range(n_):
            xx=x-b/2+(i+.5)*b/n_
            if i==dr: quad(xx-.55,xx+.55,y-.08,y+.05,z,z+2.2,green); raam(xx,y-.02,z+2.45,.9,.35,vk(1),0,None)
            else: venster(xx,y,z+1.5,1.0,1.45,k)
        quad(x+b*.22-.4,x+b*.22+.4,y+d*.5-.4,y+d*.5+.4,z+h+rh-1.4,z+h+rh+.9,brick)
        if L: licht((x,y-3.0,z+2.2),260,s=.6)
    boerderij(712,192,9,7,2.8,3.8,chalk,red); boerderij(232,168,15,9,3.1,6.0,brick2,straw); boerderij(284,172,9,8,2.9,4.0,brick,red); boerderij(896,170,14,9,3.0,5.6,brick,straw); boerderij(948,176,8.5,7,2.9,4.0,chalk,red); boerderij(410,300,11,8,3,4.6,brick2,red); boerderij(820,262,12,8,3,4.8,brick,red); boerderij(62,240,12,8,3,4.8,chalk,straw)
    # kas aan de linkerkant: glas dat 's avonds zacht oplicht
    ky=212.0; k0,k1=PX(130,ky),PX(214,ky); kz=zz(ky); kg=emis('kas',0xffc06a,.55*L) if L else mat('kasglas',0x9fb8c4,.08,noise_amt=.08,spec=.9)
    for i in range(6): a_=k0+(k1-k0)*i/6; b_=k0+(k1-k0)*(i+1)/6; m_=(a_+b_)/2; obj('kas',[(a_,ky,kz),(b_,ky,kz),(b_,ky,kz+2.6),(m_,ky,kz+4.0),(a_,ky,kz+2.6),(a_,ky+24,kz+2.6),(m_,ky+24,kz+4.0),(b_,ky+24,kz+2.6)],[(0,1,2,3,4),(4,3,6,5),(3,2,7,6)],kg); staaf((a_,ky-.05,kz),(a_,ky-.05,kz+2.6),.06,white); staaf((a_,ky-.05,kz+2.6),(m_,ky-.05,kz+4),.06,white); staaf((m_,ky-.05,kz+4),(b_,ky-.05,kz+2.6),.06,white)
    # het dorp met de kerk achter de velden, en twee molens in de verte
    vy=560.0; vz=zz(vy); slate=snowcap(mat('lei',0x39434d,.55,scale=3,noise_amt=.25),.2); vx=PX(764,vy); quad(vx-3.4,vx+3.4,vy-3.4,vy+3.4,vz-2,vz+22,brick2); spits(vx,vy,5.4,vz+22,22,slate,4,0); quad(vx+3.4,vx+26,vy-5,vy+7,vz-2,vz+9,brick2); zadel(vx+3.4,vx+26.6,vy-5.6,vy+7.6,vz+9,8,slate); wijzer(vx,vy-3.6,vz+18,2.0,.8); [raam(vx+7+i*4.8,vy-5.1,vz+5,1.9,4.4,vk(.8),1,None) for i in range(4)]
    for i in range(15): x=PX(700+i*10.5+R3.uniform(-2,2),vy+R3.uniform(-8,6)); w_=R3.uniform(3.6,5.6); y=vy-12+R3.uniform(-6,6); quad(x-w_,x+w_,y,y+8,vz-1.5,vz+3.6,R3.choice((brick,brick2,chalk))); zadel(x-w_-.5,x+w_+.5,y-.5,y+8.5,vz+3.5,4.6,R3.choice((red,red,dark))); [raam(x+q*w_*.5,y-.05,vz+1.9,1.3,1.5,vk(.75),0,None) for q in(-1,1)]
    def verre_molen(px,y,s,ph): x=PX(px,y); z=zz(y); lathe([(3.4*s,0),(1.9*s,10*s)],straw,(x,y,z)); lathe([(2.1*s,10*s),(1.8*s,11.4*s),(.3*s,12.4*s)],dark,(x,y,z)); [staaf((x,y-2.4*s,z+10.8*s),(x+math.cos(ph+k*math.pi/2)*9.4*s,y-2.4*s,z+10.8*s+math.sin(ph+k*math.pi/2)*9.4*s),.42*s,wood,.5,1) for k in range(4)]
    verre_molen(352,470,1.35,.5); verre_molen(958,505,1.4,.9)
    # lantaarns langs de dijk
    for px in(318,470,556,652,730):
        yy=132.6; xx=PX(px,yy); z_=gz(xx,yy); staaf((xx,yy,z_),(xx,yy,z_+3.5),.055,ijzer); bol((xx,yy,z_+3.65),.2,emis('lamp',0xffb060,22*L) if L else white,8); licht((xx,yy-.5,z_+3.4),800)
    # steigertje met een roeiboot
    x0=PX(690,122); quad(x0-.7,x0+.7,115,126,.42,.56,wood); [staaf((x0+s*.7,y,-1),(x0+s*.7,y,1.1),.08,wood) for s in(-1,1) for y in(115.2,119,123)]
    bv=[];bf=[]; N=14
    for i in range(N+1): t=i/N*2-1; w_=.72*(1-t**4*.95); hh_=.16+.22*t*t; bv+=[(t*2.1,-w_,.42+hh_),(t*2.1,-w_*.6,0),(t*2.1,w_*.6,0),(t*2.1,w_,.42+hh_)]
    for i in range(N):
        for k in range(3): a=i*4+k; bf.append((a,a+4,a+5,a+1))
    bo=obj('boot',bv,bf,mat('boot',0xb0402c,.5,noise_amt=.15),(x0-3.6,117,-.03),-.12,True); so=bo.modifiers.new('s','SOLIDIFY'); so.thickness=.07
