import bpy,math,sys,random
from mathutils import Vector
S=bpy.context.scene
def reset():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
def lin(h):
    c=[((h>>s)&255)/255 for s in(16,8,0)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def M(h,rough=.28,metal=0,em=0,tr=0,coat=.6):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12; b.inputs['Subsurface Weight'].default_value=.12 if not metal and not tr else 0; b.inputs['Subsurface Radius'].default_value=(.3,.2,.15)
    if em: b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=em
    if tr: b.inputs['Transmission Weight'].default_value=tr; b.inputs['Roughness'].default_value=.04
    return m
def fin(o,m,bev=0,sub=0):
    o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=5; q.limit_method='ANGLE'
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    for p in o.data.polygons: p.use_smooth=True
    return o
def ball(x,y,z,r,m,sc=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=48,ring_count=24); o=bpy.context.object; o.scale=sc; return fin(o,m)
def box(x,y,z,sx,sy,sz,m,bev=.06,rot=(0,0,0)): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev)
def cyl(x,y,z,r,h,m,bev=.04,rot=(0,0,0),v=64): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=rot,vertices=v); return fin(bpy.context.object,m,bev)
def torus(x,y,z,R,r,m,rot=(0,0,0)): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=(x,y,z),rotation=rot,major_segments=96,minor_segments=24); return fin(bpy.context.object,m)
def shape(pts,d,m,bev=.08,y=0,rot=(0,0,0),loc=(0,0,0)):
    n=len(pts); v=[(a,-d/2,b) for a,b in pts]+[(a,d/2,b) for a,b in pts]; f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('s'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('s',me); o.location=(loc[0],loc[1]+y,loc[2]); o.rotation_euler=rot; S.collection.objects.link(o); import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return fin(o,m,bev)
def lathe(pr,m,n=64,loc=(0,0,0),scy=1):
    v=[];f=[]
    for r,z in pr: v+=[(math.cos(2*math.pi*i/n)*r,math.sin(2*math.pi*i/n)*r*scy,z) for i in range(n)]
    for j in range(len(pr)-1): f+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); o=bpy.data.objects.new('l',me); o.location=loc; S.collection.objects.link(o); return fin(o,m)
def text(t,size,d,m,loc,rot=(math.pi/2,0,0)):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=size; c.extrude=d; c.bevel_depth=.012; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/w/fonts/o400b.ttf'); o=bpy.data.objects.new('t',c); o.location=loc; o.rotation_euler=rot; S.collection.objects.link(o); c.materials.append(m)
W=0xf4f7fb
def weer():
    s=M(0xffb42e,em=.12); ball(.34,.55,.42,.60,s)
    for i in range(10): a=i*math.pi/5; box(.34+math.cos(a)*.86,.55,.42+math.sin(a)*.86,.26,.13,.13,s,.06,(0,-a,0))
    c=M(W,.45); [ball(x,-.1,z,r,c) for x,z,r in((-.55,-.35,.46),(-.05,-.10,.62),(.52,-.32,.48),(.0,-.48,.42),(-.32,-.5,.34),(.34,-.52,.34))]
def verwarming():
    def fl(k,m,y,sy): lathe([(0,-1.0)]+[(k*(.80*math.sin(math.pi*min(1,(t**.72)))*(1-t*.28)),-1.0+k*2.05*t+(1-k)*.0) for t in [i/28 for i in range(1,28)]]+[(0,-1.0+k*2.05)],m,loc=(0,y,0),scy=sy)
    fl(1,M(0xff5a1f,.3,em=.10),0,.62); fl(.66,M(0xffa21f,.3,em=.25),-.26,.55); fl(.38,M(0xffe27a,.3,em=.6),-.46,.5)
def energie(): shape([(.18,1.08),(-.62,-.12),(-.08,-.12),(-.26,-1.08),(.62,.22),(.06,.22),(.42,1.08)],.46,M(0xffc21a,.22,em=.15),.10,rot=(0,0,.35))
def slim():
    box(0,.1,-.38,1.35,1.1,1.0,M(W,.5),.08); shape([(-1.0,0),(0,.86),(1.0,0),(.86,-.16),(0,.56),(-.86,-.16)],1.45,M(0x3f8cff),.05,loc=(0,.05,.18)); box(0,-.47,-.55,.36,.08,.64,M(0x3f8cff),.04); w=M(0xffc861,em=1.6); box(-.42,-.47,-.32,.26,.06,.26,w,.03); box(.42,-.47,-.32,.26,.06,.26,w,.03); box(.52,.2,.72,.2,.2,.42,M(0xe8edf5,.5),.04)
def rondom():
    r=M(0xff4d5e); lathe([(0,1.0)]+[(.62*math.sin(math.pi*(1-t)*.62+.02)**.8 if t<.62 else 0,0) for t in ()]+[(math.sin(a)*.68,.32+math.cos(a)*.68) for a in [i*2.05/24 for i in range(1,25)]]+[(.32,-.42),(0,-1.05)],r); ball(0,-.46,.36,.30,M(W,.3),(1,.75,1)); torus(0,0,-1.02,.55,.05,M(0xffffff,.3)); 
