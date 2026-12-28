# beelden voor de nieuwe apps: gerechten, ochtend/avond, pictogrammen, draaiwijzer.  python apps11.py naam,naam|alle
import bpy,sys,math,random
NM=sys.argv[-1]; sys.argv=['x','--','geen']; exec(open('/w/bl/icons.py').read().split("\nA=[")[0]); P=math.pi
def emp(loc=(0,0,0),rot=(0,0,0),l=()):
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.location=loc; e.rotation_euler=rot
    for o in l: o.parent=e
    return e
def bult(o,st,sc,seed=0,sub=3):
    t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=sc; t.noise_depth=3; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub; q=o.modifiers.new('d','DISPLACE'); q.texture=t; q.strength=st; q.mid_level=.5; e=emp((seed*3.7,seed,seed)); q.texture_coords='OBJECT'; q.texture_coords_object=e; return o
def buis(pts,r,m,cyc=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u=4; s.use_endpoint_u=not cyc; s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('c',c); S.collection.objects.link(o); c.materials.append(m); return o
KER=lambda:M(0xf4f1ea,.18); HOUTM=lambda:M(0xa9703f,.5,coat=.2)
def bord(m=None): m=m or KER(); return lathe([(0,-.10),(.62,-.10),(.66,-.12),(.72,-.06),(1.12,.10),(1.16,.13),(1.12,.15),(.72,.0),(.62,-.03),(0,-.03)],m,96)
def kom(m,r=1.0,h=.62): return lathe([(0,-.42),(.42,-.42),(.46,-.36),(.44,-.32),(r*.78,-.12),(r,h-.42),(r+.03,h-.40),(r-.02,h-.38),(r-.07,h-.44),(r*.72,-.06),(0,-.26)],m,96)
def blad(x,y,z,s,m,r): 
    o=ball(x,y,z,s,m,(1,.52,.10)); o.rotation_euler=r; return o
GR=lambda:M(0x3f9a3a,.4,coat=.2)
def eten_pasta():
    bord(); rr=random.Random(4); y=[M(0xf0cf72,.35),M(0xe9c25c,.35),M(0xf6d98a,.35)]
    for i in range(46):
        a=rr.uniform(0,6.3); R0=rr.uniform(.18,.62); z=rr.uniform(.02,.34)*(1.15-R0); n=26; tw=rr.uniform(.8,1.5); buis([((R0+.10*math.sin(k*.5+i))*math.cos(a+k*tw*.24),(R0+.10*math.sin(k*.5+i))*math.sin(a+k*tw*.24),z+.05*math.sin(k*.7+i)) for k in range(n)],.030,y[i%3])
    bult(ball(0,0,.34,.44,M(0xb5281c,.3),(1,.95,.42)),.16,.22,2)
    for i in range(6): a=i*1.05+.4; bult(ball(math.cos(a)*.27,math.sin(a)*.27,.50,.125,M(0x7a3a22,.55)),.05,.10,i)
    for i,(x,y_) in enumerate(((.0,-.05),(.10,.08))): blad(x,y_,.66,.17,GR(),(.3,.2,i*1.6+.4))
    for i in range(60): a=rr.uniform(0,6.3); q=rr.uniform(0,.4); box(math.cos(a)*q,math.sin(a)*q,.56-.3*q*q+rr.uniform(0,.04),.05,.012,.012,M(0xfff3cf,.6),.0,(rr.uniform(0,3),rr.uniform(0,3),rr.uniform(0,3)))
def eten_stamp():
    bord(); bult(ball(0,.05,.12,.74,M(0xc9cf86,.75,coat=0),(1,.95,.56)),.16,.16,1); rr=random.Random(2)
    for i in range(130): a=rr.uniform(0,6.3); q=rr.uniform(0,.66); blad(math.cos(a)*q,.05+math.sin(a)*q,.12+.42*math.sqrt(max(0,1-(q/.76)**2)),.075,M(0x3b7a34,.6),(rr.uniform(0,3),rr.uniform(0,3),rr.uniform(0,3)))
    bult(ball(.02,-.10,.50,.24,M(0x6a3512,.06),(1,.9,.22)),.05,.2,3); buis([(.95*math.cos(a),-.25+.72*math.sin(a),.30+.10*math.sin(a*2)) for a in [P*1.02+k*P*.96/14 for k in range(15)]],.155,M(0xa8432a,.25)); 
def eten_rijst():
    kom(M(0x2f6f9e,.2)); rr=random.Random(3); w=M(0xf7f1e2,.55); bult(ball(0,0,.08,.88,M(0xefe2c0,.7),(1,1,.40)),.10,.10,3)
    top=lambda q:.08+.36*math.sqrt(max(0,1-(q/.9)**2))
    for i in range(420): a=rr.uniform(0,6.3); q=.86*math.sqrt(rr.random()); ball(math.cos(a)*q,math.sin(a)*q,top(q)+.03,.036,w,(2.1,1,1)).rotation_euler=(0,rr.uniform(-.4,.4),rr.uniform(0,3))
    for c,n,k in((0xf28a2a,16,'b'),(0x57b347,26,'k'),(0xd9493a,10,'b'),(0xf6cf4a,14,'s'),(0xb9774a,10,'v')):
        m=M(c,.4)
        for i in range(n):
            a=rr.uniform(0,6.3); q=.74*math.sqrt(rr.random()); x,y,z=math.cos(a)*q,math.sin(a)*q,top(q)+.06; r=(rr.uniform(0,3),rr.uniform(0,3),rr.uniform(0,3))
            if k=='k': ball(x,y,z,.06,m)
            elif k=='s': box(x,y,z,.30,.07,.03,m,.01,(r[0]*.1,r[1]*.1,r[2]))
            elif k=='v': bult(ball(x,y,z,.12,m,(1.2,.9,.8)),.05,.1,i)
            else: box(x,y,z,.11,.11,.11,m,.02,r)
def soepkom(v,m): kom(m); cyl(0,0,.10,.90,.04,v,.0,v=96)
def eten_soep():
    soepkom(M(0xd9451f,.10),M(0xf4f1ea,.18)); 
    for x,y in((-.42,.12),(.1,.36),(.42,-.02),(-.08,-.18),(-.30,-.46),(.36,-.44)): bult(ball(x,y,.14,.145,M(0x7f4226,.5)),.04,.1,x)
    buis([(.52*math.cos(a)*(1-a/16),.52*math.sin(a)*(1-a/16)-.04,.125) for a in [k*.35 for k in range(26)]],.026,M(0xfff4e0,.2)); rr=random.Random(6)
    for i in range(22): a=rr.uniform(0,6.3); q=rr.uniform(0,.7); blad(math.cos(a)*q,math.sin(a)*q,.14,.06,GR(),(0,0,rr.uniform(0,6)))
def eten_pizza():
    cyl(0,0,-.10,1.20,.10,HOUTM(),.03); cr=M(0xc98a45,.6); bult(torus(0,0,.02,.95,.115,cr),.05,.16,1,1); cyl(0,0,.0,.95,.10,M(0xb8331c,.4),.0); bult(cyl(0,0,.05,.88,.05,M(0xf5cf6c,.32),.02,v=96),.09,.14,4,2); rr=random.Random(8)
    for x,y in((-.45,.32),(.05,.58),(.50,.30),(-.10,.05),(.42,-.24),(-.52,-.18),(-.12,-.52),(.28,-.62)): cyl(x,y,.115,.165,.035,M(0xb3322a,.3),.012); 
    for i in range(9): a=rr.uniform(0,6.3); q=rr.uniform(.1,.75); blad(math.cos(a)*q,math.sin(a)*q,.16,.13,GR(),(rr.uniform(-.3,.3),rr.uniform(-.3,.3),rr.uniform(0,6)))
    for i in range(12): a=rr.uniform(0,6.3); q=rr.uniform(.1,.8); torus(math.cos(a)*q,math.sin(a)*q,.13,.045,.022,M(0x24261f,.15))
def broc(x,y,z,s):
    cyl(x,y,z,.07*s,.30*s,M(0x9cc56a,.5),.02); rr=random.Random(int(x*50)+9)
    for i in range(26): a=rr.uniform(0,6.3); q=.20*s*math.sqrt(rr.random()); bult(ball(x+math.cos(a)*q,y+math.sin(a)*q,z+.20*s+.12*s*(1-q/(.2*s)),.085*s,M(0x2f7f36,.65)),.05,.05,i,1)
def eten_vis():
    bord(); o=box(-.05,-.10,.12,1.15,.52,.24,M(0xf58a63,.35),.10,(0,0,.18)); w=M(0xffd9c4,.5)
    e=emp((-.05,-.10,.245),(0,0,.18),[box(-.45+i*.15,0,0,.022,.46,.012,w,.004,(0,0,.35)) for i in range(7)])
    for i,x in enumerate((-.18,.16)): c=cyl(x,-.12+.05*i,.27,.17,.04,M(0xffd83a,.3),.012); cyl(x,-.12+.05*i,.294,.135,.006,M(0xfff19a,.25),.0); [box(x,-.12+.05*i,.299,.25,.012,.004,M(0xfffbe0,.4),.0,(0,0,k*P/3)) for k in range(3)]
    broc(.62,.36,.10,1.25); broc(.25,.55,.10,1.1); 
    for x,y in((-.62,.40),(-.38,.58),(-.16,.42)): bult(ball(x,y,.12,.17,M(0xe9bd62,.4),(1.2,1,.9)),.03,.2,x)
def eten_salade():
    kom(HOUTM(),1.04); rr=random.Random(12); g=[M(0x6fbf3f,.35,coat=.2),M(0x4c9c33,.35,coat=.2),M(0x9bd35a,.35,coat=.2)]; ball(0,0,-.02,.86,g[1],(1,1,.35))
    for i in range(95):
        a=rr.uniform(0,6.3); q=.86*math.sqrt(rr.random()); o=ball(math.cos(a)*q,math.sin(a)*q,.10+.30*math.sqrt(max(0,1-(q/.95)**2)),.27,g[i%3],(1,.62,.07)); o.rotation_euler=(rr.uniform(-.9,.9),rr.uniform(-.9,.9),rr.uniform(0,6.3)); bult(o,.10,.12,i,1)
    top=lambda q:.26+.26*math.sqrt(max(0,1-(q/.95)**2))
    for i in range(7): a=i*.9+.3; q=.50 if i%2 else .26; ball(math.cos(a)*q,math.sin(a)*q,top(q)+.02,.15,M(0xe03a2c,.12))
    for i in range(6): a=i*1.05; q=.62; x,y=math.cos(a)*q,math.sin(a)*q; o=emp((x,y,top(q)+.03),(.35,.1*i,i),[cyl(0,0,0,.17,.035,M(0x3d8a35,.3),.01),cyl(0,0,.004,.15,.036,M(0xd6eeb0,.3),.0)])
    for i in range(8): a=i*.8+.5; q=.36; box(math.cos(a)*q,math.sin(a)*q,top(q)+.06,.15,.15,.13,M(0xfdfaf0,.5),.025,(i,.4,i*2))
def eten_pannenkoek():
    bord(M(0x3f7fb5,.2)); rr=random.Random(3)
    for i in range(7): o=cyl(rr.uniform(-.04,.04),rr.uniform(-.04,.04),.03+i*.085,.80-.008*i,.075,M(0xd9963f if i<6 else 0xe2a54c,.5),.034,(rr.uniform(-.02,.02),rr.uniform(-.02,.02),0),96); cyl(o.location.x,o.location.y,.072+i*.085,.66-.01*i,.012,M(0xb8691f,.5),.0,v=64)
    s=M(0x7a3208,.04); s.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.25; ball(0,0,.625,.47,s,(1,.95,.10))
    for a,l in((-1.3,.42),(-.35,.26),(-2.4,.34),(1.0,.3)): x,y=math.cos(a),math.sin(a); buis([(x*.40,y*.40,.64),(x*.70,y*.70,.65),(x*.82,y*.82,.58),(x*.835,y*.835,.62-l)],.055,s)
    box(.02,-.02,.72,.24,.24,.12,M(0xffe27a,.25),.03,(0,0,.4))
def eten_burger():
    cyl(0,0,-.16,1.10,.08,HOUTM(),.03); b=M(0xd08a3c,.35); cyl(0,0,-.02,.74,.22,b,.09,v=96); bult(cyl(0,0,.14,.80,.06,M(0x63b13a,.35),.02,v=64),.16,.13,2,2); bult(cyl(0,0,.26,.78,.17,M(0x5a2c18,.6),.06,v=64),.06,.09,5,2); o=box(0,0,.365,1.18,1.18,.035,M(0xffb52e,.25),.012,(0,0,.35))
    for x,y in((-.28,.10),(.30,.05),(.0,-.34)): cyl(x,y,.41,.34,.06,M(0xdc3a2c,.15),.02)
    lathe([(0,.98)]+[(.80*math.sin(t*P/2),.44+.54*math.cos(t*P/2)) for t in [i/16 for i in range(1,17)]]+[(.76,.41),(0,.41)],b,96); rr=random.Random(4)
    for i in range(46): a=rr.uniform(0,6.3); t=rr.uniform(.05,.85); o=ball(.80*math.sin(t*P/2)*math.cos(a),.80*math.sin(t*P/2)*math.sin(a),.445+.54*math.cos(t*P/2),.036,M(0xfff1cf,.5),(1.5,1,.6)); o.rotation_euler=(0,0,a)
def eten_wrap():
    bord(M(0x3a8f86,.2)); 
    for k,(y,r) in enumerate(((.26,.10),(-.26,-.12))):
        t=M(0xeccf9b,.6); q=emp((0,y,.24),(0,0,r)); L=[]
        a=lathe([(.265,-.62),(.285,-.66),(.30,-.60),(.30,.60),(.285,.66),(.265,.62)],t,64); a.rotation_euler=(0,P/2,0); L.append(a); rr=random.Random(k+1)
        for sx in(-1,1):
            for i in range(26): u=rr.uniform(0,6.3); w=.24*math.sqrt(rr.random()); L.append(bult(ball(sx*(.60+rr.uniform(0,.05)),math.cos(u)*w,math.sin(u)*w,.065,M([0x5fae3b,0xd8402c,0x6b3a20,0xffc93a,0x2c1a16][i%5],.4)),.03,.06,i,1))
        for i in range(12): L.append(ball(rr.uniform(-.5,.5),rr.uniform(-.16,.16),.285,.05,M(0xb98545,.7),(1,1,.16)))
        for o in L: o.parent=q
    blad(-.86,.10,.12,.22,GR(),(.2,0,1.2)); ball(.80,-.72,.08,.10,M(0xe03a2c,.12)); ball(.64,-.82,.07,.09,M(0xe03a2c,.12))
def eten_oven():
    m=M(0xb8332c,.18); o=lathe([(0,-.30),(.86,-.30),(.92,-.24),(1.02,.18),(1.10,.20),(1.10,.25),(.98,.25),(.88,-.16),(0,-.18)],m,96,scy=.78); [box(x,0,.20,.26,.36,.08,m,.035) for x in(-1.14,1.14)]
    bult(lathe([(0,.24),(.70,.24),(.96,.16),(.94,.0),(0,.0)],M(0xf0b850,.4),96,scy=.78),.13,.13,3,2); rr=random.Random(5)
    for i in range(70): a=rr.uniform(0,6.3); q=.84*math.sqrt(rr.random()); ball(math.cos(a)*q,math.sin(a)*q*.78,.25,rr.uniform(.03,.09),M([0x9a4a14,0xc8781f,0x7a340e][i%3],.5),(1,1,.35))
    for i in range(18): a=rr.uniform(0,6.3); q=rr.uniform(0,.7); blad(math.cos(a)*q,math.sin(a)*q*.78,.32,.06,GR(),(0,0,rr.uniform(0,6)))
def eten_curry():
    kom(M(0x2c3440,.25)); cyl(0,0,.10,.90,.04,M(0xe39a1c,.15),.0,v=96); bult(ball(-.44,.12,.12,.46,M(0xf8f3e6,.8,coat=0),(1,1.15,.55)),.09,.06,1); rr=random.Random(7)
    for i in range(170): a=rr.uniform(0,6.3); q=.42*math.sqrt(rr.random()); ball(-.44+math.cos(a)*q,.12+math.sin(a)*q*1.1,.14+.26*math.sqrt(max(0,1-(q/.46)**2)),.032,M(0xfffaf0,.6),(2.1,1,1)).rotation_euler=(0,rr.uniform(-.5,.5),rr.uniform(0,3))
    for x,y in((.30,.40),(.55,.05),(.20,-.05),(.38,-.38),(.0,-.52),(-.32,-.62)): bult(ball(x,y,.15,.15,M(0xd98f3a,.4),(1.2,1,.8)),.06,.12,x)
    for x,y in((.12,.22),(.62,-.28),(.12,-.32)): o=box(x,y,.15,.34,.08,.05,M(0xd93527,.2),.02,(0,0,x*5))
    for i in range(7): blad(.1+i*.07-.1,.05+.12*math.sin(i*2),.22,.11,GR(),(rr.uniform(-.4,.4),rr.uniform(-.4,.4),rr.uniform(0,6)))
# ── ochtend en avond ──
def ontbijt():
    kom(M(0x4aa8ff,.2)); cyl(0,0,.10,.90,.04,M(0xfffdf6,.12),.0,v=96); rr=random.Random(2)
    for i in range(34): a=rr.uniform(0,6.3); q=.78*math.sqrt(rr.random()); torus(math.cos(a)*q,math.sin(a)*q,.15+rr.uniform(0,.05),.10,.046,M([0xf0a040,0xe8662e,0xf6c64a,0x8ac24a][i%4],.5),(rr.uniform(-.5,.5),rr.uniform(-.5,.5),0))
    s=M(0xd8dee6,.18,1); o=emp((.52,-.05,.52),(0,.62,-.5),[cyl(0,0,.35,.045,1.2,s,.02),ball(0,0,-.32,.20,s,(.8,.25,1.2))])
def tanden():
    e=emp((-.12,-.1,.0),(0,.62,0)); b=M(0x3aa0ff,.2); w=M(0xffffff,.5); L=[box(0,0,-.35,.20,.16,1.50,b,.07),box(0,0,.62,.13,.12,.50,b,.05),box(0,0,.98,.26,.16,.52,b,.07)]
    for i in range(5):
        for j in range(3): L.append(cyl(.24,-.05+j*.05,.80+i*.09,.030,.24,w if (i+j)%2 else M(0xff5d73,.5),.008,(0,P/2,0),12))
    L.append(bult(ball(.42,0,.98,.17,M(0x9df0d8,.15),(.75,.8,1.5)),.05,.2,1)); [setattr(o,'parent',e) for o in L]
    t=emp((.55,.35,-.62),(0,P/2-.10,.25)); L=[lathe([(0,-.62),(.02,-.62),(.26,.35),(.26,.48),(0,.48)],M(0xf7f9fc,.2),48,scy=.8),cyl(0,0,.60,.13,.26,M(0xff4d5e,.3),.03),box(0,-.20,-.0,.16,.05,.55,M(0xff4d5e,.3),.02)]; [setattr(o,'parent',t) for o in L]
def borstel():
    e=emp((0,0,0),(0,.70,0)); m=M(0xb06a3a,.35); L=[ball(0,0,.48,.46,m,(1,.24,1.25)),lathe([(0,-1.15),(.10,-1.12),(.13,-.8),(.09,-.3),(.13,.05),(0,.06)],m)]; k=M(0x2b2f3a,.4); L.append(ball(0,-.10,.48,.37,M(0xffc7a0,.5),(1,.20,1.25)))
    for i in range(-3,4):
        for j in range(-4,5):
            if (i/3.4)**2+(j/4.4)**2<1: L+= [cyl(i*.098,-.27,.48+j*.098,.012,.24,k,.0,(P/2,0,0),8),ball(i*.098,-.39,.48+j*.098,.022,k)]
    [setattr(o,'parent',e) for o in L]
def rugzak():
    b=M(0x3f8cff,.5); d=M(0x2456b8,.5); y=M(0xffc21a,.4); box(0,.05,-.02,1.25,.62,1.55,b,.24); box(0,-.34,-.38,.98,.26,.66,d,.12); box(0,-.485,-.18,.86,.03,.04,y,.01); box(0,-.28,.42,1.05,.05,.05,y,.01); torus(0,.05,.80,.17,.055,d,(P/2,0,0)); [box(x*.70,.05,-.30,.20,.40,.62,d,.09) for x in(-1,1)]; ball(.18,-.50,-.18,.055,y); ball(-.10,-.50,-.52,.13,M(W,.4),(1,.2,1)); shape([(math.cos(P/2+k*P/5)*(.13 if k%2==0 else .055),math.sin(P/2+k*P/5)*(.13 if k%2==0 else .055)) for k in range(10)],.05,y,.01,loc=(.30,-.34,.62))
def schoen():
    def lr(x,r,c):
        m=M(c,.16); z=M(0xf4f1ea,.4); L=[]
        L.append(lathe([(0,-.80),(.30,-.80),(.325,-.70),(.29,-.40),(.30,.0),(.335,.56),(.30,.56),(.27,.0),(0,-.1)],m,64)); L.append(ball(0,-.30,-.62,.335,m,(1,1.62,.74))); L.append(torus(0,0,.55,.325,.055,z)); L.append(torus(0,0,-.36,.292,.022,M(0xe0a010,.3)))
        o=cyl(0,-.24,-.86,.36,.12,z,.045); o.scale=(1,1.62,1); L.append(o); e=emp((x,.05,.12),(0,0,r)); [setattr(o,'parent',e) for o in L]
    lr(-.42,.18,0xffc21a); lr(.46,-.28,0xffc21a)
def blokken():
    def bl(x,y,z,c,r,l):
        m=M(c,.35); e=emp((x,y,z),(0,0,r),[box(0,0,0,.84,.84,.84,m,.09)]+[box(0,-.425,0,.64,.03,.64,M(0xfff6e4,.5),.05)]); text(l,.52,.03,m,(0,-.455,0)); bpy.data.objects['t'].name='tt'; bpy.data.objects['tt'].parent=e; bpy.data.objects['tt'].name='x'+l
    bl(-.48,.0,-.52,0xff4d5e,.18,'A'); bl(.46,.05,-.52,0x3f8cff,-.22,'B'); bl(-.02,.02,.34,0xffc21a,.10,'C')
def pyjama():
    coat(0x4a5fd0,1,0,0,0); y=M(0xffe27a,.4,em=.3); rr=random.Random(3)
    for x,z in((-.28,.35),(.25,.12),(-.18,-.28),(.30,-.52),(-.32,-.72)): shape([(math.cos(P/2+k*P/5)*(.12 if k%2==0 else .05)+x,math.sin(P/2+k*P/5)*(.12 if k%2==0 else .05)+z) for k in range(10)],.05,y,.008,y=-.235)
    [ball(0,-.25,z,.045,M(W,.3)) for z in(.42,.12,-.18,-.48)]
def wc():
    w=M(0xf6f8fb,.10); box(0,.55,.38,1.05,.36,.82,w,.09); box(0,.55,.82,1.12,.42,.09,w,.04); cyl(.0,.55,.88,.10,.05,M(0xc9d2de,.2,1),.015); lathe([(0,-.95),(.40,-.95),(.42,-.85),(.32,-.5),(.62,-.14),(.62,-.08),(.50,-.08),(.40,-.3),(0,-.42)],w,64,(0,-.18,0),1.18); o=torus(0,-.18,-.04,.53,.085,M(0x4aa8ff,.25)); o.scale=(1,1.18,.7); cyl(0,-.18,-.24,.44,.02,M(0x9fdcff,.03),.0)
def boek():
    c=M(0xd8473a,.4); p=M(0xfbf6ea,.7)
    for s in(-1,1):
        e=emp((0,0,0),(0,s*-.22,0),[box(s*.56,.0,-.10,1.10,1.40,.07,c,.03),box(s*.54,.0,.02,1.02,1.30,.17,p,.05)]); k=M(0x9aa3b5,.6)
        for i in range(6): o=box(s*.54,.44-i*.17,.112,.74 if i%3 else .5,.045,.012,k,.0); o.parent=e
    emp((0,0,-.02),(.95,0,.0),[o for o in list(S.collection.objects) if o.parent is None and o.type=='EMPTY']); y=M(0xffd24a,.3,em=.6); [ball(x,-.5,z,r,y) for x,z,r in((-.5,.95,.07),(.15,1.08,.05),(.62,.85,.09))]
def slaap():
    w=M(0xf3f6fb,.6); bult(box(.02,.0,-.62,1.95,1.05,.46,M(0x5a78e0,.6),.20),.03,.5,1,2); bult(box(-.42,-.05,-.28,.95,.72,.30,w,.13),.05,.4,2,2); m=M(0xffd86a,.35,em=.35); o=shape([(math.cos(a)*.62,math.sin(a)*.62) for a in [P*.36+i*P*1.28/22 for i in range(23)]]+[(math.cos(a)*.50+.26,math.sin(a)*.50+.05) for a in [P*1.52-i*P*1.04/18 for i in range(19)]],.26,m,.05,loc=(.30,.10,.50)); [ball(x,-.1,z,r,M(0xfff2b0,em=1.2)) for x,z,r in((.86,.86,.06),(.98,.35,.045),(-.60,.72,.055))]
# ── pictogrammen ──
def eten():
    st=M(0xdfe5ec,.12,.9); bord(M(W,.2)).location=(0,0,-.55); lathe([(0,.62)]+[(.86*math.sin(t*P/2),-.34+.96*math.cos(t*P/2)) for t in [i/20 for i in range(1,21)]]+[(.92,-.36),(.92,-.42),(0,-.42)],st,96); ball(0,0,.74,.13,M(0xffb42e,.2)); cyl(0,0,.62,.05,.12,st,.01); 
def onderhoud():
    m=M(0xb9c4d2,.2,.85); e=emp((-.05,.1,0),(0,.70,0)); L=[box(0,0,-.05,.30,.20,1.55,m,.06)]
    for z,s in((.86,1),(-.94,-1)): L.append(shape([(-.42,-.05*s),(-.30,.36*s),(-.13,.40*s),(-.15,.10*s),(.15,.10*s),(.13,.40*s),(.30,.36*s),(.42,-.05*s),(.22,-.32*s),(-.22,-.32*s)],.26,m,.05,loc=(0,0,z)))
    [setattr(o,'parent',e) for o in L]; r=M(0xff4d5e,.3); g=emp((.10,-.22,.0),(0,-.70,0),[cyl(0,0,-.55,.19,.80,r,.06,v=8),cyl(0,0,.25,.06,.95,M(0xdfe5ec,.15,1),.01),box(0,0,.80,.18,.05,.20,M(0xdfe5ec,.15,1),.02),torus(0,0,-.18,.17,.04,M(0x8a2030,.4))])
def baby():
    g=M(0xeaf6ff,.06); g.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.55; e=emp((0,0,-.05),(0,.28,0)); L=[lathe([(0,-1.0),(.46,-1.0),(.52,-.92),(.52,.18),(.44,.36),(0,.36)],g,64),lathe([(0,-.96),(.44,-.96),(.475,-.90),(.475,-.12),(0,-.12)],M(0xfffdf4,.35),64),cyl(0,0,.46,.48,.24,M(0x7aa8f0,.3),.05),lathe([(0,1.08),(.09,1.06),(.13,.96),(.11,.86),(.26,.74),(.34,.58),(0,.58)],M(0xffc9a0,.35),48)]+[box(-.12,-.52,z,.30,.03,.035,M(0x7aa8f0,.4),.01) for z in(-.70,-.45,-.20,.05)]; [setattr(o,'parent',e) for o in L]
def code():
    y=M(0xffc21a,.25); k=M(0x1c2130,.35); shape([(0,1.0),(1.08,-.86),(-1.08,-.86)],.34,k,.16,y=.06); shape([(0,.80),(.90,-.75),(-.90,-.75)],.36,y,.10); shape([(.14,.42),(-.32,-.18),(-.06,-.18),(-.16,-.64),(.34,-.02),(.06,-.02)],.14,k,.02,y=-.22)
def formule():
    k=M(0x15181f,.35); w=M(0xf7f8fa,.35); cyl(-.86,.05,-.08,.055,2.05,M(0xd8dee6,.18,1),.02); ball(-.86,.05,.98,.10,M(0xe0222c,.15)); N=7; Mz=5; f=lambda x:(-.13*math.sin(x*3.4),-.20*math.sin(x*3.4+.6)*x)
    for i in range(N):
        for j in range(Mz):
            v=[]; 
            for y in(-.035,.035):
                for a,b in((0,0),(1,0),(1,1),(0,1)):
                    x=(i+a)/N; dz,dy=f(x); v.append((-.80+x*1.86,dy+y,.86-(j+b)/Mz*1.22+dz))
            me=bpy.data.meshes.new('f'); me.from_pydata(v,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); o=bpy.data.objects.new('f',me); S.collection.objects.link(o); o.data.materials.append(k if (i+j)%2 else w)
def routine():
    s=M(0xffb42e,em=.15); ball(-.30,.12,.12,.60,s)
    for i in range(12): a=i*P/6; box(-.30+math.cos(a)*.86,.12,.12+math.sin(a)*.86,.24,.12,.11,s,.05,(0,-a,0))
    m=M(0x8f9cf5,.3,em=.10); shape([(math.cos(a)*.62,math.sin(a)*.62) for a in [P*.36+i*P*1.28/22 for i in range(23)]]+[(math.cos(a)*.50+.26,math.sin(a)*.50+.05) for a in [P*1.52-i*P*1.04/18 for i in range(19)]],.34,m,.06,loc=(.48,-.42,-.38)); ball(.92,-.6,.10,.07,M(0xfff2b0,em=1)); ball(.62,-.6,-.32,.05,M(0xfff2b0,em=1))
KL=[0xf2645a,0xffb43c,0x4fbf8b,0x3f9be8,0x9a6be0,0xf07ab0]
def beurt():
    for i in range(6):
        a0=i*P/3; pts=[(0,0)]+[(math.cos(a0+k*P/3/10)*.95,math.sin(a0+k*P/3/10)*.95) for k in range(11)]; shape(pts,.22,M(KL[i],.25),.01)
    torus(0,0,0,.96,.085,M(0xf6efe2,.25),(P/2,0,0)); m=M(0x22304c,.2); shape([(0,.80),(.17,.08),(-.17,.08)],.12,m,.03,y=-.22,rot=(0,.5,0)); cyl(0,-.22,0,.17,.20,m,.04,(P/2,0,0)); ball(0,-.33,0,.08,M(0xffffff,.2))
def beurt_pijl():     # van boven gezien, wijst omhoog in beeld
    m=M(0xf6f8fb,.14); r=M(0xe8384a,.14); shape([(0,1.02),(.20,.42),(.075,.46),(.075,-.62),(-.075,-.62),(-.075,.46),(-.20,.42)],.12,r,.035,rot=(-P/2,0,0)); cyl(0,0,.08,.24,.22,m,.05); ball(0,0,.20,.10,r,(1,1,.5)); cyl(0,-.62,.0,.13,.13,r,.04)
def taps(z0,z1,a0,b0,a1,b1,m,bev=.03,loc=(0,0,0)):          # taps toelopende bak
    v=[(x*a0,y*b0,z0) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x*a1,y*b1,z1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; me=bpy.data.meshes.new('t'); me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); o=bpy.data.objects.new('t',me); S.collection.objects.link(o); o.location=loc; return fin(o,m,bev)
def kliko(c,z=0,s=1.0,blij=True):                        # een container met een gezicht
    b=M(c,.35,coat=.3); d=M(tuple_mix(c,.72),.35,coat=.3); L=[taps(-.62,.52,.36,.34,.47,.45,b,.06),taps(.50,.60,.52,.50,.53,.51,d,.03),taps(.60,.74,.54,.52,.44,.40,d,.05),cyl(0,.56,.56,.045,.80,d,.01,(0,P/2,0))]
    for x in(-.17,.17): buis([(x+.085*math.cos(t),-.462+.012,.20+.055*math.sin(t)) for t in [P+i*P/8 for i in range(9)]],.016,M(0x142018,.3)); ball(x*1.75,-.435,.075,.052,M(0xff9a9a,.6),(1,.3,.7))
    buis([(.10*math.cos(t),-.445,.075+.07*math.sin(t)) for t in [P*1.08+i*P*.84/8 for i in range(9)]],.016,M(0x142018,.3)); return L
def tuple_mix(c,f): return int((c>>16&255)*f)<<16|int((c>>8&255)*f)<<8|int((c&255)*f)
def schuim(pts,seed=1):
    rr=random.Random(seed); w=M(0xffffff,.32,coat=.8); 
    for x,y,z,r in pts: bpy.ops.mesh.primitive_uv_sphere_add(radius=r*rr.uniform(.85,1.15),location=(x,y,z),segments=28,ring_count=16); o=bpy.context.object; fin(o,w)
def eend(x,y,z,s,r=0):
    g=M(0xffcf1f,.22); o=M(0xff7a1a,.3); e=emp((x,y,z),(0,0,r)); L=[ball(0,0,0,.17,g,(1.25,1,.80)),ball(-.12,0,.19,.115,g),ball(-.235,0,.175,.05,o,(1.2,1.1,.55)),ball(.17,0,.07,.07,g,(1.3,.8,.9)),ball(-.185,-.075,.225,.018,M(0x101418,.2)),ball(-.185,.075,.225,.018,M(0x101418,.2))]; 
    for q in L: q.parent=e
    e.scale=(s,)*3
def bad(c):
    kl=set(bpy.data.objects); kliko(c); bpy.context.view_layer.update(); e=emp((0,.02,.26),(0,-.07,0))
    for o in set(bpy.data.objects)-kl-{e}:
        if o.parent is None: o.parent=e
    k=M(0xfbf8f2,.12,coat=1); o=lathe([(0,-1.0),(.50,-1.0),(.66,-.94),(.80,-.62),(.86,-.28),(.93,-.24),(.95,-.19),(.92,-.15),(.84,-.17),(.78,-.30),(.72,-.60),(0,-.86)],k,96); o.scale=(1.22,.80,1)
    go=M(0xe2b04a,.18,.95)
    for x in(-.62,.62): 
        for y in(-.34,.34): ball(x,y,-.98,.09,go,(1,1,1.1))
    rr=random.Random(5); P2=[]
    for i in range(74): a=rr.uniform(0,2*P); q=rr.uniform(.60,1.0); P2.append((math.cos(a)*.90*q*1.02,math.sin(a)*.60*q,-.20+rr.uniform(0,.10),rr.uniform(.07,.15)))
    for i in range(12): a=rr.uniform(P*1.05,P*1.95); P2.append((math.cos(a)*1.04,math.sin(a)*.70,-.24-rr.uniform(0,.16),rr.uniform(.05,.09)))
    P2+=[(-.20,-.10,1.06,.13),(.02,-.12,1.10,.17),(.22,-.06,1.05,.13),(.05,.06,1.18,.12),(-.10,.05,1.14,.10)]; schuim(P2); eend(.66,-.42,-.02,.95,.5)
    b=M(0xffffff,.04,tr=.92)
    for x,y,z,r in((-.72,-.3,.62,.10),(-.92,-.1,.98,.065),(.70,-.2,.78,.085),(.88,.0,.42,.055),(-.62,-.4,.28,.05)): ball(x,y,z,r,b)
def bad_gft(): bad(0x3f9e4d)
def bad_rest(): bad(0x7d8896)
def bad_pmd(): bad(0xf28a1e)
def bad_papier(): bad(0x3a7fd6)
def clean(): bad(0x3f9e4d)
def netwerk():
    w=M(0xf6f8fb,.14,coat=1); d=M(0x2b3a55,.25); g=M(0x39e08a,.2,em=3.0); b=M(0x3f8cff,.12,coat=1)
    box(0,0,-.62,1.9,1.05,.34,w,.12); box(0,-.535,-.62,1.55,.02,.16,d,.01)
    for i in range(5): ball(-.55+i*.275,-.56,-.62,.045,g)
    for x in(-.78,.78): cyl(x,.36,-.40,.10,.12,d,.02); cyl(x,.36,-.40,.055,1.15,w,.03); ball(x,.36,.20,.075,b)
    for i,r in enumerate((.30,.55,.80)):
        buis([(r*math.sin(a),.05,-.18+r*math.cos(a)) for a in [-.85+k*1.7/14 for k in range(15)]],.078,b)
    ball(0,.05,-.18,.12,b)
def dagboek():
    k=M(0xb4443c,.35,coat=.6); p_=M(0xfff6e2,.7); go=M(0xe6b64a,.2,.95); l=M(0x5c7fb8,.6)
    A_=[box(0,0,-.13,1.62,2.05,.10,k,.06),box(0,0,.17,1.62,2.05,.10,k,.06),box(.04,0,.02,1.50,1.93,.24,p_,.02),box(-.78,0,.02,.12,2.05,.40,k,.05)]
    A_+=[box(.08,.36,.232,.86,.50,.02,p_,.02),box(.08,.44,.246,.60,.05,.01,l,.0),box(.08,.30,.246,.44,.05,.01,l,.0),box(.60,0,.03,.10,2.09,.44,go,.03)]
    A_+=[box(.30,-1.10,.05,.13,.42,.015,M(0x3f8cff,.5),.0)]
    e=emp((0,.05,-.05),(.62,.10,.42),[o for o in A_ if o])
    y=M(0xffc93a,.3); q=[cyl(0,0,0,.10,1.35,y,.0),cyl(0,0,.72,.104,.10,M(0xd8dde6,.2,.9),.0),cyl(0,0,.83,.10,.14,M(0xff8f9a,.5),.03)]
    emp((.98,-.62,-.30),(.35,-.42,.2),[o for o in q if o])
A=[n for n in ('eten_pasta eten_stamp eten_rijst eten_soep eten_pizza eten_vis eten_salade eten_pannenkoek eten_burger eten_wrap eten_oven eten_curry ontbijt tanden borstel rugzak schoen blokken pyjama wc boek slaap eten onderhoud baby code formule routine beurt beurt_pijl bad_gft bad_rest bad_pmd bad_papier clean netwerk dagboek').split()]
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=72; S.cycles.use_denoising=True; S.cycles.max_bounces=8; R.film_transparent=True; R.resolution_x=R.resolution_y=440; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.60,.70,.92,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
import os
for n in (A if NM=='alle' else NM.split(',')):
    if NM=='alle' and os.path.exists('/w/ico/%s.png'%n): continue
    reset(); globals()[n](); c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o)
    if n=='beurt_pijl': o.location=(0,0,7); c.type='ORTHO'; c.ortho_scale=2.35; o.rotation_euler=(0,0,0)
    else:
        et=n.startswith('eten_') or n in('ontbijt','boek'); o.location=(.9,-5.2,4.3) if et else (1.7,-6.2,2.1); c.lens=84 if et else 74; o.rotation_euler=(Vector((0,0,.06 if et else -.02))-o.location).to_track_quat('-Z','Y').to_euler()
    S.camera=o
    for loc,e,s,col in(((-3.2,-3.0,5.0),430,2.0,(1,.95,.88)),((3.6,-2.4,1.8),130,2.5,(.72,.84,1)),((0,3.4,3.6),330,2.0,(1,.98,.95))):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
    R.filepath='/w/ico/%s.png'%n; bpy.ops.render.render(write_still=True); print('BEELD',n,flush=True)
