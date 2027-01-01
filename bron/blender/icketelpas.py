# ico_ketelpas (versie 14): een witte ketel met venstertje en vlam, en een pasje met een vinkje ervoor. python icketelpas.py ketelpas
import os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'apps11.py')).read()
a,b=s.split('\nA=[',1); exec(a)
def ketelpas():
    w=M(0xf4f6fa,.25,coat=1); d=M(0x23344f,.25,coat=1); L=[box(-.12,.10,.14,1.16,.62,1.50,w,.14),box(-.12,-.20,-.46,.96,.06,.20,d,.04)]
    L+=[cyl(-.12,-.22,.28,.30,.07,d,.02,(P/2,0,0),v=64),cyl(-.42,.10,-.76,.055,.30,M(0xe08a4a,.25,metal=1) if 'metal' in M.__code__.co_varnames else M(0xe08a4a,.25,coat=1),.01,v=32),cyl(.16,.10,-.76,.055,.30,M(0x4a8fe0,.25,coat=1),.01,v=32)]
    pr=[(0,-.62),(.20,-.60),(.40,-.48),(.50,-.24),(.47,.02),(.36,.26),(.22,.48),(.10,.70),(0,.92)]; v=lathe(pr,M(0xff8a2a,.2,coat=1,em=.6),64); v.scale=(.27,.12,.27); v.location=(-.12,-.29,.25); L.append(v)
    k=[box(0,0,0,.96,.08,.66,M(0x2fae6b,.22,coat=1),.07),box(-.27,-.05,.10,.26,.04,.28,M(0xffffff,.3),.03),box(.16,-.05,.17,.40,.04,.07,M(0xffffff,.3),.02),box(.16,-.05,.02,.40,.04,.07,M(0xffffff,.3),.02),emp((.02,-.055,-.20),(0,math.radians(45),0),[box(-.085,0,.0,.17,.05,.07,M(0xffffff,.2,coat=1),.02)]),emp((.02,-.055,-.20),(0,math.radians(-48),0),[box(.14,0,.01,.34,.05,.07,M(0xffffff,.2,coat=1),.02)])]
    L.append(emp((.36,-.52,-.40),(math.radians(-4),math.radians(-9),0),[o for o in k if o]))
    e=emp((.02,0,.10),(math.radians(4),0,math.radians(-18)),[o for o in L if o]); e.scale=(1.34,1.34,1.34)
exec(b[b.index('\n')+1:].replace("A if NM=='alle' else ",''))
