# The icon of Energiestroom, with the same clay, light and camera as the others (iczon.py): a bolt with power going round it.
#   docker run --rm -v <this map>:/b:ro -v <out>:/w blender-image:1 blender -b -P /b/icstroom.py -- stroom
import math
src=open('/b/iczon.py').read()
new='''
def pijl(a0,a1,R,m,y=0):
    n=30; ring=[]
    for k in range(n+1): a=a0+(a1-a0)*k/n; ring.append((math.cos(a)*(R+.13),math.sin(a)*(R+.13)))
    for k in range(n,-1,-1): a=a0+(a1-a0)*k/n; ring.append((math.cos(a)*(R-.13),math.sin(a)*(R-.13)))
    shape(ring,.30,m,.06,y=y)
    s=1 if a1>a0 else -1; c,d=math.cos(a1),math.sin(a1); t=(-d*s,c*s)
    shape([(c*(R+.34),d*(R+.34)),(c*(R-.34),d*(R-.34)),(c*R+t[0]*.46,d*R+t[1]*.46)],.32,m,.06,y=y)
def stroom():
    pijl(math.radians(150),math.radians(28),.98,M(0x35c78a,.25)); pijl(math.radians(-30),math.radians(-152),.98,M(0x3f8cff,.22))
    k=.66; shape([(a*k,b*k) for a,b in [(.18,1.08),(-.62,-.12),(-.08,-.12),(-.26,-1.08),(.62,.22),(.06,.22),(.42,1.08)]],.46,M(0xffc21a,.22,em=.15),.07,y=-.1)
'''
exec(compile(src.replace("\nA=[",new+"\nA=[",1),'iczon','exec'))
