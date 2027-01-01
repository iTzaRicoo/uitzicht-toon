#!/bin/bash
# meekijk.sh: het scherm op een telefoon, tegen de simulator onder geheugencontrole. Kijkt ook of het dicht zit als het dicht hoort te zitten.
cd "$(dirname "$(readlink -f "$0")")/.."; Z=$(cd ..; pwd); WT=$(basename "$PWD"); G=0; F=0; t() { if [ "$2" = "$3" ]; then G=$((G+1)); echo "  goed  $1"; else F=$((F+1)); echo "  FOUT  $1: kreeg '$2', verwacht '$3'"; fi; }
start() { docker rm -f uz-mk >/dev/null 2>&1; docker network create uzpwa >/dev/null 2>&1; docker run -d --name uz-mk --network uzpwa --user $(id -u) --security-opt seccomp=unconfined -v "$Z:/h" -w /h/$WT/lvgl_ui_recovered freetoon-sim:1 sh -c "export HOME=/tmp WXBG_TEST=b,3,5,13:00 WXART_DIR=/h/wxart TOONUI_SIM_PRICES=1 TOONUI_SIM_CUSTOM_LAYOUT=1 ASAN_OPTIONS=detect_leaks=0:halt_on_error=0 TOONUI_DATA_DIR=/tmp/nik; cp -r nik /tmp/nik; printf 'mee=$1\n' > /tmp/nik/pano.cfg; setarch -R build-sim-asan/toonui-sim-asan home /tmp/a.ppm wait:1500 pwa $2 wait:${3:-60000} 2>&1" >/dev/null; sleep ${4:-9}; }
c() { docker exec uz-mk curl -s -m 8 -b /tmp/k -c /tmp/k "$@"; }; k() { c -o /tmp/uit -w '%{http_code}' "$@"; }; U=http://127.0.0.1:10081
login() { k -X POST -d 'user=admin&pass=proef&username=admin&password=proef' $U/login >/dev/null; }
start 2; t "zonder inlog geen beeld" "$(k $U/thuis/scherm)" 302; t "zonder inlog geen tik" "$(k -X POST -d 'k=tik&v=5 5 5 5 90' $U/thuis)" 302; login
t "beeld" "$(k "$U/thuis/scherm?z=0")" 200; t "maat 512x300" "$(docker exec uz-mk sh -c 'wc -c < /tmp/uit; head -c 2 /tmp/uit')" "307212
UZ"; t "heel beeld" "$(k "$U/thuis/scherm?z=0&v=1")$(docker exec uz-mk sh -c 'wc -c < /tmp/uit')" 2001228812
t "vreemde site mag niet tikken" "$(k -X POST -H 'Origin: http://kwaad.nl' -d 'k=tik&v=5 5 5 5 90' $U/thuis)" 403; t "vreemde naam (DNS)" "$(k -H 'Host: kwaad.nl' $U/thuis/scherm)" 302; t "onzin als tik" "$(for v in '' 'a b' '-1 5 5 5 90' '5 5 5 9999 90' '1024 5 5 5 90' '5 5 5 5 -3' '99999999999 1 1 1 1'; do k -X POST --data-urlencode "v=$v" -d 'k=tik' $U/thuis; done)" 403403403403403403403
t "tik op Apps" "$(k -X POST -d 'k=tik&v=935 33 935 33 90' $U/thuis)" 200; sleep 2; k "$U/thuis/scherm?z=0&v=1" >/dev/null; docker cp -q uz-mk:/tmp/uit ${UIT:-/tmp}/mk1.raw; k -X POST -d 'k=tik&v=234 38 234 38 90' $U/thuis >/dev/null; sleep 1.5; k -X POST -d 'k=tik&v=420 38 420 38 90' $U/thuis >/dev/null; k -X POST -d 'k=tik&v=989 33 989 33 90' $U/thuis >/dev/null; sleep 2
for i in $(seq 1 14); do k -X POST -d 'k=tik&v=500 300 100 300 400' $U/thuis; done > ${UIT:-/tmp}/mk.vol; t "rij loopt vol, niet over" "$(command grep -c 403 ${UIT:-/tmp}/mk.vol)" 1; sleep 8; t "zegt het in thuis.json" "$(c $U/thuis.json | command grep -o '"mee":[0-9-]*')" '"mee":2'
t "geen geheugenfouten" "$(docker logs uz-mk 2>&1 | command grep -cE 'runtime error|ERROR: Addr')" 0
start 1; login; t "alleen kijken: beeld" "$(k "$U/thuis/scherm?z=0")" 200; t "alleen kijken: tikken niet" "$(k -X POST -d 'k=tik&v=935 33 935 33 90' $U/thuis)" 403
start 0; login; t "uit: geen beeld" "$(k "$U/thuis/scherm?z=0")" 403; t "uit: geen tik" "$(k -X POST -d 'k=tik&v=935 33 935 33 90' $U/thuis)" 403
docker rm -f uz-mk >/dev/null; echo "$G goed, $F fout"
