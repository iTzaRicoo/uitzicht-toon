import bpy,bmesh,math,random,sys,os,json,numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/w/bl')
from lights import cfg
X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')[:2],**({'water':8} if X.endswith('_w') else {'mode':'blades','crop':[530,230,164],'samples':32,'out':'/w/out/wiek_'+X.split('_')[1]} if X.startswith('wiek') else {}))   # season, hdr, az, sun{}, lights, samples, out, mode(land|blades|sky), scale
if A.get('hdr')=='kloofendal_overcast': A['lights']=.5; A['sun']=[-158,36,1.0,[.92,.96,1],70]      # grijs weer: zacht licht op de gevels, hier en daar een lamp aan
R=random.Random(7)
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
season=A.get('season','winter').lstrip('g'); season='winter' if season=='wiek' else season; snow=season=='snow'; bare=season in('winter','snow')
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
# ---------- straat en kade
Q0=124.0; ZS=1.75                                  # voorkant kade, hoogte straat
brick=mat('steen',0x6b3d2e,.9,scale=1.5,noise_amt=.35); stone=snowcap(mat('hardsteen',0x8b8982,.8,scale=2,noise_amt=.2),.5); kade=mat('kade',0x54443a,.92,scale=1.2,noise_amt=.4,bump=.3)
straat=mat('straat',0x5a5450 if not snow else 0xe2e8f0,.85,scale=1.4,noise_amt=.25)
def quad(x0,x1,y0,y1,z0,z1,m,nm='q'): return obj(nm,[(a,b,c) for c in(z0,z1) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m)
quad(-200,200,Q0,Q0+1,-1.5,ZS-.18,kade); quad(-200,200,Q0-.12,Q0+.5,ZS-.18,ZS+.02,stone); obj('str',[(-300,Q0+.4,ZS),(300,Q0+.4,ZS),(300,900,ZS),(-300,900,ZS)],[(0,1,2,3)],straat)
for k in range(30): x=-150+k*10.3; quad(x-.12,x+.12,Q0-.2,Q0-.02,-.5,ZS-.2,stone)
def gz(x,y): return ZS
PX=lambda px,y:(px-512)/996*y
white=mat('kozijn',0xd8d5cc,.6,noise_amt=.05); glass=emis('glas',0xffffff,0); 
glows=[emis('gl%d'%i,c,s*A.get('glow',2.6)*L) for i,(c,s) in enumerate(((0xff8a2c,.42),(0xffa040,.30),(0xff9634,.55),(0xffb060,.20),(0xff7a24,.16)))]
doors=[mat('deur%d'%i,c,.4,noise_amt=.08) for i,c in enumerate((0x1f4a3a,0x5a1f22,0x1c2f4a,0x23231f))]
pan=snowcap(mat('pan',0x6f3a2a,.8,scale=2.2,noise_amt=.35,bump=.2),.3); lei=snowcap(mat('lei',0x3b4147,.6,scale=2.4,noise_amt=.3,bump=.2),.3); trim=snowcap(mat('band',0xcfcabd,.7,noise_amt=.08),.55)
WALL=[mat('w%d'%i,c,.9,scale=1.3,noise_amt=.28) for i,c in enumerate((0x6e3526,0x43302a,0x86493a,0xa79a84,0x5c2c24,0x3a3a3c,0x8f6a4a,0x74877f,0xb9ae9a,0x553c33))]
# ---------- grachtenpand
def gable(kind,w,h,r):          # omtrek van de gevel boven de goot, van links naar rechts
    a=w/2
    if kind=='trap':
        n=4; g=r.uniform(3.0,3.8); p=[(-a,h)]
        for i in range(n): x=a*(1-i/n*.86); z=h+g*(i+1)/n; p+= [(-x,z)] if i==0 else [(-x,h+g*i/n),(-x,z)]
        return p+[(-q,z) for q,z in p[::-1]],g
    if kind=='hals':
        g=r.uniform(3.4,4.2); b=a*.46; p=[(-a,h),(-a,h+.35),(-a*.88,h+.7),(-a*.62,h+1.0),(-b*1.08,h+1.7),(-b,h+2.1),(-b,h+g-.7),(-b*1.18,h+g-.7),(-b*1.18,h+g-.5),(-b*.6,h+g-.12),(0,h+g+.25)]; return p+[(-x,z) for x,z in p[-2::-1]],g
    if kind=='klok':
        g=r.uniform(3.0,3.8); p=[(-a,h),(-a,h+.3)]+[(-a*(1-.62*(t/8)**.55+.10*math.sin(t/8*math.pi)),h+.3+(g-.9)*t/8) for t in range(1,9)]+[(-a*.42,h+g-.55),(-a*.2,h+g-.1),(0,h+g+.1)]; return p+[(-x,z) for x,z in p[-2::-1]],g
    if kind=='tuit':
        g=r.uniform(3.0,3.8); p=[(-a,h),(-a*.28,h+g-.7),(-a*.28,h+g),(a*.28,h+g),(a*.28,h+g-.7),(a,h)]; return p,g
    g=.9; return [(-a,h),(-a,h+g),(a,h+g),(a,h)],g                                   # lijstgevel
def pand(xc,y,w,h,kind,wall,seed,lit=.62):
    r=random.Random(seed); d=11; a=w/2; T=(xc,y,ZS)
    def add(vs,fs,m): return obj('p',vs,fs,m,T)
    out,g=gable(kind,w,h,r); poly=[(-a,0)]+out+[(a,0)]; n=len(poly)
    add([(x,0,z) for x,z in poly]+[(x,.42,z) for x,z in poly],[tuple(range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],wall)
    if kind!='lijst':                                 # natuurstenen rand langs de top
        q=out; m_=len(q); o2=[]
        for i,(x,z) in enumerate(q):
            nx=x*1.0+(.16 if x>0 else -.16 if x<0 else 0); o2.append((nx,z+.16))
        add([(x,-.09,z) for x,z in q]+[(x,-.09,z) for x,z in o2]+[(x,.5,z) for x,z in o2],[(i,i+1,m_+i+1,m_+i) for i in range(m_-1)]+[(m_+i,m_+i+1,2*m_+i+1,2*m_+i) for i in range(m_-1)],trim)
    else:
        for z0,z1,e in((h+g-.42,h+g,.38),(h+.02,h+.16,.12)): add([(s*(a+(.05 if s else 0)),yy,z) for z in(z0,z1) for s,yy in((-1,-e),(1,-e),(1,.4),(-1,.4))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],trim)
    rh=(g-.5 if kind!='lijst' else 2.3); rm=pan if r.random()<.6 else lei
    if kind=='lijst': add([(-a,.2,h+.5),(a,.2,h+.5),(a,d,h+.5),(-a,d,h+.5),(-a+.9,1.8,h+rh),(a-.9,1.8,h+rh),(a-.9,d,h+rh),(-a+.9,d,h+rh)],[(0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,6,7)],rm)
    else: add([(-a,.3,h),(0,.3,h+rh),(a,.3,h),(-a,d,h),(0,d,h+rh),(a,d,h)],[(0,1,4,3),(1,2,5,4)],rm)
    add([(-a,.3,0),(-a,d,0),(-a,d,h),(-a,.3,h),(a,.3,0),(a,d,0),(a,d,h),(a,.3,h)],[(0,3,2,1),(4,5,6,7)],wall)
    cx=r.uniform(-.25,.25)*w; add([(cx+i*.45,5+j*.4,q) for q in(h+rh-1.2,h+rh+1.1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],brick)
    nc=3 if w>5.6 else 2; fl=max(3,round((h-3.6)/2.75)); fh=(h-3.7)/(fl-1) if fl>1 else 3; home=r.random()<lit+.15; 
    def win(cx,cz,ww,wh,on):
        gm=r.choice(glows) if on else glass
        add([(cx-ww/2-.13,-.05,cz-wh/2-.13),(cx+ww/2+.13,-.05,cz-wh/2-.13),(cx+ww/2+.13,-.05,cz+wh/2+.13),(cx-ww/2-.13,-.05,cz+wh/2+.13)],[(0,1,2,3)],white)
        add([(cx-ww/2,-.08,cz-wh/2),(cx+ww/2,-.08,cz-wh/2),(cx+ww/2,-.08,cz+wh/2),(cx-ww/2,-.08,cz+wh/2)],[(0,1,2,3)],gm)
        for x0,x1,z0,z1 in((cx-.035,cx+.035,cz-wh/2,cz+wh/2),(cx-ww/2,cx+ww/2,cz+wh*.12-.035,cz+wh*.12+.035)): add([(x0,-.11,z0),(x1,-.11,z0),(x1,-.11,z1),(x0,-.11,z1)],[(0,1,2,3)],white)
        add([(cx-ww/2-.2,-.16,cz-wh/2-.26),(cx+ww/2+.2,-.16,cz-wh/2-.26),(cx+ww/2+.2,-.16,cz-wh/2-.13),(cx-ww/2-.2,-.16,cz-wh/2-.13)],[(0,1,2,3)],trim)
    ww=w/nc*.60; dr=r.choice((0,nc-1))
    for i in range(nc):
        cx=-a+(i+.5)*w/nc
        if i==dr:
            add([(cx-.62,-.06,.45),(cx+.62,-.06,.45),(cx+.62,-.06,3.35),(cx-.62,-.06,3.35)],[(0,1,2,3)],white); add([(cx-.5,-.09,.45),(cx+.5,-.09,.45),(cx+.5,-.09,2.6),(cx-.5,-.09,2.6)],[(0,1,2,3)],r.choice(doors)); add([(cx-.5,-.09,2.72),(cx+.5,-.09,2.72),(cx+.5,-.09,3.25),(cx-.5,-.09,3.25)],[(0,1,2,3)],glows[2] if L and home else glass)
            for s in range(3): add([(cx+i2*(1.0+.0*s),yy,z) for z in(0,.45-.15*s) for i2,yy in((-1,-.5-.35*s),(1,-.5-.35*s),(1,0),(-1,0))],[(0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,6,7)],stone)
        else: win(cx,1.95,ww*1.05,2.15,L>0 and home and r.random()<.85)
    for f in range(1,fl):
        z=3.7+(f-.5)*fh+.05; s=1-.09*f; on=r.random()<lit
        for i in range(nc): win(-a+(i+.5)*w/nc,z,ww,min(1.95,fh*.66)*s,L>0 and on and r.random()<.8)
    if kind!='lijst':
        win(0,h+g*.36,.85 if kind!='trap' else 1.0,1.25,L>0 and r.random()<lit*.8); add([(i*.08,yy,h+g*.36+1.05+q) for q in(0,.18) for i,yy in((-1,-1.0),(1,-1.0),(1,0),(-1,0))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],white)
R2=random.Random(21); x=-82; k=0; last=None; KD=['trap','hals','klok','lijst','tuit','hals','klok','lijst']
while x<84:
    w=R2.uniform(5.0,7.4); px=512+996*(x+w/2)/137; base=9.4+3.2*max(0,min(1,(px-330)/420)); h=base+R2.uniform(-.9,1.3)
    kd=R2.choice([q for q in KD if q!=last]); last=kd; pand(x+w/2,137+R2.uniform(-.12,.12),w,h,kd,WALL[(k*3+R2.randrange(3))%len(WALL)],300+k); x+=w+.03; k+=1
for q in range(26):                                                     # daken van de straat erachter
    xx=-120+q*9.7; hh=R2.uniform(12,15.5); obj('a',[(xx-4.9,176,0),(xx+4.9,176,0),(xx+4.9,176,hh),(xx-4.9,176,hh),(xx,176,hh+3.4),(xx-4.9,190,hh),(xx,190,hh+3.4),(xx+4.9,190,hh)],[(0,1,2,4,3),(3,4,6,5),(4,2,7,6)],pan if q%2 else lei)
# ---------- kerktoren
ty=236; tx=PX(455,ty); w=3.6; b2=mat('torensteen',0x7c5140,.9,scale=1.0,noise_amt=.3); zand=snowcap(mat('zandsteen',0xb5aa94,.8,scale=1,noise_amt=.18),.55); koper=snowcap(mat('koper',0x5f8f80,.6,scale=2,noise_amt=.25),.4)
def tq(w0,z0,z1,m): return quad(tx-w0,tx+w0,ty-w0,ty+w0,z0,z1,m)
tq(w,0,25,b2); tq(w+.35,24.4,25.2,zand); tq(w*.78,25.2,31,zand); tq(w*.9,30.6,31.2,zand); tq(w*.52,31.2,35.2,koper); tq(w*.62,34.9,35.4,koper)
e=w*.5; obj('spits',[(tx-e,ty-e,35.4),(tx+e,ty-e,35.4),(tx+e,ty+e,35.4),(tx-e,ty+e,35.4),(tx,ty,45)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],koper)
n=24; obj('klok',[(tx+math.cos(2*math.pi*i/n)*1.7,ty-w*.78-.1,28+math.sin(2*math.pi*i/n)*1.7) for i in range(n)],[tuple(range(n))],emis('wijzer',0xffdf9c,.9*L) if L else white)
# ---------- iepen langs het water
leaf=snowcap(mat('blad',F,.7,scale=.35,noise_amt=.45,transl=0 if snow else .32),.25); leaf2=mat('blad2',{'autumn':0xc99a35,'spring':0x9dbb52,'summer':0x55802f}.get(season,F),.7,scale=.35,noise_amt=.4,transl=.35); decid=[]
for k in range(5):
    if bare: v,f=tree_bare(20+k,10); nb=len(f)
    else: v,f,nb=tree_leaf(20+k,10,'rond',4200)
    me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.materials.append(bark); me.materials.append(leaf if k%2 else leaf2); mi=np.zeros(len(f),np.int32); mi[nb:]=1; me.polygons.foreach_set('material_index',mi); me.update(); decid.append(me)
def put(me,x,y,s): o=bpy.data.objects.new('b',me); o.location=(x,y,ZS); o.scale=(s*.86,s*.86,s); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
for k,px in enumerate((40,152,268,392,560,668,800,905,1000)): put(decid[k%5],PX(px,127.6),127.6,R.uniform(.72,.92) if px<420 else R.uniform(.85,1.08))
# ---------- lantaarns
ijzer=mat('ijzer',0x1c2422,.5,noise_amt=.1); LP=(95,212,330,470,615,735,856,962)
for px in LP:
    yy=125.6; xx=PX(px,yy); quad(xx-.06,xx+.06,yy-.06,yy+.06,ZS,ZS+3.7,ijzer); quad(xx-.13,xx+.13,yy-.13,yy+.13,ZS,ZS+.7,ijzer)
    obj('kap',[(xx-.24,yy-.24,ZS+4.3),(xx+.24,yy-.24,ZS+4.3),(xx+.24,yy+.24,ZS+4.3),(xx-.24,yy+.24,ZS+4.3),(xx,yy,ZS+4.6)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],ijzer)
    quad(xx-.17,xx+.17,yy-.17,yy+.17,ZS+3.72,ZS+4.28,emis('lamp',0xffb060,20*L) if L else white)
    if L: bpy.ops.object.light_add(type='POINT',location=(xx,yy+.9,ZS+4.1)); q=bpy.context.object.data; q.energy=A.get('lamp',160)*6.0*L; q.color=(1,.72,.42); q.shadow_soft_size=.3
# ---------- fietsen tegen de rand
def fiets(px,m,yy=124.95):
    xx=PX(px,yy)
    for dx in(-.55,.55):
        bpy.ops.mesh.primitive_torus_add(major_radius=.34,minor_radius=.025,location=(xx+dx,yy,ZS+.36),rotation=(math.pi/2,0,0),major_segments=20,minor_segments=5); bpy.context.object.data.materials.append(ijzer)
    def bar(p,q,t=.028): a_=Vector((xx+p[0],yy,ZS+p[1])); b_=Vector((xx+q[0],yy,ZS+q[1])); d=(b_-a_); s=Vector((-d.z,0,d.x)).normalized()*t; obj('f',[tuple(a_-s),tuple(b_-s),tuple(b_+s),tuple(a_+s)],[(0,1,2,3)],m)
    for p,q in(((-.55,.36),(-.2,.9)),((-.2,.9),(.0,.36)),((.0,.36),(.42,.92)),((-.2,.86),(.40,.86)),((-.55,.36),(.0,.36)),((.55,.36),(.40,1.05)),((.30,1.07),(.50,1.05)),((-.34,.97),(-.08,.97))): bar(p,q)
FC=[mat('fk%d'%i,c,.4,noise_amt=.05) for i,c in enumerate((0x9c2f2a,0x23231f,0x2b5a7a,0x2f6a48,0xb98a2a))]
for i,px in enumerate((118,131,238,300,418,432,520,590,690,705,770,880,893)): fiets(px,FC[i%5])
# ---------- boten
def romp(xc,yc,ln,wd,hh,m,dek,zz=0):
    v=[];f=[];N=16
    for i in range(N+1): t=i/N*2-1; q=wd/2*(1-abs(t)**5*.75); s=.18*t*t*hh; v+=[(t*ln/2,-q,hh+s),(t*ln/2*.96,-q*.82,-.3),(t*ln/2*.96,q*.82,-.3),(t*ln/2,q,hh+s)]
    for i in range(N):
        for k in range(3): a_=i*4+k; f.append((a_,a_+4,a_+5,a_+1))
        f.append((i*4+3,i*4+7,i*4+4,i*4))
    f+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]; fm=[0 if (i%4)!=3 else 1 for i in range(N*4)]+[0,0]; return obj('romp',v,f,None,(xc,yc,zz),0,False,[m,dek],fm)
dek=snowcap(mat('dek',0x7a5a3c,.7,scale=3,noise_amt=.3),.5)
xb=PX(262,120.5); romp(xb,120.6,17,3.8,.75,mat('romp1',0x1d2f3a,.45,noise_amt=.1),dek); quad(xb-6.2,xb+4.6,119.4,121.9,.7,2.5,mat('opbouw',0xb9b09c,.7,noise_amt=.12)); quad(xb-6.5,xb+4.9,119.15,122.1,2.5,2.66,snowcap(mat('bootdak',0x3f5a50,.6,noise_amt=.1),.5))
for i in range(6): cx=xb-5.3+i*1.75; obj('br',[(cx-.6,119.36,1.25),(cx+.6,119.36,1.25),(cx+.6,119.36,2.15),(cx-.6,119.36,2.15)],[(0,1,2,3)],white); obj('br2',[(cx-.5,119.33,1.34),(cx+.5,119.33,1.34),(cx+.5,119.33,2.06),(cx-.5,119.33,2.06)],[(0,1,2,3)],glows[i%4] if L and i!=2 else glass)
pot=mat('pot',0x9a5030,.8); gr=mat('plant',0x3f6a30 if not bare else 0x4a5030,.8,scale=4,noise_amt=.4)
for i in range(4): cx=xb+5.4+i*.6; quad(cx-.18,cx+.18,120,120.4,.8,1.15,pot); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.3,location=(cx,120.2,1.38)); bpy.context.object.data.materials.append(gr)
for px,c,ln in((478,0x7a2f28,6.2),(640,0x2f5d7a,5.4),(842,0xb8b0a0,7.4),(938,0x2c4a3a,5.6)): romp(PX(px,121.5),121.7,ln,2.0,.55,mat('sl%d'%px,c,.4,noise_amt=.1),dek)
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
