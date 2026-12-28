import re,glob,os,subprocess
S='/s'; F='/f'; L=S+'/lvgl/src/font'; FA=S+'/lvgl/scripts/built_in_font/FontAwesome5-Solid+Brands+Regular.woff'
TXT='0x20-0x7F,0xA0-0xFF,0x2013,0x2014,0x2018-0x201D,0x2022,0x2026,0x20AC,0x2212'
def run(name,size,args,out):
    o=open(out,encoding='utf8').read(); lh=re.search(r'\.line_height = (\d+)',o)[1]; bl=re.search(r'\.base_line = (-?\d+)',o)[1]
    r=subprocess.run(['lv_font_conv','--bpp','4','--size',str(size)]+args+['--format','lvgl','--no-compress','--no-prefilter','--force-fast-kern-format','--lv-font-name',name,'--lv-include','lvgl/lvgl.h' if '/lvgl/' not in out else '../../lvgl.h','-o',out],capture_output=True,text=True)
    t=open(out,encoding='utf8').read(); t=re.sub(r'\.line_height = \d+','.line_height = '+lh,t); t=re.sub(r'\.base_line = -?\d+','.base_line = '+bl,t); open(out,'w',encoding='utf8').write(t)
    print(name,size,r.returncode,lh,bl,r.stderr[-200:])
for f in sorted(glob.glob(L+'/lv_font_montserrat_*.c')):
    n=os.path.basename(f)[:-2]; m=re.fullmatch(r'lv_font_montserrat_(\d+)',n)
    if not m or int(m[1]) not in (12,14,16,18,20,22,24,28,36,48): continue
    h=open(f,encoding='utf8').read(3000); sym=re.search(r'FontAwesome5\S*woff -r (\S+)',h)[1]; z=int(m[1]); w='o400' if z<=28 else 'o300'
    run(n,z,['--font',f'{F}/{w}.ttf','-r',TXT,'--font',FA,'-r',sym],f)
for f in sorted(glob.glob(S+'/lv_font_montserrat_*.c')):
    n=os.path.basename(f)[:-2]; src=open(f,encoding='utf8').read(); z=int(re.search(r'_(\d+)_',n)[1]); kind=n.rsplit('_',1)[1]
    rg=','.join(re.findall(r'(?:-r|--range) (\S+)',src[:1500])) or '0x20,0x2B-0x2E,0x30-0x3A,67,176'
    w={'bold':'o500','thin':'o200','custom':'o300','unit':'o300','tnum':'o400t'}[kind]
    fb=re.search(r'\.fallback = (\S+?),?\s*$',src,re.M); print(rg, fb and fb[0].strip())
    run(n,z,['--font',f'{F}/{w}.ttf','-r',rg],f)
    if fb and 'NULL' not in fb[1]:
        t=open(f,encoding='utf8').read(); decl=re.findall(r'^(?:LV_FONT_DECLARE\(.*|extern const lv_font_t .*)$',src,re.M); t2=re.sub(r'\.fallback = NULL',fb[0].strip().rstrip(','),t); 
        if t2==t: t2=re.sub(r'(\.dsc = &font_dsc[^\n]*\n)',r'\1    '+fb[0].strip().rstrip(',')+',\n',t)
        for d in decl:
            if d not in t2: t2=t2.replace('/*-----------------\n *    BITMAPS',d+'\n/*-----------------\n *    BITMAPS',1)
        open(f,'w',encoding='utf8').write(t2)
