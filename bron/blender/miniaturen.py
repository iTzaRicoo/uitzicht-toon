# miniaturen van alle werelden (kiezer) uit de gerenderde beelden, en waar nog niets is uit de proef
import os; from PIL import Image,ImageChops
W=dict(dorp='autumn',amsterdam='gsummer',kust='ksummer',rotterdam='rosummer',twente='twsummer',utrecht='utsummer',denhaag='dhsummer',groningen='grsummer',maastricht='masummer',eindhoven='eisummer',nijmegen='nisummer')
for k,s in W.items():
    f='/w/pak/%s_dagp_land.jpg'%s
    if os.path.exists(f) and os.path.exists('/w/pak/mask_%s.png'%s):
        l=Image.open(f).convert('RGB').crop((0,0,1024,426)); m=Image.open('/w/pak/mask_%s.png'%s).convert('L').crop((0,0,1024,426)); y=Image.open('/w/pak/sky_dagp.jpg').convert('RGB').crop((0,0,1024,426)); c=Image.new('RGB',(1024,600)); c.paste(ImageChops.add(l,Image.composite(Image.new('RGB',l.size),y,m)),(0,0)); c.paste(Image.open('/w/pak/%s_dagp_w0.jpg'%s).convert('RGB'),(0,426))
    elif os.path.exists('/w/png/pr_%s_dagp.png'%s): c=Image.open('/w/png/pr_%s_dagp.png'%s).convert('RGB')
    else: print('geen',k); continue
    x={'dorp':330,'amsterdam':260}.get(k,300); c.crop((x,170,x+520,170+304)).resize((178,104),Image.LANCZOS).save('/w/wxart/th_%s.jpg'%k,quality=92)
