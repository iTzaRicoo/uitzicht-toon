# stadslib.py: bouwdoos voor de steden
def quad(x0,x1,y0,y1,z0,z1,m,nm='q'): return obj(nm,[(a,b,c) for c in(z0,z1) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m)
PX=lambda px,y:(px-512)/996*y
def H(py,y): return (400-py)*y/996+3.2
ZS=1.75
brick=mat('steen',0x6b3d2e,.9,scale=1.5,noise_amt=.35); stone=snowcap(mat('hardsteen',0x8b8982,.8,scale=2,noise_amt=.2),.5); kade=mat('kade',0x54443a,.92,scale=1.2,noise_amt=.4,bump=.3)
beton=snowcap(mat('beton',0x7d8088,.85,scale=1.5,noise_amt=.25,bump=.1),.5); donker=mat('donker',0x23282f,.5,noise_amt=.1); straat=mat('straat',0x5a5450 if not snow else 0xe2e8f0,.85,scale=1.4,noise_amt=.25); ijzer=mat('ijzer',0x1c2422,.5,noise_amt=.1)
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
witst=mat("witst",0xd9dde2,.5,noise_amt=.05)
def lathe(pr,m,loc,n=28,smooth=True):
    v=[];f=[]
    for r_,z in pr: v+=[(math.cos(2*math.pi*(i+.5)/n)*r_,math.sin(2*math.pi*(i+.5)/n)*r_,z) for i in range(n)]
    for j in range(len(pr)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('l',v,f,m,loc,0,smooth)
def romp(xc,yc,ln,wd,hh,m,dek,zz=0):
    v=[];f=[];N=16
    for i in range(N+1): t=i/N*2-1; q=wd/2*(1-abs(t)**5*.75); s=.18*t*t*hh; v+=[(t*ln/2,-q,hh+s),(t*ln/2*.96,-q*.82,-.3),(t*ln/2*.96,q*.82,-.3),(t*ln/2,q,hh+s)]
    for i in range(N):
        for k in range(3): a_=i*4+k; f.append((a_,a_+4,a_+5,a_+1))
        f.append((i*4+3,i*4+7,i*4+4,i*4))
    f+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]; fm=[0 if (i%4)!=3 else 1 for i in range(N*4)]+[0,0]; return obj('romp',v,f,None,(xc,yc,zz),0,False,[m,dek],fm)

def lit(nm,col,st,off=0x27384a,rough=.1): return emis(nm,col,st*L) if L else mat(nm,off,rough,noise_amt=.05)
def grond(y0,z,m=None): obj('str',[(-400,y0,z),(400,y0,z),(400,1400,z),(-400,1400,z)],[(0,1,2,3)],m or straat)
def bol(p,r_,m,sg=10): bpy.ops.mesh.primitive_uv_sphere_add(radius=r_,location=p,segments=sg,ring_count=max(4,sg//2+1)); bpy.context.object.data.materials.append(m); return bpy.context.object
def licht(p,e,c=(1,.72,.42),s=.3):
    if L: bpy.ops.object.light_add(type='POINT',location=p); q=bpy.context.object.data; q.energy=e*L; q.color=c; q.shadow_soft_size=s; bpy.context.object.visible_glossy=False
def staaf(p,q,t,m,k0=1,k1=1):
    p,q=Vector(p),Vector(q); d=(q-p).normalized(); s=Vector((0,1,0)) if abs(d.y)<.9 else Vector((1,0,0)); u=d.cross(s).normalized(); w_=d.cross(u).normalized(); v=[]
    for c,k in((p,k0),(q,k1)): v+=[tuple(c+u*a*t*k+w_*b*t*k) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    return obj('b',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],m)
def plaat(pts,y,d,m,nm='plaat'): n=len(pts); return obj(nm,[(x,y,z) for x,z in pts]+[(x,y+d,z) for x,z in pts],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)      # vlakke vorm in het zicht, naar achteren uitgetrokken
def zadel(x0,x1,y0,y1,z,h,m,as_='x'):      # zadeldak; as_ = richting van de nok
    ym,xm=(y0+y1)/2,(x0+x1)/2
    if as_=='x': return obj('dak',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),(x0,ym,z+h),(x1,ym,z+h)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],m)
    return obj('dak',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),(xm,y0,z+h),(xm,y1,z+h)],[(1,2,5,4),(3,0,4,5),(0,1,4),(2,3,5)],m)
