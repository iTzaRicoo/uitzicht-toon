# ---------- strand en duinen
def sm(a,b,t): t=max(0,min(1,(t-a)/(b-a))); return t*t*(3-2*t)
LX,LY=(612-512)/996*168,168.0                          # hier staat de vuurtoren
def hz(x,y):
    if y<123: return -1.3
    z=1.7*sm(123,150,y)-.05+.18*noise.noise(Vector((x*.05,y*.09,2)))*sm(124,130,y)
    d=noise.fractal(Vector((x*.020+3,y*.026,1.7)),1,2,4); z+=sm(148,176,y)*(4.6+4.8*max(-.55,d))+.35*noise.noise(Vector((x*.3,y*.3,5)))*sm(150,165,y)
    q=math.exp(-((x-LX)**2/260+(y-LY-2)**2/190)); z=z*(1-q)+8.2*q
    z=z*(1-sm(300,520,y))+6*sm(300,520,y); return z
NX,NY=300,170; vs=[];fs=[];fm=[]
for j in range(NY):
    t=j/(NY-1); y=117+(2600-117)*t**2.9
    for i in range(NX): x=(i/(NX-1)-.5)*(y*1.55+60); vs.append((x,y,hz(x,y+2.2*math.sin(x*.05)*(1-sm(150,170,y)))))
for j in range(NY-1):
    for i in range(NX-1): a=j*NX+i; fs.append((a,a+1,a+NX+1,a+NX)); fm.append(0 if vs[a][1]<151 else 1)
zand=mat('zand',0xd9c59a if not snow else 0xe6ebf2,.95,scale=.6,noise_amt=.12,bump=.12); duin=snowcap(mat('duin',{'winter':0x8f8a5a,'snow':0x8f8a60,'summer':0x7d8c4e,'autumn':0x9a8650}.get(season,0x7d8c4e),.95,scale=.16,col2=0xc9b588,bump=.3),.35)
obj('grond',vs,fs,None,smooth=True,mats=[zand,duin],fm=fm)
def gz(x,y): return hz(x,y+2.2*math.sin(x*.05)*(1-sm(150,170,y)))
PX=lambda px,y:(px-512)/996*y
# helmgras
r=random.Random(3); rv=[];rf=[]
for k in range(90):
    x,y=r.gauss(0,.45),r.gauss(0,.45); h=r.uniform(.5,1.15); a=r.uniform(0,3.14); lx,ly=r.gauss(0,.3),r.gauss(0,.3); i=len(rv); dx,dy=math.cos(a)*.028,math.sin(a)*.028; rv+=[(x-dx,y-dy,-.1),(x+dx,y+dy,-.1),(x+lx,y+ly,h)]; rf.append((i,i+1,i+2))
helm=mat('helm',{'winter':0xa89a62,'snow':0xb5ab80,'summer':0x8fa05a,'autumn':0xb09a58}.get(season,0x8fa05a),.9,scale=2,transl=.3); me=bpy.data.meshes.new('helm'); me.from_pydata(rv,[],rf); me.materials.append(helm)
for k in range(2300):
    y=151+70*R.random()**1.5; x=R.uniform(-.56,.56)*y
    if noise.noise(Vector((x*.06,y*.06,9)))<-.12: continue
    o=bpy.data.objects.new('r',me); o.location=(x,y,gz(x,y)); q=R.uniform(.8,1.7); o.scale=(q,q,q); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
# dennen achter de duinen
pine=snowcap(mat('naald',0x2c4228,.8,scale=.5,noise_amt=.4),.15); den=[]
for k in range(3):
    v,f,nb=tree_leaf(70+k,10,'den',2600); me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.materials.append(bark); me.materials.append(pine); mi=np.zeros(len(f),np.int32); mi[nb:]=1; me.polygons.foreach_set('material_index',mi); me.update(); den.append(me)
for k in range(1500):
    y=225+500*R.random()**1.5; x=R.uniform(-.62,.62)*y
    if noise.noise(Vector((x*.012,y*.01,4)))<.05: continue
    o=bpy.data.objects.new('b',R.choice(den)); q=R.uniform(.55,1.0); o.location=(x,y,gz(x,y)-.2); o.scale=(q*1.25,q*1.25,q); o.rotation_euler[2]=R.uniform(0,6.28); S.collection.objects.link(o)
