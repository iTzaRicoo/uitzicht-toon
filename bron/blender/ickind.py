# icoon van de app Kinderen: een beertje.  python ickind.py kind  (bouwstenen: apps11.py)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def kind():
    br=M(0xc98a4e,.6,coat=.1); li=M(0xf0d3a8,.6); zw=M(0x1d1a20,.12,coat=1); ro=M(0xe85a6a,.35)
    ball(0,.05,-.02,.92,br,(1,.92,.90))
    for x in(-.68,.68): ball(x,.10,.66,.32,br,(1,.6,1)); ball(x,-.10,.66,.18,li,(1,.5,1))
    ball(0,-.74,-.24,.40,li,(1.08,.62,.80)); ball(0,-1.00,-.08,.12,zw,(1.35,.7,.9))
    for x in(-.34,.34): ball(x,-.80,.20,.095,zw); ball(x+.03,-.885,.235,.028,M(0xffffff,.2))
    for x in(-.60,.60): ball(x,-.66,-.16,.13,ro,(1,.35,.8))
    buis([(.20*math.sin(a),-.985+.05*abs(math.sin(a)),-.33-.09*math.cos(a)) for a in [-1.1+k*2.2/12 for k in range(13)]],.028,zw)
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