def nieuws():
    p=M(W,.5); box(0,.1,0,1.55,.22,1.75,p,.05,(0,0,.3)); g=M(0x7f8ba0,.5); b=M(0x3f8cff)
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.rotation_euler=(0,0,.3); e.location=(0,.1,0)
    for o in [box(0,-.13,.60,1.2,.05,.24,M(0xff4d5e),.03),box(-.32,-.13,.02,.56,.05,.60,b,.03)]+[box(.34,-.13,z,.5,.04,.08,g,.03) for z in(.26,.06,-.14)]+[box(0,-.13,z,1.2,.04,.08,g,.03) for z in(-.42,-.62)]: o.parent=e
def sterren():
    ball(0,0,0,.70,M(0xff9a4a,.35)); torus(0,0,0,1.02,.07,M(0xffdf9e,.3),(.10,-.42,0)); torus(0,0,0,1.20,.035,M(0xe0a868,.3),(.10,-.42,0)); y=M(0xfff2b0,em=1.2); [ball(x,-.2,z,r,y) for x,z,r in((.95,.85,.09),(-.95,-.75,.07),(-.8,.9,.055))]
def woord():
    box(0,.15,0,1.8,.4,1.8,M(0x1d2c4a,.25),.16); on=M(0xffffff,em=2.2); of=M(0x5b7199,.5)
    for i,(t,l) in enumerate(zip('HETISTIEN',[1,1,1,0,1,0,1,0,1])): text(t,.52,.03,on if l else of,((i%3-1)*.52,-.10,(1-i//3)*.52-.0))
def timer():
    g=M(0xbfe4ff,tr=.95,coat=0); lathe([(.62,-.86),(.60,-.55),(.10,-.02),(.10,.02),(.60,.55),(.62,.86)],g); s=M(0xffb347,.7,em=.2,coat=0); lathe([(0,-.84),(.56,-.84),(.52,-.58),(.20,-.34),(0,-.26)],s); lathe([(0,.10),(.12,.10),(.34,.36),(0,.40)],s); w=M(0x9b5cff); cyl(0,0,-.98,.80,.2,w,.07); cyl(0,0,.98,.80,.2,w,.07); [cyl(math.cos(a)*.68,math.sin(a)*.68,0,.055,1.9,w,.02) for a in(.6,2.6,4.2,5.4)]
def brief():
    box(-.1,.15,0,1.55,.18,1.6,M(0xffd94a,.55),.05,(0,-.12,.25)); l=M(0xb08a1a,.6); e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.rotation_euler=(0,-.12,.25); e.location=(-.1,.15,0)
    for o in [box(-.05,-.11,z,w,.03,.075,l,.02) for z,w in((.42,1.1),(.14,1.1),(-.14,.75))]: o.parent=e
    p=bpy.data.objects.new('p',None); S.collection.objects.link(p); p.location=(.50,-.35,-.28); p.rotation_euler=(0,.72,0)
    for o in [cyl(0,0,.35,.13,1.15,M(0xff5d73),.02,v=6),cyl(0,0,1.0,.135,.18,M(0xf0b9c2),.04),lathe([(0,-.52),(.05,-.44),(.13,-.23)],M(0xf3d6ae,.5)),cyl(0,0,.88,.138,.09,M(0xc9d2de,.25,1),.01),ball(0,0,-.48,.045,M(0x333333))]: o.parent=p
def vertrek():
    b=M(0x2fbf71); box(0,.1,.08,1.5,1.0,1.5,b,.18); g=M(0x16263c,.08); box(0,-.40,.32,1.22,.06,.62,g,.08); box(0,-.41,.76,.8,.05,.14,M(0xffc861,em=1.8),.04); y=M(0xfff0c0,em=2.0); [cyl(x,-.42,-.38,.12,.06,y,.02,(math.pi/2,0,0)) for x in(-.5,.5)]; k=M(0x20242c,.5); [box(x,.1,-.78,.28,.8,.34,k,.08) for x in(-.46,.46)]; box(0,-.41,-.38,.5,.05,.1,M(0xe8edf5),.03)
def week():
    c=[0x4aa8ff,0x35c78a,0xffc21a,0xff7a3d]; [box(-.72+i*.48,0,-.95+h/2,.34,.42,h,M(c[i]),.09) for i,h in enumerate((.75,1.25,.95,1.85))]; box(0,.0,-1.02,2.1,.7,.12,M(W,.4),.05)
def klimaat():
    g=M(0x35c78a,.35); 
    def leaf(sc,loc,rot,m):
        v=[];f=[];n=20
        for i in range(n+1):
            t=i/n; w=.62*math.sin(math.pi*t**.8)*(1-.15*t); z=-1+2*t; c=.22*math.sin(math.pi*t)
            v+=[(-w,-c+.10*w,z),(0,-c-.12,z),(w,-c+.10*w,z)]
        for i in range(n): f+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
        me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f); o=bpy.data.objects.new('b',me); S.collection.objects.link(o); o.scale=(sc,)*3; o.location=loc; o.rotation_euler=rot; fin(o,m); q=o.modifiers.new('d','SOLIDIFY'); q.thickness=.09; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2
    leaf(1.02,(-.22,0,.05),(0,.42,.15),g); d=M(0x4aa8ff,.08); lathe([(0,.62)]+[(.40*math.sin(math.pi*(t**1.7))**.9,.62-1.12*t) for t in [i/24 for i in range(1,24)]]+[(0,-.50)],d,loc=(.62,-.45,-.38))
def herinner():
    r=M(0xff4d5e); w=M(W,.35); cyl(0,.05,-.05,.86,.42,r,.12,(math.pi/2,0,0)); cyl(0,-.18,-.05,.70,.06,w,.02,(math.pi/2,0,0)); k=M(0x22304c,.4); box(0,-.24,.17,.09,.05,.46,k,.03); box(.16,-.24,-.05,.38,.05,.09,k,.03); ball(0,-.24,-.05,.08,r)
    for x in(-1,1): o=ball(x*.62,.05,.80,.34,r,(1,.8,.62)); o.rotation_euler=(0,x*.62,0); cyl(x*.55,.05,-.88,.08,.42,M(0x5b6b86,.3),.03,(0,x*-.5,0))
    ball(0,.05,.95,.10,M(0x5b6b86,.3))
PIP={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}
def die(loc,s,rot,body,pip):
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.location=loc; e.rotation_euler=rot; b=box(0,0,0,s,s,s,body,s*.14); b.parent=e; h=s/2+.002
    F={1:lambda a,b:(a,b,h),6:lambda a,b:(a,b,-h),2:lambda a,b:(a,-h,b),5:lambda a,b:(a,h,b),3:lambda a,b:(h,a,b),4:lambda a,b:(-h,a,b)}
    for n,f in F.items():
        for a,c in PIP[n]:
            x,y,z=f(a*s*.25,c*s*.25); o=ball(x,y,z,s*.085,pip); ax={1:2,6:2,2:1,5:1,3:0,4:0}[n]; q=[1,1,1]; q[ax]=.22; o.scale=q; o.parent=e
    return e
def dobbel(): die((-.42,.25,.12),1.12,(.30,.20,.55),M(0xff4d5e,.18),M(W,.3)); die((.62,-.45,-.45),.86,(-.35,.30,-.40),M(W,.22),M(0x22304c,.3))
def uitzicht():
    fr=M(W,.35); box(0,.12,0,2.0,.2,1.7,fr,.09); box(0,0,0,1.72,.06,1.42,M(0x6fc3ff,.5,em=.25),.02); g=M(0x35c78a,.5); shape([(-.86,-.71),(.86,-.71),(.86,-.12),(.35,-.30),(-.2,-.05),(-.86,-.34)],.10,g,.02,y=-.05); ball(-.42,-.08,.34,.17,M(0xffc21a,em=.8),(1,.5,1)); b=M(0x9a5a3c,.5)
    shape([(.28,-.45),(.62,-.45),(.54,.12),(.36,.12)],.16,b,.02,y=-.12); w=M(0xffffff,.4)
    for k in range(4): a=k*math.pi/2+.5; box(.45+math.cos(a)*.24,-.26,.14+math.sin(a)*.24,.46,.03,.09,w,.01,(0,-a,0))
def instel():
    m=M(0x9fb0c8,.22,.75); n=10; pts=[]
    for i in range(n):
        for r,d in((.66,-.21),(.98,-.13),(.98,.13),(.66,.21)): a=2*math.pi*i/n+d*(.95 if r<.8 else .85); pts.append((math.cos(a)*r,math.sin(a)*r))
    shape(pts,.42,m,.06,rot=(0,0,.25)); cyl(0,-.03,0,.34,.50,M(0x3f8cff),.05,(math.pi/2,0,.25))
def radar():
    u=M(0x3f8cff,.25); v=[];f=[];n=64;R_=1.0
    for j in range(13):
        t=j/12*math.pi/2; 
        for i in range(n): a=2*math.pi*i/n; k=1-.09*abs(math.sin(a*4))*(j/12)**3; v.append((math.cos(a)*math.sin(t)*R_*k,math.sin(a)*math.sin(t)*R_*k,math.cos(t)*.74+.10+(.05*abs(math.sin(a*4)) if j==12 else 0)))
    for j in range(12): f+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); o=bpy.data.objects.new('p',me); S.collection.objects.link(o); o.rotation_euler=(0,.30,0); fin(o,u); q=o.modifiers.new('d','SOLIDIFY'); q.thickness=.05
    s=M(W,.3); cyl(-.13,0,-.35,.045,1.35,s,.01,(0,.30,0)); torus(-.44,0,-.98,.17,.045,s,(math.pi/2,0,0)); ball(.30,0,.86,.07,s); d=M(0x7cc8ff,.08); [ball(x,-.5,z,.11,d,(1,1,1.5)) for x,z in((-.95,-.55),(.62,-.42),(.30,-.95))]
def vandaag():
    m=M(0xff7a4d,.25); lathe([(0,-.62),(.50,-.62),(.60,-.56),(.64,-.40),(.66,.50),(.62,.54),(.58,.50),(.56,-.36),(0,-.40)],m,loc=(-.10,0,-.18)); torus(.60,0,-.16,.30,.085,m,(math.pi/2,0,0)); cyl(-.10,0,.24,.57,.03,M(0x5a2d17,.2),.01); w=M(W,.5,em=.25)
    for x,h in((-.36,.0),(-.02,.16),(.26,.02)):
        for k in range(40): t=k/39; ball(x+.09*math.sin(t*5+x*4),0,.56+h+t*.50,.055*(1-.75*abs(t-.4)),w)
def aftel():
    w=M(W,.35); box(0,0,-.08,1.55,.26,1.55,w,.12); box(0,-.03,.54,1.56,.27,.40,M(0xff4d5e,.25),.10); k=M(0x5b6b86,.25,.4)
    for x in(-.42,.42): cyl(x,-.03,.78,.075,.34,k,.03)
    g=M(0xc9d3e2,.5); r=M(0xff4d5e,.3)
    for j in range(3):
        for i in range(4): box(-.51+i*.34,-.15,.12-j*.32,.20,.05,.18,r if (i,j)==(2,1) else g,.03)
def muts():
    m=M(0x3f8cff,.75); lathe([(0,.62)]+[(.80*math.sin(t*math.pi/2),-.18+.80*math.cos(t*math.pi/2)) for t in [i/16 for i in range(1,17)]]+[(.80,-.40),(0,-.40)],m); 
    for i in range(30): a=2*math.pi*i/30; o=cyl(.83*math.cos(a),.83*math.sin(a),-.42,.095,.44,M(0xf5f7fb,.8) if i%1==0 else m,.04)
    rr=random.Random(3)
    for i in range(70): a=rr.uniform(0,6.3); b=rr.uniform(-1,1); q=math.sqrt(1-b*b)*.17; ball(q*math.cos(a),q*math.sin(a),.72+b*.17,.10,M(0xff5d6c,.85))
def coat(c,arm,hood,btn,zip_):
    m=M(c,.6); shape([(-.52,-.95),(.52,-.95),(.56,.30),(.40,.66),(.18,.72),(-.18,.72),(-.40,.66),(-.56,.30)],.42,m,.16)
    for x in(-1,1):
        o=box(x*.70,0,-.02 if arm else .34,.32,.36,1.30 if arm else .52,m,.14); o.rotation_euler=(0,x*(-.20 if arm else -.62),0)
        if arm: q=box(x*.83,0,-.66,.34,.38,.16,M(0x22304c,.7),.06); q.rotation_euler=(0,x*-.20,0)
    if hood: o=torus(0,-.05,.72,.30,.15,M(0xe9d2b0,.95),(.35,0,0))
    else: torus(0,-.08,.70,.19,.05,M(0xf5f7fb,.6),(.5,0,0))
    if zip_: box(0,-.24,-.12,.05,.04,1.50,M(0xe8ecf4,.3,.5),.01)
    if btn: [box(x*.30,-.24,-.48,.30,.05,.24,M(0x22304c,.6),.03) for x in(-1,1)]
def jas(): coat(0x2f9e6e,1,1,1,1)
def trui():
    coat(0xe8a23a,1,0,0,0); s=M(0xf5f7fb,.7); [box(0,-.235,z,1.0,.03,.10,s,.01) for z in(.05,-.20)]
def shirt():
    coat(0xff5d6c,0,0,0,0); ball(0,-.24,.10,.24,M(0xffd24a,.5),(1,.15,1))
def bril():
    k=M(0x1b2438,.12); 
    for x in(-1,1): torus(x*.50,0,0,.40,.075,k,(math.pi/2,0,0)); cyl(x*.50,0,0,.39,.06,M(0x2b3f66,.03),.02,(math.pi/2,0,0)); o=box(x*.95,.42,.10,.07,.95,.10,k,.03); o.rotation_euler=(0,0,x*.08)
    o=torus(0,0,.08,.13,.055,k,(math.pi/2,0,0))
def memory():
    b=M(0x6a5cff,.3); w=M(W,.35); o=box(.30,.22,.10,.98,.10,1.32,b,.10); o.rotation_euler=(0,.22,0)
    for k in range(3):
        for j in range(4): q=ball(.30+(-.26+k*.26)*math.cos(.22)+(-.42+j*.28)*math.sin(.22),.16,.10-(-.26+k*.26)*math.sin(.22)+(-.42+j*.28)*math.cos(.22),.055,M(0xb9b2ff,.4),(1,.4,1))
    e=box(-.30,-.20,-.06,.98,.10,1.32,w,.10); e.rotation_euler=(0,-.16,0); v=[]
    for k in range(10): a=math.pi/2+k*math.pi/5; q=.36 if k%2==0 else .16; v.append((math.cos(a)*q,math.sin(a)*q))
    shape(v,.10,M(0xffc21a,.25),.03,rot=(0,-.16,0),loc=(-.30,-.28,-.06))
def ballon():
    for x,z,c,y in((-.46,.36,0xff4d5e,.1),(.44,.42,0x3f8cff,.05),(.0,.10,0xffc21a,-.35)):
        m=M(c,.12); o=ball(x,y,z,.44,m,(1,1,1.18)); lathe([(0,.0),(.09,-.09),(0,-.09)],m,loc=(x,y,z-.50)); k=M(0xe8ecf4,.6)
        for t in range(24): q=t/23; ball(x*(1-q)+.04*math.sin(q*9+x*5),y*(1-q),(z-.58)*(1-q)-1.05*q,.018,k)
def boodschap():
    b=M(0xe0b27a,.75); box(0,0,-.32,1.20,.72,1.20,b,.05); r=M(0xc8955c,.8); torus(0,-.40,.30,.24,.04,r,(math.pi/2,0,0)); g=M(0x35c78a,.4)
    ball(-.34,.02,.40,.26,M(0xff4d4d,.18)); cyl(-.34,.02,.68,.025,.14,M(0x5a3a1c),.01); ball(-.24,.02,.72,.09,g,(1.4,.6,.4))
    for k in range(5): a=-.5+k*.25; o=cyl(.30+a*.25,.05,.52+.1*math.cos(a*3),.06,.62,g,.05); o.rotation_euler=(0,a*.7,0)
    o=cyl(.02,.18,.52,.10,1.05,M(0xe8a85a,.6),.09); o.rotation_euler=(0,.25,0)
def wifi():
    m=M(0x3fb4ff,.2); ball(0,0,-.66,.17,m)
    for R_ in(.48,.86,1.24):
        for k in range(61): a=math.pi/2+(k/60-.5)*1.50; ball(math.cos(a)*R_,0,-.66+math.sin(a)*R_,.105,m)
def tafels():
    for x,z,c,t,r in((-.50,-.45,0xff4d5e,'7',.15),(.52,-.48,0x3f8cff,'8',-.12),(.02,.48,0xffc21a,'x',.08)):
        o=box(x,0,z,.90,.90,.90,M(c,.3),.12); o.rotation_euler=(0,0,r); w=M(W,.35); text(t,.80,.05,w,(x+.46*math.sin(r),-.47*math.cos(r),z),(math.pi/2,0,r))
def kosten():
    g=M(0xffc21a,.22,.55); 
    for k in range(5): cyl(-.40+(.03 if k%2 else 0),.1,-.82+k*.20,.50,.17,g,.05)
    for k in range(2): cyl(.52,.0,-.82+k*.20,.44,.17,g,.05)
    cyl(.40,-.12,.28,.62,.17,g,.05,(math.pi/2-.12,0,-.25)); text('\u20ac',.92,.05,M(0xfff3c4,.3,.2),(.37,-.25,.27),(math.pi/2-.12,0,-.25))
def klus():
    v=[]
    for k in range(10): a=math.pi/2+k*math.pi/5; q=1.05 if k%2==0 else .50; v.append((math.cos(a)*q,math.sin(a)*q))
    shape(v,.42,M(0xffc21a,.2),.13,rot=(0,0,.22)); k=M(0x5a2d17,.4); [ball(x,-.34,.08,.075,k,(1,.5,1.4)) for x in(-.20,.22)]
    for t in range(15): a=math.pi*(1.18+.64*t/14); ball(.01+.26*math.cos(a),-.35,-.02+.24*math.sin(a),.035,k)
def score():
    g=M(0xffc21a,.18,.6); lathe([(0,-.42),(.10,-.40),(.12,-.12),(.42,.08),(.60,.50),(.62,.84),(.56,.84),(.50,.50),(.30,.20),(0,.12)],g,loc=(0,0,.05)); 
    for x in(-1,1): torus(x*.62,0,.56,.26,.06,g,(math.pi/2,0,0))
    cyl(0,0,-.50,.34,.14,g,.05); box(0,0,-.78,.86,.72,.36,M(0x3a4a78,.3),.07); box(0,-.37,-.78,.42,.03,.16,M(0xffe08a,.3,.4),.02)
def vier():
    b=M(0x2f6fe8,.25); box(0,.05,0,1.95,.30,1.75,b,.12); r=M(0xff4d5e,.2); y=M(0xffc21a,.2); e=M(0x12285e,.6)
    G=['....','.y..','ryr.','yrry']
    for j in range(4):
        for i in range(4): c={'r':r,'y':y,'.':e}[G[j][i]]; o=cyl(-.66+i*.44,-.10,.60-j*.40,.165,.10 if c is not e else .06,c,.03,(math.pi/2,0,0))
def rust():
    P=[M(0xff8ab8,.35),M(0xffa9cc,.35),M(0xffd0e2,.35)]
    for ring,(n,tilt,sc,z) in enumerate(((8,1.12,1.0,-.30),(8,.70,.88,-.22),(5,.28,.72,-.12))):
        for k in range(n):
            a=2*math.pi*(k+.5*ring)/n; v=[];f_=[];N=14
            for i in range(N+1): t=i/N; w=.27*math.sin(math.pi*t**.75)*sc; c=.10*math.sin(math.pi*t); v+=[(-w,.06*w/.27,t*.98*sc),(0,-c,t*.98*sc),(w,.06*w/.27,t*.98*sc)]
            for i in range(N): f_+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
            me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f_); o=bpy.data.objects.new('b',me); S.collection.objects.link(o); o.rotation_euler=(tilt,0,a); o.location=(0,0,z-.15); fin(o,P[ring]); q=o.modifiers.new('d','SOLIDIFY'); q.thickness=.05; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2
    ball(0,0,-.05,.15,M(0xffd24a,.4)); lathe([(0,-.62),(.95,-.60),(1.0,-.55),(0,-.52)],M(0x2f9e6e,.4))
