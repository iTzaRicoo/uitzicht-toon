import sys; sys.argv=['x','niets']; src=open('/w/bl/icons.py').read(); exec(src[:src.index("A=['weer'")])
import random,math; from mathutils import Vector; S=bpy.context.scene; R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'
def note(col,seed,fn):
    reset(); m=M(col,.85,coat=0); N=40; r=random.Random(seed); v=[];f=[]
    a1,a2=r.uniform(.25,.5),r.uniform(.05,.25)
    for j in range(N+1):
        for i in range(N+1): x,y=i/N*2-1,j/N*2-1; h=.02+a1*max(0,(x*.55-y*.85)-.35)**2.2+a2*.12*max(0,-y)**3+.012*math.sin(x*3+seed); v.append((x*1.36,y*1.0,h))
    for j in range(N):
        for i in range(N): a=j*(N+1)+i; f.append((a,a+1,a+N+2,a+N+1))
    me=bpy.data.meshes.new('n'); me.from_pydata(v,[],f); me.shade_smooth(); o=bpy.data.objects.new('n',me); S.collection.objects.link(o); me.materials.append(m); o.rotation_euler=(0,0,math.radians(r.uniform(-2.2,2.2)))
    bpy.ops.mesh.primitive_plane_add(size=20,location=(0,0,0)); g=bpy.context.object; g.is_shadow_catcher=True
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); c.type='ORTHO'; c.ortho_scale=3.05; o.location=(0,0,6); S.camera=o
    for loc,en,sz in(((-3.0,3.4,4.2),330,2.2),((3.4,-1.0,3.6),90,3)): l=bpy.data.lights.new('a','AREA'); l.energy=en; l.size=sz; q=bpy.data.objects.new('a',l); q.location=loc; q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
    R.resolution_x,R.resolution_y=678,519; R.film_transparent=True; S.cycles.samples=48; R.filepath='/w/ico/'+fn; bpy.ops.render.render(write_still=True)
for i,c in enumerate((0xffdf5a,0xff9fb4,0x8fd3f4,0xaee58a)): note(c,3+i,'papier%d.png'%i)
