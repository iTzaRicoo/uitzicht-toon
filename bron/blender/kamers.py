# kamers.py: achter elke app een eigen decor. De voorwerpen van het pictogram, groot en onscherp aan de randen, in de kleuren van de app. Tekst moet altijd leesbaar blijven.
# python kamers.py sleutel,sleutel|alle samples
import bpy,sys,math,random,re,os
NM,SMP=sys.argv[-2],int(sys.argv[-1]); src=open('/w/bl/icons.py').read().split("\nA=[")[0]; s2=open('/w/bl/apps11.py').read(); s2=s2[s2.index("def emp("):s2.index("\nA=[n for n")]
extra=''
for f in('dier.py','reken.py','ketel.py'): pass
sys.argv=['x','--','geen']; exec(src); P=math.pi; exec(s2)
mesh=dict((k,[int(x,16) for x in v.split(',')]) for k,v in re.findall(r'\{ "([^"]+)",\s*((?:0x[0-9a-f]{6}(?:, )?){4}) \}',open('/w/ft/src/lvgl_ui_recovered/src/mesh.inc').read()))
# sleutel: (titel in mesh.inc, voorwerpen: groot rechts, links onder, ver weg)
K={'vandaag':('Vandaag','vandaag','jas','vandaag'),'weer':('Weer','weer','radar','weer'),'nieuws':('Nieuws','nieuws','nieuws','vandaag'),'vertrek':('Vertrek','vertrek','vertrek','woord'),'rondom':('Rondom huis','rondom','rondom','ball'),'aftel':('Aftellen','ballon','aftel','ballon'),'verwarming':('Verwarming','verwarming','verwarming','ball'),'energie':('Energie','energie','energie','ball'),'slim':('Slim thuis','slim','slim','ball'),'week':('Weekrapport','week','week','ball'),'klimaat':('Binnenklimaat','klimaat','klimaat','ball'),'timer':('Timer','timer','timer','ball'),'herinner':('Herinneringen','herinner','herinner','ball'),'brief':('Briefje','brief','brief','ball'),'memory':('Memory','memory','memory','ball'),'dobbel':('Dobbelstenen','dobbel','dobbel','ball'),'agenda':('Agenda','agenda','aftel','ball'),'kalender':('Kalender','aftel','agenda','ball'),'boodschap':('Boodschappen','boodschap','boodschap','ball'),'gasten':('Gasten','wifi','wifi','ball'),'tafels':('Tafels','tafels','tafels','ball'),'kosten':('Wat kost het?','kosten','kosten','ball'),'klus':('Klusjes','klus','klus','klus'),'score':('Scorebord','score','score','ball'),'vier':('Vier op een rij','vier','vier','ball'),'sluip':('Sluipverbruik','sluip','sluip','ball'),'teken':('Tekenbord','teken','teken','ball'),'regels':('Jouw regels','indel','indel','ball'),'foto':("Foto's",'foto','foto','ball'),'instel':('Mijn Toon','instel','instel','instel'),'rust':('Tot rust','rust','slaap','ball'),
 'eten':('Wat eten we?','eten_salade','eten_pizza','eten'),'routine':('Ochtend en avond','routine','slaap','ball'),'beurt':('Wie is aan de beurt?','beurt','beurt','ball'),'formule':('Formule 1','formule','formule','ball'),'onderhoud':('Onderhoud','onderhoud','onderhoud','ball'),'baby':('Baby','baby','slaap','ball'),'code':('Weercode','radar','code','weer'),'clean':('Cleanprofs','clean','clean','ball'),'netwerk':('Netwerk','netwerk','netwerk','ball'),'dagboek':('Dagboek','dagboek','dagboek','ball')}
def groep(fn,loc,sc,rot):
    voor=set(bpy.data.objects); 
    if fn=='ball': return
    globals()[fn](); e=bpy.data.objects.new('g',None); S.collection.objects.link(e); bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-voor-{e}:
        if o.parent is None: m=o.matrix_world.copy(); o.parent=e; o.matrix_world=m
    e.location=loc; e.scale=(sc,)*3; e.rotation_euler=rot
def maak(k):
    t,a,b,c=K[k]; base,c1,c2,c3=mesh[t]; reset()
    groep(a,(4.35,0,-1.35),2.05,(.05,.10,-.42)); groep(b,(-5.5,-1.9,-2.75),1.35,(.10,-.30,.55)); 
    if c!='ball': groep(c,(1.2,5.5,2.55),1.15,(.1,.35,.2)); groep(c,(-3.6,8,3.0),1.0,(-.1,-.4,-.3))
    bk=M(base,.95,coat=0); n=60; v=[]; f=[]          # achterwand die rond overloopt in de vloer
    for x in(-26,26):
        for i in range(n): a_=i/(n-1); 
        pr=[(-14,-3.35),(6,-3.35)]+[(6+5*math.sin(q*P/2/14),-3.35+5*(1-math.cos(q*P/2/14))) for q in range(1,15)]+[(11,16)]
        v+=[(x,y,z) for y,z in pr]
    m=len(v)//2; f=[(i,i+1,m+i+1,m+i) for i in range(m-1)]; me=bpy.data.meshes.new('w'); me.from_pydata(v,[],f); o=bpy.data.objects.new('w',me); S.collection.objects.link(o); fin(o,bk)
    g=M(c1,.2,em=.0); rr=random.Random(hash(k)%999)
    for i in range(16): m_=M([c1,c2,c3][i%3],.25); ball(rr.uniform(-9,9),rr.uniform(3,9),rr.uniform(-2.6,4.2),rr.uniform(.08,.30),m_)
    cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); S.collection.objects.link(o); o.location=(0,-15,.7); cam.lens=46; o.rotation_euler=(Vector((0,2,.0))-o.location).to_track_quat('-Z','Y').to_euler(); S.camera=o; cam.dof.use_dof=True; cam.dof.focus_distance=14.0; cam.dof.aperture_fstop=.16
    def licht(loc,e,s,col,to):
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; l.color=lin(col)[:3]; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
    licht((9,3,8),2600,5,c1,(3,8,0)); licht((-9,0,1),1500,5,c2,(-6,8,-3)); licht((8,-6,-1),900,4,c3,(5,5,-3)); licht((2.5,-7,7.5),700,3.5,0xfff2e0,(4.4,0,-1.2)); licht((-7,-8,3),200,2,0xffffff,(-5.5,-2,-2.6))
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=lin(base); w.node_tree.nodes['Background'].inputs[1].default_value=.9
    R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SMP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; R.film_transparent=False; R.resolution_x=1024; R.resolution_y=600; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGB'; R.filepath='/w/kam/%s.png'%k; bpy.ops.render.render(write_still=True); print('KAMER',k,flush=True)
for k in (K if NM=='alle' else NM.split(',')):
    if NM=='alle' and os.path.exists('/w/kam/%s.png'%k): continue
    try: maak(k)
    except Exception as e: print('FOUT',k,e,flush=True)
