import bpy,bmesh,math,random,sys,os,json,numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/w/bl')
from lights import cfg
X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')[:2],**({'water':8} if X.endswith('_w') else {'mode':'blades','crop':[530,230,164],'samples':32,'out':'/w/out/wiek_'+X.split('_')[1]} if X.startswith('wiek') else {}))   # season, hdr, az, sun{}, lights, samples, out, mode(land|blades|sky), scale
R=random.Random(7)
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
season=A.get('season','winter'); season='winter' if season=='wiek' else season; snow=season=='snow'; bare=season in('winter','snow')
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
grass=mat('gras',G[0],.95,scale=.05,col2=G[1],bump=.25)
if not snow:                                        # velden: weiland, stoppel en akker naast elkaar
    n=grass.node_tree.nodes; l=grass.node_tree.links; b=n['Principled BSDF']; src=b.inputs['Base Color'].links[0].from_socket; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.011,.0045,0); mp.inputs['Rotation'].default_value=(0,0,.22); l.new(tc.outputs['Object'],mp.inputs[0]); vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=1; l.new(mp.outputs[0],vo.inputs['Vector']); sp=n.new('ShaderNodeSeparateColor'); l.new(vo.outputs['Color'],sp.inputs[0]); rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; el=rp.color_ramp.elements; el[0].color=(1,1,1,1); el[1].position=.5; el[1].color=(1.25,1.12,.8,1); q=el.new(.74); q.color=(.62,.70,.62,1); q=el.new(.87); q.color=(1.05,.72,.5,1); l.new(sp.outputs[0],rp.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.8; l.new(src,mx.inputs[6]); l.new(rp.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color'])

if snow: grass.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6
bark=snowcap(mat('schors',0x4a3f35,.95,scale=8),.35)
# ---------- grond
def hz(x,y):
    if y<124: return -1.2
    a=min(1,(y-124)/7.0); z=.9*a*a*(3-2*a)+ .25*noise.noise(Vector((x*.06,y*.06,3)))*a
    f=max(0,(y-300)/900.0); r=noise.fractal(Vector((x*.0016+4,y*.0013,7.7)),1,2,5)
    z+=min(1,f)*(16+34*max(-.4,r))*(1+.5*f)
    return z
NX,NY=260,150; vs=[];fs=[]
for j in range(NY):
    t=j/(NY-1); y=118+ (2600-118)*t**2.6
    for i in range(NX): 
        x=(i/(NX-1)-.5)*(y*1.55+60); k=.35*math.sin(x*.11)+1.3*noise.noise(Vector((x*.03,0,1)))
        vs.append((x,y,hz(x,y+k*4 if y<200 else y)))
for j in range(NY-1):
    for i in range(NX-1): a=j*NX+i; fs.append((a,a+1,a+NX+1,a+NX))
if A['mode']!='blades': obj('grond',vs,fs,grass,smooth=True)
def gz(x,y): k=.35*math.sin(x*.11)+1.3*noise.noise(Vector((x*.03,0,1))); return hz(x,y+k*4 if y<200 else y)
# ---------- water
def water():
    m=bpy.data.materials.new('water'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(.012,.022,.028,1); b.inputs['Roughness'].default_value=.035; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=.9
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.16,.62,1); l.new(tc.outputs['Object'],mp.inputs['Vector'])
    a=n.new('ShaderNodeTexNoise'); a.noise_dimensions='4D'; m['x']=1; a.name='golf'; a.inputs['Scale'].default_value=1.0; a.inputs['Detail'].default_value=5; a.inputs['Roughness'].default_value=.55; l.new(mp.outputs[0],a.inputs['Vector'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=A.get('ripple',.10); bp.inputs['Distance'].default_value=.10; l.new(a.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal']); return m
if A['mode']!='blades': obj('water',[(-400,.5,0),(400,.5,0),(400,140,0),(-400,140,0)],[(0,1,2,3)],water())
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
    PX=lambda px,y:(px-512)/996*y
    n=0
    for k in range(26000):                                # bossen en houtwallen op de achtergrond
        y=230+2200*R.random()**1.7; x=R.uniform(-.62,.62)*y; d=noise.noise(Vector((x*.0052,y*.0040,11))) + (.35 if y>520 else 0)*noise.noise(Vector((x*.02,y*.02,2)))
        lim=.16 if y<520 else .02
        if d<lim: continue
        c=R.random(); put(R.choice(den) if noise.noise(Vector((x*.004,y*.004,30)))>.12 else R.choice(decid),x,y,R.uniform(.8,1.5)); n+=1
        if n>5200: break
    for px in (30,52,75,97,120): put(R.choice(pop),PX(px,172),172,R.uniform(1.0,1.2))
    for px in (905,930,956,983,1008): put(R.choice(pop),PX(px,205),205,R.uniform(1.0,1.25))
    for k in range(74):
        px=R.uniform(130,900); y=R.uniform(150,225); 
        if 575<px<655 and y<175: continue
        if y<158 and 330<px<575 and R.random()<.65: continue
        if 446<px<500 and y<178: continue
        put(R.choice(decid),PX(px,y),y,R.uniform(1.05,1.75))
    for px,y,sc_ in((292,166,1.5),(545,214,1.8),(784,186,1.55),(180,214,1.9),(664,196,1.7),(487,206,1.6)): put(R.choice(den),PX(px,y),y,sc_)
    hv=[];hf=[]; r=random.Random(9)
    for k in range(1500): c=Vector((r.uniform(-3,3),r.uniform(-.45,.45),r.uniform(0,1.25))); x=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*.13; yv=x.cross(Vector((r.gauss(0,1),r.gauss(0,1),1))).normalized()*.1; i=len(hv); hv+=[tuple(c-x),tuple(c+yv),tuple(c+x),tuple(c-yv)]; hf.append((i,i+1,i+2,i+3))
    hm=bpy.data.meshes.new('heg'); hm.from_pydata(hv,[],hf); hm.materials.append(snowcap(mat('heg',0x2c3a20 if season!='autumn' else 0x5a4522,.9,scale=1,noise_amt=.4),.2))
    for px,y,ro in((330,136,.1),(352,136,0),(380,137,-.05),(415,136,.05),(440,140,.1),(490,137,0),(518,139,-.1),(545,136,.1),(574,139,0),(700,160,.1),(735,161,0),(205,170,-.1),(250,171,.1),(790,180,.3),(165,190,-.2)): o=bpy.data.objects.new('heg',hm); o.location=(PX(px,y),y,gz(PX(px,y),y)); o.rotation_euler[2]=ro; S.collection.objects.link(o)
    # riet en gras langs het water
    rv=[];rf=[]; r=random.Random(3)
    for k in range(260):
        x,y=r.gauss(0,.9),r.gauss(0,.35); h=r.uniform(.6,1.7); a=r.uniform(0,3.14); w=.022; lx,ly=r.gauss(0,.22),r.gauss(0,.22); i=len(rv); dx,dy=math.cos(a)*w,math.sin(a)*w
        rv+=[(x-dx,y-dy,-.4),(x+dx,y+dy,-.4),(x+lx,y+ly,h)]; rf.append((i,i+1,i+2))
    reed=mat('riet',{'winter':0x86724a,'snow':0xa89868,'spring':0x7f9a45,'summer':0x6f8a3c,'autumn':0xa88a48}[season],.9,scale=2,transl=.3); me=bpy.data.meshes.new('riet'); me.from_pydata(rv,[],rf); me.materials.append(reed)
    for k in range(430):
        x=R.uniform(-78,78); d=noise.noise(Vector((x*.07,0,5)))
        if d<-.02 or 6<x<19: continue
        kk=.35*math.sin(x*.11)+1.3*noise.noise(Vector((x*.03,0,1))); o=bpy.data.objects.new('r',me); o.location=(x,124.6-kk*4+R.uniform(-.8,1.4),.05); q=R.uniform(.7,1.25); o.scale=(q,q,q*(1+.5*d)); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
# ---------- huizen
def house(px,y,w,d,h,rh,rot,wall,roof,seed,ch=True):
    r=random.Random(seed); x=(px-512)/996*y; z=gz(x,y)-.15
    T=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')
    def add(vs,fs,m): o=obj('h',vs,fs,m); o.matrix_world=T; return o
    a,b=w/2,d/2; add([(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h),(-a,0,h+rh),(a,0,h+rh)],[(0,1,5,4),(2,3,7,6),(1,2,6,9,5),(3,0,4,8,7)],wall)
    e=.45; k=rh/b; add([(-a-e,-b-e,h-e*k),(a+e,-b-e,h-e*k),(a+e,0,h+rh+.08),(-a-e,0,h+rh+.08),(-a-e,b+e,h-e*k),(a+e,b+e,h-e*k),(-a-e,-b-e,h-e*k+.22),(a+e,-b-e,h-e*k+.22),(a+e,0,h+rh+.3),(-a-e,0,h+rh+.3),(-a-e,b+e,h-e*k+.22),(a+e,b+e,h-e*k+.22)],[(6,7,8,9),(8,11,10,9),(0,1,7,6),(4,5,11,10),(0,6,9,3),(1,2,8,7),(3,9,10,4),(2,5,11,8)],roof)
    if ch: cx=r.uniform(-.3,.3)*w; add([(cx+i*.4,j*.4,q) for q in(h+rh-.6,h+rh+1.0) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],brick)
    def win(cx,cz,ww,wh,side):
        on=L>0 and r.random()<A.get('home',.72); g=glow if on else glass
        for (sx,sz,off,m) in((ww+.22,wh+.22,.03,white),(ww,wh,.06,g)):
            q=[(-sx/2,-sz/2),(sx/2,-sz/2),(sx/2,sz/2),(-sx/2,sz/2)]
            if side=='v': vs=[(cx+u,-b-off,cz+t) for u,t in q]
            else: s=1 if side=='r' else -1; vs=[(s*(a+off),cx+u*s,cz+t) for u,t in q]
            add(vs,[(0,1,2,3)],m)
        if side=='v': add([(cx-.03,-b-.08,cz-wh/2),(cx+.03,-b-.08,cz-wh/2),(cx+.03,-b-.08,cz+wh/2),(cx-.03,-b-.08,cz+wh/2)],[(0,1,2,3)],white)
    nw=max(2,int(w/2.3)); door=r.randrange(nw)
    for i in range(nw):
        cx=-a+(i+.5)*w/nw
        if i==door: add([(cx-.5,-b-.05,0),(cx+.5,-b-.05,0),(cx+.5,-b-.05,2.1),(cx-.5,-b-.05,2.1)],[(0,1,2,3)],green)
        else: win(cx,1.45,1.05,1.3,'v')
    for s in 'lr': win(0,1.5,1.0,1.3,s); win(0,h+rh*.32,.8,1.0,s)
if A['mode']!='blades':
    wood=snowcap(mat('schuur',0x3b332b,.9,scale=3,noise_amt=.3),.6)
    brick=mat('steen',0x6b3d2e,.9,scale=1.5,noise_amt=.35); brick2=mat('steen2',0x7c5140,.9,scale=1.2,noise_amt=.3); chalk=mat('wit',0xb9b2a4,.85,scale=1,noise_amt=.12)
    red=snowcap(mat('pan',0x6f3a2a,.8,scale=2.2,noise_amt=.35,bump=.2),.3); dark=snowcap(mat('pan2',0x3f4348,.7,scale=2.2,noise_amt=.3,bump=.2),.3); straw=snowcap(mat('riet2',0x5a4c39,.95,scale=1.5,noise_amt=.35,bump=.3),.48)
    white=mat('kozijn',0xc9c7c0,.6,noise_amt=.05); green=mat('deur',0x1f4a3a,.5,noise_amt=.1); glass=emis('glas',0xffffff,0); glow=emis('gloed',0xff9a3c,A.get('glow',2.6)*L)
    hp=math.pi/2
    H=[(340,143,7,10,3.0,3.9,.12,brick,red),(366,151,12,7,2.6,3.9,-.18,chalk,straw),(398,140,6.6,9,2.9,3.6,hp+.16,brick2,dark),(425,149,11,7,2.7,3.8,.10,brick,red),(441,163,7,9,3.1,3.9,hp-.3,chalk,dark),(506,146,7,10,3.0,3.8,hp+.22,brick2,red),(531,155,11.5,7,2.7,4.0,-.14,brick,straw),(556,141,6.4,9,2.9,3.5,hp-.12,chalk,red),(578,160,10,7,2.8,3.7,.25,brick2,dark),(384,176,10,7,3,3.8,.6,brick,red),(414,188,9,7,3.1,3.6,-.4,brick2,dark),(522,184,10,7,3,3.8,.5,chalk,red),(548,192,9,7,3,3.7,-.6,brick,red),(720,169,14,8,2.5,5.0,.16,brick2,straw),(752,176,8,6,2.6,3.4,hp-.3,wood,dark),(234,183,14,8,2.5,5.0,-.22,brick,straw),(268,178,7,9,2.8,3.4,hp+.25,brick2,red),(858,232,12,8,2.6,4.6,.3,chalk,straw),(120,236,12,8,2.6,4.6,-.3,brick,red)]
    for i,q in enumerate(H): house(*q,seed=100+i)
    # kerk
    y=176; x=(472-512)/996*y; z=gz(x,y); w=2.35
    slate=snowcap(mat('lei',0x39434d,.55,scale=3,noise_amt=.25),.2)
    def box(x0,x1,y0,y1,z0,z1,m): return obj('k',[(a,b,c) for c in(z0,z1) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m,(x,y,z))
    box(-w,w,-w,w,-.3,11.5,brick2); box(-w-.18,w+.18,-w-.18,w+.18,11.3,11.75,chalk)
    e=w+.25; obj('spits',[(-e,-e,11.7),(e,-e,11.7),(e,e,11.7),(-e,e,11.7),(-1.15,-1.15,14),(1.15,-1.15,14),(1.15,1.15,14),(-1.15,1.15,14),(0,0,23)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],slate,(x,y,z))
    obj('schip',[(w,-3.4,0),(w+13,-3.4,0),(w+13,3.4,0),(w,3.4,0),(w,-3.4,5),(w+13,-3.4,5),(w+13,3.4,5),(w,3.4,5),(w,0,9),(w+13,0,9)],[(0,1,5,4),(2,3,7,6),(1,2,6,9,5)],brick2,(x,y,z)); obj('dak',[(w,-3.9,4.4),(w+13.4,-3.9,4.4),(w+13.4,0,9.15),(w,0,9.15),(w,3.9,4.4),(w+13.4,3.9,4.4)],[(0,1,2,3),(3,2,5,4)],slate,(x,y,z))
    for k in range(4): cx=w+2+k*3; obj('kr',[(cx-.45,-3.46,1.3),(cx+.45,-3.46,1.3),(cx+.45,-3.46,3.4),(cx,-3.46,4.2),(cx-.45,-3.46,3.4)],[(0,1,2,3,4)],glow if L else glass,(x,y,z))
    n=24; obj('klok',[(math.cos(2*math.pi*i/n)*.95,-w-.1,9.6+math.sin(2*math.pi*i/n)*.95) for i in range(n)],[tuple(range(n))],emis('wijzer',0xffdf9c,.8*L) if L else white,(x,y,z))
    for px,yy in((330,136),(395,134.5),(468,134.5),(545,134.5),(592,136),(690,140)):   # lantaarns
        xx=(px-512)/996*yy; zz=gz(xx,yy); box2=obj('paal',[(a*.05,b*.05,c) for c in(0,3.6) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],dark,(xx,yy,zz))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(xx,yy,zz+3.7),segments=12,ring_count=8); bpy.context.object.data.materials.append(emis('lamp',0xffb060,22*L) if L else white)
        if L: bpy.ops.object.light_add(type='POINT',location=(xx,yy-.5,zz+3.5)); q=bpy.context.object.data; q.energy=A.get('lamp',160)*L; q.color=(1,.72,.42); q.shadow_soft_size=.3
    # steiger met roeiboot
    wood=snowcap(mat('hout',0x6b5a48,.9,scale=4,noise_amt=.35),.6)
    x0=(300-512)/996*122; obj('steiger',[(x0-.7,114,.55),(x0+.7,114,.55),(x0+.7,128,.6),(x0-.7,128,.6),(x0-.7,114,.4),(x0+.7,114,.4)],[(0,1,2,3),(0,4,5,1)],wood)
    for yy in(114.2,117.5,121): 
        for s in(-1,1): obj('p',[(a*.09,b*.09,c) for c in(-1,1.1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],wood,(x0+s*.75,yy,0))
    bv=[];bf=[]; N=14
    for i in range(N+1):
        t=i/N*2-1; ww=.72*(1-t**4*.95); hh=.16+.22*t*t
        bv+=[(t*2.1,-ww,.42+hh),(t*2.1,-ww*.6,0),(t*2.1,ww*.6,0),(t*2.1,ww,.42+hh)]
    for i in range(N): 
        for k in range(3): a=i*4+k; bf.append((a,a+4,a+5,a+1))
    bo=obj('boot',bv,bf,mat('boot',0x2f5d7a,.5,noise_amt=.15),(x0+3.4,116.5,-.03),.18,True); so=bo.modifiers.new('s','SOLIDIFY'); so.thickness=.07
# ---------- molen
MY=131; MX=(610-512)/996*MY; HZ=14.6; YAW=math.radians(16)
def ring(n,r,z): return [(math.cos(2*math.pi*(i+.5)/n)*r,math.sin(2*math.pi*(i+.5)/n)*r,z) for i in range(n)]
if A['mode']!='blades':
    zb=gz(MX,MY)-.1; n=8
    def lathe(pr,m,smooth=False,loc=(MX,MY,zb),n=8):
        v=[];f=[]
        for r,z in pr: v+=ring(n,r,z)
        for j in range(len(pr)-1):
            for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('m',v,f,m,loc,0,smooth)
    lathe([(3.75,0),(3.4,4.0)],brick); lathe([(3.5,4.0),(2.95,7.2),(2.35,9.8),(1.95,HZ-zb-1.35)],straw)
    lathe([(4.9,3.95),(4.9,4.1)],wood)
    for i in range(24):
        a=2*math.pi*i/24; c,s=math.cos(a)*4.8,math.sin(a)*4.8; obj('b',[(c+u*.05,s+v*.05,z) for z in(4.1,5.05) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],white,(MX,MY,zb))
    lathe([(4.85,5.0),(4.85,5.1)],white,n=24); 
    lathe([(2.1,HZ-zb-1.4),(2.2,HZ-zb-1.0),(1.95,HZ-zb+.2),(1.15,HZ-zb+1.1),(.2,HZ-zb+1.45)],straw,True,n=16)
    lathe([(2.2,HZ-zb-1.45),(2.24,HZ-zb-1.22)],white,n=16)
    for z,wz,on in((1.8,1.5,1),(6.3,1.0,1),(9.2,.8,0)):
        r=[3.55,3.1,2.45][[1.8,6.3,9.2].index(z)]; obj('mr',[(-.62,-r-.02,z-wz/2-.1),(.62,-r-.02,z-wz/2-.1),(.62,-r-.02,z+wz/2+.1),(-.62,-r-.02,z+wz/2+.1)],[(0,1,2,3)],white,(MX,MY,zb)); obj('mr2',[(-.5,-r-.05,z-wz/2),(.5,-r-.05,z-wz/2),(.5,-r-.05,z+wz/2),(-.5,-r-.05,z+wz/2)],[(0,1,2,3)],glow if L and on else glass,(MX,MY,zb))
else:
    wood=mat('hout',0x4a3b30,.8,scale=4,noise_amt=.3); cloth=mat('doek',0xd8cdb8,.9,scale=1,noise_amt=.12,transl=.35); red=mat('rood',0x8a3a2c,.6,noise_amt=.1); RB=9.0; ph=0
    P=bpy.data.objects.new('naaf',None); S.collection.objects.link(P); P.location=(MX+math.sin(YAW)*0,MY-2.6,HZ); P.rotation_mode='XYZ'; P.rotation_euler=(math.radians(-6),0,YAW)
    Q=bpy.data.objects.new('as',None); S.collection.objects.link(Q); Q.parent=P; Q.rotation_euler=(0,ph,0)
    def bx(x0,x1,z0,z1,t,m,y=0):
        o=obj('w',[(a,b,c) for c in(z0,z1) for a,b in((x0,y-t),(x1,y-t),(x1,y+t),(x0,y+t))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],m); return o
    for b in range(4):
        E_=bpy.data.objects.new('roe',None); S.collection.objects.link(E_); E_.parent=Q; E_.rotation_euler=(0,b*math.pi/2,0)
        for o in [bx(-.11,.11,0,RB,.11,wood),bx(1.45,1.52,1.6,RB,.03,wood),bx(-.5,-.44,1.6,RB,.03,wood),bx(.70,.75,1.6,RB,.03,wood)]+[bx(-.5,1.52,z-.03,z+.03,.03,wood) for z in np.arange(1.6,RB+.01,.47)]+[bx(.12,1.46,1.65,RB-.3,.012,cloth,-.05)]: o.parent=E_
    o=bx(-.32,.32,-.32,.32,.3,red); o.parent=Q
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
