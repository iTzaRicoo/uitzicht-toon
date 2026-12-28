# auto.py: een rode elektrische fastback (stijl van een Mustang Mach-E) als gladde huid over doorsneden. Geen logo's.
import bpy, math, sys, numpy as np
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; UIT=A[0]; W,H,SP=int(A[1]),int(A[2]),int(A[3]); HOEK=A[4] if len(A)>4 else 'hero'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def smooth(xs,ys):
    xs=np.array(xs,float); ys=np.array(ys,float); d=np.diff(ys)/np.diff(xs); m=np.zeros(len(xs)); m[1:-1]=np.where(d[:-1]*d[1:]>0,2*d[:-1]*d[1:]/(d[:-1]+d[1:]+1e-9),0); m[0]=d[0]; m[-1]=d[-1]
    def f(x):
        x=np.clip(x,xs[0],xs[-1]); i=min(max(np.searchsorted(xs,x)-1,0),len(xs)-2); h=xs[i+1]-xs[i]; t=(x-xs[i])/h
        return (2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*h*m[i]+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*h*m[i+1]
    return f
# lengteprofielen, x van achter (-2.36) naar voor (+2.36)
half =smooth([-2.36,-2.30,-2.1,-1.5,-.4,.8,1.6,2.05,2.27,2.36],[.55,.72,.84,.935,.925,.925,.935,.86,.70,.46])      # halve breedte
schou=smooth([-2.36,-2.2,-1.5,-.5,.6,1.3,2.0,2.25,2.36],[.98,1.06,1.07,.99,.95,.93,.83,.74,.60])                    # hoogte van de schouder
top  =smooth([-2.36,-2.22,-1.95,-1.5,-.9,-.2,.25,.95,1.3,1.8,2.15,2.30,2.36],[1.00,1.115,1.21,1.395,1.555,1.61,1.575,1.10,1.045,.95,.84,.73,.60])
bodem=smooth([-2.36,-2.2,-1.9,0,1.9,2.2,2.36],[.55,.36,.25,.22,.24,.31,.44])
dakb =smooth([-2.36,-1.9,-1.4,-.8,.1,.6,1.0,1.4,2.0,2.36],[.50,.66,.60,.585,.585,.66,.76,.80,.70,.42])              # halve breedte bovenin
NX,NV=900,320; xs=np.linspace(-2.36,2.36,NX)
P=[];
for x in xs:
    w,s,t,b,d=half(x),schou(x),top(x),bodem(x),dakb(x); K=[]
    lip=.035*math.exp(-((x)/2.2)**4)
    pts=[(0,b),(w*.80,b),(w*.965,b+.10),(w*.955-.018,b+.26),(w*1.0,(b+s)/2+.10),(w*.985,s-.07),(w*.93,s),(max(d,.01)*.55+w*.40,s+(t-s)*.30),(d+.02*(t-s),s+(t-s)*.80),(d*.86,t-(t-s)*.045-.004),(d*.45,t-.002),(0,t)]
    pts=np.array(pts); seg=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T)+1e-6)]; u=seg/seg[-1]
    # chaikin voor ronde overgangen
    q=pts
    for _ in range(4): q=np.r_[q[:1],np.c_[.75*q[:-1]+.25*q[1:],.25*q[:-1]+.75*q[1:]].reshape(-1,2),q[-1:]]
    sg=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T)+1e-9)]; uu=np.linspace(0,sg[-1],NV); P.append(np.c_[np.interp(uu,sg,q[:,0]),np.interp(uu,sg,q[:,1])])
P=np.array(P)
def mat(n,c,r=.4,m=0,coat=0,em=None,es=1,tr=0,al=1):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.03; b.inputs['Transmission Weight'].default_value=tr
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    return M
rood=mat('rood',(.42,.006,.012),.28,.55,1); glas=mat('glas',(.006,.008,.012),.04,0,1); zwart=mat('zwart',(.012,.012,.014),.42); band=mat('band',(.012,.012,.013),.75); velg=mat('velg',(.30,.31,.33),.22,1); donker=mat('donker',(.02,.02,.024),.25,.8); led=mat('led',(1,1,1),.3,em=(.85,.93,1),es=14); achter=mat('achter',(.5,0,0),.3,em=(1,.02,.02),es=7); chroom=mat('chroom',(.7,.7,.72),.12,1); groen=mat('groen',(.1,1,.5),.3,em=(.1,1,.45),es=10)
MATS=[rood,glas,zwart]
V=[];F=[];FM=[]
for i in range(NX):
    for j in range(NV): V.append((xs[i],P[i,j,0],P[i,j,1]))