def auto():
    r=M(0xff4d5e,.15); g=M(0x1b2438,.08); shape([(-1.05,-.42),(1.05,-.42),(1.08,-.05),(.92,.10),(.55,.16),(.30,.56),(-.45,.56),(-.78,.14),(-1.02,.06)],.92,r,.13,rot=(0,0,.35)); shape([(.47,.16),(.25,.47),(-.05,.47),(-.05,.16)],.96,g,.03,rot=(0,0,.35)); shape([(-.13,.16),(-.13,.47),(-.40,.47),(-.66,.16)],.96,g,.03,rot=(0,0,.35))
    for x in(-.60,.62):
        for y in(-.45,.45): X_=x*math.cos(.35)-y*math.sin(.35); Y_=x*math.sin(.35)+y*math.cos(.35); cyl(X_,Y_,-.44,.25,.20,M(0x23262e,.5),.05,(math.pi/2,0,.35)); cyl(X_+.0,Y_-.03,-.44,.13,.22,M(0xd5dbe6,.2,.6),.03,(math.pi/2,0,.35))
    ball(1.0*math.cos(.35)+.30*math.sin(.35),1.0*math.sin(.35)-.30*math.cos(.35),-.10,.11,M(0xffe9a8,em=1.2))
def sirene():
    b=M(0x2f7bff,.06,em=.35); lathe([(0,.80),(.30,.77),(.52,.62),(.62,.36),(.64,-.10),(0,-.10)],b); cyl(0,0,-.28,.80,.32,M(0x22304c,.3),.08); cyl(0,0,-.50,.92,.14,M(0x5b6b86,.3,.3),.05); ball(-.18,-.42,.42,.10,M(W,.1,em=1.2),(1,.4,1.6))
    for a in(-1.0,-.5,.5,1.0): o=box(math.sin(a)*1.02,-.1,.42+math.cos(a)*.62,.09,.09,.30,M(0x9fd0ff,.3,em=1.0),.04); o.rotation_euler=(0,a,0)