# ---------- bouwsels
white=mat('witverf',0xdedbd2,.55,noise_amt=.06); red=mat('rood',0xb02a22,.5,noise_amt=.1); glass=emis('glas',0xffffff,0); glow=emis('gloed',0xff9634,1.25*L); glow2=emis('gloed2',0xffb060,.8*L); hout=snowcap(mat('hout',0x7a6a55,.9,scale=3,noise_amt=.35),.55); lei=snowcap(mat('lei',0x3b4147,.6,scale=2.4,noise_amt=.3),.3); pan=snowcap(mat('pan',0x8a3f2a,.8,scale=2.2,noise_amt=.35,bump=.2),.3); donker=mat('donker',0x23282c,.5,noise_amt=.1)
def lathe(pr,m,loc,n=32,smooth=True):
    v=[];f=[]
    for r_,z in pr: v+=[(math.cos(2*math.pi*(i+.5)/n)*r_,math.sin(2*math.pi*(i+.5)/n)*r_,z) for i in range(n)]
    for j in range(len(pr)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple((len(pr)-1)*n+i for i in range(n))); return obj('l',v,f,m,loc,0,smooth)
def quad(x0,x1,y0,y1,z0,z1,m,nm='q'): return obj(nm,[(a,b,c) for c in(z0,z1) for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m)
zb=gz(LX,LY)-.6; TH=19.0; rad=lambda z:3.0-1.15*(z/TH)**.8; loc=(LX,LY,zb); nb_=6
for k in range(nb_): z0,z1=TH*k/nb_,TH*(k+1)/nb_; lathe([(rad(z0),z0),(rad((z0+z1)/2),(z0+z1)/2),(rad(z1),z1)],red if k%2==0 else white,loc)
lathe([(1.9,TH-.5),(2.75,TH),(2.75,TH+.22),(2.5,TH+.24)],donker,loc); [quad(LX+math.cos(a)*2.65-.04,LX+math.cos(a)*2.65+.04,LY+math.sin(a)*2.65-.04,LY+math.sin(a)*2.65+.04,zb+TH+.2,zb+TH+1.25,donker) for a in [2*math.pi*i/20 for i in range(20)]]; lathe([(2.68,TH+1.2),(2.68,TH+1.28)],donker,loc)
lathe([(1.45,TH+.2),(1.45,TH+1.0)],white,loc); lathe([(1.38,TH+1.0),(1.38,TH+2.9)],emis('lens',0xffe0a0,9*L) if L else glass,loc,12,False); [quad(LX+math.cos(a)*1.42-.05,LX+math.cos(a)*1.42+.05,LY+math.sin(a)*1.42-.05,LY+math.sin(a)*1.42+.05,zb+TH+1,zb+TH+2.95,donker) for a in [2*math.pi*(i+.5)/8 for i in range(8)]]
lathe([(1.75,TH+2.85),(1.6,TH+3.2),(.9,TH+4.0),(.15,TH+4.4),(.1,TH+5.6)],red,loc)
for z in(3.2,8.0,12.6): r_=rad(z)+.03; quad(LX-.42,LX+.42,LY-r_-.05,LY-r_+.3,zb+z-.65,zb+z+.65,white); quad(LX-.3,LX+.3,LY-r_-.09,LY-r_+.3,zb+z-.5,zb+z+.5,glow if L else glass)
if L: bpy.ops.object.light_add(type='POINT',location=(LX,LY-3.5,zb+TH+2)); q=bpy.context.object.data; q.energy=900*L; q.color=(1,.82,.55); q.shadow_soft_size=.6
def huis(px,y,w,d,h,rh,wall,roof,seed,z=None,lit=.8,front=True):       # nok naar voren of dwars
    r=random.Random(seed); x=PX(px,y); z=gz(x,y)-.15 if z is None else z; a=w/2; T=(x,y,z)
    def add(v,f,m): return obj('h',v,f,m,T)
    if front:
        add([(-a,0,0),(a,0,0),(a,0,h),(0,0,h+rh),(-a,0,h),(-a,d,0),(a,d,0),(a,d,h),(0,d,h+rh),(-a,d,h)],[(0,1,2,3,4),(1,6,7,2),(5,0,4,9)],wall); e=.25; k=rh/a
        add([(-a-e,-e,h-e*k),(0,-e,h+rh+.05),(a+e,-e,h-e*k),(-a-e,d,h-e*k),(0,d,h+rh+.05),(a+e,d,h-e*k),(-a-e,-e,h-e*k+.18),(0,-e,h+rh+.25),(a+e,-e,h-e*k+.18),(-a-e,d,h-e*k+.18),(0,d,h+rh+.25),(a+e,d,h-e*k+.18)],[(6,7,10,9),(7,8,11,10),(0,1,7,6),(1,2,8,7)],roof)
    else:
        b=d/2; add([(-a,0,0),(a,0,0),(a,d,0),(-a,d,0),(-a,0,h),(a,0,h),(a,d,h),(-a,d,h),(-a,b,h+rh),(a,b,h+rh)],[(0,1,5,4),(1,2,6,9,5),(3,0,4,8,7)],wall); e=.35; add([(-a-e,-e,h-e*rh/b),(a+e,-e,h-e*rh/b),(a+e,b,h+rh+.1),(-a-e,b,h+rh+.1),(-a-e,d+e,h-e*rh/b),(a+e,d+e,h-e*rh/b)],[(0,1,2,3),(3,2,5,4)],roof)
        add([(a*.5+i*.4,b+j*.4,q) for q in(h+rh-.6,h+rh+1.0) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,6,7)],red)
    return x,z,add
