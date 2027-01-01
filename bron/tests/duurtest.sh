#!/bin/bash
# duurtest.sh [rondes]: opent en sluit elke app, rondes achter elkaar in een en dezelfde sessie, en telt na elke ronde geheugen, objecten, timers, draden en
# open bestanden. Blijft het groeien na de derde ronde, dan lekt er iets. Zes groepen apps tegelijk, elk een eigen sessie.
cd "$(dirname "$(readlink -f "$0")")/.."; WT=$(basename "$PWD"); Z=$(cd ..; pwd); R=${1:-8}; O=${UIT:-/tmp/duur}; mkdir -p $O; N=$(command grep -oE '#define APN [0-9]+' lvgl_ui_recovered/src/apps.inc | awk '{print $3}')
for i in 0 1 2 3 4 5; do T=$(python3 - $N $i $R <<'P'
import sys
n,i,R=map(int,sys.argv[1:]); o=['wait:4000','stand:begin']
for r in range(1,R+1):
    for k in range(i,n,6): o+=['app:%d'%k,'wait:500','app:-1','wait:300']
    o+=['wait:3000','stand:%d'%r]
print(' '.join(o))
P
); docker run --rm --security-opt seccomp=unconfined -v "$Z:/h" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 sh -c "export WXART_DIR=/h/wxart TOONUI_SIM_PRICES=1 TOONUI_SIM_CUSTOM_LAYOUT=1 WXBG_TEST=b,3,5,13:00 TOONUI_DATA_DIR=/tmp/nik; cp -r nik /tmp/nik; printf 'dier=kat\nzon=1\n' > /tmp/nik/pano.cfg; setarch -R build-sim/toonui-sim home /tmp/a.ppm $T 2>&1; echo \"[stand] einde rc=\$?\"" > $O/groep$i.log 2>&1 & done; wait
for i in 0 1 2 3 4 5; do echo "== groep $i ($(command grep -c '^\[app\]' $O/groep$i.log) wissels)"; command grep "^\[stand\]" $O/groep$i.log; done
