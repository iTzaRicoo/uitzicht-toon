from PIL import Image,ImageEnhance
E='pasta stamp rijst soep pizza vis salade pannenkoek burger wrap oven curry'.split(); R='shirt ontbijt tanden borstel rugzak schoen blokken pyjama wc boek slaap'.split(); I='eten onderhoud baby code formule routine beurt clean netwerk dagboek'.split(); t=0
import os
def uit(src,dst,sz,trim=0):
    global t
    a=Image.open('/w/ico/%s.png'%src).convert('RGBA')
    if trim:
        b=a.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox(); w,h=b[2]-b[0],b[3]-b[1]; m=int(max(w,h)*1.04); q=Image.new('RGBA',(m,m)); q.paste(a.crop(b),((m-w)//2,(m-h)//2)); a=q
    b=a.convert('RGBa').resize((sz,sz),Image.LANCZOS).convert('RGBA'); al=b.split()[3]; c=ImageEnhance.Contrast(ImageEnhance.Color(b.convert('RGB')).enhance(1.28)).enhance(1.06); bg=Image.new('RGB',b.size,(120,130,150)); bg.paste(c,mask=al.point(lambda v:255 if v>5 else 0))
    for p,im,q in(('',bg,88),('_a',al,90)): f='/w/wxart/%s%s.jpg'%(dst,p); im.save(f,quality=q,subsampling=0); t+=os.path.getsize(f)
for n in E: uit('eten_'+n,'eten_'+n,300,1)
for n in R: uit(n,'rt_'+n,300,1); uit(n,'rt_%s_s'%n,78,1)
for n in ('gft','rest','pmd','papier'): uit('bad_'+n,'bad_'+n,340,1)
for n in I: uit(n,'ico_'+n,116)
uit('beurt_pijl','beurt_pijl',260); uit('klus','rt_ster',260,1); print('KB',t//1024)
