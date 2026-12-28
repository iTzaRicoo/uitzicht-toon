# maakt de bestanden voor de Toon: <seizoen>_<licht>_land.jpg/_sky.jpg/_wN.jpg, mask_<seizoen>.png, wiek_<licht>.png
import sys,os,numpy as np; sys.path.insert(0,'/w/bl')
from grade import *
from lights import cfg,LIGHTS
O='/w/pak/'; os.makedirs(O,exist_ok=True)
def jpg(y,fn,q=92): Image.fromarray(dith(y)).save(O+fn,quality=q,subsampling=0,optimize=False)
def scene(season,light):
    A=cfg(season,light); s,l,al=comp(A); a=np.clip(al,0,1)
    jpg(finish(l/np.maximum(a,.02),A)*a,f'{season}_{light}_land.jpg',93)
    Image.fromarray((a[...,0]*255+.5).astype(np.uint8)).save(O+f'mask_{season}.png',optimize=True)
    k=sky(A,0,1480,440); 
    # brede strook: cilindrisch, zelfde hoogte als het beeld
    jpg(finish(k,A),f'{season}_{light}_sky.jpg',93) if not os.path.exists(O+f'sky_{light}.jpg') else None
    if not os.path.exists(O+f'sky_{light}.jpg'): os.rename(O+f'{season}_{light}_sky.jpg',O+f'sky_{light}.jpg')
    for w in range(8):
        if w==0: c=s*(1-al)+l; y=finish(c,A)[426:]
        else:
            e=exr(A['out']+'_rgb_%04d.exr'%(10+w)); e=e[-174:]; y=finish(s[426:]*(1-e[...,3:4])+e[...,:3],A)
        jpg(y,f'{season}_{light}_w{w}.jpg',90)
def wiek(light):
    A=cfg('winter',light); fr=[]
    for k in range(24):
        e=exr('/w/out/wiek_%s_rgb_%04d.exr'%(light,k+1)); a=np.clip(e[...,3:4],0,1); y=finish(e[...,:3]/np.maximum(a,.03),A); fr.append(np.concatenate([y,a],2))
    f=np.concatenate(fr,0); Image.fromarray((np.clip(f,0,1)*255+.5).astype(np.uint8),'RGBA').save(O+f'wiek_{light}.png',optimize=True)
x=sys.argv[-1].split('_')
if x[0]=='wiek': wiek(x[1])
else: scene(*x[:2])
print('PAK',sys.argv[-1])