def alarm():
    v=[(0,1.0),(1.05,-.78),(-1.05,-.78)]; shape(v,.34,M(0xffc21a,.2),.20,rot=(0,0,.22)); k=M(0x22304c,.4); o=box(.04,-.26,.10,.17,.10,.68,k,.07); o.rotation_euler=(0,0,.22); ball(.04,-.27,-.48,.11,k,(1,.6,1))
def wasmachine():
    w=M(W,.25); box(0,0,0,1.55,1.2,1.75,w,.12); torus(0,-.60,-.12,.50,.085,M(0xb9c4d6,.2,.6),(math.pi/2,0,0)); cyl(0,-.58,-.12,.47,.10,M(0x2f6fd0,.05),.03,(math.pi/2,0,0)); [ball(x,-.64,z,r,M(0xcfe6ff,.05),(1,.5,1)) for x,z,r in((-.16,-.24,.11),(.12,-.10,.08),(.02,-.34,.09),(.22,-.30,.06),(-.22,.02,.06))]
    box(-.42,-.61,.66,.48,.05,.18,M(0x22304c,.3),.03); cyl(.42,-.62,.66,.12,.10,M(0x5b6b86,.3,.3),.03,(math.pi/2,0,0)); ball(.66,-.62,.66,.045,M(0x35c78a,em=1))
