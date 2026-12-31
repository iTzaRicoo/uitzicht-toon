# iconen van Files (auto's achter elkaar), OV-storingen (trein met waarschuwing) en Waterstanden (peilschaal in het water).
#   python iconderweg.py files|ovstoring|water   (bouwstenen: apps11.py; zelfde licht en camera)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def auto(x,y,z,k,c):
    m=M(c,.18,coat=1); g=M(0x1b2740,.12); L=[box(0,0,-.02,.80,1.24,.30,m,.11),box(0,.06,.25,.66,.70,.32,m,.13),box(0,.06,.27,.68,.50,.20,g,.05),box(0,-.285,.25,.54,.05,.20,g,.03,(.35,0,0)),box(0,.415,.25,.54,.05,.20,g,.03,(-.35,0,0))]
    for sx in(-.40,.40):
        for sy in(-.38,.40): L.append(cyl(sx,sy,-.17,.155,.13,M(0x161b26,.6),.03,(0,P/2,0))); L.append(cyl(sx*1.10,sy,-.17,.075,.06,M(0xcfd8e4,.25),.01,(0,P/2,0)))
    for sx in(-.26,.26): L.append(box(sx,-.62,.02,.17,.05,.10,M(0xfff3c4,em=1.1),.02)); L.append(box(sx,.62,.02,.17,.05,.10,M(0xff3b30,em=1.5),.02))
    e=emp((x,y,z),(0,0,0),L); e.scale=(k,k,k); return e
def files():
    L=[box(0,.1,-.64,1.30,3.1,.12,M(0x47536a,.7),.05)]+[box(0,-1.15+i*.5,-.572,.06,.26,.02,M(0xffffff,.5),.0) for i in range(6)]
    L+=[auto(.0,-.98,-.26,.86,0xff4d3d),auto(.0,.10,-.26,.86,0xffc21a),auto(.0,1.18,-.26,.86,0x3f8cff)]; emp((.05,.05,.10),(math.radians(8),0,math.radians(-38)),[o for o in L if o])
def ovstoring():
    y=M(0xffc917,.2,coat=1); bl=M(0x1f4fae,.2,coat=1); g=M(0x16233c,.1); L=[box(0,.35,.02,1.20,1.9,1.44,y,.24),box(0,-.605,.30,.92,.05,.52,g,.10),box(0,.35,-.42,1.215,1.86,.34,bl,.14),box(0,-.62,-.62,.70,.08,.16,M(0x2a3347,.5),.04)]
    for sx in(-.42,.42): L.append(cyl(sx,-.61,-.30,.10,.05,M(0xfff6d2,em=2.0),.02,(P/2,0,0)))
    for yy in(-.10,.44,.98):
        for sx in(-.605,.605): L.append(box(sx,yy,.28,.04,.36,.44,g,.05))
    L+=[box(0,.35,-.88,1.5,2.3,.07,M(0x7b6a58,.8),.02)]+[box(sx,.35,-.81,.07,2.4,.07,M(0xb9c2cf,.25,metal=.8),.01) for sx in(-.42,.42)]; emp((-.14,.1,.05),(0,0,math.radians(-26)),L)
    e=shape([(-.46,-.38),(.46,-.38),(0,.46)],.14,M(0xff5a3c,.2,coat=1),.09); w=shape([(-.30,-.28),(.30,-.28),(0,.27)],.17,M(0xffffff,.3),.05); emp((.68,-1.15,-.42),(0,0,math.radians(8)),[o for o in(e,w,box(0,-.11,.00,.075,.05,.24,M(0x26304a,.4),.03),ball(0,-.115,-.19,.05,M(0x26304a,.4))) if o])
def water():
    n=40; pts=[(-1.05,-.92)]+[(-1.05+2.1*i/n,-.12+.09*math.sin(i/n*P*4)) for i in range(n+1)]+[(1.05,-.92)]; shape(pts,1.25,M(0x2f8df0,.08,coat=1),.05,y=.18); shape([(x,z-.20) for x,z in pts[1:-1]]+[(1.05,-.92),(-1.05,-.92)],1.40,M(0x1f6ed0,.12,coat=1),.05,y=.02)
    box(-.12,-.02,.30,.50,.16,2.0,M(0xffffff,.25,coat=1),.05); r=M(0x1c3f8f,.3)
    for i in range(6): box(-.24 if i%2 else -.12,-.115,1.06-i*.21,.20 if i%2 else .42,.03,.075,r,.012)
    d=M(0xff5a3c,.2,coat=1); shape([(-.17,0),(.13,.15),(.13,-.15)],.14,d,.04,y=-.05,loc=(.40,-.05,.22)); 
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