idx=lambda i,j:i*NV+j
def soort(x,y,z,i):
    s,t,b=schou(x),top(x),bodem(x); h=(z-s)/max(t-s,1e-3); d=dakb(x)
    if t-s>.16:
        # zijramen: tussen schouder en dak, spits naar achter
        if y>d*.90 and .13<h<.86 and -1.62<x<.93:
            voor=.90-.86*max(h-.05,0); acht=-1.60+.62*max(h-.02,0)**.8
            if acht<x<voor and not(-.345<x<-.265): return 1
            return 2 if acht-.05<x<voor+.03 else 0
        if x>.10 and y<d*(.985-.10*max(0,h-.3)) and x<.965-.10*(y/.66)**2 and h>.30+.12*(y/.66)**2: return 1                    # voorruit
        if x<-1.02 and x>-1.93 and y<d*.86 and h>.6: return 1                                       # achterruit
        if -1.02<=x<=.12 and y<d*.84 and h>.9: return 1                                             # glazen dak
    if z<b+.115+.02*(abs(x)/2.2)**2: return 2                                                                       # onderrand
    return 0
for i in range(NX-1):
    for j in range(NV-1):
        x=(xs[i]+xs[i+1])/2; y=(P[i,j,0]+P[i+1,j+1,0])/2; z=(P[i,j,1]+P[i+1,j+1,1])/2; F.append((idx(i,j),idx(i,j+1),idx(i+1,j+1),idx(i+1,j))); FM.append(soort(x,y,z,i))
for i in (0,NX-1): F.append(tuple(idx(i,j) for j in (range(NV) if i else range(NV-1,-1,-1)))); FM.append(0)
me=bpy.data.meshes.new('huid'); me.from_pydata(V,[],F); [me.materials.append(m) for m in MATS]; me.polygons.foreach_set('material_index',FM); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); body=bpy.data.objects.new('auto',me); S.collection.objects.link(body)
mi=body.modifiers.new('m','MIRROR'); mi.use_axis=(False,True,False); mi.use_clip=True; mi.merge_threshold=.002
WX=(1.49,-1.49); R=.375
def cyl(n,r,d,loc,m,verts=96,bev=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=(math.pi/2,0,0),vertices=verts); o=bpy.context.object; o.name=n; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    return o
for x in WX:
    c=cyl('kas',R+.045,4,(x,0,R),zwart); c.hide_render=True; c.visible_camera=c.visible_shadow=c.visible_glossy=c.visible_diffuse=False; c.name='uitsnede%d'%int(x>0); b=body.modifiers.new('w','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; b.solver='EXACT'
    for s in(1,-1):
        cyl('binnen',R+.04,.05,(x,s*.52,R),zwart); y=s*(half(x)-.135); cyl('band',R,.235,(x,y,R),band,96,.03); cyl('rand',R*.735,.24,(x,y,R),donker,96,.006); f=s*(half(x)-.012)
        bpy.ops.mesh.primitive_torus_add(major_radius=R*.725,minor_radius=.013,location=(x,f,R),rotation=(math.pi/2,0,0),major_segments=96,minor_segments=10); bpy.context.object.data.materials.append(velg); bpy.ops.object.shade_smooth()
        for k in range(5):
            for dz in(-.13,.13):
                a=k*2*math.pi/5+dz+.3; bpy.ops.mesh.primitive_cube_add(size=1,location=(x+math.cos(a)*R*.40,f-s*.006,R+math.sin(a)*R*.40)); o=bpy.context.object; o.scale=(R*.66,.022,.034); o.rotation_euler=(0,-a-dz*.55,0); o.data.materials.append(velg); b=o.modifiers.new('b','BEVEL'); b.width=.007; b.segments=3
        cyl('naaf',.058,.05,(x,f-s*.006,R),velg,48,.008)
def opp(x,z):                                                                                  # y van de huid op hoogte z
    i=int(np.clip((x+2.36)/4.72*(NX-1),0,NX-1)); q=P[i]; k=int(np.argmax(q[:,0])); s=q[k:] if z>q[k,1] else q[:k+1][::-1]; zz=s[:,1]; o=np.argsort(zz); return float(np.interp(z,zz[o],s[o,0]))
def strook(pts,r,m,s=1):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts): p.co=(q[0],q[1]*s,q[2],1)
    o=bpy.data.objects.new('c',cu); cu.materials.append(m); S.collection.objects.link(o); return o
def vlak(fn,nu,nv,m):
    v=[fn(a/(nu-1),b/(nv-1)) for a in range(nu) for b in range(nv)]; f=[(a*nv+b,a*nv+b+1,(a+1)*nv+b+1,(a+1)*nv+b) for a in range(nu-1) for b in range(nv-1)]; me=bpy.data.meshes.new('v'); me.from_pydata(v,[],f); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('v',me); S.collection.objects.link(o); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; so.offset=0; return o
def neus(y,z): return sum(_neus(y+a,z+b) for a in(-.05,-.025,0,.025,.05) for b in(-.014,0,.014))/15
def _neus(y,z):                                                                                 # x van de neus bij (y,z)
    lo,hi=1.2,2.36
    for _ in range(30):
        m=(lo+hi)/2; b,t=bodem(m),top(m)
        if b<z<t and opp(m,z)>=abs(y): lo=m
        else: hi=m
    return lo
