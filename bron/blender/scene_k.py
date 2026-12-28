import bpy,bmesh,math,random,sys,os,json,numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/w/bl')
from lights import cfg
X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')[:2],**({'water':8} if X.endswith('_w') else {'mode':'blades','crop':[530,230,164],'samples':32,'out':'/w/out/wiek_'+X.split('_')[1]} if X.startswith('wiek') else {}))   # season, hdr, az, sun{}, lights, samples, out, mode(land|blades|sky), scale
R=random.Random(7)
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
season=A.get('season','winter').lstrip('k'); season='winter' if season=='wiek' else season; snow=season=='snow'; bare=season in('winter','snow')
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
# ---------- water
def water():
    m=bpy.data.materials.new('water'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(.012,.022,.028,1); b.inputs['Roughness'].default_value=.035; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=.9
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.10,.42,1); l.new(tc.outputs['Object'],mp.inputs['Vector'])
    a=n.new('ShaderNodeTexNoise'); a.noise_dimensions='4D'; m['x']=1; a.name='golf'; a.inputs['Scale'].default_value=1.0; a.inputs['Detail'].default_value=5; a.inputs['Roughness'].default_value=.55; l.new(mp.outputs[0],a.inputs['Vector'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=max(A.get('ripple',.10)*2.2,.26); bp.inputs['Distance'].default_value=.10; l.new(a.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal']); return m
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
# ---------- strand en duinen
def sm(a,b,t): t=max(0,min(1,(t-a)/(b-a))); return t*t*(3-2*t)
LX,LY=(612-512)/996*168,168.0                          # hier staat de vuurtoren
def hz(x,y):
    if y<123: return -1.3
    z=1.7*sm(123,150,y)-.05+.18*noise.noise(Vector((x*.05,y*.09,2)))*sm(124,130,y)
    d=noise.fractal(Vector((x*.020+3,y*.026,1.7)),1,2,4); z+=sm(148,176,y)*(4.6+4.8*max(-.55,d))+.35*noise.noise(Vector((x*.3,y*.3,5)))*sm(150,165,y)
    q=math.exp(-((x-LX)**2/260+(y-LY-2)**2/190)); z=z*(1-q)+8.2*q
    z=z*(1-sm(300,520,y))+6*sm(300,520,y); return z
NX,NY=300,170; vs=[];fs=[];fm=[]
for j in range(NY):
    t=j/(NY-1); y=117+(2600-117)*t**2.9
    for i in range(NX): x=(i/(NX-1)-.5)*(y*1.55+60); vs.append((x,y,hz(x,y+2.2*math.sin(x*.05)*(1-sm(150,170,y)))))
for j in range(NY-1):
    for i in range(NX-1): a=j*NX+i; fs.append((a,a+1,a+NX+1,a+NX)); fm.append(0 if vs[a][1]<151 else 1)
zand=mat('zand',0xd9c59a if not snow else 0xe6ebf2,.95,scale=.6,noise_amt=.12,bump=.12); duin=snowcap(mat('duin',{'winter':0x8f8a5a,'snow':0x8f8a60,'summer':0x7d8c4e,'autumn':0x9a8650}.get(season,0x7d8c4e),.95,scale=.16,col2=0xc9b588,bump=.3),.35)
obj('grond',vs,fs,None,smooth=True,mats=[zand,duin],fm=fm)
def gz(x,y): return hz(x,y+2.2*math.sin(x*.05)*(1-sm(150,170,y)))
PX=lambda px,y:(px-512)/996*y
# helmgras
r=random.Random(3); rv=[];rf=[]
for k in range(90):
    x,y=r.gauss(0,.45),r.gauss(0,.45); h=r.uniform(.5,1.15); a=r.uniform(0,3.14); lx,ly=r.gauss(0,.3),r.gauss(0,.3); i=len(rv); dx,dy=math.cos(a)*.028,math.sin(a)*.028; rv+=[(x-dx,y-dy,-.1),(x+dx,y+dy,-.1),(x+lx,y+ly,h)]; rf.append((i,i+1,i+2))
helm=mat('helm',{'winter':0xa89a62,'snow':0xb5ab80,'summer':0x8fa05a,'autumn':0xb09a58}.get(season,0x8fa05a),.9,scale=2,transl=.3); me=bpy.data.meshes.new('helm'); me.from_pydata(rv,[],rf); me.materials.append(helm)
for k in range(2300):
    y=151+70*R.random()**1.5; x=R.uniform(-.56,.56)*y
    if noise.noise(Vector((x*.06,y*.06,9)))<-.12: continue
    o=bpy.data.objects.new('r',me); o.location=(x,y,gz(x,y)); q=R.uniform(.8,1.7); o.scale=(q,q,q); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
# dennen achter de duinen
pine=snowcap(mat('naald',0x2c4228,.8,scale=.5,noise_amt=.4),.15); den=[]
for k in range(3):
    v,f,nb=tree_leaf(70+k,10,'den',2600); me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.materials.append(bark); me.materials.append(pine); mi=np.zeros(len(f),np.int32); mi[nb:]=1; me.polygons.foreach_set('material_index',mi); me.update(); den.append(me)
for k in range(1500):
    y=225+500*R.random()**1.5; x=R.uniform(-.62,.62)*y
    if noise.noise(Vector((x*.012,y*.01,4)))<.05: continue
    o=bpy.data.objects.new('b',R.choice(den)); q=R.uniform(.55,1.0); o.location=(x,y,gz(x,y)-.2); o.scale=(q*1.25,q*1.25,q); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
# ---------- bouwsels
white=mat('witverf',0xdedbd2,.55,noise_amt=.06); red=mat('rood',0xb02a22,.5,noise_amt=.1); glass=emis('glas',0xffffff,0); glow=emis('gloed',0xff9634,1.25*L); glow2=emis('gloed2',0xffb060,.8*L); hout=snowcap(mat('hout',0x7a6a55,.9,scale=3,noise_amt=.35),.55); lei=snowcap(mat('lei',0x3b4147,.6,scale=2.4,noise_amt=.3),.3); pan=snowcap(mat('pan',0x8a3f2a,.8,scale=2.2,noise_amt=.35,bump=.2),.3); donker=mat('donker',0x23282c,.5,noise_amt=.1)
def lathe(pr,m,loc,n=32,smooth=True):
    v=[];f=[]
    for r_,z in pr: v+=[(math.cos(2*math.pi*(i+.5)/n)*r_,math.sin(2*math.pi*(i+.5)/n)*r_,z) for i in range(n)]
    for j in range(len(pr)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('l',v,f,m,loc,0,smooth)
def quad(x0,x1,y0,y1,z0,z1,m,nm='q'): return obj(nm,[(a,b,c) for c in(z0,z1) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m)
zb=gz(LX,LY)-.6; TH=19.0; rad=lambda z:3.0-1.15*(z/TH)**.8; loc=(LX,LY,zb); nb_=6
for k in range(nb_): z0,z1=TH*k/nb_,TH*(k+1)/nb_; lathe([(rad(z0),z0),(rad((z0+z1)/2),(z0+z1)/2),(rad(z1),z1)],red if k%2==0 else white,loc)
lathe([(1.9,TH-.5),(2.75,TH),(2.75,TH+.22),(2.5,TH+.24)],donker,loc); [quad(LX+math.cos(a)*2.65-.04,LX+math.cos(a)*2.65+.04,LY+math.sin(a)*2.65-.04,LY+math.sin(a)*2.65+.04,zb+TH+.2,zb+TH+1.25,donker) for a in [2*math.pi*i/20 for i in range(20)]]; lathe([(2.68,TH+1.2),(2.68,TH+1.28)],donker,loc)
lathe([(1.45,TH+.2),(1.45,TH+1.0)],white,loc); lathe([(1.38,TH+1.0),(1.38,TH+2.9)],emis('lens',0xffe0a0,9*L) if L else glass,loc,12,False); [quad(LX+math.cos(a)*1.42-.05,LX+math.cos(a)*1.42+.05,LY+math.sin(a)*1.42-.05,LY+math.sin(a)*1.42+.05,zb+TH+1,zb+TH+2.95,donker) for a in [2*math.pi*(i+.5)/8 for i in range(8)]]
lathe([(1.75,TH+2.85),(1.6,TH+3.2),(.9,TH+4.0),(.15,TH+4.4),(.1,TH+5.6)],red,loc)
for z in(3.2,8.0,12.6): r_=rad(z)+.03; quad(LX-.42,LX+.42,LY-r_-.05,LY-r_+.3,zb+z-.65,zb+z+.65,white); quad(LX-.3,LX+.3,LY-r_-.09,LY-r_+.3,zb+z-.5,zb+z+.5,glow if L else glass)
if L: bpy.ops.object.light_add(type='POINT',location=(LX,LY-3.5,zb+TH+2)); q=bpy.context.object.data; q.energy=900*L; q.color=(1,.82,.55); q.shadow_soft_size=.6
def huis(px,y,w,d,h,rh,wall,roof,seed,z=None,lit=.8,front=True):       # nok naar voren of dwars
    r=random.Random(seed); x=PX(px,y); z=gz(x,y)-.15 if z is None else z; a=w/2; T=(x,y,z)
    def add(v,f,m): return obj('h',v,f,m,T)
    if front:
        add([(-a,0,0),(a,0,0),(a,0,h),(0,0,h+rh),(-a,0,h),(-a,d,0),(a,d,0),(a,d,h),(0,d,h+rh),(-a,d,h)],[(0,1,2,3,4),(1,6,7,2),(5,0,4,9)],wall); e=.25; k=rh/a
        add([(-a-e,-e,h-e*k),(0,-e,h+rh+.05),(a+e,-e,h-e*k),(-a-e,d,h-e*k),(0,d,h+rh+.05),(a+e,d,h-e*k),(-a-e,-e,h-e*k+.18),(0,-e,h+rh+.25),(a+e,-e,h-e*k+.18),(-a-e,d,h-e*k+.18),(0,d,h+rh+.25),(a+e,d,h-e*k+.18)],[(6,7,10,9),(7,8,11,10),(0,1,7,6),(1,2,8,7)],roof)
    else:
        b=d/2; add([(-a,0,0),(a,0,0),(a,d,0),(-a,d,0),(-a,0,h),(a,0,h),(a,d,h),(-a,d,h),(-a,b,h+rh),(a,b,h+rh)],[(0,1,5,4),(1,2,6,9,5),(3,0,4,8,7)],wall); e=.35; add([(-a-e,-e,h-e*rh/b),(a+e,-e,h-e*rh/b),(a+e,b,h+rh+.1),(-a-e,b,h+rh+.1),(-a-e,d+e,h-e*rh/b),(a+e,d+e,h-e*rh/b)],[(0,1,2,3),(3,2,5,4)],roof)
        add([(a*.5+i*.4,b+j*.4,q) for q in(h+rh-.6,h+rh+1.0) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,6,7)],red)
    return x,z,add
CK=[0xe9e6dc,0x3f7fae,0xc8453a,0xe0b04a,0x5a9a86,0xe9e6dc,0x2f5a86,0xd8794a,0x8fb7c8]; CM=[mat('c%d'%i,c,.6,noise_amt=.08) for i,c in enumerate(CK)]
for i in range(9):                                       # strandhuisjes op een rij
    px=212+i*25.5; y=141+.6*math.sin(i*2); x,z,add=huis(px,y,2.7,3.2,2.35,1.05,CM[i],hout if i%3 else white,40+i,z=gz(PX(px,141),141)+.25)
    quad(x-1.5,x+1.5,y-1.5,y,z-.35,z,hout); on=L>0 and i in(0,2,3,5,8); add([(-.95,-.05,.1),(-.1,-.05,.1),(-.1,-.05,2.0),(-.95,-.05,2.0)],[(0,1,2,3)],white if i%5 else CM[1]); add([(.2,-.05,1.0),(1.0,-.05,1.0),(1.0,-.05,1.9),(.2,-.05,1.9)],[(0,1,2,3)],glow if on else glass)
    if on and i%2==0: bpy.ops.object.light_add(type='POINT',location=(x,y-1.2,z+2.2)); q=bpy.context.object.data; q.energy=70*L; q.color=(1,.7,.4)
x,z,add=huis(676,158,15,7,3.1,3.2,mat('wachter',0xe2ddd0,.8,noise_amt=.1),pan,60,front=False)       # huis van de wachter
for i in range(6): cx=-6.4+i*2.5; (add([(cx-.5,-.06,0),(cx+.5,-.06,0),(cx+.5,-.06,2.15),(cx-.5,-.06,2.15)],[(0,1,2,3)],mat('dr',0x1f4a6a,.5)) if i==2 else (add([(cx-.68,-.04,.85),(cx+.68,-.04,.85),(cx+.68,-.04,2.3),(cx-.68,-.04,2.3)],[(0,1,2,3)],white),add([(cx-.55,-.07,.97),(cx+.55,-.07,.97),(cx+.55,-.07,2.18),(cx-.55,-.07,2.18)],[(0,1,2,3)],glow if L and i!=4 else glass)))
# strandpaviljoen op palen
px,y=850,139; x=PX(px,y); z=gz(x,y)+1.6; quad(x-13,x+11,y-4,y+8,z-.25,z,hout); [quad(x+q-.14,x+q+.14,y+p-.14,y+p+.14,z-3,z,hout) for q in range(-12,12,3) for p in(-3.6,2)]
quad(x-7,x+9,y,y+7,z,z+3.1,mat('pav',0x39444a,.7,noise_amt=.1)); quad(x-8.2,x+10,y-1.2,y+7.6,z+3.1,z+3.38,snowcap(mat('pavd',0xd8d5cc,.6,noise_amt=.05),.5))
for i in range(7): cx=x-6+i*2.25; quad(cx-.98,cx+.98,y-.08,y+.1,z+.3,z+2.75,(glow if i%3 else glow2) if L else glass)
for i in range(11): cx=x-12.6+i*2.3; quad(cx-.04,cx+.04,y-3.9,y-3.82,z,z+1.05,white)
quad(x-13,x+11,y-3.92,y-3.82,z+1.02,z+1.12,white)
for i in range(16):                                       # lampjes boven het terras
    cx=x-12.8+i*1.55; zz=z+3.0-.55*math.sin((i%8)/7*math.pi); bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(cx,y-3.4,zz),segments=8,ring_count=6); bpy.context.object.data.materials.append(emis('lp',0xffc070,14*L) if L else white)
if L: bpy.ops.object.light_add(type='AREA',location=(x,y-3,z+2.8)); q=bpy.context.object.data; q.energy=420*L; q.color=(1,.72,.42); q.size=8
for i,c in enumerate((0xd84a3a,0xe8e4da,0x3f7fae)):       # parasols dicht of open
    cx=x-11.5+i*1.9; quad(cx-.03,cx+.03,y-2,y-1.94,z,z+2.3,hout); lathe([(1.0 if season=='summer' else .14,2.0 if season=='summer' else 1.2),(.05,2.5)],mat('par%d'%i,c,.7),(cx,y-2,z),10,False)
# paalhoofden de zee in
for px,n_ in((96,17),(470,15),(730,12)):
    for i in range(n_): yy=134-i*2.4; xx=PX(px,134)+i*.25; h=1.5-.05*i+R.uniform(-.1,.15); quad(xx-.17,xx+.17,yy-.17,yy+.17,-1.5,max(.25,h),hout)
# zeilboot en vissersbootje
def romp(xc,yc,ln,wd,hh,m,dek):
    v=[];f=[];N=16
    for i in range(N+1): t=i/N*2-1; q=wd/2*(1-abs(t)**4*.9); s=.35*t*t*hh; v+=[(t*ln/2,-q,hh+s),(t*ln/2*.9,-q*.6,-.3),(t*ln/2*.9,q*.6,-.3),(t*ln/2,q,hh+s)]
    for i in range(N):
        for k in range(3): a_=i*4+k; f.append((a_,a_+4,a_+5,a_+1))
        f.append((i*4+3,i*4+7,i*4+4,i*4))
    f+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]; return obj('romp',v,f,None,(xc,yc,0),0,False,[m,dek],[0 if (i%4)!=3 else 1 for i in range(N*4)]+[0,0])
sx=PX(545,112); romp(sx,112,7.6,2.3,.85,mat('sb',0x243f5a,.4,noise_amt=.1),hout); quad(sx-.06,sx+.06,111.95,112.05,.8,10.6,hout); zeil=mat('zeil',0xe8dcc0,.9,noise_amt=.06,transl=.4); obj('z1',[(sx+.15,112,1.6),(sx+3.6,112.2,1.7),(sx+.15,112,10.2)],[(0,1,2)],zeil); obj('z2',[(sx-.15,112,1.3),(sx-3.5,111.8,1.4),(sx-.15,112,9.0)],[(0,1,2)],zeil)
if L: bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(sx,111.9,10.7),segments=8,ring_count=6); bpy.context.object.data.materials.append(emis('top',0xffe0b0,20*L))
bx=PX(166,117); romp(bx,117,5.2,1.9,.7,mat('vb',0xb8382c,.45,noise_amt=.1),hout); quad(bx-.2,bx+1.2,116.6,117.5,.7,1.9,white)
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
