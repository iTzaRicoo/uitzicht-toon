import bpy,bmesh,math,random,sys,os,json,numpy as np
from mathutils import Vector,Matrix,noise
sys.path.insert(0,'/w/bl')
from lights import cfg
X=sys.argv[-1]; A=json.loads(X) if X[0]=='{' else cfg(*X.split('_')[:2],**({'water':8} if X.endswith('_w') else {'mode':'blades','crop':[530,230,164],'samples':32,'out':'/w/out/wiek_'+X.split('_')[1]} if X.startswith('wiek') else {}))   # season, hdr, az, sun{}, lights, samples, out, mode(land|blades|sky), scale
if A.get('hdr')=='kloofendal_overcast': A['lights']=.5; A['sun']=[-158,36,1.0,[.92,.96,1],70]      # grijs weer: zacht licht op de gevels, hier en daar een lamp aan
R=random.Random(7)
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
SN=A.get('season','rosummer'); STAD=SN[:2]; season=SN[2:]; season={'':'summer'}.get(season,season); season='winter' if season=='wiek' else season; snow=season=='snow'; bare=season in('winter','snow')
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
W1={'ro':190,'ei':150,'ma':260,'ni':200}.get(STAD,140)
def water():
    m=bpy.data.materials.new('water'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=(.012,.022,.028,1); b.inputs['Roughness'].default_value=.035; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=.9
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.16,.62,1); l.new(tc.outputs['Object'],mp.inputs['Vector'])
    a=n.new('ShaderNodeTexNoise'); a.noise_dimensions='4D'; m['x']=1; a.name='golf'; a.inputs['Scale'].default_value=1.0; a.inputs['Detail'].default_value=5; a.inputs['Roughness'].default_value=.55; l.new(mp.outputs[0],a.inputs['Vector'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=max(A.get('ripple',.10)*1.5,.16); bp.inputs['Distance'].default_value=.10; l.new(a.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal']); return m
if A['mode']!='blades': obj('water',[(-400,.5,0),(400,.5,0),(400,W1,0),(-400,W1,0)],[(0,1,2,3)],water())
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
exec(open('/w/bl/stadslib.py').read()); exec(open('/w/bl/stad_%s.py'%STAD).read())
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
S.render.engine='CYCLES'; C=S.cycles; C.device='CPU'; C.samples=min(32,A.get('samples',32)); C.use_adaptive_sampling=True; C.adaptive_threshold=.03; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.max_bounces=5; C.glossy_bounces=3; C.transparent_max_bounces=4; C.sample_clamp_indirect=4; C.caustics_reflective=False; C.caustics_refractive=False
sc=A.get('scale',1); S.render.resolution_x=1024*sc; S.render.resolution_y=600*sc; S.render.resolution_percentage=100; S.render.film_transparent=True; S.render.threads_mode='FIXED'; S.render.threads=A.get('threads',8)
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
        C.samples=16
        for k in range(1,nw): g.inputs['W'].default_value=k*A.get('dw',.11); S.frame_set(10+k); bpy.ops.render.render()
print('KLAAR',A['out'],len(bpy.data.objects),flush=True)
