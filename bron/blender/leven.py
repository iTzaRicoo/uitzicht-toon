# figuren voor het levende dorp en de huisdieren. gebruik: blender -b -P leven.py -- naam,naam|alle
import sys,math
src=open('/w/bl/icons.py').read(); src=src[:src.index('def weer():')]; exec(src)
def tube(a,b,r,m,r2=None):
    a=Vector(a);b=Vector(b);d=b-a; bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2 or r,depth=d.length,location=(a+b)/2,vertices=24); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); fin(o,m); ball(a.x,a.y,a.z,r,m); ball(b.x,b.y,b.z,r2 or r,m); return o
SK=0xf2c3a0
def rider(ph,jas,broek,haar,tas=None,helm=None):
    k=M(0x1c2430,.5); fr=M(helm or 0x2b5fb0,.3); hub=[(-.52,.33),(.52,.33)]
    for x,z in hub: torus(x,0,z,.31,.035,k,(math.pi/2,0,0)); torus(x,0,z,.30,.012,M(0xd8dee6),(math.pi/2,0,0))
    for a,b in(((-.52,.33),(-.02,.36)),((-.02,.36),(.36,.80)),((-.20,.82),(.36,.80)),((-.02,.36),(-.22,.92)),((-.52,.33),(-.20,.82)),((.52,.33),(.36,.98))): tube((a[0],0,a[1]),(b[0],0,b[1]),.035,fr)
    tube((.36,0,.98),(.26,0,1.04),.035,k); box(-.23,0,.95,.26,.16,.08,k,.03)
    j=M(jas,.6); b=M(broek,.7); s=M(SK,.6); hip=Vector((-.20,0,1.05)); sho=Vector((.04,0,1.55)); tube(hip,sho,.17,j,.18); ball(.12,-.0,1.84,.17,s); ball(.09,.02,1.90,.18,M(haar,.7),(1,1,.9))
    if helm: ball(.09,0,1.93,.195,M(helm,.3),(1.05,1,.8))
    for sd,off in((-.10,0),(.10,math.pi)):
        a=ph+off; ped=Vector((-.02+.17*math.cos(a),sd,.36+.17*math.sin(a))); kn=(hip+ped)/2+Vector((.24,sd*.3,.10)); tube(hip+Vector((0,sd,0)),kn,.095,b,.075); tube(kn,ped,.075,b,.06); box(ped.x+.05,sd,ped.z-.02,.20,.09,.08,k,.03)
        tube(sho+Vector((0,sd*1.5,-.04)),(.18,sd*1.6,1.26),.06,j); tube((.18,sd*1.6,1.26),(.32,sd*1.2,1.08),.05,j)
    if tas: box(-.20,0,1.42,.24,.34,.42,M(tas,.5),.07,(0,.44,0))
    ball(.60,-.02,.86,.055,M(0xfff3a0,em=3))
def walker(ph,jas,broek,haar,x=0,hat=None,umb=None):
    j=M(jas,.6);b=M(broek,.7);s=M(SK,.6);k=M(0x22262e,.5); sw=.30*math.sin(ph); hip=Vector((x,0,.86)); tube(hip,(x+.03,0,1.42),.17,j,.17); ball(x+.06,0,1.72,.17,s); ball(x+.03,.02,1.78,.18,M(haar,.7),(1,1,.9))
    if hat: ball(x+.03,0,1.84,.185,M(hat,.8),(1,1,.75)); ball(x+.03,0,2.0,.06,M(0xffffff,.8))
    for sd,q in((-.09,sw),(.09,-sw)):
        kn=Vector((x+q*.7+.04,sd,.46)); ft=Vector((x+q*1.25,sd,.08+max(0,-q)*.25)); tube(hip+Vector((0,sd,0)),kn,.095,b,.08); tube(kn,ft,.08,b,.065); box(ft.x+.06,sd,ft.z-.02,.22,.1,.09,k,.03)
        if not(umb and sd<0): tube((x+.03,sd*2,1.36),(x-q*.6+.05,sd*2.3,.96),.055,j)
    if umb: tube((x+.03,-.18,1.36),(x+.26,-.22,1.42),.055,j); tube((x+.26,-.22,1.36),(x+.22,-.2,2.3),.02,k); lathe([(0,.36)]+[(.72*math.sin(t*math.pi/16),.36*math.cos(t*math.pi/16)) for t in range(1,8)]+[(.72,.02),(.66,.05),(0,.28)],M(umb,.4),loc=(x+.2,-.2,2.0))
