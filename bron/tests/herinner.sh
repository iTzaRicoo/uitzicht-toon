#!/bin/bash
# herinner.sh: drie herinneringen op een versnelde ochtend. De eerste gaat met het kruisje dicht, twee staan op dezelfde tijd, een wordt uitgesteld. Alle drie moeten komen.
cd "$(dirname "$(readlink -f "$0")")/.."; WT=$(basename "$PWD"); Z=$(cd ..; pwd); O=${UIT:-$(mktemp -d)}; mkdir -p $O; G=0; F=0
t() { if [ "$2" = "$3" ]; then G=$((G+1)); echo "  goed  $1"; else F=$((F+1)); echo "  FOUT  $1: kreeg '$2', verwacht '$3'"; fi; }
T="wait:3500 ppm:/o/1.ppm 989,33 wait:2500 ppm:/o/2.ppm 642,401 wait:5000 ppm:/o/3.ppm wait:7000 ppm:/o/4.ppm 382,401 wait:24000 ppm:/o/5.ppm 382,401 wait:1500"
docker run --rm --user $(id -u) --security-opt seccomp=unconfined -v "$Z:/h" -v "$O:/o" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 sh -c "export HOME=/tmp TZ=CET-1CEST,M3.5.0,M10.5.0/3 SIM_IDLE=1 SIM_KLOK='2027-03-02 07:58:30,60' WXART_DIR=/h/wxart ASAN_OPTIONS=detect_leaks=0:halt_on_error=0 TOONUI_DATA_DIR=/tmp/nik; cp -r nik /tmp/nik; rm -f /tmp/nik/pano.cfg; printf '8 0 3 1 0 Kliko buiten zetten\n8 0 0 1 0 Medicijnen\n8 35 0 1 0 Planten water geven\n' > /tmp/nik/pano_rem.txt; setarch -R build-sim-asan/toonui-sim-asan home /tmp/a.ppm $T > /o/log 2>&1; cp /tmp/nik/pano_rem.txt /o/rem.txt"
t "geen geheugenfouten" "$(command grep -cE 'runtime error|ERROR: Addr' $O/log)" 0
t "alle drie geweest" "$(awk '$5>0' $O/rem.txt | wc -l)" 3
t "de eenmalige staat daarna uit" "$(awk '$3==3{print $4}' $O/rem.txt)" 0
t "de andere twee blijven aan" "$(awk '$3==0 && $4==1' $O/rem.txt | wc -l)" 2
echo "$G goed, $F fout"; [ $F = 0 ]