def foto():
    b=M(0x3a4660,.3); box(0,0,-.08,1.75,.62,1.12,b,.16); box(-.30,0,.52,.62,.50,.22,b,.08); cyl(.12,-.36,-.10,.44,.22,M(0xd5dbe6,.2,.5),.04,(math.pi/2,0,0)); cyl(.12,-.48,-.10,.36,.14,M(0x1b2438,.1),.03,(math.pi/2,0,0)); cyl(.12,-.55,-.10,.24,.06,M(0x2f6fd0,.03),.02,(math.pi/2,0,0)); ball(.03,-.59,0,.055,M(W,.1,em=1),(1,.4,1))
    ball(-.62,-.33,.28,.09,M(0xffc21a,em=.6),(1,.4,1)); box(.60,-.32,.32,.28,.06,.14,M(0xfff3c4,.2,em=.8),.03); cyl(.55,0,.53,.13,.10,M(0xff4d5e,.3),.03); box(0,-.315,-.52,1.70,.02,.10,M(0xff7a4d,.4),.005)
def wk(c=0xf4f7fb,dz=0,sc=1.0):
    m=M(c,.35)
    for x,y,z,r in((-.55,0,-.10,.42),(-.12,-.05,.18,.56),(.42,0,.02,.46),(.78,.02,-.18,.30),(-.02,-.02,-.20,.42)): ball(x*sc,y,z*sc+dz,r*sc,m)
