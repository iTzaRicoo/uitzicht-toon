import bpy,bmesh,math,random,sys,os,json,numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/w/bl')
from lights import cfg
X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')[:2],**({'water':8} if X.endswith('_w') else {'mode':'blades','crop':[423,222,164],'samples':32,'out':'/w/out/bowiek_'+X.split('_')[1]} if X.startswith('bowiek') else {}))   # season, hdr, az, sun{}, lights, samples, out, mode(land|blades|sky), scale
if A.get('hdr')=='kloofendal_overcast': A['lights']=.5; A['sun']=[-158,36,1.0,[.92,.96,1],70]      # grijs weer: zacht licht op de velden, hier en daar een lamp aan
R=random.Random(7)
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
SN=A.get('season','bosummer'); season=SN[2:]; season='winter' if season in('wiek','') else season; snow=season=='snow'; bare=season in('winter','snow')
def lin(h): 
    c=[((h>>s)&255)/255 for s in(16,8,0)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(name,col,rough=.8,noise_amt=.25,scale=3,bump=0,col2=None,spec=.3,transl=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec
    tc=n.new('ShaderNodeTexCoord'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale; nz.inputs['Detail'].default_value=6; l.new(tc.outputs['Object'],nz.inputs['Vector'])
    rp=n.new('ShaderNodeValToRGB'); c=lin(col); d=lin(col2) if col2 else [x*(1-noise_amt) for x in c[:3]]+[1]
    rp.color_ramp.elements[0].position=.35; rp.color_ramp.elements[1].position=.65; rp.color_ramp.elements[0].color=d; rp.color_ramp.elements[1].color=c
    l.new(nz.outputs['Fac'],rp.inputs['Fac']); last=rp.outputs['Color']
    m['last']=0
    if bump:
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; l.new(nz.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal'])
    if transl:
        tr=n.new('ShaderNodeBsdfTranslucent'); mx=n.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value=transl; l.new(last,tr.inputs['Color']); l.new(b.outputs[0],mx.inputs[1]); l.new(tr.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],n['Material Output'].inputs['Surface'])
    l.new(last,b.inputs['Base Color'])
    return m
def snowcap(m,amt=.55):          # white where the surface looks up
    if not snow: return m
    n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; src=b.inputs['Base Color'].links[0].from_socket
    g=n.new('ShaderNodeNewGeometry'); s=n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'],s.inputs[0]); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=amt-.12; r.color_ramp.elements[1].position=amt+.05; l.new(s.outputs['Z'],r.inputs['Fac'])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(r.outputs['Color'],mx.inputs[0]); l.new(src,mx.inputs[6]); mx.inputs[7].default_value=(.86,.9,.97,1); l.new(mx.outputs[2],b.inputs['Base Color']); return m
def obj(name,verts,faces,m,loc=(0,0,0),rot=0,smooth=False,mats=None,fm=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.validate()
    for x in (mats or [m]): me.materials.append(x)
    if fm: 
        for p,k in zip(me.polygons,fm): p.material_index=k
    if smooth: me.shade_smooth()
    o=bpy.data.objects.new(name,me); o.location=loc; o.rotation_euler[2]=rot; S.collection.objects.link(o); return o
def emis(name,col,st):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; b=n['Principled BSDF']; b.inputs['Base Color'].default_value=(.02,.03,.04,1); b.inputs['Roughness'].default_value=.08; b.inputs['Emission Color'].default_value=lin(col); b.inputs['Emission Strength'].default_value=st; return m
L=A.get('lights',0)
# ---------- kleuren per seizoen
G={'winter':(0x4a5429,0x3a4220),'snow':(0xe8eef6,0xdfe7f0),'spring':(0x57772c,0x3f5f22),'summer':(0x4a6b28,0x36521e),'autumn':(0x635f2c,0x4c4622)}[season]
F={'winter':0x3c4a2a,'snow':0x55604a,'spring':0x5f8a34,'summer':0x365a24,'autumn':0xa85a26}[season]
grass=mat('gras',G[0],.95,scale=.55,col2=G[1],bump=.35)
if snow: grass.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6
bark=snowcap(mat('schors',0x4a3f35,.95,scale=8),.35)
# Bollenstreek: tulpenvelden in banen tot aan de duinen, een grondzeiler aan de ringvaart, de tocht met het ophaalbruggetje, de bollenschuur
SLP=.088; VX=572
def hz(x,y):
    if y<124: return -1.2
    a=min(1,(y-124)/5.0); z=.9*a*a*(3-2*a)+.10*noise.noise(Vector((x*.06,y*.06,3)))*a
    if y>131: z+=SLP*(min(y,540)-131)
    f=max(0,(y-620)/900.0); r=noise.fractal(Vector((x*.0019+4,y*.0013,7.7)),1,2,5)
    return z+min(1,f)*(22+46*max(-.3,r))*(1+.6*f)
def bank(x): return .35*math.sin(x*.11)+1.3*noise.noise(Vector((x*.03,0,1)))
def gz(x,y): k=bank(x); return hz(x,y+k*2 if y<131 else y)
PX=lambda px,y:(px-512)/996*y
U=lambda x,y:x-(VX-512)/996*(y-128)            # dwars op de banen: die lopen naar het verdwijnpunt
TU=PX(592,128); TW=3.1                          # de tocht: midden en halve breedte bij u
CR=[(203,1.7),(322,2.2)]                        # dwarssloten
SL=[-128,-92,-57,-24,34,71,108,146]             # sloten met de banen mee (u)
def sloot(x,y):
    u=U(x,y); d=abs(u-TU)-TW if y>120 else 9
    if y>139:
        for s in SL: d=min(d,abs(u-s)-1.1)
        for c,w in CR: d=min(d,abs(y-c)-w)
    return d
NX,NY=300,170; vs=[];fs=[]
for j in range(NY):
    t=j/(NY-1); y=118+(3000-118)*t**2.9
    for i in range(NX):
        x=(i/(NX-1)-.5)*(y*1.5+70); vs.append((x,y,-1.3 if abs(U(x,y)-TU)<TW+.4 and y<141 else hz(x,y+bank(x)*2 if y<131 else y)-(1.4 if 138.5<y<539 else 0)))
for j in range(NY-1):
    for i in range(NX-1): a=j*NX+i; fs.append((a,a+1,a+NX+1,a+NX))
if A['mode']!='blades': obj('grond',vs,fs,grass,smooth=True)
# ---------- water
def water():
    m=bpy.data.materials.new('water'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(.012,.022,.028,1); b.inputs['Roughness'].default_value=.035; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=.9
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.16,.62,1); l.new(tc.outputs['Object'],mp.inputs['Vector'])
    a=n.new('ShaderNodeTexNoise'); a.noise_dimensions='4D'; m['x']=1; a.name='golf'; a.inputs['Scale'].default_value=1.0; a.inputs['Detail'].default_value=5; a.inputs['Roughness'].default_value=.55; l.new(mp.outputs[0],a.inputs['Vector'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=A.get('ripple',.10); bp.inputs['Distance'].default_value=.10; l.new(a.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal']); return m
if A['mode']!='blades': obj('water',[(-400,.5,0),(400,.5,0),(400,132,0),(-400,132,0)],[(0,1,2,3)],water())
if A['mode']!='blades':
    # ---------- velden: percelen tussen de sloten, met bedden die op het verdwijnpunt af lopen
    dvx=(VX-512)/996; XU=lambda u,y:u+dvx*(y-128); zz=lambda y:.9+SLP*(min(y,540)-131)
    aarde=mat('aarde',{'winter':0x43352a,'snow':0xe6ecf4,'spring':0x5b4836,'summer':0x5f4c38,'autumn':0x4d3b2d}[season],.95,scale=.9,noise_amt=.35,bump=.3)
    def rand_(nm,c,c2,rough=.85,tr=.22,sc=2.6): return mat(nm,c,rough,scale=sc,col2=c2,transl=0 if snow else tr)
    SOORT={}
    KL={'rood':(0xc21f1e,0x6e2416),'geel':(0xecc22a,0xa8881e),'roze':(0xe283a8,0x9c5a72),'wit':(0xebe7da,0xa9b48c),'oranje':(0xe67f2c,0x9a5420),'paars':(0x733a86,0x443a50),'blauw':(0x6d68b0,0x474a70),'zalm':(0xe8a68a,0xa8765a),'donker':(0x7a1a34,0x46202a)}
    gr=(0x5f8a3a,0x3c6126)
    if season=='spring': SOORT={k:(rand_('t'+k,*v),.46) for k,v in KL.items()}; SOORT['groen']=(rand_('groen',*gr),.34); RY=['rood','geel','roze','wit','paars','oranje','groen','zalm','geel','rood','blauw','wit','donker','roze','geel','groen','oranje','rood']
    elif season=='summer': SOORT={'graan':(rand_('graan',0xd3b45c,0xa98a3c),.95),'aard':(rand_('aard',0x4c7a30,0x2f5420),.55),'biet':(rand_('biet',0x5f9238,0x3d6a26),.42),'gras':(rand_('grs',0x6d9440,0x4f7430),.2),'dahl':(rand_('dahl',0xe0566a,0x4c7030),.7),'glad':(rand_('glad',0xf0b8c8,0x56803a),.7),'stop':(rand_('stop',0xc8b070,0x9c8448),.16)}; RY=['aard','graan','graan','biet','dahl','gras','graan','aard','glad','biet','stop','graan','gras','aard','biet','graan']
    elif season=='autumn': SOORT={'ploeg':(rand_('ploeg',0x5a4434,0x3c2d22,tr=0),.22),'mos':(rand_('mos',0xd2c040,0x6f8a34),.6),'gras':(rand_('grs',0x66803a,0x4a622c),.2),'rog':(rand_('rog',0x7d9c4a,0x55702f),.25),'stro':(rand_('stro',0xb89a5c,0x8a7040),.24)}; RY=['ploeg','rog','ploeg','mos','gras','ploeg','stro','rog','ploeg','gras','mos','ploeg','stro']
    elif season=='winter': SOORT={'stro':(rand_('stro',0xb29a68,0x856c44,tr=0),.24),'ploeg':(rand_('ploeg',0x4c3b2e,0x33271e,tr=0),.2),'rog':(rand_('rog',0x5f7a3c,0x445c2c),.18),'gras':(rand_('grs',0x56683a,0x414f2a),.15)}; RY=['stro','ploeg','stro','rog','ploeg','stro','gras','stro','ploeg','rog']
    else: SOORT={'wit':(rand_('sn1',0xeef3f9,0xd9e2ee),.22),'wit2':(rand_('sn2',0xe4ebf4,0xc9d3e0),.16),'stro':(rand_('sn3',0xe6e2d6,0xa8946c,sc=1.4),.26)}; RY=['wit','stro','wit2','wit','stro','wit2','wit']
    KOP={}; KPM={}      # per m2, hoogte, breedte, lengte van de bloem of aar
    if season=='spring': KOP={k:(9,.46,1.5,1.35) for k in KL}
    elif season=='summer': KOP={'dahl':(5,.72,1.5,.8),'glad':(6,.85,.9,2.4),'graan':(16,.98,.45,2.2)}
    elif season=='autumn': KOP={'mos':(12,.62,.9,1.0)}
    for k in KOP: KPM[k]=mat('kop'+k,(KL[k] if season=='spring' else {'dahl':(0xd8405c,0xe88a3a),'glad':(0xf0a8c0,0xf4ece0),'graan':(0xdcbc64,0xb48f40),'mos':(0xe0cc3a,0xb8a42a)}[k])[0],.6,scale=.9,col2=(KL[k] if season=='spring' else {'dahl':(0xd8405c,0xe88a3a),'glad':(0xf0a8c0,0xf4ece0),'graan':(0xdcbc64,0xb48f40),'mos':(0xe0cc3a,0xb8a42a)}[k])[1] if season!='spring' else None,noise_amt=.22,transl=.3)
    # de grenzen van de percelen in u, met de sloten ertussen
    KV=[(TU+TW+.5,36)]; u=37.6
    while u<330: KV.append((u,u+33.5)); u+=35.6
    u=TU-TW-.5
    while u>-360: KV.append((u-33.5,u)); u-=35.6
    YB=[(137.5,CR[0][0]-CR[0][1]),(CR[0][0]+CR[0][1],CR[1][0]-CR[1][1]),(CR[1][0]+CR[1][1],536)]
    WERF=[(-14.5,TU-TW-.5,137.5,163),(19,40,189,212)]      # molenwerf en erf: gras, geen bloemen
    erf=mat('erfgras',G[0],.95,scale=.5,col2=G[1],bump=.2); np_=np.random.default_rng(5); nb=0
    for (u0,u1) in KV:
        for bi,(y0,y1) in enumerate(YB):
            if XU(u1,y1)<-.60*y1-20 or XU(u0,y1)>.60*y1+20: continue
            c=[(XU(u,y),y) for u,y in((u0,y0),(u1,y0),(u1,y1),(u0,y1))]; obj('kavel',[(x,y,zz(y)) for x,y in c]+[(x+(0),y,zz(y)-.9) for x,y in c],[(0,1,2,3),(0,4,5,1),(1,5,6,2),(3,2,6,7),(0,3,7,4)],None,mats=[aarde,erf],fm=[0,1,1,1,1])
            obj('berm',[(XU(u0+a,y),y,zz(y)+.03) for a,y in((0,y0),(1.1,y0),(1.1,y1),(0,y1))]+[(XU(u1-a,y),y,zz(y)+.03) for a,y in((1.1,y0),(0,y0),(0,y1),(1.1,y1))]+[(XU(u,y),y,zz(y)+.03) for u,y in((u0,y0),(u1,y0),(u1,y0+1.6),(u0,y0+1.6))],[(0,1,2,3),(4,5,6,7),(8,9,10,11)],erf)
            # banen van ongeveer 5,5 meter, elk drie of vier bedden
            nl=max(3,round((u1-u0-2.6)/5.4)); bw=(u1-u0-2.6)/nl
            for q in range(nl):
                su=u0+1.3+q*bw; k=RY[(int(abs(u0)*.37)+q+bi*5)%len(RY)]; m,h=SOORT[k]; nbd=4 if bw>4.6 else 3; pw=bw/nbd; V=[];Fc=[]
                for b in range(nbd):
                    a0=su+b*pw+.17; a1=su+(b+1)*pw-.17; step=.55 if bi==0 else 1.1 if bi==1 else 2.2; ys=np.arange(y0+2.2,y1-1.2,step); nx=6 if bi==0 else 4; i0=len(V)
                    for y in ys:
                        if any(w0-1<(a0+a1)/2<w1+1 and wy0<y<wy1 for w0,w1,wy0,wy1 in WERF): y_ok=0
                        else: y_ok=1
                        for t in range(nx):
                            e=t in(0,nx-1); uu=a0+(a1-a0)*t/(nx-1); zt=zz(y)+(.02 if e else (h*(1+np_.uniform(-.22,.18))))*y_ok-(.3 if not y_ok else 0); V.append((XU(uu,y)+np_.uniform(-.05,.05),y+np_.uniform(-.2,.2)*step,zt))
                    for r_ in range(len(ys)-1):
                        for t in range(nx-1): z_=i0+r_*nx+t; Fc.append((z_,z_+1,z_+nx+1,z_+nx))
                if V: obj('bed',V,Fc,SOORT['groen'][0] if season=='spring' and bi==0 and k!='groen' else m); nb+=len(Fc)
                if bi==0 and k in KOP:                       # vooraan staan ze er een voor een
                    n_=int((su+bw-su)*(y1-y0-3)*KOP[k][0]); uu=np_.uniform(su+.2,su+bw-.2,n_); fr=((uu-su)%pw)/pw; yy=np_.uniform(y0+2.2,y1-1.4,n_); xx=XU(uu,yy); ok=(fr>.14)&(fr<.86)&(np.abs(xx)<.62*yy)
                    for w0,w1,wy0,wy1 in WERF: ok&=~((uu>w0-1)&(uu<w1+1)&(yy>wy0)&(yy<wy1))
                    xx,yy=xx[ok],yy[ok]; n_=len(xx); hh_=np_.uniform(.86,1.18,n_)*KOP[k][1]; rr_=np_.uniform(.055,.085,n_)*KOP[k][2]; zg=.9+SLP*(yy-131); an=np_.uniform(0,1.57,n_)
                    if n_:
                        ca,sa=np.cos(an)*rr_,np.sin(an)*rr_; q_=KOP[k][3]; P_=np.stack([np.stack([xx,yy,zg+hh_-.05*q_],1)]+[np.stack([xx+a_,yy+b_,zg+hh_+.03*q_],1) for a_,b_ in((ca,sa),(-sa,ca),(-ca,-sa),(sa,-ca))]+[np.stack([xx+np_.uniform(-.02,.02,n_),yy,zg+hh_+.13*q_],1)],1).reshape(-1,3); b_=np.arange(n_)[:,None]*6; F0=np.array([(0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)]); FF=(b_[:,:,None]+F0[None]).reshape(-1,3)
                        me=bpy.data.meshes.new('koppen'); me.vertices.add(len(P_)); me.vertices.foreach_set('co',P_.ravel()); me.loops.add(FF.size); me.loops.foreach_set('vertex_index',FF.ravel()); me.polygons.add(len(FF)); me.polygons.foreach_set('loop_start',np.arange(len(FF))*3); me.update(); me.validate(); me.materials.append(KPM[k]); o_=bpy.data.objects.new('koppen',me); S.collection.objects.link(o_); nb+=len(FF)
    for w0,w1,wy0,wy1 in WERF: obj('werf',[(XU(u,y),y,zz(y)+.10) for u,y in((w0,wy0),(w1,wy0),(w1,wy1),(w0,wy1))],[(0,1,2,3)],erf)
    print('bedden',nb,flush=True)
    # losse bloemen of aren op de voorste percelen, zodat de rand niet glad is
    # het water in de sloten en de tocht
    def slootwater():
        m=water(); m.name='sloot'; n=m.node_tree.nodes; n['golf'].inputs['Scale'].default_value=.7; return m
    slw=slootwater()
    if snow: b_=slw.node_tree.nodes['Principled BSDF']; b_.inputs['Base Color'].default_value=(.10,.14,.18,1); b_.inputs['Roughness'].default_value=.12
    obj('slw',[(-420,139,zz(139)-.5),(420,139,zz(139)-.5),(420,545,zz(540)-.5),(-420,545,zz(540)-.5)],[(0,1,2,3)],slw)
    P=[(122,.0),(131,.06),(139,.45),(152,zz(152)-.47),(545,zz(540)-.47)]; obj('tocht',[(XU(TU+s*(TW+1.2),y),y,z+.012) for y,z in P for s in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],slw)
# ---------- bomen
def tree_bare(seed,h):
    r=random.Random(seed); v=[];f=[]
    def tube(p,q,a,b,n=4):
        d=(q-p); z=d.normalized(); x=z.orthogonal().normalized(); y=z.cross(x); i0=len(v)
        for c,rad in((p,a),(q,b)):
            for k in range(n): t=2*math.pi*k/n; v.append(tuple(c+x*math.cos(t)*rad+y*math.sin(t)*rad))
        for k in range(n): f.append((i0+k,i0+(k+1)%n,i0+n+(k+1)%n,i0+n+k))
    def grow(p,d,ln,rad,dep):
        q=p+d*ln; tube(p,q,rad,rad*.72,5 if dep<2 else 3)
        if dep>=7 or rad<.006: return
        for k in range(2 if dep else 3 if r.random()<.6 else 2):
            ax=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.35))).normalized(); nd=(d+ax*r.uniform(.38,.75)+Vector((0,0,.10))).normalized(); grow(q,nd,ln*r.uniform(.68,.86),rad*r.uniform(.58,.72),dep+1)
        if dep>1 and r.random()<.6: grow(p.lerp(q,.6),(d+Vector((r.gauss(0,.9),r.gauss(0,.9),.1))).normalized(),ln*.55,rad*.45,dep+2)
    grow(Vector((0,0,-.3)),Vector((r.gauss(0,.04),r.gauss(0,.04),1)).normalized(),h*.24,h*.022,0); return v,f
def tree_leaf(seed,h,shape,dens=5200):
    r=random.Random(seed); v,f=tree_bare(seed,h) if shape=='rond' else ([],[]); 
    if shape!='rond': v=[(-.15,0,-.3),(.15,0,-.3),(.0,.2,-.3),(0,0,h*.9)]; f=[(0,1,3),(1,2,3),(2,0,3)]
    nb=len(f); bl=[]
    if shape=='rond':
        for k in range(16): a=r.uniform(0,6.28); q=r.uniform(0,1)**.6; bl.append((Vector((math.cos(a)*h*.30*q,math.sin(a)*h*.30*q,h*(.42+.42*r.random()*(1-.45*q)))),h*r.uniform(.13,.21)))
    elif shape=='populier':
        for k in range(16): t=k/15; bl.append((Vector((r.gauss(0,.2),r.gauss(0,.2),h*(.16+.78*t))),h*.085*(1.15-abs(t-.4))))
    for k in range(dens):
        if shape=='den':
            t=r.random()**1.5; a=r.uniform(0,6.28); rad=h*.20*(1-t)*r.uniform(.55,1)*(1+.25*math.sin(t*60)); c=Vector((math.cos(a)*rad,math.sin(a)*rad,h*(.08+.92*t)-rad*.28))
        else:
            b,q=r.choice(bl); d=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); c=b+d*q*r.uniform(.72,1.05)
        s=r.uniform(.10,.22)*(h/10)*(1.5 if shape=='den' else 1); x=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*s; y=x.cross(Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))).normalized()*s*.7
        i=len(v); v+= [tuple(c-x),tuple(c+y),tuple(c+x),tuple(c-y)]; f.append((i,i+1,i+2,i+3))
    return v,f,nb
if A['mode']!='blades':
    leaf=snowcap(mat('blad',F,.7,scale=.35,noise_amt=.45,transl=0 if snow else .32),.25); pine=snowcap(mat('naald',0x263a22,.8,scale=.5,noise_amt=.4),.15)
    leaf2=mat('blad2',{'autumn':0xc99a35,'spring':0x9dbb52,'summer':0x55802f}.get(season,F),.7,scale=.35,noise_amt=.4,transl=.35)
    kinds=[]
    def proto(v,f,nb,ml,wh):
        me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.materials.append(bark); me.materials.append(ml); mi=np.zeros(len(f),np.int32); mi[nb:]=1; me.polygons.foreach_set('material_index',mi); me.update(); wh.append(me)
    decid=[];pop=[];den=[]
    for k in range(5):
        if bare: v,f=tree_bare(20+k,10); proto(v,f,len(f),leaf,decid)
        else: v,f,nb=tree_leaf(20+k,10,'rond'); proto(v,f,nb,leaf if k%2 else leaf2,decid)
    for k in range(2):
        if bare: v,f=tree_bare(50+k,11); v=[(a*.42,b*.42,c*1.25) for a,b,c in v]; proto(v,f,len(f),leaf,pop)
        else: v,f,nb=tree_leaf(50+k,14,'populier',4200); proto(v,f,nb,leaf,pop)
    for k in range(3): v,f,nb=tree_leaf(70+k,10,'den',3000); proto(v,f,nb,pine,den)
    def put(me,x,y,s,dz=0): o=bpy.data.objects.new('b',me); o.location=(x,y,gz(x,y)+dz); o.scale=(s*R.uniform(.85,1.15),s*R.uniform(.85,1.15),s); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
    n=0
    for k in range(30000):                                # het duinbos en de houtwallen achter de velden
        y=548+1500*R.random()**2.2; x=R.uniform(-.62,.62)*y; d=noise.noise(Vector((x*.0062,y*.0040,11)))
        if d<(-.16 if y<640 else -.02): continue
        put(R.choice(den) if noise.noise(Vector((x*.006,y*.005,30)))>.05 else R.choice(decid),x,y,R.uniform(.75,1.35)*(1 if y<700 else 1.25)); n+=1
        if n>3400: break
    for k,px in enumerate(range(20,300,17)): put(R.choice(pop),PX(px+R.uniform(-2,2),420),420,R.uniform(.95,1.2))      # een rij populieren als windsingel
    for px in range(792,1010,19): put(R.choice(pop),PX(px+R.uniform(-2,2),330),330,R.uniform(.9,1.1))
    for px,y,s in((618,222,1.15),(690,222,1.35),(702,214,1.1),(585,330,1.0),(436,172,1.0),(704,232,1.3),(118,190,1.3),(150,202,1.5),(300,196,1.25),(322,206,1.4),(745,250,1.4),(28,170,1.2),(925,186,1.3),(962,196,1.45),(1004,180,1.2)): put(R.choice(decid),PX(px,y),y,s)
    hv=[];hf=[]; r=random.Random(9)
    for k in range(1500): c=Vector((r.uniform(-3,3),r.uniform(-.45,.45),r.uniform(0,1.25))); x=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*.13; yv=x.cross(Vector((r.gauss(0,1),r.gauss(0,1),1))).normalized()*.1; i=len(hv); hv+=[tuple(c-x),tuple(c+yv),tuple(c+x),tuple(c-yv)]; hf.append((i,i+1,i+2,i+3))
    hm=bpy.data.meshes.new('heg'); hm.from_pydata(hv,[],hf); hm.materials.append(snowcap(mat('heg',0x2c3a20 if season!='autumn' else 0x5a4522,.9,scale=1,noise_amt=.4),.2))
    for px,y,ro in((168,164,.05),(196,164,0),(268,164,0),(640,176,.02),(664,176,0),(690,177,0),(880,166,0),(912,166,.05)): o=bpy.data.objects.new('heg',hm); o.location=(PX(px,y),y,gz(PX(px,y),y)); o.rotation_euler[2]=ro; S.collection.objects.link(o)
    # riet en gras langs het water
    rv=[];rf=[]; r=random.Random(3)
    for k in range(260):
        x,y=r.gauss(0,.9),r.gauss(0,.35); h=r.uniform(.6,1.7); a=r.uniform(0,3.14); w=.022; lx,ly=r.gauss(0,.22),r.gauss(0,.22); i=len(rv); dx,dy=math.cos(a)*w,math.sin(a)*w
        rv+=[(x-dx,y-dy,-.4),(x+dx,y+dy,-.4),(x+lx,y+ly,h)]; rf.append((i,i+1,i+2))
    reed=mat('riet',{'winter':0x86724a,'snow':0xa89868,'spring':0x7f9a45,'summer':0x6f8a3c,'autumn':0xa88a48}[season],.9,scale=2,transl=.3); me=bpy.data.meshes.new('riet'); me.from_pydata(rv,[],rf); me.materials.append(reed)
    for k in range(430):
        x=R.uniform(-78,78); d=noise.noise(Vector((x*.07,0,5)))
        if d<-.10 or abs(x-TU)<TW+1.6: continue
        kk=.35*math.sin(x*.11)+1.3*noise.noise(Vector((x*.03,0,1))); o=bpy.data.objects.new('r',me); o.location=(x,124.2-kk*2+R.uniform(-.8,1.4),.05); q=R.uniform(.7,1.25); o.scale=(q,q,q*(1+.5*d)); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
exec(open('/w/bl/bol_huis.py').read())
# ---------- camera, lucht, licht
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); cam.location=(0,0,3.2); cam.rotation_euler=(math.pi/2,0,0); cd.lens=35; cd.sensor_width=36; cd.shift_y=100/1024; cd.clip_end=6000; S.camera=cam
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; n=W.node_tree.nodes; l=W.node_tree.links; bg=n['Background']
from hdr import load
hh=load('/w/hdr/'+A['hdr']+'_puresky_1k.hdr'); hh=np.minimum(hh,A.get('smax',60)/max(A.get('sky',1),1e-6)); gg=hh.mean(2,keepdims=True); hh=np.maximum((gg+(hh-gg)*A.get('sat',1))*np.array(A.get('tint',[1,1,1]))*A.get('sky',1),0)
im=bpy.data.images.new('lucht',hh.shape[1],hh.shape[0],float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.concatenate([hh[::-1],np.ones(hh.shape[:2]+(1,))],2).astype(np.float32).ravel()); im.update()
e=n.new('ShaderNodeTexEnvironment'); e.image=im; mp=n.new('ShaderNodeMapping'); tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Generated'],mp.inputs['Vector']); l.new(mp.outputs[0],e.inputs['Vector']); mp.inputs['Rotation'].default_value[2]=-(A['az']-.25)*2*math.pi; l.new(e.outputs[0],bg.inputs['Color'])
if A.get('sun'):
    q=bpy.data.lights.new('z','SUN'); q.energy=A['sun'][2]; q.color=A['sun'][3]; q.angle=math.radians(A['sun'][4] if len(A['sun'])>4 else 1); o=bpy.data.objects.new('z',q); S.collection.objects.link(o); o.visible_glossy=False
    az,el=math.radians(A['sun'][0]),math.radians(A['sun'][1]); d=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES'; C=S.cycles; C.device='CPU'; C.samples=A.get('samples',48); C.use_adaptive_sampling=True; C.adaptive_threshold=.03; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.max_bounces=5; C.glossy_bounces=3; C.transparent_max_bounces=4; C.sample_clamp_indirect=4; C.caustics_reflective=False; C.caustics_refractive=False
