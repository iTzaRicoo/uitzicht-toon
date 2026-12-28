# koelkast.py dicht|open samples : LG-achtige koel-vriescombinatie, doorzichtige achtergrond
import bpy,sys,math,random; from mathutils import Vector
ST=sys.argv[1]; N=int(sys.argv[2]); random.seed(3)
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=N; S.cycles.use_denoising=True; S.render.film_transparent=True; S.render.resolution_x=760; S.render.resolution_y=1080; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
def mat(c,r=.4,m=0,e=None,es=0,tr=0,a=1):
    q=bpy.data.materials.new('m'); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Transmission Weight'].default_value=tr
    if e: b.inputs['Emission Color'].default_value=(*e,1); b.inputs['Emission Strength'].default_value=es
    return q
def blok(x0,x1,y0,y1,z0,z1,m,bev=.004,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3
    if par: o.parent=par; o.matrix_parent_inverse=par.matrix_world.inverted()
    return o
def bol(x,y,z,r,m,s=(1,1,1),par=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=32,ring_count=20); o=bpy.context.object; o.scale=s; bpy.ops.object.shade_smooth(); o.data.materials.append(m)
    if par: o.parent=par; o.matrix_parent_inverse=par.matrix_world.inverted()
    return o
def cil(x,y,z0,z1,r,m,r2=None,par=None):
    bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r if r2 is None else r2,depth=z1-z0,location=(x,y,(z0+z1)/2),vertices=40); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); q=o.modifiers.new('b','BEVEL'); q.width=.003; q.segments=2; q.limit_method='ANGLE'
    if par: o.parent=par; o.matrix_parent_inverse=par.matrix_world.inverted()
    return o