def dr(xs,c=0x3f9bff,z0=-.55):
    d=M(c,.06)
    for k,(x,z) in enumerate(xs): lathe([(0,.62)]+[(.40*math.sin(math.pi*(t**1.7))**.9,.62-1.12*t) for t in [i/20 for i in range(1,20)]]+[(0,-.50)],d,loc=(x,-.12,z0+z)); o=bpy.context.collection.objects[-1]; o.scale=(.21,.21,.27)
def zon_(x=0,z=0,r=.52,m_=None):
    m=M(0xffbe1a,.2,em=.35); ball(x,.25,z,r,m)
    for k in range(10): a=k*math.pi/5; o=cyl(x+math.cos(a)*r*1.62,.25,z+math.sin(a)*r*1.62,.075*r/.52,.30*r/.52,m,.05); o.rotation_euler=(0,math.pi/2-a,0)
def maan_(x=0,z=0,r=.72):
    m=M(0xffe9a8,.35,em=.18); N=40; v=[]
    for k in range(N+1): a=math.radians(60)+math.radians(300-0)*k/N*1.0; v.append((x+math.cos(a)*r,z+math.sin(a)*r))
    c=(x+r*.52,z+r*.20); r2=r*.80; w=[]
    for k in range(N+1): a=math.radians(292)-math.radians(222)*k/N; w.append((c[0]+math.cos(a)*r2,c[1]+math.sin(a)*r2))
    shape(v[4:-7]+w[2:-2],.34,m,.09,y=.1)
