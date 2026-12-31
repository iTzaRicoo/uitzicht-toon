# icoon van de app Telefoon: een telefoon met de thermostaatring op het scherm.  python ictelefoon.py telefoon  (bouwstenen: apps11.py)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def telefoon():
    L=[box(0,0,0,1.22,2.30,.20,M(0xe9ecf2,.14,coat=1),.10), box(0,0,.105,1.08,2.12,.02,M(0x14264a,.18),.06)]
    for i in range(18):
        a=math.radians(220-i*(260/17)); c=0x5aa9f5 if i<7 else 0xf2c14a if i<13 else 0xf0803a
        L.append(box(math.cos(a)*.38,.28+math.sin(a)*.38,.135,.13,.035,.03,M(c,.2,em=1.2),.01,(0,0,a)))
    L.append(cyl(0,.28,.125,.24,.03,M(0x2a4a86,.2),.01,v=64))
    for x,c in((-.30,0x3f8cff),(0,0xffffff),(.30,0x3fd08a)): L.append(box(x,-.56,.13,.22,.22,.03,M(c,.25),.05))
    L.append(box(0,-.90,.125,.34,.05,.02,M(0xffffff,.3),.02))
    emp((0,.05,-.02),(math.radians(66),math.radians(-4),math.radians(-20)),[o for o in L if o])
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