for s in(1,-1):
    yk=lambda a:.40+.36*a
    zk=lambda a,b:.672+.030*a+(.092-.030*a)*(b-.5)
    vlak(lambda a,b,s=s:(neus(yk(a),zk(a,b))+.004,s*yk(a),zk(a,b)),50,14,glas)
    for k in range(3):
        a0=.20+k*.27; strook([(neus(yk(a0+.10*q),zk(a0+.10*q,.14+.72*q))+.011,yk(a0+.10*q),zk(a0+.10*q,.14+.72*q)) for q in np.linspace(0,1,10)],.0065,led,s)
    strook([(neus(yk(a),zk(a,.97))+.010,yk(a),zk(a,.97)) for a in np.linspace(.02,.98,30)],.0045,led,s)
    strook([(-2.10+.0*z,opp(-2.13,z)+.004,z) for z in np.linspace(.88,1.0,6)],.02,achter,s)
    strook([(x,opp(x,.60+.0*x)+.004,.60) for x in np.linspace(-1.0,1.0,30)],.004,zwart,s)
    for x in(.98-.02,-.30,-1.22): strook([(x+ (0 if x>-1 else .12*max(0,(z-.55))) ,opp(x,z)+.0015,z) for z in np.linspace(.40,schou(x)-.02,24)],.0035,zwart,s)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(.80,s*1.015,1.03),segments=40,ring_count=20); o=bpy.context.object; o.scale=(.075,.115,.066); o.data.materials.append(rood); bpy.ops.object.shade_smooth()
vlak(lambda a,b:(neus((a-.5)*(.62+.10*b),.50+.20*b)+.004,(a-.5)*(.62+.10*b),.50+.20*b),50,20,mat('neus',(.10,.003,.005),.25,.5,1))
for q in(0,1): strook([(neus(.31+.05*b,.50+.20*b)+.006,.31+.05*b,.50+.20*b) for b in np.linspace(0,1,14)],.004,zwart,1 if q else -1)
vlak(lambda a,b:(neus((a-.5)*(.98-.14*b),.355+.075*b)+.006,(a-.5)*(.98-.14*b),.355+.075*b),50,10,zwart)
for x in WX:
    for s in(1,-1):
        h=[]
        for a in np.linspace(math.radians(-14),math.radians(194),60):
            px,pz=x+math.cos(a)*(R+.052),R+math.sin(a)*(R+.052)
            if pz>bodem(px)+.03: h.append((px,opp(px,pz)-.012,pz))
        strook(h,.021,zwart,s)
if HOEK=='laad':                                                                               # laadkabel linksvoor
    px,pz=1.22,.80; py=opp(px,pz); cyl('klep',.062,.02,(px,py+.004,pz),zwart,48,.004); cyl('ring',.070,.012,(px,py+.004,pz),groen,64); cyl('stekker',.04,.16,(px,py+.09,pz),zwart,48,.01)
    pts=[(px,py+.16,pz),(px+.03,py+.30,pz-.02),(px+.12,py+.42,pz-.24),(px+.25,py+.50,.18),(px+.6,py+.62,.022),(px+1.2,py+.60,.02),(px+1.9,py+.9,.02)]; cu=bpy.data.curves.new('k','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.019; cu.bevel_resolution=5; sp=cu.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True; sp.order_u=4; cu.resolution_u=24
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('k',cu); cu.materials.append(zwart); S.collection.objects.link(o)
# licht en camera
def lamp(loc,size,e,c,doel=(0,0,.7),sy=None):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=c
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(doel)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
lamp((-1.6,-1.2,5.0),4.6,55,(1,.97,.93),sy=.4); lamp((2.2,6.2,2.7),4.6,330,(.86,.92,1),sy=.7); lamp((6.2,-2.2,2.4),2.2,120,(1,.92,.85),sy=1.0); lamp((-5,3.5,2.0),3,200,(.55,.72,1),sy=1.0); lamp((-3,-5,3),3,22,(1,.6,.5))
w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.035,.045,.07,1); S.world=w
bpy.ops.mesh.primitive_plane_add(size=60); g=bpy.context.object; g.is_shadow_catcher=True
ca=bpy.data.cameras.new('c'); c=bpy.data.objects.new('c',ca); S.collection.objects.link(c); S.camera=c
if HOEK=='icoon': loc,doel,ca.lens=(5.9,5.6,2.7),(.30,.10,.62),50
else: loc,doel,ca.lens=(6.0,5.3,1.75),(.02,.05,.70),58
c.location=loc; c.rotation_euler=(Vector(doel)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.render.film_transparent=True; S.render.resolution_x=W; S.render.resolution_y=H; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=UIT; bpy.ops.render.render(write_still=True)
