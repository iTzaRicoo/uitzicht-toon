# iconen van versie 9: Maandbudget (spaarvarken met munt), Vorig jaar (twee kalenderbladen met staven), Isolatierapport (huis met een sjaal), Pakketjes (doos met lint).
#   python icnegen.py budget|vorigjaar|isolatie|pakket   (bouwstenen: apps11.py; zelfde licht en camera)
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def budget():
    r=M(0xff8fa8,.22,coat=1); d=M(0xe8607f,.25,coat=1); k=M(0x2a2030,.15); L=[ball(0,0,0,.80,r,(1.16,.92,.90)),cyl(.98,-.02,.02,.25,.20,d,.06,(0,P/2,0),v=48)]
    for y in(-.10,.08): L.append(ball(1.10,y,.03,.045,k,(.5,1,1.3)))
    for x in(-.46,.42):
        for y in(-.36,.36): L.append(cyl(x,y,-.70,.16,.34,d,.05))
    for y in(-.36,.36): L.append(ball(.56,y,.66,.21,d,(.62,.80,1.05)))
    L+=[ball(.80,-.42,.26,.075,k),ball(.83,-.46,.29,.022,M(0xffffff,em=2)),buis([(-.92,0,.12),(-1.06,-.06,.26),(-1.12,.04,.34),(-1.0,.08,.40)],.045,d),box(-.04,0,.755,.46,.10,.04,M(0x5a2438,.4),.02)]
    g=M(0xffc52a,.16,coat=1,em=.12); e=emp((-.04,0,1.04),(0,0,math.radians(8)),[cyl(0,0,0,.34,.085,g,.03,(P/2,0,0),v=64),cyl(0,-.045,0,.25,.03,M(0xffdf7a,.2,em=.15),.01,(P/2,0,0),v=64)])
    q=emp((0,0,-.10),(math.radians(2),0,math.radians(-28)),[o for o in L if o]+[e]); q.scale=(.88,.88,.88)
def vorigjaar():
    def blad(x,y,z,c,kop,h,sc):
        w=M(c,.4); L=[box(0,0,0,1.18,.12,1.26,w,.07),box(0,-.01,.50,1.18,.14,.30,M(kop,.25,coat=1),.06)]
        for i,v in enumerate(h): L.append(box(-.36+i*.24,-.085,-.50+v/2,.15,.05,v,M((0xff9a5a,0x8fb4ff)[i%2],.3,coat=1),.02))
        for sx in(-.32,.32): L.append(cyl(sx,-.02,.70,.055,.20,M(0x8a93a6,.2),.02))
        e=emp((x,y,z),(math.radians(2),0,math.radians(-16)),[o for o in L if o]); e.scale=(sc,sc,sc)
    blad(.34,.42,.22,0xcfd8e6,0x7f8fb0,(.62,.44,.70,.50),.92); blad(-.24,-.28,-.12,0xfafcff,0x2f8fe0,(.40,.30,.46,.34),1.02)
def isolatie():
    w=M(0xf6ecdc,.4,coat=.4); d=M(0xd9583a,.3,coat=1); L=[box(0,0,-.28,1.40,1.00,1.02,w,.06)]
    for sx in(-1,1): L.append(box(sx*.42,0,.50,1.10,1.22,.13,d,.05,(0,sx*math.radians(38),0)))
    L+=[shape([(-.68,.0),(.68,.0),(0,.54)],.98,w,.01)]; L[-1].location.z+=.20 if False else .0
    L+=[box(0,-.51,-.56,.30,.05,.44,M(0x6a4a34,.4),.03),box(.46,.0,.92,.20,.20,.46,M(0xb0452f,.5),.03)]
    for sx in(-.44,.44): L.append(box(sx,-.51,.02 if False else .06,.26,.05,.24,M(0xffd97a,.3,em=1.3),.03))
    s1=M(0x2f9ae0,.75,coat=0); s2=M(0xffffff,.75,coat=0); n=44
    for i in range(n):
        t=i/n*2*P; c,s_=math.cos(t),math.sin(t); f=lambda v:math.copysign(abs(v)**.45,v); L.append(ball(f(c)*.80,f(s_)*.60,-.20+.03*math.sin(t*3),.155,s1 if (i//4)%2 else s2,(1,1,.95)))
    for i in range(7): L.append(ball(-.30+.02*math.sin(i),-.70-.015*i,-.30-.095*i,.135,s1 if (i//2)%2 else s2,(1.15,.7,.85)))
    L.append(ball(-.28,-.70,-.20,.20,s1,(1.1,.8,1)))
    e=emp((0,0,-.02),(math.radians(3),0,math.radians(-26)),[o for o in L if o]); e.scale=(.98,.98,.98)
def pakket():
    k=M(0xc98f52,.6); L=[box(0,0,-.10,1.56,1.16,1.10,k,.05),box(0,0,.47,1.60,1.20,.06,M(0xd8a266,.6),.02)]; t=M(0x3f8fe8,.25,coat=1)
    L+=[box(0,0,.505,.30,1.215,.02,t,.005),box(0,-.592,-.02 if False else .20,.30,.02,.56,t,.005),box(.44,-.586,-.30,.46,.02,.34,M(0xffffff,.4),.01)]
    for i,(w,h) in enumerate(((.34,.03),(.28,.03),(.31,.03))): L.append(box(.44,-.60,-.22-i*.07,w,.01,h,M(0x4a5468,.5),.002))
    v=M(0x33a06a,.25,coat=1); L+=[cyl(-.40,-.592,-.34,.17,.03,v,.01,(P/2,0,0)),buis([(-.48,-.62,-.34),(-.42,-.62,-.41),(-.31,-.62,-.27)],.026,M(0xffffff,.2))]
    e=emp((0,0,-.02),(math.radians(4),0,math.radians(-30)),[o for o in L if o])
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
