# iconen van versie 13: Huischeck (huis met een vinkje en een batterij) en Eenvoudig (een grote klok met twee grote knoppen).
#   python icsimpel.py huischeck|eenvoudig
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def huischeck():
    w=M(0xf6ecdc,.4,coat=.4); d=M(0x2f7fd8,.3,coat=1); L=[box(0,0,-.30,1.40,1.00,1.00,w,.06)]
    for sx in(-1,1): L.append(box(sx*.42,0,.46,1.10,1.22,.13,d,.05,(0,sx*math.radians(38),0)))
    L+=[shape([(-.68,.0),(.68,.0),(0,.54)],.98,w,.01)]
    g=M(0x35c46a,.2,coat=1); v=M(0xffffff,.25); L+=[cyl(-.10,-.56,-.20,.40,.14,g,.05,(P/2,0,0),v=64),buis([(-.28,-.66,-.20),(-.14,-.66,-.35),(.10,-.66,-.03)],.055,v)]
    k=M(0x28324a,.3,coat=1); L+=[box(.66,-.60,-.34,.34,.34,.72,k,.07),box(.66,-.60,.06,.16,.16,.10,M(0xaab4c8,.2),.03),box(.66,-.78,-.50,.24,.04,.26,g,.03),box(.66,-.78,-.20,.24,.04,.14,M(0x4a5876,.4),.03)]
    e=emp((-.06,0,0),(math.radians(3),0,math.radians(-22)),[o for o in L if o])
def eenvoudig():
    r=M(0xf7f9fd,.25,coat=1); z=M(0x1f2a44,.3); L=[cyl(0,0,.22,.86,.22,M(0x2f7fd8,.25,coat=1),.08,(P/2,0,0),v=96),cyl(0,-.10,.22,.72,.06,r,.02,(P/2,0,0),v=96)]
    for i in range(4): t=i*P/2; L.append(box(math.sin(t)*.58,-.145,.22+math.cos(t)*.58,.07 if i%2==0 else .14,.03,.14 if i%2==0 else .07,z,.02))
    L+=[buis([(0,-.17,.22),(0,-.17,.64)],.045,z),buis([(0,-.17,.22),(.30,-.17,.36)],.055,z),cyl(0,-.17,.22,.08,.06,M(0xff7a3a,.25,coat=1),.02,(P/2,0,0),v=48)]
    for x,c in((-.46,0x4fa8f0),(.46,0xff8a4a)): L+=[box(x,-.06,-.90,.72,.34,.42,M(c,.25,coat=1),.16),box(x,-.25,-.90,.28,.04,.07,r,.02)]
    L.append(box(.46,-.25,-.90,.07,.04,.28,r,.02))
    e=emp((0,0,.06),(math.radians(4),0,math.radians(-20)),[o for o in L if o])
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
