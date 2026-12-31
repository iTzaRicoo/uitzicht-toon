# iconen van Kamers (een opengewerkt huis), Home Assistant (een huis met een verbonden hart) en Samen slim (klok met zon en blad).
#   python ichuis.py kamers|hass|slimplan   (bouwstenen: apps11.py; zelfde licht en camera)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def kamers():
    w=M(0xf3ede2,.35,coat=.6); L=[box(0,.42,0,2.0,.10,1.70,w,.04),box(-.98,0,0,.10,.92,1.70,w,.04),box(.98,0,0,.10,.92,1.70,w,.04),box(0,0,-.86,2.08,1.0,.10,M(0x9a7a5a,.5),.03),box(0,0,.02,1.94,.92,.09,w,.02),box(.08,0,.44,.09,.90,.78,w,.02),box(-.12,0,-.42,.09,.90,.78,w,.02)]
    L+=[box(-.44,.355,.44,.94,.03,.76,M(0xffc861,.6,em=.55),.0),box(.53,.355,.44,.80,.03,.76,M(0x7fb4ff,.6,em=.20),.0),box(-.55,.355,-.42,.76,.03,.76,M(0x8fe0b8,.6,em=.22),.0),box(.44,.355,-.42,1.00,.03,.76,M(0xff9f8a,.6,em=.40),.0)]
    r=M(0x3f7de0,.2,coat=1)
    for sx in(-1,1): L.append(box(sx*.60,0,1.17,1.52,1.20,.13,r,.05,(0,sx*math.radians(37),0)))
    L+=[box(-.44,.08,.20,.62,.34,.20,M(0xff6a4a,.3,coat=1),.07),box(-.44,.24,.34,.62,.10,.26,M(0xff6a4a,.3,coat=1),.05),cyl(-.44,-.05,.72,.13,.13,M(0xfff0c0,em=2.6),.03),box(.54,.10,.17,.60,.40,.14,M(0xffffff,.4),.05),box(.72,.10,.27,.18,.32,.08,M(0xbcd4ff,.5),.03),box(-.60,.14,-.66,.48,.34,.30,M(0x2fa87a,.3,coat=1),.05),cyl(-.60,.10,-.46,.12,.10,M(0xffe27a,.3),.02),box(.44,.16,-.70,.74,.26,.22,M(0x8a5ad8,.3,coat=1),.06),ball(.44,.10,-.44,.13,M(0xffd98a,em=2.2))]
    e=emp((0,0,-.10),(math.radians(4),0,math.radians(-22)),[o for o in L if o]); e.scale=(.84,.84,.84)
def hass():
    b=M(0x18a8e8,.18,coat=1); e=shape([(-1.02,-.02),(0,.98),(1.02,-.02),(.80,-.02),(.80,-.86),(-.80,-.86),(-.80,-.02)],.52,b,.12); w=M(0xffffff,.18,coat=1); L=[e]
    y=-.36
    L.append(buis([(0,y,-.78),(0,y,.34)],.060,w)); L.append(buis([(0,y,-.52),(.36,y,-.16),(.36,y,.02)],.055,w)); L.append(buis([(0,y,-.30),(-.36,y,.04),(-.36,y,.16)],.055,w))
    for x,z in((0,.42),(.36,.10),(-.36,.24)): L.append(ball(x,y,z,.145,w))
    e=emp((0,0,-.02),(math.radians(4),0,math.radians(-20)),[o for o in L if o]); e.scale=(1.22,1.22,1.22)
def slimplan():
    L=[cyl(0,0,0,.92,.26,M(0x2a9a6a,.2,coat=1),.08,(P/2,0,0),v=96),cyl(0,-.13,0,.78,.06,M(0xf6faf4,.3),.02,(P/2,0,0),v=96)]
    for k in range(24):
        t=k/24*2*P; h=.10+.13*(.5+.5*math.cos(t*2+.6)); c=0x4fd08a if 9<=k<=14 else 0xffb84a if k%24 in(0,1,2,3,4,20,21,22,23) else 0xff7a5a; L.append(box(math.sin(t)*(.70-h/2),-.17,math.cos(t)*(.70-h/2),.085,.03,h,M(c,.3,em=.25),.01,(0,t,0)))
    d=M(0x22304a,.3); L+=[buis([(0,-.21,0),(.20,-.21,.24)],.034,d),buis([(0,-.21,0),(.02,-.21,-.36)],.026,d),ball(0,-.21,0,.06,d)]
    emp((-.08,0,-.02),(0,0,math.radians(-16)),[o for o in L if o])
    s=[ball(0,0,0,.30,M(0xffc52a,.2,coat=1,em=.35))]+[box(math.sin(k*P/4)*.43,0,math.cos(k*P/4)*.43,.075,.075,.16,M(0xffb01a,.25,em=.4),.03,(0,k*P/4,0)) for k in range(8)]; emp((.74,-.42,.66),(0,0,math.radians(-10)),s)
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
