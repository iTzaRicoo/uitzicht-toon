# ketel.py: de ketelruimte voor de app Ketel, recht van voren zodat de software precies weet waar alles hangt (100 px = 1 eenheid)
import bpy,sys,math
sys.argv=['x','--','geen']; exec(open('/w/bl/icons.py').read().split("\nA=[")[0])
reset(); X=lambda p:(p-512)/100; Z=lambda p:(300-p)/100
def pipe(pts,r,m):
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        A=Vector((X(a[0]),-.35,Z(a[1]))); B=Vector((X(b[0]),-.35,Z(b[1]))); d=B-A
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(A+B)/2,vertices=48); q=bpy.context.object; q.rotation_euler=d.to_track_quat('Z','Y').to_euler(); fin(q,m)
        if i: ball(A.x,A.y,A.z,r*1.22,m)
wall=M(0x24506a,.75,coat=0); n=wall.node_tree; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=26; t.inputs['Detail'].default_value=9; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],[q for q in n.nodes if q.type=='BSDF_PRINCIPLED'][0].inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=30,rotation=(math.pi/2,0,0),location=(0,.0,0)); bpy.context.object.data.materials.append(wall)
wh=M(0xf2f5f8,.22); gr=M(0xc3ccd6,.3); dk=M(0x0a0f18,.12); st=M(0xd8dee6,.22,1); br=M(0xd9a441,.25,1); cu=M(0xe0714a,.24,.85); bl=M(0x6fa3d8,.26,.75)
# ketel
box(X(215),-.42,Z(222),2.30,.80,2.64,wh,.16); box(X(215),-.84,Z(318),1.70,.05,.40,dk,.05); box(X(215),-.80,Z(276),2.31,.05,.012,gr,.0)
cyl(X(215),-.84,Z(182),.56,.09,st,.03,(math.pi/2,0,0)); cyl(X(215),-.89,Z(182),.47,.05,dk,.02,(math.pi/2,0,0))
cyl(X(268),-.40,Z(60),.24,1.3,gr,.02); torus(X(268),-.40,Z(86),.25,.035,st)
# leidingen
pipe([(280,350),(280,366),(672,366),(672,276),(716,276)],.085,cu); pipe([(170,350),(170,416),(738,416)],.085,bl)
for x,y,m in((280,357,br),(170,357,br),(340,366,br),(250,416,br),(716,416,br)):
    v=y in(366,416); cyl(X(x),-.35,Z(y),.125,.20,m,.02,(0,math.pi/2,0) if v else (0,0,0),6)
for x,y in((560,366),(520,416),(672,320)): box(X(x),-.12,Z(y),.16,.24,.16,gr,.03)
# manometer
cyl(X(430),-.35,Z(340),.055,.46,br,.01); cyl(X(430),-.50,Z(272),.60,.22,st,.05,(math.pi/2,0,0)); cyl(X(430),-.62,Z(272),.525,.03,M(0xfdfdfb,.35),.01,(math.pi/2,0,0))
def arc(a0,a1,r,w,c):
    k=24; P=[(X(430)+r*math.sin(a0+(a1-a0)*i/k),Z(272)+r*math.cos(a0+(a1-a0)*i/k)) for i in range(k+1)]+[(X(430)+(r-w)*math.sin(a1-(a1-a0)*i/k),Z(272)+(r-w)*math.cos(a1-(a1-a0)*i/k)) for i in range(k+1)]
    me=bpy.data.meshes.new('a'); me.from_pydata([(x,-.640,z) for x,z in P],[],[(i,i+1,2*k-i,2*k+1-i) for i in range(k)]); o=bpy.data.objects.new('a',me); S.collection.objects.link(o); m=M(c,.5,coat=0); o.data.materials.append(m)
G=lambda bar:math.radians(-125+250*bar/4)
arc(G(0),G(1),.46,.09,0xe8502f); arc(G(1),G(2),.46,.09,0x2fae5c); arc(G(2),G(3),.46,.09,0xf0b429); arc(G(3),G(4),.46,.09,0xe8502f)
for i in range(9):
    a=G(i/2); l=.10 if i%2==0 else .06; b=box(X(430)+(.33-l/2)*math.sin(a),-.645,Z(272)+(.33-l/2)*math.cos(a),.018 if i%2 else .026,.01,l,M(0x22304c,.5,coat=0),0,(0,a,0))
# radiator met knop
for i in range(9): box(X(742+i*28.5),-.26,Z(344),.255,.22,1.72,wh,.07)
box(X(856),-.20,Z(262),2.56,.30,.10,wh,.03); box(X(856),-.20,Z(426),2.56,.24,.08,wh,.03)
for i in range(18): box(X(744+i*13.2),-.352,Z(259.5),.075,.01,.035,gr,.0)
cyl(X(716),-.35,Z(276),.13,.16,st,.02,(0,math.pi/2,0)); cyl(X(706),-.60,Z(276),.17,.36,wh,.05,(math.pi/2,0,0)); cyl(X(706),-.795,Z(276),.12,.03,gr,.01,(math.pi/2,0,0))
# licht en camera
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); c.type='ORTHO'; c.ortho_scale=10.24; o.location=(0,-12,0); o.rotation_euler=(math.pi/2,0,0); S.camera=o
def area(loc,e,s,col,to=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
area((-3.4,-3.8,4.6),520,2.2,(1,.93,.82),(-1.5,0,0)); area((4.8,-3.4,3.2),260,2.4,(.72,.86,1),(2.5,0,-.5)); area((0,-7,-1.5),60,5,(.8,.9,1))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.62,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.28
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=160; S.cycles.use_denoising=True; S.cycles.max_bounces=8; R.resolution_x=1024; R.resolution_y=600; R.image_settings.file_format='PNG'; R.filepath='/w/out/ketel.png'
try: S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
bpy.ops.render.render(write_still=True); print('KLAAR ketel')
