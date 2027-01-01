#!/bin/bash
# aap.sh [zaden...]: in elke app 60 keer zomaar tikken, slepen en vasthouden, onder geheugencontrole. Env LAPP, PANO, APPS.
cd "$(dirname "$(readlink -f "$0")")/.."; WT=$(basename "$PWD"); Z=$(cd ..; pwd); O=${UIT:-/tmp/aap}; mkdir -p $O; N=$(command grep -oE '#define APN [0-9]+' lvgl_ui_recovered/src/apps.inc | awk '{print $3}')
for s in ${@:-1}; do for i in 0 1 2 3 4 5; do T=$(python3 - $N $i $s "$APPS" <<'P'
import sys,random
n,i,s=map(int,sys.argv[1:4]); L=[int(x) for x in sys.argv[4].split()] or list(range(n)); o=['wait:3000']
for k in L[i::6]:
    r=random.Random(s*1000+k); o+=['app:%d'%k,'wait:700']
    for _ in range(60):
        q=r.random(); x,y=r.randrange(8,1016),r.randrange(60 if r.random()<.8 else 8,592)
        if q<.82: o+=[f'{x},{y}']
        elif q<.93: o+=[f'drag:{x},{y},{r.randrange(8,1016)},{r.randrange(8,592)}']
        else: o+=[f'hold:{x},{y}']
        o+=['wait:%d'%r.choice([20,40,80,200])]
    o+=['app:-1','wait:200']
o+=['wait:1500','stand:einde']; print(' '.join(o))
P
); docker run --rm --network none --user $(id -u) --security-opt seccomp=unconfined -v "$Z:/h" -v "$O:/o" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 sh -c "export HOME=/tmp WXBG_TEST=b,3,5,13:00 WXART_DIR=/h/wxart TOONUI_SIM_PRICES=1 TOONUI_SIM_CUSTOM_LAYOUT=1 ASAN_OPTIONS=detect_leaks=0:halt_on_error=0 TOONUI_DATA_DIR=/tmp/nik; cp -r nik /tmp/nik; printf 'zon=1\n${PANO}\n' > /tmp/nik/pano.cfg; ${LAPP:+bash /h/$LAPP;} setarch -R build-sim-asan/toonui-sim-asan home /tmp/a.ppm $T > /o/z$s-$i.log 2>&1; echo einde \$? >> /o/z$s-$i.log" & done; wait; echo "zaad $s: $(cat $O/z$s-?.log | command grep -c '^\[app\]') wissels, $(cat $O/z$s-?.log | command grep -cE 'runtime error|ERROR: Addr') geheugenfouten, $(command grep -h '^einde' $O/z$s-?.log | tr '\n' ' ')"; command grep -hE "runtime error|ERROR: Addr" -A6 $O/z$s-?.log | command grep -v "lvgl/src" | cut -c1-170 | head -${L:-12}; done