sc=A.get('scale',1); S.render.resolution_x=1024*sc; S.render.resolution_y=600*sc; S.render.resolution_percentage=100; S.render.film_transparent=True; S.render.threads_mode='FIXED'; S.render.threads=A.get('threads',6)
if A['mode']=='blades':
    bx0,by0,sz=A['crop']; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x=bx0/1024; S.render.border_max_x=(bx0+sz)/1024; S.render.border_max_y=1-by0/600; S.render.border_min_y=1-(by0+sz)/600
S.view_settings.view_transform='Raw'
vl=S.view_layers[0]; vl.use_pass_mist=True; W.mist_settings.start=100; W.mist_settings.depth=2400; W.mist_settings.falloff='LINEAR'
S.use_nodes=True; t=S.node_tree; t.nodes.clear(); rl=t.nodes.new('CompositorNodeRLayers')
for nm,so,ch in(('rgb','Image','RGBA'),)+((('mist','Mist','RGB'),) if A['mode']!='blades' else ()):
    fo=t.nodes.new('CompositorNodeOutputFile'); fo.base_path=os.path.dirname(A['out']); fo.format.file_format='OPEN_EXR'; fo.format.color_mode=ch; fo.format.color_depth='16'; fo.file_slots[0].path=os.path.basename(A['out'])+'_'+nm+'_'; t.links.new(rl.outputs[so],fo.inputs[0])
co=t.nodes.new('CompositorNodeComposite'); t.links.new(rl.outputs['Image'],co.inputs[0])
C.use_animated_seed=False; S.render.use_persistent_data=True; S.frame_set(1)
if A['mode']=='blades':
    N=24
    for k in range(N):
        Q.rotation_euler=(0,A.get('dir',1)*k/N*math.pi/2+.2,0); S.frame_set(k+1); bpy.ops.render.render()
else:
    bpy.ops.render.render()
    nw=A.get('water',0)
    if nw:
        S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x=0; S.render.border_max_x=1; S.render.border_min_y=0; S.render.border_max_y=1-426/600
        g=bpy.data.materials['water'].node_tree.nodes['golf']
        for k in range(1,nw): g.inputs['W'].default_value=k*A.get('dw',.11); S.frame_set(10+k); bpy.ops.render.render()
print('KLAAR',A['out'],len(bpy.data.objects),flush=True)
