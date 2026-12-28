import bpy,bmesh,math,random,sys,os,json,numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/w/bl')
from lights import cfg
X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')[:2],**({'water':8} if X.endswith('_w') else {'mode':'blades','crop':[530,230,164],'samples':32,'out':'/w/out/wiek_'+X.split('_')[1]} if X.startswith('wiek') else {}))   # season, hdr, az, sun{}, lights, samples, out, mode(land|blades|sky), scale
R=random.Random(7)
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
season=A.get('season','winter'); season='snow' if season=='tsnow' else 'summer'; season='winter' if season=='wiek' else season; snow=season=='snow'; bare=season in('winter','snow')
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
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=max(A.get('ripple',.10)*1.5,.16); bp.inputs['Distance'].default_value=.10; l.new(a.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal']); return m
if A['mode']!='blades': obj('water',[(-400,.5,0),(400,.5,0),(400,190,0),(-400,190,0)],[(0,1,2,3)],water())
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
# ---------- kade aan de overkant
FS=182.0; ZS=2.2
def quad(x0,x1,y0,y1,z0,z1,m,nm='q'): return obj(nm,[(a,b,c) for c in(z0,z1) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m)
PX=lambda px,y:(px-512)/996*y
beton=snowcap(mat('beton',0x7d8088,.85,scale=1.5,noise_amt=.25,bump=.1),.5); donker=mat('donker',0x23282f,.5,noise_amt=.1); white=mat('wit',0xd9dde2,.5,noise_amt=.05)
quad(-260,260,FS,FS+3,-1.5,ZS,beton); obj('str',[(-400,FS+2,ZS),(400,FS+2,ZS),(400,1200,ZS),(-400,1200,ZS)],[(0,1,2,3)],snowcap(mat('straat',0x54585f if not snow else 0xe2e8f0,.8,scale=1,noise_amt=.2),.5))
def gz(x,y): return ZS
# ---------- torens: raster van ramen in het materiaal, elk raam een eigen lot
def tower_mat(i,wall,gl,ww,wh,lit,warm):
    m=bpy.data.materials.new('t%d'%i); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; tc=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Position'],sp.inputs[0]); ad=n.new('ShaderNodeMath'); l.new(sp.outputs[0],ad.inputs[0]); l.new(sp.outputs[1],ad.inputs[1]); cb=n.new('ShaderNodeCombineXYZ'); l.new(ad.outputs[0],cb.inputs[0]); l.new(sp.outputs[2],cb.inputs[1])
    br=n.new('ShaderNodeTexBrick'); br.offset=0; br.squash=1; br.inputs['Color1'].default_value=(0,0,0,1); br.inputs['Color2'].default_value=(1,1,1,1); br.inputs['Mortar'].default_value=(0,0,0,1); br.inputs['Scale'].default_value=1; br.inputs['Mortar Size'].default_value=min(ww,wh)*.13; br.inputs['Mortar Smooth'].default_value=.05; br.inputs['Brick Width'].default_value=ww; br.inputs['Row Height'].default_value=wh; l.new(cb.outputs[0],br.inputs['Vector'])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(br.outputs['Fac'],mx.inputs[0]); mx.inputs[6].default_value=lin(gl); mx.inputs[7].default_value=lin(wall); l.new(mx.outputs[2],b.inputs['Base Color'])
    rg=n.new('ShaderNodeMix'); rg.data_type='FLOAT'; l.new(br.outputs['Fac'],rg.inputs[0]); rg.inputs[2].default_value=.10; rg.inputs[3].default_value=.7; l.new(rg.outputs[0],b.inputs['Roughness'])
    if L>0:
        rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=1-lit-.02; e[1].position=1-lit+.02; c=lin(warm); e[0].color=(0,0,0,1); e[1].color=c; k=rp.color_ramp.elements.new(min(.995,1-lit*.35)); k.color=[q*.45 for q in c[:3]]+[1]; l.new(br.outputs['Color'],rp.inputs['Fac'])
        g=n.new('ShaderNodeMix'); g.data_type='RGBA'; l.new(br.outputs['Fac'],g.inputs[0]); l.new(rp.outputs['Color'],g.inputs[6]); g.inputs[7].default_value=(0,0,0,1); l.new(g.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.92*L
    return m
r=random.Random(12); WM=[(0xa9b0b8,0x27384a),(0x5a626c,0x1f3144),(0xc9c4b8,0x2b3b4a),(0x3c434c,0x24405a),(0x8f7f70,0x263442),(0xd6d9dd,0x34495e),(0x6d4a3c,0x22303e)]; WC=[0xffb35c,0xffc98a,0xffe0b8,0xffa24a,0xdfe8ff]
TM=[tower_mat(i,*WM[i%7],r.choice((1.0,1.3,1.6,2.1)),r.choice((1.25,1.4,1.6)),r.uniform(.24,.44),WC[i%5]) for i in range(14)]
def H(py,y): return (400-py)*y/996+3.2
def toren(px,wpx,y,top,mi,d=12,step=None,mast=0):
    x0,x1=PX(px-wpx/2,y),PX(px+wpx/2,y); h=H(top,y); quad(x0,x1,y,y+d,0,h,TM[mi%14],'tor'); quad(x0-.1,x1+.1,y-.1,y+d+.1,h,h+.5,beton)
    if step: q=(x1-x0)*step[0]; h2=H(step[1],y); quad(x0+q,x1-(0 if step[2] else q),y+1,y+d-1,h,h2,TM[(mi+1)%14],'tor'); quad(x0+q-.1,x1-(0 if step[2] else q)+.1,y+.9,y+d-.9,h2,h2+.4,beton); h=h2
    if mast: quad((x0+x1)/2-.12,(x0+x1)/2+.12,y+4,y+4.24,h,h+mast,white); (bpy.ops.mesh.primitive_uv_sphere_add(radius=.35,location=((x0+x1)/2,y+4.1,h+mast),segments=10,ring_count=6),bpy.context.object.data.materials.append(emis('rood',0xff2a1a,14*L) if L else white))
for px,w,y,top,mi,st,ma in((22,46,205,352,0,None,0),(70,40,215,338,4,None,0),(112,34,198,356,2,None,0),(150,44,220,344,1,None,0),(196,38,205,350,6,None,0),(238,40,225,333,3,None,0),(284,36,206,347,5,None,0),(322,34,236,326,7,None,0),
 (366,42,214,318,8,(.18,300,0),0),(410,36,232,286,3,None,5),(446,30,210,330,2,None,0),(478,44,226,262,1,(.22,240,1),6),(522,34,208,322,9,None,0),(556,30,238,300,10,None,0),(690,38,214,306,11,None,0),(728,34,232,276,5,None,4),(766,46,222,248,0,(.3,222,0),7),(812,34,206,318,12,None,0),(846,40,234,270,8,None,0),(890,44,216,292,13,(.2,278,1),0),(934,36,228,316,6,None,0),(972,42,208,304,2,None,0),(1012,40,226,328,1,None,0)): toren(px,w,y,top,mi,step=st,mast=ma)
for k in range(46):                                        # lage bebouwing aan de kade
    px=-10+k*23+r.uniform(-4,4); y=r.uniform(188,196); toren(px,r.uniform(20,30),y,r.uniform(366,381),r.randrange(14),d=8)
for k in range(60): px=-20+k*18; y=r.uniform(300,520); toren(px+r.uniform(-6,6),r.uniform(12,24),y,r.uniform(338,374),r.randrange(14),d=14)
# uitkijktoren met schotel
ex,ey=PX(330,268),268.0
def lathe(pr,m,loc,n=28,smooth=True):
    v=[];f=[]
    for r_,z in pr: v+=[(math.cos(2*math.pi*(i+.5)/n)*r_,math.sin(2*math.pi*(i+.5)/n)*r_,z) for i in range(n)]
    for j in range(len(pr)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('l',v,f,m,loc,0,smooth)
h=H(262,ey); lathe([(1.5,0),(1.3,h*.66)],white,(ex,ey,0)); lathe([(1.4,h*.62),(4.6,h*.655),(4.8,h*.67)],white,(ex,ey,0)); lathe([(4.7,h*.67),(4.7,h*.695)],emis('ei',0xffc070,2.2*L) if L else mat('eg',0x27384a,.1),(ex,ey,0)); lathe([(4.9,h*.695),(4.5,h*.71),(.8,h*.715),(.5,h)],white,(ex,ey,0))
# ---------- de brug: een geknikte pyloon met tuien
by=152.0; dz=5.2; x0,x1=PX(150,by),PX(1090,by); staal=mat('staal',0xb9cfdc,.35,noise_amt=.05); quad(x0,x1,by-1.6,by+1.6,dz-.75,dz,staal,'dek'); quad(x0,x1,by-1.75,by-1.6,dz,dz+.55,white); quad(x0-90,x0,by-1.4,by+30,dz-.8,dz,staal)
bx=PX(628,by); TOPX,TOPZ=bx+6.8,H(196,by); KX,KZ=bx-1.6,H(292,by)
def balk(p,q,t,m,ty=None):
    p,q=Vector(p),Vector(q); d=(q-p).normalized(); s=Vector((0,1,0)); u=d.cross(s).normalized(); v=[]; ty=ty or t
    for c,k in((p,1.15),(q,.75)): v+=[tuple(c+u*a*t*k+s*b*ty*k) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    return obj('b',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],m)
for s in(-1,1): balk((bx+2.2,by+s*2.6,-1),(KX,by+s*1.2,KZ),.62,staal); balk((bx+7.2,by+s*2.6,-1),(KX+.6,by+s*1.1,KZ-.4),.5,staal)
balk((KX,by,KZ-.3),(TOPX,by,TOPZ),.75,staal,1.1); quad(bx-1,bx+9,by-4,by+4,-1.5,.9,beton)
for i in range(17):
    t=i/16; a=Vector((KX,by,KZ)).lerp(Vector((TOPX,by,TOPZ)),.16+.80*t); e=PX(560-t*372,by); (balk((a.x,by-.2,a.z),(e,by-1.3,dz),.055,white),balk((a.x,by+.2,a.z),(e,by+1.3,dz),.055,white))
for i in range(4): a=Vector((KX,by,KZ)).lerp(Vector((TOPX,by,TOPZ)),.62+.12*i); e=PX(806+i*18,by); balk((a.x,by,a.z),(e,by,dz),.10,white)
for px in(188,330,880,1030): xx=PX(px,by); quad(xx-.9,xx+.9,by-1.3,by+1.3,-1.5,dz-.7,beton)
for k in range(34):                                        # lampen op de brug
    xx=x0+k*(x1-x0)/33; quad(xx-.05,xx+.05,by-1.62,by-1.52,dz,dz+2.3,donker); bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(xx,by-1.6,dz+2.35),segments=8,ring_count=6); bpy.context.object.data.materials.append(emis('lb',0xffd9a0,16*L) if L else white)
if L:
    for loc,en,c in(((bx-3,by-7,2.0),2600,(.75,.88,1)),((bx+10,by-6,2.0),1800,(.75,.88,1)),((bx+2,by-9,24),2600,(.78,.9,1)),((bx-22,by-6,1.5),900,(1,.8,.55))): bpy.ops.object.light_add(type='POINT',location=loc); bpy.context.object.visible_glossy=False; q=bpy.context.object.data; q.energy=en*3.2*L; q.color=c; q.shadow_soft_size=.8
for k in range(7): cx=x0+6+k*13.7; quad(cx-1.5,cx+1.5,by-.9,by+.1,dz+.1,dz+(1.5 if k%3 else 2.4),mat('au%d'%k,(0xb03a2e,0xd9d9d9,0x2f5d8a,0x23282f,0xc9a23a,0xe8e8e8,0x3a7a5a)[k],.3)); (quad(cx-1.62,cx-1.5,by-.8,by-.1,dz+.6,dz+.85,emis('kl',0xfff2d0,10*L)) if L else None)
# ---------- bomen en lampen op de kade, boten
if True:
    leaf=snowcap(mat('blad',0x3f6a2c,.7,scale=.35,noise_amt=.45,transl=0 if snow else .3),.25); dc=[]
    for k in range(3):
        if bare: v,f=tree_bare(20+k,8); nb=len(f)
        else: v,f,nb=tree_leaf(20+k,8,'rond',2200)
        me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.materials.append(bark); me.materials.append(leaf); mi=np.zeros(len(f),np.int32); mi[nb:]=1; me.polygons.foreach_set('material_index',mi); me.update(); dc.append(me)
    for k in range(44): px=8+k*24; o=bpy.data.objects.new('b',dc[k%3]); o.location=(PX(px,185.5),185.5,ZS); q=r.uniform(.55,.8); o.scale=(q,q,q); o.rotation_euler[2]=r.uniform(0,6); S.collection.objects.link(o)
for k in range(26): xx=PX(14+k*41,183); quad(xx-.06,xx+.06,182.8,182.92,ZS,ZS+3.4,donker); bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(xx,182.8,ZS+3.5),segments=8,ring_count=6); bpy.context.object.data.materials.append(emis('lk',0xffb868,20*L) if L else white)
def romp(xc,yc,ln,wd,hh,m,dek):
    v=[];f=[];N=16
    for i in range(N+1): t=i/N*2-1; q=wd/2*(1-abs(t)**4*.9); s=.35*t*t*hh; v+=[(t*ln/2,-q,hh+s),(t*ln/2*.9,-q*.6,-.3),(t*ln/2*.9,q*.6,-.3),(t*ln/2,q,hh+s)]
    for i in range(N):
        for k in range(3): a_=i*4+k; f.append((a_,a_+4,a_+5,a_+1))
        f.append((i*4+3,i*4+7,i*4+4,i*4))
    f+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]; return obj('romp',v,f,None,(xc,yc,0),0,False,[m,dek],[0 if (i%4)!=3 else 1 for i in range(N*4)]+[0,0])
bo=PX(268,118); geel=mat('geel',0xf0b91e,.35,noise_amt=.05); romp(bo,118,8.4,2.5,.9,mat('rz',0x1c2126,.4),geel); quad(bo-2.6,bo+1.9,117.1,118.9,.9,2.1,emis('kajuit',0xffc680,1.3*L) if L else mat('kg',0x27384a,.1)); quad(bo-2.9,bo+2.2,116.95,119.05,2.1,2.32,geel)
rv=PX(900,146); romp(rv,146,34,4.6,1.5,mat('rv',0x6a2a24,.6,noise_amt=.2),snowcap(mat('dk',0x7a5a4a,.8,scale=2,noise_amt=.3),.5)); quad(rv+10,rv+15,144.5,147.5,1.6,4.3,white); quad(rv+10.4,rv+14.6,144.4,144.5,3.0,3.9,emis('br',0xffc070,1.6*L) if L else mat('bg',0x27384a,.1)); [quad(rv-13+i*7.4,rv-7.2+i*7.4,144.4,147.6,1.5,3.3,snowcap(mat('ct%d'%i,c,.6,noise_amt=.1),.55)) for i,c in enumerate((0xc8553a,0x2f6a9a,0x4a8a5a))]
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
