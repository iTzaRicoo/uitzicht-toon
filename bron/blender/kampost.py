# kampost.py: render + eigen kleurverloop -> rustig decor kam_<titel>.jpg (zelfde verloop als mesh.inc)
import re,math,os,numpy as np
from PIL import Image,ImageFilter
src=open('/w/ft/src/lvgl_ui_recovered/src/mesh.inc').read(); L=re.findall(r'\{ "([^"]+)",\s*((?:0x[0-9a-f]{6}(?:, )?){4}) \}',src); idx={k:i for i,(k,_) in enumerate(L)}; col={k:[int(x,16) for x in v.split(',')] for k,v in L}
K=dict(re.findall(r"'(\w+)':\([\"']([^\"']+(?:'s)?)[\"'],",open('/w/bl/kamers.py').read())); K['foto']="Foto's"
rgb=lambda h:np.array([h>>16&255,h>>8&255,h&255],float)
def verloop(t,lt=2):
    th=idx[t]; b,a1,a2,a3=[rgb(x) for x in col[t]]; y,x=np.mgrid[0:600,0:1024].astype(float); x=x+46*np.sin(y*.0085+th); y=y+34*np.sin(x*.0070+th*2); c=np.broadcast_to(b,(600,1024,3)).copy()
    for (px,py,rx,ry),k,g in(((860,40,520,330),a1,.80),((60,640,560,380),a2,.66),((900,640,480,330),a3,.60)): w=np.exp(-(((x-px)/rx)**2+((y-py)/ry)**2)*1.25)*g; c+=(k-c)*w[...,None]
    left=1-.20*np.exp(-((x-200)**2/160000+(y-60)**2/40000)); return c*(.62+.09*lt)*left[...,None]
slug=lambda t:re.sub('[^a-z0-9]','',t.lower()); tot=0
extra={'agenda':['Agenda koppelen'],'eten':['Zo maak je het']}
for k,t in K.items():
    p='/w/kam/%s.png'%k
    if not os.path.exists(p) or t not in idx: print('geen',k,t); continue
    im=Image.open(p).convert('RGB').filter(ImageFilter.GaussianBlur(5.0)); r=np.asarray(im,float); g=verloop(t); lum=r.mean(2,keepdims=True); r=r*.55; m=np.clip(lum/255*1.9,0,1)*.62+.12; o=g*(1-m)+(r+g*.18)*m
    X,Y=np.meshgrid(np.arange(1024),np.arange(600)); mid=np.exp(-(((X-430)/420.)**2+((Y-300)/230.)**2)*1.1)[...,None]; o=o*(1-mid*.25)+g*mid*.25; o=np.clip(o+np.random.default_rng(1).uniform(-.8,.8,o.shape),0,255).astype(np.uint8)
    for q in [t]+extra.get(k,[]): f='/w/wxart/kam_%s.jpg'%slug(q); Image.fromarray(o).save(f,quality=80,subsampling=1); tot+=os.path.getsize(f)
print('KB',tot//1024)
