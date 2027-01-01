# iconen van versie 13: Status verbruik (duim omhoog, en een uitroepteken als het niet uitkomt), Zuinig stoken (vlam met een blad), Schimmelwacht (muurhoek met druppel).
#   python icstook.py status|statuslet|zuinig|schimmel   (bouwstenen: apps11.py; zelfde licht en camera)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def status():
    g=M(0x3fc36b,.22,coat=1); m=M(0x2c6fd0,.28,coat=1); w=M(0xffffff,.3)
    L=[box(-.66,0,-.22,.42,.70,1.02,m,.10),box(-.42,0,-.22,.12,.62,.90,w,.05)]
    L+=[box(.12,0,-.22,1.02,.56,.94,g,.20)]
    for i in range(4): L.append(box(.50,-.02,.16-i*.245,.62,.62,.235,g,.11))
    L+=[emp((-.06,0,.50),(0,math.radians(14),0),[box(0,0,.10,.36,.44,.92,g,.17)])]
    e=emp((.02,0,-.06),(math.radians(4),0,math.radians(-24)),[o for o in L if o]); e.scale=(1.02,1.02,1.02)
def statuslet():
    o=M(0xffa02a,.22,coat=1); w=M(0xffffff,.25,coat=1); L=[cyl(0,0,0,1.0,.30,o,.12,(P/2,0,0),v=96),cyl(0,-.13,0,.84,.08,M(0xffb84a,.25,coat=1),.03,(P/2,0,0),v=96)]
    L+=[box(0,-.22,.18,.22,.16,.74,w,.10),ball(0,-.23,-.46,.145,w,(1,.7,1))]
    e=emp((0,0,0),(math.radians(4),0,math.radians(-22)),[q for q in L if q])
def zuinig():
    def vlam(x,y,z,s,m,d):
        pr=[(0,-.62),(.20,-.60),(.40,-.48),(.50,-.24),(.47,.02),(.36,.26),(.22,.48),(.10,.70),(0,.92)]; o=lathe(pr,m,64); o.scale=(s,s*d,s); o.location=(x,y,z); return o
    L=[vlam(-.10,.10,-.10,1.20,M(0xff6a2a,.2,coat=1,em=.25),.72),vlam(-.10,-.16,-.30,.78,M(0xffc23a,.2,coat=1,em=.5),.62)]
    n=18; q=[]; 
    for i in range(n+1): t=i/n; q.append((math.sin(t*P)**.8*.36*(1-.25*t),t*1.25))
    pts=[(r,h) for r,h in q]+[(-r,h) for r,h in reversed(q[1:-1])]; bl=shape(pts,.07,M(0x57c84d,.25,coat=1),.03)
    nerf=buis([(0,-.05,-.18),(0,-.055,.35),(0,-.05,1.10)],.030,M(0xd9f7c8,.3)); zn=[buis([(0,-.052,.22+i*.24),(s_*.22,-.05,.40+i*.22)],.016,M(0xd9f7c8,.3)) for i in range(3) for s_ in(-1,1)]
    L.append(emp((.26,-.46,-.74),(math.radians(-6),math.radians(28),0),[o for o in [bl,nerf]+zn if o]))
    e=emp((0,0,.02),(math.radians(4),0,math.radians(-18)),[o for o in L if o])
def schimmel():
    w=M(0xf3ead9,.55); v=M(0xb98a5a,.5); L=[box(-.06,.50,.06,1.56,.14,1.50,w,.03),box(-.77,-.14,.06,.14,1.30,1.50,M(0xe2d6c0,.55),.03),box(-.06,-.10,-.74,1.56,1.34,.12,v,.03)]
    rr=random.Random(5); z=M(0x4f7a52,.8,coat=0)
    for i in range(34): u=rr.random()**1.6; h=rr.random()**1.5; L.append(ball(-.66+u*.62,.425,.74-h*.62,.030+.040*rr.random(),z,(1,.3,1)))
    for i in range(20): u=rr.random()**1.6; h=rr.random()**1.5; L.append(ball(-.695,.38-u*.5,.74-h*.5,.028+.034*rr.random(),z,(.3,1,1)))
    d=lathe([(0,-.46),(.20,-.43),(.36,-.30),(.42,-.10),(.37,.12),(.25,.36),(.12,.60),(0,.84)],M(0x3aa4f2,.08,coat=1,em=.08),64); d.location=(.26,-.42,-.16); d.scale=(1.05,.95,1.05); L+=[d,ball(.14,-.78,-.20,.07,M(0xffffff,em=1.2),(.7,.4,1.3))]
    e=emp((0,.05,0),(math.radians(6),0,math.radians(-30)),[o for o in L if o]); e.scale=(.90,.90,.90)
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
