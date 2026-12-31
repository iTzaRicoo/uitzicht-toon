# icoon van de app Systeem: een wijzermeter.  python systeem.py systeem  (bouwstenen: apps11.py)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def systeem():
    e=emp((0,0,0),(math.radians(62),0,0),[])
    L=[cyl(0,0,0,1.02,.34,M(0xe9ecf2,.16),.08,v=96), cyl(0,0,.17,.86,.06,M(0x1b2b49,.25),.02,v=96)]
    K=[0x3fd08a,0x3fd08a,0x6fd06a,0xb9cf52,0xf2c14a,0xf29a3c,0xe9604a]
    for i,c in enumerate(K):
        a=math.radians(210-i*40); L.append(box(math.cos(a)*.66,math.sin(a)*.66,.24,.30,.13,.05,M(c,.25),.03,(0,0,a+P/2)))
    a=math.radians(118); L.append(box(math.cos(a)*.26,math.sin(a)*.26,.30,.66,.075,.05,M(0xffffff,.2),.03,(0,0,a))); L.append(cyl(0,0,.32,.13,.12,M(0x3f8cff,.15),.03))
    for o in L: o.parent=e
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
