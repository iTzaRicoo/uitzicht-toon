#!/bin/bash
# eenvoud.sh: het eenvoudige scherm. Het gaat vanzelf open na een herstart, blijft staan, is niet per ongeluk te verlaten, en gaat 's nachts wel uit.
cd "$(dirname "$(readlink -f "$0")")/.."; WT=$(basename "$PWD"); Z=$(cd ..; pwd); docker run --rm -i --user $(id -u) --security-opt seccomp=unconfined -v "$Z:/h" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 bash -s <<'I'
export HOME=/tmp TZ=CET-1CEST,M3.5.0,M10.5.0/3 SIM_IDLE=1 WXART_DIR=/h/wxart TOONUI_SIM_CUSTOM_LAYOUT=1 ASAN_OPTIONS=detect_leaks=0:halt_on_error=0 TOONUI_DATA_DIR=/tmp/nik; G=0; F=0; E=0
t() { if [ "$2" = "$3" ]; then G=$((G+1)); echo "  goed  $1"; else F=$((F+1)); echo "  FOUT  $1: kreeg '$2', verwacht '$3'"; fi; }
d() { b=$1; c=$2; k=$3; shift 3; rm -rf /tmp/nik; cp -r nik /tmp/nik; printf "$c\n" > /tmp/nik/pano.cfg; printf "auto_dim_enabled=1\nauto_dim_seconds=5\nauto_home_enabled=1\nauto_home_seconds=5\nwx_background=1\n" > /tmp/nik/toonui.cfg; SIM_KLOK="$b,$k" SIM_AS=${AS:-1} setarch -R build-sim-asan/toonui-sim-asan home /tmp/x.ppm "$@" < /dev/null > /tmp/log 2>&1; E=$((E + $(grep -cE 'ERROR: Addr' /tmp/log))); w=; while read -r _ u x; do [ "$x" = "$w" ] || printf '%s ' "$x"; w=$x; done < <(grep -a '^\[staat\]' /tmp/log); }
on() { grep "^eenvoud=" /tmp/nik/pano.cfg | cut -d= -f2; }; S="wait:5000 staat"
t "uit: gewoon het rustscherm" "$(d "2027-01-05 14:00:00" "eenvoud=0,1,1,1" 60 $S $S $S)" "rust "
t "aan: het blijft staan, zonder rustscherm" "$(d "2027-01-05 14:00:00" "eenvoud=1,1,1,1" 60 $S $S $S $S)" "aan "
t "'s avonds gaat het uit, 's morgens weer aan" "$(d "2027-01-05 22:20:00" "eenvoud=1,1,1,1\nschermtijd=1,1350,1380,1380,15" 60 $S wait:8000 staat wait:20000 staat wait:10000 staat wait:10000 staat)" "aan donker aan "
t "op Slapen: donker, als dat zo is ingesteld" "$(AS=2 d "2027-01-05 23:30:00" "eenvoud=1,1,1,1" 60 $S wait:5000 staat)" "donker "
d "2027-01-05 14:00:00" "eenvoud=1,1,1,1" 1 wait:3000 935,33 wait:400 988,33 wait:400 500,300 wait:400 30,30 wait:400 995,28 wait:1500 kijk:een > /dev/null; t "tikken brengt je er niet uit" "$(on)" "1,1,1,1"; t "en het staat er nog" "$(grep -ac '^\[kijk\] een klaar' /tmp/log)" 1
d "2027-01-05 14:00:00" "eenvoud=1,1,1,1" 1 wait:3000 fdrag:9,400,995,28,997,29,/tmp/f wait:2500 > /dev/null; t "drie tellen vasthouden wel" "$(on)" "0,1,1,1"
d "2027-01-05 14:00:00" "eenvoud=1,0,0,0\nkind=1,0,0,ff,0,0" 1 wait:4000 > /dev/null; t "samen met het kinderscherm: geen gevecht" "$(on)" "1,0,0,0"
for x in "eenvoud=9,9,9,9" "eenvoud=-1" "eenvoud=" "eenvoud=x,1,1,1"; do d "2027-01-05 14:00:00" "$x" 60 $S $S; echo; done | sort -u > /tmp/k; t "een kapotte regel zet niets aan" "$(cat /tmp/k)" "rust "; t "geen geheugenfouten" "$E" 0; echo "$G goed, $F fout"; [ $F = 0 ]
I
