# icoon van de app FreeToon: het apparaat met een pijl terug.  python icfreetoon.py freetoon  (bouwstenen: apps11.py)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def freetoon():
    L=[box(0,0,0,2.10,1.50,.22,M(0xe9ecf2,.14,coat=1),.12), box(0,.02,.115,1.84,1.16,.02,M(0x12203c,.18),.05)]
    m=M(0x3fd08a,.2,em=.6); P2=[(-.42+.0,.0)]
    L.append(buis([(.42*math.cos(a)+.06,.34*math.sin(a)-.02,.17) for a in [math.radians(-120+k*255/22) for k in range(23)]],.062,m))
    c=bpy.data.meshes.new('t'); c.from_pydata([(-.60,.24,.13),(-.10,.36,.13),(-.22,-.12,.13),(-.60,.24,.21),(-.10,.36,.21),(-.22,-.12,.21)],[],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]); o=bpy.data.objects.new('t',c); S.collection.objects.link(o); c.materials.append(m); L.append(o)
    emp((0,.05,0),(math.radians(70),0,math.radians(-18)),[o for o in L if o])
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
