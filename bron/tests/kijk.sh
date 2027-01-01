#!/bin/bash
# kijk.sh [asan|sim|sim1]: opent elke app rechtstreeks en laat de pixelcontroleur ernaar kijken. Env: ENVV (extra omgeving), PANO (pano.cfg), LAPP (bestand met extra commando's), UIT, TIK (extra tikken per app).
cd "$(dirname "$(readlink -f "$0")")/.."; WT=$(basename "$PWD"); Z=$(cd ..; pwd); B=${1:-asan}; O=${UIT:-/tmp/kijk}; mkdir -p $O; case $B in sim1) P=build-sim1/toonui-sim1 A=/h/wxart1;; asan) P=build-sim-asan/toonui-sim-asan A=/h/wxart;; *) P=build-sim/toonui-sim A=/h/wxart;; esac
rm -f $O/*.log $O/*.ppm; N=$(command grep -oE '#define APN [0-9]+' lvgl_ui_recovered/src/apps.inc | awk '{print $3}')
for i in 0 1 2 3 4 5; do T=$(python3 - $N $i "$TIK" <<'P'
import sys
n,i=map(int,sys.argv[1:3]); o=['wait:4000','kijk:hoofd','page:1','wait:900','kijk:pagina2','page:2','wait:900','kijk:pagina3','page:0','wait:600'] if i==0 else ['wait:4000']
A=__import__("os").environ.get("APPS"); L=[int(x) for x in A.split()] if A else list(range(n))
for k in L[i::6]: o+=['app:%d'%k,'wait:1800','kijk:a%02d'%k,'ppm:/o/a%02d.ppm'%k,*sys.argv[3].split(),'app:-1','wait:500']
print(' '.join(o))
P
); E=""; for v in ${ENVV:-WXBG_TEST=b,3,5,13:00}; do E="$E export '${v//\~/ }';"; done
docker run --rm --user $(id -u) --security-opt seccomp=unconfined -v "$Z:/h" -v "$O:/o" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 sh -c "export HOME=/tmp WXART_DIR=$A TOONUI_SIM_PRICES=1 TOONUI_SIM_CUSTOM_LAYOUT=1 ASAN_OPTIONS=detect_leaks=0:halt_on_error=0 TOONUI_DATA_DIR=/tmp/nik; $E cp -r nik /tmp/nik; printf '${PANO:-zon=1}\n' > /tmp/nik/pano.cfg; ${LAPP:+bash /h/$LAPP;} setarch -R $P home /tmp/a.ppm $T > /o/t$i.log 2>&1; echo einde \$? >> /o/t$i.log" & done; wait
cat $O/t?.log | command grep "^\[kijk\]" | command grep -v " klaar " | sort | uniq -c; echo "schermen $(cat $O/t?.log | command grep -c ' klaar '), geheugenfouten $(cat $O/t?.log | command grep -cE 'runtime error|ERROR: Addr')"; command grep -h "^einde" $O/t?.log | tr '\n' ' '
