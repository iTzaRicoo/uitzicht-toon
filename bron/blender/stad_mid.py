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