def schild(x0,x1,y0,y1,z,h,m,i=.35):       # schilddak
    w_=(x1-x0)*i; ym=(y0+y1)/2; return obj('dak',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),(x0+w_,ym,z+h),(x1-w_,ym,z+h)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],m)
def spits(x,y,w_,z,h,m,n=4,k=0): return obj('spits',[(x+math.cos(2*math.pi*(i+.5)/n+k)*w_,y+math.sin(2*math.pi*(i+.5)/n+k)*w_,z) for i in range(n)]+[(x,y,z+h)],[(i,(i+1)%n,n) for i in range(n)],m)
def raam(cx,y,cz,ww,wh,m,boog=0,lijst=None):
    n=8; pts=[(cx-ww/2,cz-wh/2),(cx+ww/2,cz-wh/2)]+([(cx+math.cos(math.pi*i/n)*ww/2,cz+wh/2+math.sin(math.pi*i/n)*ww/2*boog) for i in range(n+1)] if boog else [(cx+ww/2,cz+wh/2),(cx-ww/2,cz+wh/2)])
    if lijst: b=.13; q=[(cx+(x-cx)*(1+2*b/ww),cz+(z-cz)*(1+2*b/wh)) for x,z in pts]; obj('l',[(x,y-.03,z) for x,z in q],[tuple(range(len(q)))],lijst)
    return obj('r',[(x,y-.06,z) for x,z in pts],[tuple(range(len(pts)))],m)
def gloed(i=0): return glows[i%len(glows)] if L else glass
def wijzer(x,y,z,r_,k=.9): n=24; return obj('klok',[(x+math.cos(2*math.pi*i/n)*r_,y,z+math.sin(2*math.pi*i/n)*r_) for i in range(n)],[tuple(range(n))],emis('wijzer',0xffdf9c,k*L) if L else white)
leaf=snowcap(mat('blad',F,.7,scale=.35,noise_amt=.45,transl=0 if snow else .32),.25); leaf2=mat('blad2',{'autumn':0xc99a35,'spring':0x9dbb52,'summer':0x55802f}.get(season,F),.7,scale=.35,noise_amt=.4,transl=.35); BOOM=[]
for k in range(4):
    if bare: v,f=tree_bare(20+k,10); nb=len(f)
    else: v,f,nb=tree_leaf(20+k,10,'rond',3600)
    me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.materials.append(bark); me.materials.append(leaf if k%2 else leaf2); mi=np.zeros(len(f),np.int32); mi[nb:]=1; me.polygons.foreach_set('material_index',mi); me.update(); BOOM.append(me)
def boom(px,y,s,z=None): o=bpy.data.objects.new('b',R.choice(BOOM)); o.location=(PX(px,y),y,ZS if z is None else z); o.scale=(s*R.uniform(.85,1.1),s*R.uniform(.85,1.1),s); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
def lantaarn(px,y,z=None,h=3.7,e=160,c=0xffb060):
    z=ZS if z is None else z; xx=PX(px,y); quad(xx-.06,xx+.06,y-.06,y+.06,z,z+h,ijzer); bol((xx,y,z+h+.18),.2,emis('lamp%d'%int(px),c,20*L) if L else white,8); licht((xx,y+.6,z+h),e*5)
def panden(x0,x1,y,hmin,hmax,seed,muur=None,kd=('trap','hals','klok','lijst','tuit'),lt=.62,wmin=5.0,wmax=7.4):
    r2=random.Random(seed); x=x0; k=0; last=None
    while x<x1-1:
        w_=min(r2.uniform(wmin,wmax),max(3.4,x1-x)); kk=r2.choice([q for q in kd if q!=last] or list(kd)); last=kk; pand(x+w_/2,y+r2.uniform(-.12,.12),w_,r2.uniform(hmin,hmax),kk,(muur or WALL)[(k*3+r2.randrange(3))%len(muur or WALL)],seed*10+k,lt); x+=w_+.03; k+=1
def parasol(px,y,z,c): xx=PX(px,y); quad(xx-.04,xx+.04,y-.04,y+.04,z,z+2.3,ijzer); lathe([(1.35,z+2.15),(.05,z+2.75)],snowcap(mat('par%d'%c,c,.7,noise_amt=.06),.5),(xx,y,0),12)
