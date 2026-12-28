import re,subprocess
S='/s'
for z in (12,14,16,18,20,22,24,28):
    f=f'/s/outfit_{z}.c'; o=open(f,encoding='utf8').read(); sym=re.search(r'FontAwesome5\S*woff -r (\S+)',o)[1]; lh=re.search(r'\.line_height = (\d+)',o)[1]; bl=re.search(r'\.base_line = (-?\d+)',o)[1]; n=f'lv_font_montserrat_{z}'
    r=subprocess.run(['lv_font_conv','--bpp','4','--size',str(z),'--font','/f/o400.ttf','-r','0x20-0x7F,0xA0-0xFF,0x2013,0x2014,0x2018-0x201D,0x2022,0x2026,0x20AC,0x2212','--font',S+'/lvgl/scripts/built_in_font/FontAwesome5-Solid+Brands+Regular.woff','-r',sym,'--format','lvgl','--no-compress','--no-prefilter','--force-fast-kern-format','--lv-font-name',n,'--lv-include','lvgl/lvgl.h','-o',f],capture_output=True,text=True); print(z,r.returncode,r.stderr[-100:])
    t=open(f,encoding='utf8').read(); t=re.sub(r'\.line_height = \d+','.line_height = '+lh,t); t=re.sub(r'\.base_line = -?\d+','.base_line = '+bl,t); open(f,'w',encoding='utf8').write(t)