def hondje(x,ph,c=0x8a5a34):
    m=M(c,.7); d=M(0x5a3a22,.7); tube((x-.28,0,.44),(x+.22,0,.46),.15,m); ball(x+.40,0,.66,.15,m); tube((x+.40,0,.63),(x+.56,0,.60),.075,m,.06); ball(x+.61,0,.62,.035,M(0x111111)); [ball(x+.34,sd,.68,.08,d,(.7,.5,1.3)) for sd in(-.13,.13)]
    for i,(q,sd) in enumerate(((-.26,-.08),(-.26,.08),(.18,-.08),(.18,.08))): w=.12*math.sin(ph+(i%2)*math.pi+(i//2)); tube((x+q,sd,.36),(x+q+w,sd,.06),.05,m)
    tube((x-.40,0,.50),(x-.56,0,.74+.05*math.sin(ph*2)),.04,m,.03)
def bike1(): rider(.3,0x2f7fd6,0x30384a,0x4a3020)
def bike2(): rider(.3+math.pi/2,0x2f7fd6,0x30384a,0x4a3020)
def kid1(): rider(.3,0xff5a4a,0x35507a,0xd9a441,0xffc21a,0x35c78a)
def kid2(): rider(.3+math.pi/2,0xff5a4a,0x35507a,0xd9a441,0xffc21a,0x35c78a)
def kidb1(): rider(1.1,0x9b5cff,0x2a3142,0x2c1a10,0x2ec4d6,0xff7ab0)
def kidb2(): rider(1.1+math.pi/2,0x9b5cff,0x2a3142,0x2c1a10,0x2ec4d6,0xff7ab0)
def _wd(ph,**k): walker(ph,0x2e8b6a,0x3a4256,0x6b6660,-.35,**k); hondje(.72,ph*1.0+.5); tube((-.02,-.2,1.0),(.62,0,.62),.012,M(0xc03030))
def loop1(): _wd(0,hat=0xd94a3a)
def loop2(): _wd(math.pi/2,hat=0xd94a3a)
def loop3(): _wd(math.pi,hat=0xd94a3a)
def loop4(): _wd(-math.pi/2,hat=0xd94a3a)
def plu1(): _wd(0,umb=0xe0403a)
def plu2(): _wd(math.pi/2,umb=0xe0403a)
def plu3(): _wd(math.pi,umb=0xe0403a)
def plu4(): _wd(-math.pi/2,umb=0xe0403a)
def _sk(q,jas,hat):
    j=M(jas,.6);b=M(0x2b3346,.7);k=M(0x20242c,.4); tube((-.12,0,.80),(.22,0,1.22),.17,j); ball(.38,0,1.44,.165,M(SK,.6)); ball(.35,0,1.52,.18,M(hat,.8),(1,1,.8)); ball(.28,0,1.68,.055,M(0xffffff)); box(.28,-.02,1.28,.2,.36,.1,M(0xffd94a,.8),.04)
    for sd,w in((-.1,q),(.1,-q)): kn=(.10+w*.3,sd,.48); ft=(-.05+w*.75,sd,.12+(.12 if w<0 else 0)); tube((-.12,sd,.78),kn,.095,b,.08); tube(kn,ft,.075,b,.06); box(ft[0]+.05,sd,ft[2]-.06,.3,.08,.06,k,.02); box(ft[0]+.07,sd,ft[2]-.11,.44,.02,.03,M(0xdfe8f2,.2,1),.005)
    tube((.1,-.2,1.18),(-.25+q*.4,-.25,.95),.055,j); tube((.1,.2,1.18),(-.25-q*.4,.25,.95),.055,j)
def sch1(): _sk(.55,0x2f7fd6,0xe0403a)
def sch2(): _sk(-.55,0x2f7fd6,0xe0403a)
def scha1(): _sk(.55,0xe0403a,0x35c78a)
def scha2(): _sk(-.55,0xe0403a,0x35c78a)
def _hull(L,B,D,m,mi,sheer=.18):
    n=24; v=[];f=[]
    for i in range(n+1):
        t=i/n*2-1; w=B*(1-abs(t)**2.6)**.7+.015; h=D+sheer*t*t; x=t*L
        v+=[(x,-w,h),(x*.93,-w*.55,.0),(x*.93,w*.55,.0),(x,w,h)]
    for i in range(n):
        a=i*4;b=a+4; f+=[(a,b,b+1,a+1),(a+1,b+1,b+2,a+2),(a+2,b+2,b+3,a+3)]
    me=bpy.data.meshes.new('h'); me.from_pydata(v,[],f); o=bpy.data.objects.new('h',me); S.collection.objects.link(o); fin(o,m); q=o.modifiers.new('d','SOLIDIFY'); q.thickness=.05
    g=[]; vv=[]
    for i in range(n+1): t=i/n*2-1; w=B*(1-abs(t)**2.6)**.7*.9; vv+=[(t*L*.96,-w,D*.72),(t*L*.96,w,D*.72)]
    for i in range(n): g.append((i*2,i*2+2,i*2+3,i*2+1))
    me=bpy.data.meshes.new('d'); me.from_pydata(vv,[],g); o=bpy.data.objects.new('d',me); S.collection.objects.link(o); fin(o,mi)
def _roei(q):
    _hull(1.5,.42,.42,M(0xb5522e,.4),M(0x8a6a44,.7)); j=M(0xf2f4f8,.7); tube((-.05,0,.46),(-.12+q*.12,0,1.0),.17,j); ball(-.12+q*.18,0,1.30,.16,M(SK,.6)); ball(-.14+q*.18,.02,1.36,.17,M(0x5a4030,.8),(1,1,.85)); w=M(0xe2c08a,.5)
    for sd in(-1,1): tube((-.1,sd*.16,.9),(.28-q*.2,sd*.3,.72),.05,j); tube((.28-q*.2,sd*.3,.72),(.1+q*.75,sd*1.0,.12),.028,w); box(.1+q*.80,sd*1.08,.08,.26,.05,.13,w,.02)
def roei1(): _roei(1)
def roei2(): _roei(-1)
def zeil():
    _hull(1.35,.36,.40,M(0x1f4e9c,.25),M(0xc9a46a,.6)); w=M(0xfafcff,.6); tube((.05,0,.4),(.05,0,3.5),.035,M(0xc9a46a,.5)); shape([(0,0),(-1.15,.05),(-.06,2.75)],.03,w,.0,loc=(.0,0,.72)); shape([(.12,0),(1.10,-.05),(.14,2.3)],.03,M(0xff6b4a,.6),.0,loc=(.03,0,.62)); tube((-.45,0,.45),(-.42,0,.92),.15,M(0xffc21a,.6)); ball(-.42,0,1.14,.14,M(SK,.6))
def zwaan():
    def z(x,s,c,b):
        m=M(c,.6); ball(x,0,.24*s,.42*s,m,(1.25,.75,.68)); ball(x-.38*s,0,.42*s,.2*s,m,(1.3,.6,.8)); p=[(x+.38*s,.28*s),(x+.52*s,.55*s),(x+.44*s,.82*s),(x+.52*s,1.02*s)]
        for a,q in zip(p,p[1:]): tube((a[0],0,a[1]),(q[0],0,q[1]),.085*s,m)
        ball(x+.55*s,0,1.04*s,.12*s,m); tube((x+.62*s,0,1.02*s),(x+.80*s,0,.96*s),.045*s,M(b,.5),.02*s)
    z(1.1,1,0xffffff,0xff8a2e); z(-.5,.95,0xffffff,0xff8a2e); [z(x,.42,0xb8b2ac,0x555555) for x in(-1.45,-2.0,.35)]
def tram():
    r=M(0x1fa85a,.25); w=M(0xf4f7fb,.3); g=M(0x1d2c40,.08); y=M(0xffe9a0,em=1.3); k=M(0x2a2f38,.6)
    for i in range(3):
        x=-3.4+i*3.4; box(x,0,.62,3.25,.9,.62,r,.10); box(x,0,1.25,3.25,.88,.85,w,.10); [box(x-1.2+q*.60,-.45,1.28,.48,.04,.46,y,.03) for q in range(5)]; box(x,0,.22,2.2,.7,.26,k,.05); box(x,0,1.75,2.2,.5,.12,M(0xaab4c0),.03)
    box(5.02,-.3,1.25,.10,.4,.6,g,.04); ball(5.05,-.3,.62,.10,M(0xfff3a0,em=3)); tube((0,0,1.8),(.4,0,2.35),.03,k); tube((.4,0,2.35),(0,0,2.8),.03,k)
def tractor():
    r=M(0x2f9e44,.3); k=M(0x20242c,.7); y=M(0xffd43b,.4); box(.42,0,.86,1.2,.6,.5,r,.12); box(-.42,0,.85,.7,.8,.5,r,.1); box(-.42,0,1.52,.66,.72,.74,M(0x9fd2f2,.1),.06); box(-.42,0,1.94,.84,.86,.10,r,.04); [cyl(x,sd,z,q,.26,k,.05,(math.pi/2,0,0)) for x,z,q in((-.48,.56,.56),(.78,.36,.36)) for sd in(-.42,.42)]; [cyl(x,-.57,z,q,.04,y,.01,(math.pi/2,0,0)) for x,z,q in((-.48,.56,.28),(.78,.36,.18))]; cyl(.72,-.1,1.35,.05,.6,k,.01); ball(1.05,-.2,.95,.07,M(0xfff3a0,em=3))
    box(-2.0,0,.72,1.7,.9,.35,M(0xb5522e,.6),.05); [cyl(-2.0,sd,.36,.34,.2,k,.05,(math.pi/2,0,0)) for sd in(-.44,.44)]; tube((-1.2,0,.55),(-.8,0,.55),.04,k); [ball(-2.6+i*.4,.0,1.02,.32,M(0xe3b94a,.9),(1,1.2,.8)) for i in range(4)]
def _balloon(c1,c2):
    n=16
    for i in range(n):
        a0=2*math.pi*i/n; a1=2*math.pi*(i+1)/n; v=[];f=[]; K=22
        for j in range(K+1):
            t=j/K; ang=t*math.pi*.86; r=1.0*math.sin(ang)**.92*(1 if ang<1.7 else 1-.10*(ang-1.7)); z=1.15+math.cos(ang)*1.05-(.35*max(0,ang-1.9)**1.5)
            for q in range(4): a=a0+(a1-a0)*q/3; b=1+.035*math.sin(math.pi*q/3); v.append((math.cos(a)*r*b,math.sin(a)*r*b,z))
        for j in range(K):
            for q in range(3): s=j*4+q; f.append((s,s+1,s+5,s+4))
        me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f); o=bpy.data.objects.new('b',me); S.collection.objects.link(o); fin(o,M([c1,c2,0xfff4e0][i%3],.45))
    b=M(0xa8743c,.8); box(0,0,-.85,.34,.34,.28,b,.05); [tube((sx*.15,sy*.15,-.72),(sx*.24,sy*.24,-.12),.012,M(0x333333)) for sx in(-1,1) for sy in(-1,1)]; ball(0,0,-.30,.09,M(0xffc861,em=6)); [ball(x,-.05,-.62,.07,M(SK,.6)) for x in(-.07,.08)]
def ballon1(): _balloon(0xe8412f,0xffb52e)
def ballon2(): _balloon(0x2f7fd6,0x35c7c0)
def vlieger():
    m=M(0xff4d5e,.4); m2=M(0xffd43b,.4); shape([(0,.9),(-.55,.15),(0,-.75)],.04,m,.0); shape([(0,.9),(.55,.15),(0,-.75)],.04,m2,.0); p=[(0,-.75),(.18,-1.1),(-.05,-1.45),(.2,-1.8),(0,-2.15)]
    for a,b in zip(p,p[1:]): tube((a[0],0,a[1]),(b[0],0,b[1]),.02,M(0xffffff)); box(b[0],0,b[1],.22,.03,.12,M(0x3f8cff,.5),.02)
def stoom():
    _hull(3.6,.8,.95,M(0x8f1d1d,.35),M(0x9a7446,.7),.42); w=M(0xf4efe2,.5); y=M(0xffe9a0,em=1.2); box(-.6,0,1.35,2.6,1.0,.7,w,.06); [cyl(-1.6+i*.42,-.51,1.38,.11,.04,y,.01,(math.pi/2,0,0)) for i in range(6)]; box(-1.3,0,2.0,1.0,.9,.6,w,.06); [box(-1.55+i*.3,-.46,2.05,.2,.03,.26,y,.01) for i in range(3)]; cyl(.1,0,2.35,.24,1.3,M(0x20242c,.4),.04); cyl(.1,0,2.72,.25,.28,M(0xe0403a,.4),.02)
    tube((2.3,0,1.0),(2.3,0,3.4),.04,M(0x6b4a2a)); shape([(0,0),(.95,-.22),(0,-.46)],.03,M(0xffc21a,.6),0,loc=(2.32,0,3.4)); tube((-3.0,0,1.3),(-3.0,0,2.4),.03,M(0x6b4a2a)); [box(-3.35,0,2.28-i*.16,.6,.03,.15,M(c,.6),0) for i,c in enumerate((0xc8102e,0xffffff,0x1f4e9c))]
    x=1.2; tube((x,0,.95),(x,0,1.65),.27,M(0xc8102e,.6),.2); tube((x,0,1.6),(x,0,1.72),.2,w); ball(x,0,1.98,.17,M(SK,.6)); ball(x+.03,-.02,1.84,.19,M(0xffffff,.9),(1,1,1.3)); shape([(-.19,0),(-.23,.30),(0,.58),(.23,.30),(.19,0)],.18,M(0xc8102e,.5),.02,loc=(x,0,2.10)); box(x,-.1,2.32,.05,.03,.34,M(0xffc21a,.3,1),.01); box(x,-.1,2.32,.22,.03,.05,M(0xffc21a,.3,1),.01); tube((x+.42,0,.95),(x+.42,0,2.5),.03,M(0xffc21a,.3,1))
    [box(1.9+i*.36,0,1.12,.3,.4,.3,M(c,.5),.04) for i,c in enumerate((0x35c78a,0x3f8cff))]
def slee():
    g=M(0xffcf5a,.25,.6); r=M(0xc8102e,.35); box(-2.6,0,.62,1.2,.6,.5,r,.14); shape([(-.62,0),(-.75,.62),(-.45,.55),(-.3,.0)],.6,r,.05,loc=(-2.6,0,.8)); tube((-3.3,-.2,.18),(-1.8,-.2,.18),.04,g); tube((-1.8,-.2,.18),(-1.55,-.2,.45),.04,g); [tube((x,-.2,.2),(x,-.2,.42),.03,g) for x in(-3,-2.2)]
    tube((-2.5,0,.9),(-2.5,0,1.42),.26,r,.2); ball(-2.45,0,1.66,.17,M(SK,.6)); ball(-2.40,-.03,1.55,.2,M(0xffffff,.9),(1,1,1.1)); tube((-2.48,0,1.78),(-2.66,0,2.10),.17,r,.05); ball(-2.68,0,2.13,.07,M(0xffffff)); ball(-3.05,0,1.25,.36,M(0x8a5a34,.9))
    for i in range(3):
        x=-.3+i*1.45; m=M(0x9a6a40,.7); d=M(0x5a3a22,.7); tube((x-.34,0,.86),(x+.28,0,.90),.19,m); tube((x+.30,0,.95),(x+.52,0,1.30),.10,m); ball(x+.60,0,1.40,.13,m,(1.35,.9,.9)); ball(x+.78,0,1.37,.05,M(0xff2a2a,em=4) if i==2 else M(0x2a1c14)); [tube((x+.52,sd*.08,1.5),(x+.42,sd*.2,1.86),.022,d) for sd in(-1,1)]; [tube((x+.47,sd*.14,1.68),(x+.62,sd*.22,1.86),.018,d) for sd in(-1,1)]
        for q,a in((-.30,-.35),(-.24,-.10),(.20,.42),(.26,.20)): tube((x+q,0,.74),(x+q+a*.5,0,.44),.05,m); tube((x+q+a*.5,0,.44),(x+q+a*1.1,0,.28),.04,d)
        tube((x-.6,0,1.0),(x+.35,0,1.05),.015,g)
def tas_(x,z,c,k=1): box(x,-.16,z,.24*k,.14,.30*k,M(c,.5),.02); torus(x,-.16,z+.19*k,.07,.012,M(c,.5),(math.pi/2,0,0))
def _win(ph): walker(ph,0xd8406a,0x2b3346,0xc98a3a); sw=.18*math.sin(ph); tas_(.18-sw,.78,0xffc93a); tas_(-.14+sw,.76,0x2f9fe0,1.1)
def winkel1(): _win(0)
def winkel2(): _win(math.pi/2)
def winkel3(): _win(math.pi)
def winkel4(): _win(-math.pi/2)
def _stel(ph): walker(ph,0x2f5fa8,0x39404e,0x4a3020,-.42); walker(ph+.6,0xe8e2d4,0x7a2f4a,0x2c1a10,.42,hat=0x35c78a); tas_(.72,.74,0xe8402f,1.15)
def stel1(): _stel(0)
def stel2(): _stel(math.pi/2)
def stel3(): _stel(math.pi)
def stel4(): _stel(-math.pi/2)
def taxi():
    _hull(1.9,.55,.50,M(0x14181f,.2),M(0xffc21a,.4),.22); y=M(0xffc21a,.25); box(-.25,0,.78,1.5,.80,.50,y,.10); box(-.2,0,1.18,1.25,.74,.34,M(0x22344a,.08),.08); box(-.25,0,1.40,1.35,.80,.07,y,.03); [box(-.75+i*.25,-.41,.66,.13,.03,.13,M(0x14181f if i%2 else 0xffffff,.4),0) for i in range(6)]; ball(1.55,-.1,.80,.07,M(0xfff3a0,em=3)); tube((-1.6,0,.6),(-1.6,0,1.25),.02,M(0x888888)); box(-1.78,0,1.14,.34,.02,.2,M(0x1fa85a,.6),0)
def schip():
    _hull(5.6,.95,.80,M(0x1f3a4a,.35),M(0x8a5a3a,.7),.16); r=M(0xa03a2a,.5); [box(-3.6+i*1.45,0,.98,1.38,1.3,.42,r if i%2 else M(0x8a8f96,.4),.05) for i in range(5)]; w=M(0xf4f4ee,.4); box(4.0,0,1.45,1.5,1.2,1.1,w,.07); box(4.0,-.62,1.72,1.2,.03,.4,M(0xffe9a0,em=.9),.02); box(4.1,0,2.35,.9,1.0,.62,w,.06); box(4.1,-.52,2.42,.72,.03,.34,M(0x22344a,.08),.02); tube((4.4,0,2.6),(4.4,0,3.5),.03,M(0x888888)); box(4.10,0,3.35,.6,.02,.34,M(0xc8102e,.6),0); box(4.10,-.005,3.24,.6,.02,.11,M(0x1f4e9c,.6),0); tube((-4.9,0,.9),(-4.9,0,1.9),.03,M(0x888888))
def _tram(c1,c2,c3):
    r=M(c1,.25); w=M(c2,.3); y=M(0xffe9a0,em=1.3); k=M(0x2a2f38,.6); b=M(c3,.3)
    for i in range(3):
        x=-3.4+i*3.4; box(x,0,.62,3.25,.9,.62,r,.10); box(x,0,.98,3.27,.91,.12,b,.03); box(x,0,1.28,3.25,.88,.80,w,.10); [box(x-1.2+q*.60,-.45,1.32,.48,.04,.46,y,.03) for q in range(5)]; box(x,0,.22,2.2,.7,.26,k,.05); box(x,0,1.75,2.2,.5,.12,M(0xaab4c0),.03)
    box(5.02,-.3,1.25,.10,.4,.6,M(0x1d2c40,.08),.04); ball(5.05,-.3,.62,.10,M(0xfff3a0,em=3)); tube((0,0,1.8),(.4,0,2.35),.03,k); tube((.4,0,2.35),(0,0,2.8),.03,k)
def tramro(): _tram(0x1f4f8f,0xdfe5ea,0x4fbf5a)
def tramdh(): _tram(0xc23a2a,0xf0e6cc,0xb8923a)
def _ruiter(ph):
    m=M(0x7a4526,.6); d=M(0x2a1a12,.7); tube((-.62,0,1.12),(.50,0,1.18),.27,m); tube((.55,0,1.28),(.98,0,1.86),.16,m); ball(1.12,0,1.90,.15,m,(1.35,.8,.85)); tube((1.1,0,1.88),(1.36,0,1.72),.10,m,.07); [ball(.98,q,2.08,.05,m,(.6,.5,1.3)) for q in(-.07,.07)]; tube((.48,0,1.52),(.90,0,2.02),.07,d); tube((-.85,0,1.25),(-1.08,0,.62+.06*math.sin(ph*2)),.07,d,.03)
    for i,(x,q) in enumerate(((-.58,-.12),(-.50,.12),(.42,-.12),(.50,.12))): a=.42*math.sin(ph+(0,math.pi,math.pi,0)[i]); kn=(x+a*.45,q,.62); tube((x,q,1.02),kn,.10,m,.06); tube(kn,(x+a*(.9 if a>0 else .6),q,.10+(.16 if a<-.1 else 0)),.055,m,.05)
    j=M(0xc8102e,.6); s=M(SK,.6); tube((-.05,0,1.48),(.02,0,2.02),.16,j); ball(.05,0,2.30,.15,s); ball(.04,0,2.38,.165,M(0x1c2430,.3),(1.05,1,.75)); tube((-.04,-.2,1.42),(.18,-.30,1.02),.085,M(0xe8e2d4,.7)); tube((.18,-.30,1.02),(.10,-.30,.72),.075,M(0x1c1614,.4)); tube((.02,-.16,1.92),(.42,-.12,1.62),.05,j)
def ruiter1(): _ruiter(.4)
def ruiter2(): _ruiter(.4+math.pi/2)
def ruiter3(): _ruiter(.4+math.pi)
def ruiter4(): _ruiter(.4-math.pi/2)
# ---------- huisdieren ----------
def eyes(xs,y,z,r,st,iris=0x2a1c12,side=0):
    for x in xs:
        if st in('open','look'):
            ball(x,y,z,r,M(iris,.05,coat=1)); o=-.38 if st=='look' else 0; ball(x-r*.30+o*r*.6,y-r*.82,z+r*.38,r*.30,M(0xffffff,em=1.5)); ball(x+r*.32+o*r*.3,y-r*.88,z-r*.32,r*.13,M(0xffffff,em=1.2))
        elif st=='dicht': torus_arc(x,y-r*.55,z+r*.25,r*.85,r*.14,math.pi,2*math.pi)
        else: torus_arc(x,y-r*.55,z-r*.35,r*.85,r*.17,0,math.pi)
def torus_arc(x,y,z,R,r,a0,a1,c=0x2a1c12):
    m=M(c,.4); p=[(x+R*math.cos(a0+(a1-a0)*i/10),y,z+R*.75*math.sin(a0+(a1-a0)*i/10)) for i in range(11)]
    for a,b in zip(p,p[1:]): tube(a,b,r,m)
def kat(st,acc=None):
    o=M(0xf59a3c,.75,coat=.1); d=M(0xd97622,.75,coat=.1); w=M(0xfff3e4,.75,coat=.1); pk=M(0xff9fae,.5); HZ=.52
    if st.startswith('slaap'):
        b=1.03 if st=='slaap2' else 1; ball(.05,.1,-.42,.80,o,(1.18,.85,.62*b)); ball(-.62,-.34,-.46,.44,o,(1.05,.95,.88)); [shape([(-.15,0),(0,.30),(.15,0)],.14,o,.05,loc=(-.62+q,-.30,-.14),rot=(0,q*.7,0)) for q in(-.25,.25)]; ball(-.66,-.66,-.56,.17,w,(1.2,.6,.8)); ball(-.66,-.78,-.50,.045,pk); eyes((-.84,-.46),-.72,-.42,.085,'dicht')
        p=[(.95,-.05,-.62),(.85,-.55,-.72),(.35,-.78,-.76),(-.15,-.82,-.78)]; [tube(a,q,.13,o if i<2 else w) for i,(a,q) in enumerate(zip(p,p[1:]))]; [box(x,-.18-.3*0,.06*b-abs(x-.2)*.12,.10,.7,.10,d,.04) for x in(-.0,.28,.56)]; return
    ball(0,.10,-.52,.60,o,(1.0,.85,1.05)); ball(0,-.28,-.52,.38,w,(.85,.55,1.1)); [ball(x,-.42,-.98,.19,w if 1 else o,(.95,1.2,.65)) for x in(-.25,.25)]; [tube((x,-.30,-.45),(x,-.40,-.92),.135,o) for x in(-.25,.25)]
    ball(0,-.02,HZ,.66,o,(1.10,.92,.92)); ball(0,-.50,HZ-.22,.27,w,(1.25,.62,.82)); ball(0,-.70,HZ-.10,.065,pk,(1.3,.7,.8))
    for q in(-1,1): shape([(-.24,0),(.02,.46),(.25,0)],.20,o,.07,loc=(q*.40,0,HZ+.44),rot=(0,q*.28,0)); shape([(-.13,0),(.01,.27),(.14,0)],.06,pk,.03,loc=(q*.40,-.12,HZ+.49),rot=(0,q*.28,0))
    [box(x,-.36,HZ+.50-abs(x)*.25,.075,.26,.20,d,.03,(-.5,0,0)) for x in(-.17,0,.17)]
    tl=.18 if st=='blij2' else -.06 if st=='blij' else .05; p=[(.45,.35,-.92),(.88,.30,-.78),(1.02+tl*.5,.25,-.36),(.92+tl,.22,.02)]; [tube(a,q,.115,o if i<2 else d) for i,(a,q) in enumerate(zip(p,p[1:]))]
    eyes((-.28,.28),-.52,HZ+.06,.135,'blij' if st.startswith('blij') else st,0x1d2a1a)
    if st.startswith('blij'): ball(0,-.70,HZ-.27,.10,M(0x9c3340,.6),(1,.5,.8)); [ball(x,-.50,HZ-.16,.10,M(0xffb09a,.8),(1.2,.4,.7)) for x in(-.46,.46)]
    else: [torus_arc(x,-.73,HZ-.20,.075,.016,math.pi,2*math.pi) for x in(-.07,.07)]
    [tube((q*.30,-.62,HZ-.20+k*.05),(q*.72,-.60,HZ-.22+k*.12),.010,w) for q in(-1,1) for k in(-1,0,1)]
    hat(acc,HZ+.52,.52,HZ+.06,.28,-.60,-.02)
def hond(st,acc=None):
    b=M(0xc98a54,.75,coat=.1); d=M(0x7a4a2a,.75,coat=.1); w=M(0xfff6ea,.75,coat=.1); n=M(0x1c1614,.15); HZ=.50
    if st.startswith('slaap'):
        q=1.03 if st=='slaap2' else 1; ball(.10,.1,-.46,.78,b,(1.25,.85,.60*q)); ball(-.66,-.36,-.50,.42,b,(1.05,.95,.85)); ball(-.80,-.72,-.66,.24,w,(1.15,.9,.72)); ball(-.84,-.93,-.58,.085,n,(1.2,.8,.8)); [ball(-.66+s*.43,-.50,-.40,.21,d,(.6,.8,1.25)) for s in(-1,1)]; eyes((-.80,-.46),-.72,-.42,.08,'dicht'); [ball(x,-.80,-.86,.16,w,(1.5,1.1,.7)) for x in(-.28,.12)]; tube((1.0,0,-.55),(1.18,-.3,-.72),.10,b); return
    ball(0,.10,-.52,.60,b,(1.0,.88,1.05)); ball(0,-.30,-.48,.38,w,(.82,.55,1.15)); [ball(x,-.44,-.98,.20,w,(.95,1.25,.62)) for x in(-.28,.28)]; [tube((x,-.30,-.45),(x,-.42,-.92),.14,b) for x in(-.28,.28)]
    ball(0,0,HZ,.62,b,(1.06,.92,.95)); ball(0,-.22,HZ+.22,.30,w,(.42,1.05,1.05)); ball(0,-.56,HZ-.20,.30,w,(1.15,.85,.78)); ball(0,-.83,HZ-.08,.11,n,(1.25,.7,.85))
    [ball(q*.64,-.02,HZ-.02,.27,d,(.52,.8,1.45)) for q in(-1,1)]; ball(.28,-.38,HZ+.12,.24,d,(1,.6,1.05))
    tl=.22 if st=='blij2' else -.10 if st=='blij' else 0; tube((.45,.4,-.80),(.86+tl,.3,-.46),.10,b); tube((.86+tl,.3,-.46),(.92+tl*1.6,.28,-.20),.09,w)
    eyes((-.26,.26),-.55,HZ+.10,.12,'blij' if st.startswith('blij') else st)
    if st.startswith('blij'): ball(.03,-.80,HZ-.40,.13,M(0xff7d90,.5),(.85,.5,1.35))
    else: [torus_arc(x,-.84,HZ-.24,.08,.018,math.pi,2*math.pi) for x in(-.08,.08)]
    torus(0,-.02,-.06,.50,.065,M(0x2f7fd6,.4),(.12,0,0)); ball(0,-.56,-.16,.09,M(0xffc93a,.2,.8)); hat(acc,HZ+.52,.50,HZ+.10,.26,-.62,0)
def uil(st,acc=None):
    b=M(0x8f7a66,.8,coat=.05); d=M(0x5f4d3f,.8,coat=.05); w=M(0xf6eadb,.8,coat=.05); y=M(0xffb52e,.4); HZ=.42; sl=st.startswith('slaap'); q=1.03 if st=='slaap2' else 1
    ball(0,.05,-.34,.72,b,(.98,.85,1.05*q)); ball(0,-.32,-.42,.50,w,(.95,.62,1.10*q)); [ball((i-(1.5 if r%2 else 1))*.24,-.60+r*.01,-.18-r*.20,.055,d,(1.3,.5,.7)) for r in range(4) for i in range(4 if r%2 else 3)]
    up=.38 if st=='blij2' else .16 if st=='blij' else 0
    for s in(-1,1): o=ball(s*(.68+up*.35),.0,-.34+up*.5,.46,d,(.36,.72,1.15)); o.rotation_euler=(0,-s*(.12+up*1.6),0); [ball(s*(.20+k*.11),-.42,-1.04,.075,y,(.8,1.5,.6)) for k in(-.6,.4,1.4)]
    ball(0,0,HZ,.62,b,(1.14,.92,.86)); [shape([(-.20,0),(s*.16,.40),(.20,0)],.20,d,.07,loc=(s*.46,-.02,HZ+.36),rot=(0,s*.35,0)) for s in(-1,1)]
    [ball(s*.27,-.36,HZ+.02,.31,w,(1,.62,1)) for s in(-1,1)]; tube((0,-.60,HZ-.04),(0,-.72,HZ-.20),.075,y,.02)
    if sl: eyes((-.27,.27),-.50,HZ+.0,.17,'dicht')
    elif st.startswith('blij'): eyes((-.27,.27),-.50,HZ+.02,.17,'blij')
    elif st=='dicht': eyes((-.27,.27),-.50,HZ+.02,.17,'dicht')
    else: [ball(s*.27,-.45,HZ+.02,.20,y,(1,.55,1)) for s in(-1,1)]; eyes((-.27,.27),-.50,HZ+.02,.135,st,0x120c08)
    hat(acc,HZ+.44,.54,HZ+.02,.27,-.62,0)
def hat(a,z,r,ez,ex,ey,y0):
    if a=='muts':
        w=M(0xffffff,.95,coat=0); c=M(0xd6202c,.7,coat=.1); torus(0,y0,z-.02,r*.78,.12,w); p=[(0,y0,z+.02),(.06,y0,z+.36),(.28,y0,z+.60),(.56,y0-.05,z+.52)]; rr=[r*.76,r*.50,r*.28,.09]; [tube(p[i],p[i+1],rr[i],c,rr[i+1]) for i in range(3)]; ball(.60,y0-.05,z+.48,.13,w)
    elif a=='feest':
        lathe([(r*.62,0),(0,.78)],M(0x9b5cff,.4),loc=(0,y0,z)); [torus(0,y0,z+t,r*.62*(1-t/.78)+.01,.03,M(c,.4)) for t,c in((.12,0xffd43b),(.34,0x35c78a),(.54,0xff5d73))]; ball(0,y0,z+.80,.11,M(0xffd43b,.5,em=.3))
    elif a=='bril':
        k=M(0x14181f,.08); [ball(s*ex,ey-.05,ez,.20,k,(1.12,.35,.92)) for s in(-1,1)]; tube((-ex*.5,ey-.10,ez+.06),(ex*.5,ey-.10,ez+.06),.03,k); [tube((s*(ex+.18),ey-.02,ez+.06),(s*(ex+.36),ey+.45,ez+.08),.025,k) for s in(-1,1)]
    elif a=='sjaal':
        c=M(0x2f9e8f,.9,coat=0); c2=M(0xffe08a,.9,coat=0); zz=-.05; torus(0,-.02,zz,.46,.13,c,(.1,0,0)); tube((.18,-.50,zz-.05),(.26,-.60,zz-.48),.10,c); box(.265,-.62,zz-.50,.22,.12,.10,c2,.03)
D='kat','hond','uil'
P=['open','dicht','look','blij','blij2','slaap1','slaap2']
# naam: (px breed, px hoog, wereldbreedte, midden x, midden z)
B={'bike1':(26,28,1.95,0,1.02),'loop1':(30,30,2.1,.15,1.02),'plu1':(30,34,2.1,.15,1.18),'sch1':(26,26,1.9,.05,.9),'roei1':(56,30,3.2,0,.74),'zeil':(44,58,2.9,0,1.85),'zwaan':(60,18,4.4,-.35,.55),'tram':(128,34,10.8,0,1.35),'tractor':(54,32,4.3,-.8,1.1),'ballon1':(72,92,2.62,0,.64),'vlieger':(26,56,1.5,0,-.6),'stoom':(150,84,7.8,-.1,1.75),'slee':(150,48,8.0,-.35,1.05)}
B.update({'winkel1':(18,28,1.28,.02,1.0),'stel1':(30,29,2.05,.05,1.0),'taxi':(48,24,4.0,0,.9),'schip':(170,54,11.6,0,1.65),'tramro':(128,34,10.8,0,1.35),'tramdh':(128,34,10.8,0,1.35),'ruiter1':(42,38,2.85,.12,1.28)})
AL={}
for k,v in B.items(): AL[k]=v
for a,b in(('bike1',('bike2','kid1','kid2','kidb1','kidb2')),('loop1',('loop2','loop3','loop4')),('plu1',('plu2','plu3','plu4')),('sch1',('sch2','scha1','scha2')),('roei1',('roei2',)),('ballon1',('ballon2',)),('winkel1',('winkel2','winkel3','winkel4')),('stel1',('stel2','stel3','stel4')),('ruiter1',('ruiter2','ruiter3','ruiter4'))):
    for q in b: AL[q]=B[a]
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=64; S.cycles.use_denoising=True; S.cycles.max_bounces=6; R.film_transparent=True; R.threads_mode='FIXED'; R.threads=4; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
def lights():
    for loc,e,s,col in(((-3.2,-3.6,4.6),420,2.2,(1,.96,.9)),((3.6,-2.4,1.2),130,2.5,(.7,.82,1)),((0,3.2,3.4),320,2.0,(1,1,1))):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
def shot(n,cam,ortho,rx,ry,look):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); o.location=cam
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    else: c.lens=72
    o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler(); S.camera=o; R.resolution_x=rx; R.resolution_y=ry; R.filepath='/w/lev/%s.png'%n; bpy.ops.render.render(write_still=True); print('FIG',n,flush=True)
