import bpy,math,sys,random
from mathutils import Vector
A=sys.argv[-3:]; beeld,uit,hoek=A[0],A[1],A[2]
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
def lin(h): return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in [((h>>s)&255)/255 for s in(16,8,0)]]+[1]
def M(h,r=.5,metal=0,em=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=em
    return m
def bump(m,sc,st):
    t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=8; b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=.01; t.links.new(n.outputs['Fac'],b.inputs['Height']); t.links.new(b.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal']); return m
def box(x,y,z,sx,sy,sz,m,bev,seg=8):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=seg; q.limit_method='NONE'
    for p in o.data.polygons: p.use_smooth=True
    return o
def plaat(w,h,r,d,m,y):      # rounded slab, standing against the wall
    pts=[]; n=14
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n); pts.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    k=len(pts); v=[(x,-d,z) for x,z in pts]+[(x,0,z) for x,z in pts]; f=[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]
    me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('p',me); o.location.y=y; S.collection.objects.link(o); me.materials.append(m); q=o.modifiers.new('b','BEVEL'); q.width=.012; q.segments=5; q.limit_method='ANGLE'; q.angle_limit=math.radians(50)
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return o
muur=bump(M(0xb9a894,.92),26,.16); bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(muur)
wit=M(0xf6f5f2,.22); zw=M(0x050507,.12); plaat(1.86,1.20,.12,.09,wit,-.012); plaat(1.755,1.075,.045,.004,zw,-.102)
# the picture
im=bpy.data.images.load(beeld); m=bpy.data.materials.new('s'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; x=t.nodes.new('ShaderNodeTexImage'); x.image=im; x.interpolation='Cubic'; t.links.new(x.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.25; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=.10; b.inputs['Specular IOR Level'].default_value=.25
w=1.70; h=w*600/1024; me=bpy.data.meshes.new('s'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o=bpy.data.objects.new('s',me); o.location.y=-.1075; S.collection.objects.link(o); me.materials.append(m)
# a wooden sideboard below, with a vase and a stack of books
hout=M(0x7a4e2d,.38); nt=hout.node_tree; wv=nt.nodes.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value=3; wv.inputs['Detail'].default_value=6; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,9,14); tc=nt.nodes.new('ShaderNodeTexCoord'); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=lin(0x55331b); cr.color_ramp.elements[1].color=lin(0xa06c42); nt.links.new(tc.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],wv.inputs['Vector']); nt.links.new(wv.outputs['Fac'],cr.inputs['Fac']); nt.links.new(cr.outputs['Color'],nt.nodes['Principled BSDF'].inputs['Base Color'])
T=-1.12; box(0,-.62,T-.06,7,1.24,.12,hout,.02); box(0,-.60,T-1.1,6.9,1.16,1.9,hout,.02)
def lathe(pr,m,loc,n=72):
    v=[(math.cos(2*math.pi*i/n)*r,math.sin(2*math.pi*i/n)*r,z) for r,z in pr for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)]; me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); o=bpy.data.objects.new('l',me); o.location=loc; S.collection.objects.link(o); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; return o
lathe([(0,0),(.13,0),(.20,.10),(.215,.22),(.17,.36),(.085,.45),(.075,.50),(.095,.53),(.07,.53),(.06,.48),(0,.4)],bump(M(0xd9cdbb,.6),40,.1),(1.52,-.52,T))
R=random.Random(4); st=M(0x6b5a35,.8); bl=M(0xc98a4a,.75); 
for i in range(15):
    a=R.uniform(0,6.28); s=R.uniform(.12,.42); L=R.uniform(.55,.98); P=[Vector((1.52,-.52,T+.45))+Vector((math.cos(a)*s*t*t,math.sin(a)*s*t*t*.55,L*t)) for t in [k/12 for k in range(13)]]
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=.0045; sp=c.splines.new('POLY'); sp.points.add(12); [setattr(sp.points[k],'co',(*p,1)) for k,p in enumerate(P)]; o=bpy.data.objects.new('c',c); S.collection.objects.link(o); c.materials.append(st)
    for k in range(6,13):
        for q in range(4): bpy.ops.mesh.primitive_uv_sphere_add(radius=.02,location=P[k]+Vector([R.uniform(-.03,.03) for _ in range(3)]),segments=10,ring_count=6); e=bpy.context.object; e.scale=(.55,.55,1.6); e.rotation_euler=(R.uniform(-.8,.8),R.uniform(-.8,.8),0); e.data.materials.append(bl)
y=T
for (sx,sy,sz,c,r) in ((.62,.42,.07,0x2f4a5e,.10),(.56,.40,.055,0xd8d2c4,-.06),(.50,.36,.06,0xa8492f,.16)): o=box(-1.36,-.56,y+sz/2,sx,sy,sz,M(c,.7),.008,3); o.rotation_euler.z=r; y+=sz
lathe([(0,0),(.075,0),(.085,.02),(.09,.15),(.082,.15),(.076,.03),(0,.03)],M(0xf2efe8,.3),(-1.34,-.54,y))
def licht(loc,en,size,col,naar=(0,0,-.1),t='AREA'):
    l=bpy.data.lights.new('l',t); l.energy=en; l.color=col
    if t=='AREA': l.size=size
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(naar)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
licht((-3.4,-2.6,2.9),210,1.1,(1,.80,.58)); licht((3.8,-3.8,1.6),62,2.6,(.62,.76,1)); licht((-2.7,-.55,-.35),9,.10,(1,.66,.34),t='POINT')
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.10,.12,.17,1); W.node_tree.nodes['Background'].inputs[1].default_value=.55
c=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',c); S.collection.objects.link(cam); S.camera=cam
if hoek=='schuin': cam.location=(-1.35,-4.5,.12); naar=Vector((.10,0,-.16)); c.lens=50
else: cam.location=(.42,-5.0,.08); naar=Vector((.02,0,-.20)); c.lens=50
cam.rotation_euler=(naar-cam.location).to_track_quat('-Z','Y').to_euler(); c.dof.use_dof=True; c.dof.focus_distance=(Vector((0,-.1,0))-cam.location).length; c.dof.aperture_fstop=1.4
r=S.render; r.engine='CYCLES'; S.cycles.samples=160; S.cycles.use_denoising=True; r.resolution_x=1600; r.resolution_y=900; r.threads_mode='FIXED'; r.threads=8; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; r.filepath=uit; r.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