def w_zon(): zon_(0,0,.62)
def w_wolk(): wk(0xe6ebf2)
def w_regen(): wk(0xdbe2ec,.28); dr(((-.55,-.05),(-.05,-.22),(.45,-.05)))
def w_zwaar(): wk(0x8a97ab,.32); dr(((-.68,-.02),(-.28,-.26),(.10,-.02),(.48,-.26),(.82,-.04)),0x2f7fe8)
def w_onweer(): wk(0x7d879b,.32); shape([(.10,.30),(-.34,-.34),(-.04,-.34),(-.20,-.92),(.36,-.14),(.04,-.14),(.30,.30)],.22,M(0xffc21a,.2,em=.5),.05,y=-.35,loc=(0,0,-.10)); dr(((-.72,-.10),(.72,-.10)),0x2f7fe8)
def w_sneeuw():
    wk(0xe9eef5,.30); m=M(0xffffff,.5)
    for x,z in((-.60,-.62),(-.12,-.86),(.36,-.60),(.76,-.84),(.10,-.50)): ball(x,-.2,z,.115,m)
def w_mist():
    wk(0xd5dce6,.34); m=M(0xc3ccd9,.4)
    for k,(x,w) in enumerate(((0,1.7),(.12,1.3),(-.10,1.5))): cyl(x,-.1,-.42-k*.24,.075,w,m,.07,(0,math.pi/2,0))
def w_maan(): maan_(-.08,0,.86)
def w_nachtwolk(): maan_(.42,.42,.62); wk(0xc9d3e2,-.18,.88)
def sluip():
    w=M(0xf4f7fb,.35); g=M(0x35c78a,.3); m=M(0xc9d2de,.22,1); k=M(0x2a3342,.5)
    e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.rotation_euler=(0,-.62,.25); e.location=(.12,0,.10)
    for o in [cyl(0,0,-.02,.50,.62,g,.10),cyl(0,0,.36,.56,.18,w,.06),cyl(0,0,-.44,.30,.30,g,.10),cyl(-.20,0,.78,.07,.60,m,.05),cyl(.20,0,.78,.07,.60,m,.05)]: o.parent=e
    p=[(-.18,0,-.42),(-.42,.0,-.78),(-.10,.05,-1.05),(.42,.05,-.98),(.86,.0,-.66)]
    for i in range(len(p)-1):
        a=Vector(p[i]);b=Vector(p[i+1]); d=b-a; bpy.ops.mesh.primitive_cylinder_add(radius=.085,depth=d.length,location=(a+b)/2,vertices=32); q=bpy.context.object; q.rotation_euler=d.to_track_quat('Z','Y').to_euler(); fin(q,k); ball(b.x,b.y,b.z,.085,k)
    c=M(0xffc93a,.2,.7); o=cyl(.62,-.5,.62,.36,.10,c,.03,(math.pi/2,0,.3)); text('\u20ac',.46,.03,M(0xa86a10,.4),(.60,-.58,.61),(math.pi/2,0,.3))
def teken():
    v=[]; 
    pal=[(1.02*math.cos(t)*(1-.10*math.cos(3*t+.5)),.82*math.sin(t)*(1+.05*math.sin(2*t))) for t in [i*2*math.pi/40 for i in range(40)]]
    o=shape(pal,.16,M(0xe2b27a,.5),.05,rot=(-.62,0,0),loc=(-.08,.05,-.12))
    for x,z,c in((-.66,.18,0xe8402f),(-.30,.50,0xffd43b),(.18,.52,0x2fae5c),(.58,.28,0x2f7fe8),(-.62,-.24,0x9b4fe0)): ball(x-.08,-.10-z*.55,z*.82-.10,.17,M(c,.15),(1,.62,.8))
    e=bpy.data.objects.new('p',None); S.collection.objects.link(e); e.location=(.42,-.55,.02); e.rotation_euler=(.15,.62,0)
    for q in [cyl(0,0,.55,.075,1.25,M(0x2f7fe8,.25),.03),cyl(0,0,-.12,.095,.26,M(0xc9d2de,.25,1),.02),lathe([(0,-.66),(.05,-.55),(.13,-.38),(.09,-.24)],M(0xe8402f,.4))]: q.parent=e