staal=mat((.20,.215,.235),.33,.85); zij=mat((.075,.08,.09),.5,.4); wit=mat((.86,.89,.92),.35); glas=mat((.85,.95,1),.05,0,tr=.9); don=mat((.012,.013,.016),.25); rub=mat((.05,.05,.055),.7)
W,D,H=.30,.62,2.03; ZV=.74
blok(-W,W,.06,D,.03,H,zij,.012) if ST=='dicht' else None
if ST=='open':
    t=.045
    blok(-W,-W+t,.06,D,ZV-.002,H,zij,.004); blok(W-t,W,.06,D,ZV-.002,H,zij,.004); blok(-W+t,W-t,D-.04,D-.001,ZV,H-t,zij,0); blok(-W+t,W-t,.06,D-.001,H-t,H-.001,zij,0); blok(-W,W,.06,D,.03,ZV,zij,.01)
    bi=mat((.90,.94,.97),.35); blok(-W+t,-W+t+.006,.07,D-.04,ZV,H-t,bi,0); blok(W-t-.006,W-t,.07,D-.04,ZV,H-t,bi,0); blok(-W+t,W-t,D-.05,D-.04,ZV,H-t,bi,0); blok(-W+t,W-t,.07,D-.04,ZV,ZV+.01,bi,0); blok(-W+t,W-t,.07,D-.04,H-t-.008,H-t,bi,0)
    led=mat((1,1,1),.5,0,(.93,.97,1),14); blok(-.17,.17,.30,.40,H-t-.014,H-t-.009,led,0); blok(-.012,.012,D-.056,D-.051,ZV+.35,H-.2,led,0)
    PL=[1.04,1.28,1.52,1.75]
    for z in PL: blok(-W+t+.008,W-t-.008,.11,D-.06,z,z+.007,glas,0); blok(-W+t+.008,W-t-.008,.105,.116,z-.004,z+.012,wit,.002)
    blok(-W+t+.015,-.004,.10,D-.08,ZV+.02,ZV+.22,mat((.75,.88,.95),.12,0,tr=.75),.008); blok(.004,W-t-.015,.10,D-.08,ZV+.02,ZV+.22,mat((.75,.88,.95),.12,0,tr=.75),.008)
    for i in range(7): bol(-.20+.05*(i%4),.17+.05*(i//4),ZV+.07+.035*(i//4),.034,mat([(.75,.10,.06),(.25,.55,.12),(.85,.45,.05)][i%3],.35))
    for i in range(5): bol(.05+.045*i,.18+.02*(i%2),ZV+.075,.036,mat((.20,.48,.10) if i%2 else (.55,.70,.20),.6),(1,1,.9))
    melk=mat((.95,.96,.98),.4); blauw=mat((.05,.20,.62),.4)
    for k,x in enumerate((-.20,-.115)): blok(x-.035,x+.035,.17,.24,PL[0]+.008,PL[0]+.175,melk,.004); blok(x-.036,x+.036,.169,.241,PL[0]+.05,PL[0]+.10,blauw if k==0 else mat((.10,.45,.16),.4),.004)
    kaas=mat((.93,.62,.10),.45); cil(.02,.22,PL[0]+.008,PL[0]+.075,.075,kaas); bol(.16,.20,PL[0]+.045,.036,mat((.70,.08,.05),.3)); bol(.20,.25,PL[0]+.045,.036,mat((.70,.08,.05),.3))
    for i in range(6): bol(-.19+.052*i,.17,PL[1]+.034,.025,mat((.82,.62,.45),.6),(1,1,1.28))
    blok(.13,.23,.15,.26,PL[1]+.008,PL[1]+.055,mat((.85,.20,.16),.4),.006); blok(.135,.225,.155,.255,PL[1]+.056,PL[1]+.098,mat((.95,.93,.88),.4),.006)
    cil(-.19,.22,PL[2]+.008,PL[2]+.11,.036,mat((.60,.05,.07),.15,0,tr=.3)); cil(-.19,.22,PL[2]+.11,PL[2]+.128,.037,wit); cil(-.105,.24,PL[2]+.008,PL[2]+.09,.034,mat((.88,.55,.08),.15,0,tr=.3)); cil(-.105,.24,PL[2]+.09,PL[2]+.105,.035,wit)
    # pinguin met sjaal: hij woont hier
    px,py,pz=.10,.20,PL[2]+.008; zw=mat((.03,.035,.05),.45); bu=mat((.95,.95,.93),.55); sn=mat((.98,.50,.05),.4); sj=mat((.80,.07,.08),.8)
    bol(px,py,pz+.068,.062,zw,(1,.92,1.12)); bol(px,py-.020,pz+.062,.050,bu,(.92,.85,1.05)); bol(px,py,pz+.152,.045,zw); bol(px-.016,py-.026,pz+.152,.023,bu,(1,.8,1.1)); bol(px+.016,py-.026,pz+.152,.023,bu,(1,.8,1.1))
    for q in(-1,1): bol(px+q*.015,py-.045,pz+.158,.0055,zw); bol(px+q*.063,py-.005,pz+.075,.03,zw,(.32,.7,1.5)); bol(px+q*.026,py-.045,pz+.006,.02,sn,(1.1,1.5,.4))
    bol(px,py-.050,pz+.144,.011,sn,(1.1,1.4,.7)); bpy.ops.mesh.primitive_torus_add(location=(px,py,pz+.118),major_radius=.040,minor_radius=.0125); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(sj); blok(px+.012,px+.034,py-.062,py-.050,pz+.055,pz+.115,sj,.004)
    cil(-.18,.24,PL[3]+.008,PL[3]+.13,.03,mat((.10,.35,.12),.1,0,tr=.6)); blok(.00,.20,.16,.32,PL[3]+.008,PL[3]+.07,mat((.96,.80,.45),.5),.01); bol(.10,.24,PL[3]+.075,.018,mat((.80,.06,.06),.3))
    l=bpy.data.lights.new('b','AREA'); l.energy=7; l.size=.4; l.color=(.93,.97,1); o=bpy.data.objects.new('b',l); o.location=(0,.22,H-.07); S.collection.objects.link(o)
def deur(z0,z1,hoek,binnen):
    e=bpy.data.objects.new('sch',None); S.collection.objects.link(e); e.location=(W,.06,0); bpy.context.view_layer.update(); blok(-W,W,0,.055,z0,z1,staal,.010,e); blok(-W+.01,W-.01,.055,.062,z0+.01,z1-.01,rub,.002,e)
    if binnen:
        blok(-W+.03,W-.03,.060,.085,z0+.03,z1-.03,wit,.012,e)
        for z in(z0+.10,z0+.45,z0+.78):
            blok(-W+.05,W-.05,.085,.165,z,z+.008,wit,.003,e); blok(-W+.05,W-.05,.157,.166,z,z+.07,glas,.003,e)
            for i in range(4):
                x=-W+.10+i*.11; c=[(.10,.30,.08),(.75,.10,.08),(.90,.75,.10),(.85,.88,.92),(.35,.15,.05)][(i+int(z*7))%5]; h=.12+.07*((i*3+int(z*10))%3)/2; cil(x,.12,z+.009,z+h,.027,mat(c,.2,0,tr=.25),par=e); cil(x,.12,z+h,z+h+.035,.012,mat((.9,.9,.9),.4),par=e)
    e.rotation_euler=(0,0,math.radians(hoek)); return e
top=deur(ZV+.006,H,0 if ST=='dicht' else 112,ST=='open'); deur(.05,ZV-.006,0,False)
blok(-W+.02,W-.02,.10,.16,.0,.05,don,.004)
if ST=='dicht':
    sch=mat((.01,.012,.016),.12); blok(-.10,.10,-.003,.002,1.44,1.50,sch,.002)
    for x in(-.055,.0,.055): blok(x-.014,x+.014,-.0045,-.003,1.462,1.478,mat((.6,.85,1),.4,0,(.55,.82,1),5),0)
    mg=[(-.17,1.24,(.85,.15,.12)),(-.10,1.30,(.95,.72,.10)),(-.04,1.21,(.15,.50,.85))]
    for x,z,c in mg: bpy.ops.mesh.primitive_cylinder_add(radius=.016,depth=.008,location=(x,-.004,z),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat(c,.35))
    pa=mat((.96,.95,.90),.8); o=blok(-.215,-.115,-.0035,-.001,1.09,1.235,pa,0); o.rotation_euler=(0,math.radians(-3),0)
bpy.ops.mesh.primitive_plane_add(size=8,location=(0,0,0)); bpy.context.object.is_shadow_catcher=True
def licht(p,naar,e,s,c): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c; o=bpy.data.objects.new('l',l); o.location=p; o.rotation_euler=(Vector(naar)-Vector(p)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
k=.55 if ST=='open' else 1
licht((-2.2,-2.4,2.6),(0,0,1.1),120*k,1.6,(1,.93,.84)); licht((2.4,-1.6,1.8),(0,.2,1),55*k,1.2,(.75,.85,1)); licht((0,1.6,3),(0,.3,1.6),50*k,1,(.7,.82,1))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.13,.20,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
c=bpy.data.cameras.new('c'); c.lens=62; o=bpy.data.objects.new('c',c); o.location=(-1.35,-3.9,1.55); o.rotation_euler=(Vector((.10,.12,1.00))-o.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); S.camera=o
S.render.filepath='/w/kk_%s.png'%ST; bpy.ops.render.render(write_still=True); print('KLAAR',ST)