CK=[0xe9e6dc,0x3f7fae,0xc8453a,0xe0b04a,0x5a9a86,0xe9e6dc,0x2f5a86,0xd8794a,0x8fb7c8]; CM=[mat('c%d'%i,c,.6,noise_amt=.08) for i,c in enumerate(CK)]
for i in range(9):                                       # strandhuisjes op een rij
    px=212+i*25.5; y=141+.6*math.sin(i*2); x,z,add=huis(px,y,2.7,3.2,2.35,1.05,CM[i],hout if i%3 else white,40+i,z=gz(PX(px,141),141)+.25)
    quad(x-1.5,x+1.5,y-1.5,y,z-.35,z,hout); on=L>0 and i in(0,2,3,5,8); add([(-.95,-.05,.1),(-.1,-.05,.1),(-.1,-.05,2.0),(-.95,-.05,2.0)],[(0,1,2,3)],white if i%5 else CM[1]); add([(.2,-.05,1.0),(1.0,-.05,1.0),(1.0,-.05,1.9),(.2,-.05,1.9)],[(0,1,2,3)],glow if on else glass)
    if on and i%2==0: bpy.ops.object.light_add(type='POINT',location=(x,y-1.2,z+2.2)); q=bpy.context.object.data; q.energy=70*L; q.color=(1,.7,.4)