def indel():
    w=M(0xf4f7fb,.45); b=M(0x3f8cff,.3); y=M(0xffc21a,.3); g=M(0x35c78a,.3); r=M(0xff6b4a,.3); e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.rotation_euler=(0,0,.28)
    for o in [box(0,.14,0,1.95,.16,1.75,M(0x22304e,.4),.14),box(-.52,-.02,.48,.72,.20,.50,b,.08),box(-.52,-.02,-.06,.72,.18,.30,w,.07),torus(.44,-.06,.24,.36,.10,y,(math.pi/2,0,0)),box(-.46,-.02,-.55,.84,.18,.34,g,.07),box(.48,-.16,-.50,.70,.22,.44,r,.08,(0,-.14,0))]: o.parent=e
def agenda():
    w=M(0xf6f8fc,.45); b=M(0x3f7bf0,.3); k=M(0xc9d2de,.25,.8); g=M(0xaab6cc,.5); e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.rotation_euler=(0,0,.28)
    P=[box(0,.08,-.04,1.75,.26,1.75,w,.14),box(0,-.03,.66,1.77,.14,.40,b,.10)]+[cyl(x,-.02,.94,.07,.34,k,.03) for x in(-.48,.48)]
    for i,(c,l) in enumerate(((0x35c78a,.95),(0xffb52e,.72),(0xe8506a,.86))): z=.24-i*.38; P+=[box(-.62,-.08,z,.12,.06,.24,M(c,.4),.03),box(-.44+l/2,-.08,z+.05,l,.05,.09,g,.03),box(-.44+l*.31,-.08,z-.08,l*.62,.05,.06,M(0xd5dce8,.5),.02)]
    for o in P: o.parent=e
A=['agenda','sluip','teken','indel','weer','verwarming','energie','slim','rondom','nieuws','sterren','woord','timer','brief','vertrek','week','klimaat','herinner','dobbel','uitzicht','instel','radar','vandaag','aftel','muts','jas','trui','shirt','bril','memory','ballon','boodschap','wifi','tafels','kosten','klus','score','vier','rust','auto','sirene','alarm','wasmachine','foto','w_zon','w_wolk','w_regen','w_zwaar','w_onweer','w_sneeuw','w_mist','w_maan','w_nachtwolk']
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=96; S.cycles.use_denoising=True; S.cycles.max_bounces=8; R.film_transparent=True; R.resolution_x=R.resolution_y=640; R.threads_mode='FIXED'; R.threads=3; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
if sys.argv[-1]=='stenen':
    from mathutils import Matrix,Euler
    UP={1:(0,0,0),6:(math.pi,0,0),2:(-math.pi/2,0,0),5:(math.pi/2,0,0),3:(0,-math.pi/2,0),4:(0,math.pi/2,0)}; rr=random.Random(5); R.resolution_x=R.resolution_y=220; S.cycles.samples=64
    for k in range(18):
        reset(); b=M(0xf7f5f0,.16); p=M(0x1b2438,.3); e=die((0,0,0),1.3,(0,0,0),b,p)
        if k<6: e.rotation_euler=(Matrix.Rotation(.42,4,'Z')@Euler(UP[k+1]).to_matrix().to_4x4()).to_euler()
        else: e.rotation_euler=(rr.uniform(0,6.3),rr.uniform(0,6.3),rr.uniform(0,6.3))
        c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); o.location=(0,-3.6,5.6); c.lens=82; o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler(); S.camera=o
        for loc,en,sz in(((-3.2,-2.6,4.8),420,2.0),((3.6,-1.4,2.2),110,2.5),((0,3.2,3.4),160,2.0)):
            l=bpy.data.lights.new('a','AREA'); l.energy=en; l.size=sz; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
        R.filepath='/w/ico/steen_%02d.png'%k; bpy.ops.render.render(write_still=True)
    sys.exit()
for n in (sys.argv[-1].split(',') if sys.argv[-1]!='alle' else A):
    reset(); globals()[n]()
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); o.location=(1.9,-6.2,2.0); c.lens=78; o.rotation_euler=(Vector((0,0,-.02))-o.location).to_track_quat('-Z','Y').to_euler(); S.camera=o
    for loc,e,s,col in(((-3.2,-3.6,4.6),420,2.2,(1,.96,.9)),((3.6,-2.4,1.2),130,2.5,(.7,.82,1)),((0,3.2,3.4),320,2.0,(1,1,1))):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=col; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
    R.filepath='/w/ico/gr_%s.png'%n; bpy.ops.render.render(write_still=True); print('ICOON',n,flush=True)