want=sys.argv[-1].split(','); al=want==['alle']
for n,(pw,ph,ws,cx,cz) in AL.items():
    if not al and n not in want: continue
    reset(); globals()[n]()
    s=bpy.data.lights.new('s','SUN'); s.energy=3.4; s.angle=.1; s.color=(1,.96,.9); q=bpy.data.objects.new('s',s); q.rotation_euler=(.85,-.25,.35); S.collection.objects.link(q)
    shot(n,(cx,-20,cz+3.0),ws*max(1,ph/pw),pw*8,ph*8,(cx,0,cz))
for d in D:
    for p in P:
        n=d+'_'+p
        if not al and n not in want and d not in want: continue
        reset(); globals()[d](p); lights(); shot(n,(.55,-7.4,1.35),0,384,384,(0,0,.02))
    for a in('muts','feest','bril','sjaal'):
        n=d+'_'+a
        if not al and n not in want and d not in want: continue
        reset(); 
        globals()[d]('open',None); base=list(S.collection.all_objects)
        for o in base: o.is_holdout=True
        {'kat':lambda:hat(a,.52+.52,.52,.58,.28,-.60,-.02),'hond':lambda:hat(a,.50+.52,.50,.60,.26,-.62,0),'uil':lambda:hat(a,.42+.44,.54,.44,.27,-.62,0)}[d](); lights(); shot(n,(.55,-7.4,1.35),0,384,384,(0,0,.02))