x,z,add=huis(676,158,15,7,3.1,3.2,mat('wachter',0xe2ddd0,.8,noise_amt=.1),pan,60,front=False)       # huis van de wachter
for i in range(6): cx=-6.4+i*2.5; (add([(cx-.5,-.06,0),(cx+.5,-.06,0),(cx+.5,-.06,2.15),(cx-.5,-.06,2.15)],[(0,1,2,3)],mat('dr',0x1f4a6a,.5)) if i==2 else (add([(cx-.68,-.04,.85),(cx+.68,-.04,.85),(cx+.68,-.04,2.3),(cx-.68,-.04,2.3)],[(0,1,2,3)],white),add([(cx-.55,-.07,.97),(cx+.55,-.07,.97),(cx+.55,-.07,2.18),(cx-.55,-.07,2.18)],[(0,1,2,3)],glow if L and i!=4 else glass)))
# strandpaviljoen op palen
px,y=850,139; x=PX(px,y); z=gz(x,y)+1.6; quad(x-13,x+11,y-4,y+8,z-.25,z,hout); [quad(x+q-.14,x+q+.14,y+p-.14,y+p+.14,z-3,z,hout) for q in range(-12,12,3) for p in(-3.6,2)]
quad(x-7,x+9,y,y+7,z,z+3.1,mat('pav',0x39444a,.7,noise_amt=.1)); quad(x-8.2,x+10,y-1.2,y+7.6,z+3.1,z+3.38,snowcap(mat('pavd',0xd8d5cc,.6,noise_amt=.05),.5))
for i in range(7): cx=x-6+i*2.25; quad(cx-.98,cx+.98,y-.08,y+.1,z+.3,z+2.75,(glow if i%3 else glow2) if L else glass)
for i in range(11): cx=x-12.6+i*2.3; quad(cx-.04,cx+.04,y-3.9,y-3.82,z,z+1.05,white)
quad(x-13,x+11,y-3.92,y-3.82,z+1.02,z+1.12,white)
for i in range(16):                                       # lampjes boven het terras
    cx=x-12.8+i*1.55; zz=z+3.0-.55*math.sin((i%8)/7*math.pi); bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(cx,y-3.4,zz),segments=8,ring_count=6); bpy.context.object.data.materials.append(emis('lp',0xffc070,14*L) if L else white)
if L: bpy.ops.object.light_add(type='AREA',location=(x,y-3,z+2.8)); q=bpy.context.object.data; q.energy=420*L; q.color=(1,.72,.42); q.size=8
for i,c in enumerate((0xd84a3a,0xe8e4da,0x3f7fae)):       # parasols dicht of open
    cx=x-11.5+i*1.9; quad(cx-.03,cx+.03,y-2,y-1.94,z,z+2.3,hout); lathe([(1.0 if season=='summer' else .14,2.0 if season=='summer' else 1.2),(.05,2.5)],mat('par%d'%i,c,.7),(cx,y-2,z),10,False)
# paalhoofden de zee in
for px,n_ in((96,17),(470,15),(730,12)):
    for i in range(n_): yy=134-i*2.4; xx=PX(px,134)+i*.25; h=1.5-.05*i+R.uniform(-.1,.15); quad(xx-.17,xx+.17,yy-.17,yy+.17,-1.5,max(.25,h),hout)
# zeilboot en vissersbootje
def romp(xc,yc,ln,wd,hh,m,dek):
    v=[];f=[];N=16
    for i in range(N+1): t=i/N*2-1; q=wd/2*(1-abs(t)**4*.9); s=.35*t*t*hh; v+=[(t*ln/2,-q,hh+s),(t*ln/2*.9,-q*.6,-.3),(t*ln/2*.9,q*.6,-.3),(t*ln/2,q,hh+s)]
    for i in range(N):
        for k in range(3): a_=i*4+k; f.append((a_,a_+4,a_+5,a_+1))
        f.append((i*4+3,i*4+7,i*4+4,i*4))
    f+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)]; return obj('romp',v,f,None,(xc,yc,0),0,False,[m,dek],[0 if (i%4)!=3 else 1 for i in range(N*4)]+[0,0])
sx=PX(545,112); romp(sx,112,7.6,2.3,.85,mat('sb',0x243f5a,.4,noise_amt=.1),hout); quad(sx-.06,sx+.06,111.95,112.05,.8,10.6,hout); zeil=mat('zeil',0xe8dcc0,.9,noise_amt=.06,transl=.4); obj('z1',[(sx+.15,112,1.6),(sx+3.6,112.2,1.7),(sx+.15,112,10.2)],[(0,1,2)],zeil); obj('z2',[(sx-.15,112,1.3),(sx-3.5,111.8,1.4),(sx-.15,112,9.0)],[(0,1,2)],zeil)
if L: bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(sx,111.9,10.7),segments=8,ring_count=6); bpy.context.object.data.materials.append(emis('top',0xffe0b0,20*L))
bx=PX(166,117); romp(bx,117,5.2,1.9,.7,mat('vb',0xb8382c,.45,noise_amt=.1),hout); quad(bx-.2,bx+1.2,116.6,117.5,.7,1.9,white)
