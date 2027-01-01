#!/bin/bash
# tijd.sh: "Scherm op tijd" met een versnelde klok (een seconde is een minuut). Standaard uit, 's avonds donker, 's morgens vanzelf aan, niet bij Weg.
cd "$(dirname "$(readlink -f "$0")")/.."; WT=$(basename "$PWD"); Z=$(cd ..; pwd); docker run --rm -i --user $(id -u) --security-opt seccomp=unconfined -v "$Z:/h" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 bash -s <<'I'
export HOME=/tmp TZ=CET-1CEST,M3.5.0,M10.5.0/3 SIM_IDLE=1 WXART_DIR=/h/wxart ASAN_OPTIONS=detect_leaks=0:halt_on_error=0; G=0; F=0
t() { if [ "$2" = "$3" ]; then G=$((G+1)); echo "  goed  $1"; else F=$((F+1)); echo "  FOUT  $1: kreeg '$2', verwacht '$3'"; fi; }
# beeld: donker (zwart), rust (dimscherm) of aan (hoofdscherm), elke 5 minuten in de nagebootste tijd
loop() { # naam begin pano.cfg toonui.cfg staat aantal
  D=/tmp/nik; rm -rf $D; cp -r nik $D; printf "$3\n" > $D/pano.cfg; printf "auto_dim_enabled=1\nauto_dim_seconds=5\nwx_background=1\n$4\n" > $D/toonui.cfg; T=; for i in $(seq 1 $6); do T="$T wait:5000 staat"; done
  SIM_KLOK="$2,60" SIM_AS=$5 TOONUI_DATA_DIR=$D setarch -R build-sim-asan/toonui-sim-asan home /tmp/x.ppm $T < /dev/null > /tmp/log-$1 2>&1
  w=; while read -r _ u x; do [ "$x" = "$w" ] || printf '%s ' "$x"; w=$x; done < <(grep -a '^\[staat\]' /tmp/log-$1); }
# t naam verwachte opeenvolging
p() { t "$1" "$(loop "$2" "$3" "$4" "$5" "$6" "$7")" "$8 "; }; A=1,1350,420,510
p "standaard uit: niets verandert" uitgezet "2027-01-04 22:20:00" "klok=0" "" 1 4 "rust"
p "'s avonds donker" avond "2027-01-04 22:20:00" "schermtijd=$A,60" "" 1 4 "rust donker"
p "'s morgens vanzelf aan, na een kwartier weer rust" ochtend "2027-01-05 06:48:00" "schermtijd=$A,15" "" 1 8 "donker aan rust"
p "ook als het programma nog op Slapen staat" slapen "2027-01-05 06:48:00" "schermtijd=$A,15" "" 2 8 "donker aan donker"
p "bij Weg blijft het uit" weg "2027-01-05 06:48:00" "schermtijd=$A,60" "" 3 5 "donker"
p "in het weekend de andere tijd: 7 uur nog donker" zat7 "2027-01-09 06:48:00" "schermtijd=$A,15" "" 1 5 "donker"
p "in het weekend de andere tijd: half negen aan" zat8 "2027-01-09 08:18:00" "schermtijd=$A,15" "" 1 8 "donker aan rust"
p "uit na middernacht" laat "2027-01-05 00:20:00" "schermtijd=1,30,420,510,60" "" 1 4 "rust donker"
p "tot 's avonds: blijft aan, daarna donker" dag "2027-01-05 22:18:00" "schermtijd=$A,0" "" 1 6 "aan donker"
p "ook wie nooit dimt: 's avonds uit, 's morgens aan" nooit "2027-01-04 22:28:00" "schermtijd=1,1350,1420,1420,60" "auto_dim_enabled=0" 1 18 "aan donker aan"
p "met de zon: anderhalf uur na zonsondergang uit (16:42 in januari)" zonuit "2027-01-05 18:02:00" "schermtijd=$A,60\nschermzon=1,90,0,0,0,0" "" 1 5 "rust donker"
p "met de zon: bij zonsopkomst aan (8:48)" zonop "2027-01-05 08:38:00" "schermtijd=1,1350,420,510,15\nschermzon=0,0,1,0,1,0" "" 1 8 "donker aan rust"
p "een kapotte zonregel: gewoon de klok" zonkapot "2027-01-04 22:20:00" "schermtijd=$A,60\nschermzon=7,9999,x" "" 1 4 "rust donker"
p "een kapotte regel zet niets aan" kapot "2027-01-04 22:20:00" "schermtijd=7,-9,99999,1,1" "" 1 4 "rust"
p "zonder goede klok gebeurt er niets" klok "2000-01-01 06:48:00" "schermtijd=$A,60" "" 1 5 "rust"
t "geen geheugenfouten" "$(cat /tmp/log-* | grep -caE 'ERROR: Addr')" 0; echo "$G goed, $F fout"; [ $F = 0 ]
I
