# maakt de set voor de Toon 1: per scène één samengesteld beeld, de wieken in zes standen
import glob,os,sys,shutil
from PIL import Image,ImageChops
A='/w/wxart/'; O='/w/wxart1/'
for f in glob.glob(A+'*'):
    b=os.path.basename(f)
    if b.startswith('mask_'): Image.open(f).convert('L').save(O+b,'JPEG',quality=60,optimize=True); continue
    if b.startswith('kam_'): Image.open(f).convert('RGB').resize((800,480),Image.LANCZOS).save(O+b,quality=62,subsampling=2,optimize=True); continue
    if any(b.startswith(p) for p in('eten_','rt_','beurt_','bad_')): im=Image.open(f); im.save(O+b,quality=74,optimize=True,**({} if im.mode=='L' else {'subsampling':2})); continue
    if any(b.startswith(p) for p in('ico_','sm_','wi_','wj_','wh_','kl_','gr_','st_','th_','papier','stenen','haltes','mask_','dier','leven')): shutil.copy(f,O+b)
L=['nachtb','nachth','schemer','dagb','dagp','zonp','zonh','dagh','storm','mist']; n=0
sky={l:Image.open(A+'sky_%s.jpg'%l).convert('RGB').crop((0,0,1024,426)) for l in L}
SEI=sorted(os.path.basename(f)[5:-4] for f in glob.glob(A+'mask_*.jpg'))
for s in SEI:
    if not all(os.path.exists(A+'%s_%s_w0.jpg'%(s,l)) for l in L) or s in('tsummer','tsnow'): continue
    m=Image.open(A+'mask_%s.jpg'%s).convert('L').crop((0,0,1024,426))
    for l in L:
        if l in('storm','mist'): continue      # die leidt de Toon 1 zelf af uit dagb (art.inc)
        land=Image.open(A+'%s_%s_land.jpg'%(s,l)).convert('RGB').crop((0,0,1024,426)); c=Image.new('RGB',(1024,600)); c.paste(ImageChops.add(land,Image.composite(Image.new('RGB',(1024,426)),sky[l],m)),(0,0)); c.paste(Image.open(A+'%s_%s_w0.jpg'%(s,l)).convert('RGB'),(0,426)); c.resize((800,480),Image.LANCZOS).save(O+'l_%s_%s.jpg'%(s,l),quality=61,subsampling=2,optimize=True); n+=1
for l in L:
    for e,md in(('','RGB'),('_a','L')):
        a=Image.open(A+'wiek_%s%s.jpg'%(l,e)).convert(md); o=Image.new(md,(164,164*6))
        for k in range(6): o.paste(a.crop((0,164*k*4,164,164*k*4+164)),(0,164*k))
        o.save(O+'l_wiek_%s%s.jpg'%(l,e),quality=90,subsampling=0)
print(n,'scenes')
