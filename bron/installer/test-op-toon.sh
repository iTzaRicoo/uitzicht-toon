#!/bin/bash
# test-op-toon.sh: test op-toon.sh in een namaak-Toon (docker), met een nep-GitHub en een wegwerpsleutel. Raakt geen echte Toon en geen internet.
#   bash test-op-toon.sh              alles (ongeveer tien minuten)
#   bash test-op-toon.sh update pwa   alleen onderdelen waarvan de naam zo begint
#   UZ_ECHT=MAP BEELD1=wxart1 BEELD2=wxart bash test-op-toon.sh echt     met de bestanden van een echte uitgave, op ware grootte
#   HOUD=1 ...                        laat de werkmap en containers staan
# De namaak-Toon is Alpine 3.7: BusyBox 1.27.2 en openssl 1.0.2, net als de Toon, maar op een gewone pc-processor. head, tail, od en ps doen streng mee
# (geen -c, geen -N, geen -5). Het echte programma draait hier niet: een klein scriptje doet alsof. Wat dit dus NIET test: echte flash, echt geheugen, het scherm.
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd); X=uz-optest-$$; W=$(mktemp -d /tmp/uz-optest.XXXXXX); GOED=0; FOUT=0; MISLUKT=""
PV=$(sed -n "s/^pwaversie=//p" "$H/../pwa/pwa.txt")
IMG=uz-namaaktoon:5; NET=$X-net; C=$X-toon; S=$X-github
opruimen() { [ -n "${HOUD:-}" ] && { echo "Werkmap: $W"; return; }; docker rm -f "$C" "$S" >/dev/null 2>&1; docker network rm "$NET" >/dev/null 2>&1; rm -rf "${W:?}"; }
trap opruimen EXIT; trap 'exit 130' INT TERM
command -v docker >/dev/null || { echo "docker is nodig"; exit 2; }

# ---------- het namaak-spul ----------
if ! docker image inspect $IMG >/dev/null 2>&1; then echo "Namaak-Toon bouwen..."; mkdir -p "$W/img"
cat > "$W/img/toon-start" <<'T'
#!/bin/sh
# doet wat ui_launcher.sh doet: het programma steeds opnieuw starten; na drie snelle crashes de vorige versie terug
n=0; while :; do
  if [ -x /mnt/data/toonui ]; then a=$(date +%s); if [ "$(dd if=/mnt/data/toonui bs=1 skip=1 count=3 2>/dev/null)" = ELF ]; then /stub/toonui; else /mnt/data/toonui; fi; b=$(date +%s)
    if [ -f /var/volatile/tmp/toonui_restart ]; then rm -f /var/volatile/tmp/toonui_restart; n=0; elif [ $((b - a)) -lt 5 ]; then n=$((n + 1)); else n=0; fi
    [ -n "$TERUG3" ] && [ $n -ge 3 ] && [ -f /mnt/data/toonui.prev ] && { mv -f /mnt/data/toonui.prev /mnt/data/toonui; n=0; }; fi
  sleep 1; done
T
cat > "$W/img/streng" <<'T'
#!/bin/sh
# head, tail en od zoals op de Toon: zonder de opties die daar ontbreken
n=${0##*/}; for a in "$@"; do case "$n:$a" in head:-c*|tail:-c*|od:-N*|head:-[0-9]*) echo "$n: invalid option $a" >&2; echo "$n $*" >> /tmp/verboden; exit 1 ;; esac; done; exec busybox "$n" "$@"
T
cat > "$W/img/grep" <<'T'
#!/bin/sh
# de Toon heeft glibc: herhalen mag daar tot 32767 keer, hier (musl) tot 255. De proef hoeft alleen te weten dat het patroon klopt
n=$#; while [ $n -gt 0 ]; do a=$1; shift; case "$a" in *8,900*) a=$(printf '%s' "$a" | sed 's/{8,900}/{8,255}/g') ;; esac; set -- "$@" "$a"; n=$((n - 1)); done; exec busybox grep "$@"
T
cat > "$W/img/Dockerfile" <<'T'
FROM alpine:3.7
RUN apk add -q --no-cache curl openssl ca-certificates procps python3 busybox-extras && mkdir -p /mnt/data /etc/opkg /var/volatile/tmp /qmf/www && rm -f /etc/inittab
COPY streng toon-start grep /usr/local/bin/
RUN chmod 755 /usr/local/bin/*; for n in head tail od; do ln -s streng /usr/local/bin/$n; done; ln -s /bin/busybox /usr/local/bin/pidof
RUN mkdir /stub && printf '#!/bin/sh\nwhile :; do sleep 1; done\n' > /stub/toonui && chmod 755 /stub/toonui
CMD ["/usr/local/bin/toon-start"]
T
docker build -q -t $IMG "$W/img" >/dev/null || { echo "bouwen mislukt"; exit 2; }; fi

cat > "$W/server.py" <<'T'
# nep-GitHub. /v5/x gewoon; /knip/v5/x breekt de eerste keer halverwege af; /dood/... breekt de landschappen altijd af; /traag/... langzaam. Kent Range, net als GitHub.
import http.server,os,ssl,threading,time,sys
from socketserver import ThreadingMixIn
seen={}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): open('/tmp/verzoeken','a').write(s.path+' '+str(s.headers.get('Range'))+'\n')
    def do_GET(s):
        p=s.path.split('?')[0].strip('/').split('/'); m=p.pop(0) if p[0] in('knip','dood','traag') else ''
        f='/gh/'+'/'.join(p)
        if '..' in f or not os.path.isfile(f): s.send_error(404); return
        d=open(f,'rb').read(); a=0; r=s.headers.get('Range')
        if r: a=int(r.split('=')[1].split('-')[0])
        if a>=len(d): s.send_error(416); return
        s.send_response(206 if r else 200); s.send_header('Content-Length',str(len(d)-a))
        if r: s.send_header('Content-Range','bytes %d-%d/%d'%(a,len(d)-1,len(d)))
        s.end_headers(); b=d[a:]
        if m=='knip' and len(d)>20000 and not seen.get(f): seen[f]=1; s.wfile.write(b[:len(b)//2]); s.wfile.flush(); s.connection.close(); return
        if m=='dood' and '/volledig' in f and 'basis' not in f: s.wfile.write(b[:1000]); s.wfile.flush(); s.connection.close(); return
        if m=='traag':
            for i in range(0,len(b),20000): s.wfile.write(b[i:i+20000]); s.wfile.flush(); time.sleep(.12)
            return
        s.wfile.write(b)
class T(ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
t=T(('',8443),H); t.socket=ssl.wrap_socket(t.socket,certfile='/gh/tls/s.pem',server_side=True); threading.Thread(target=t.serve_forever).start()
T(('',8000),H).serve_forever()
T

# ---------- een nep-uitgave ----------
G=$W/gh; mkdir -p "$G/tls" "$W/b1" "$W/b2"; openssl genrsa -out "$W/sleutel.pem" 2048 2>/dev/null; openssl genrsa -out "$W/vals.pem" 2048 2>/dev/null
ruis() { openssl enc -aes-128-ctr -pass "pass:$1" -nosalt -in /dev/zero 2>/dev/null | head -c "$2"; }
for m in 1 2; do B=$W/b$m; [ $m = 1 ] && k=40000 || k=90000
  for f in leven.bin haltes.txt ico_formule.jpg ico_formule_a.jpg kam_formule1.jpg ico_vertrek.jpg gr_vertrek.jpg ico_weer.jpg stenen.jpg sky_zon.jpg; do ruis "$m$f" 30000 > "$B/$f"; done
  for w in "" g k ro tw ut dh gr ma ei ni; do for s in winter summer; do for d in dagb nachth storm; do ruis "$m$w$s$d" $k > "$B/$([ $m = 1 ] && echo "l_$w${s}_$d.jpg" || echo "$w${s}_${d}_w0.jpg")"; done; ruis "$m$w$s" 5000 > "$B/mask_$w$s.jpg"; done; done; ruis "$m wiek" 5000 > "$B/$([ $m = 1 ] && echo l_)wiek_dagb.jpg"; done
prog() { printf '#!/bin/sh\n# versie %s model %s /mnt/data/wxart\n%s\nwhile :; do sleep 1; done\nexit\n' "$1" "$2" "$3"; ruis "p$1$2" 900000; }
printf '#!/bin/sh\n# nagemaakt installatiescript van FreeToon\necho "@@STEP 1/1: nep"; printf "#!/bin/sh\\n# gewone FreeToon\\nwhile :; do sleep 1; done\\n" > /mnt/data/toonui; chmod 755 /mnt/data/toonui; echo "auto_dim_enabled=0" > /mnt/data/toonui.cfg\n' > "$W/ft.sh"
teken() { openssl dgst -sha256 -sign "$2" -out "$1.sig" "$1.txt"; }
uitgave() {                                      # uitgave MAP NUMMER [EXTRA-REGEL-IN-PROGRAMMA]
  local u=$G/$1 v=$2 m; mkdir -p "$u"; { echo "versie=$v"; [ -z "${NAAM:-}" ] || echo "naam=$NAAM"; echo "datum=1 januari 2027"; echo "nieuw=Proef"; } > "$u/versie.txt"
  for m in 1 2; do prog "$v" $m "${3:-}" > "$W/p"; gzip -9nc "$W/p" > "$u/uitzicht-toon$m.gz"; { echo "prog$m=uitzicht-toon$m.gz"; echo "maat$m=$(stat -c %s "$u/uitzicht-toon$m.gz")"; echo "som$m=$(sha256sum < "$u/uitzicht-toon$m.gz" | cut -d' ' -f1)"; echo "echt$m=$(sha256sum < "$W/p" | cut -d' ' -f1)"; } >> "$u/versie.txt"
    if [ -n "${DELTA:-}" ]; then tar cf - -C "$W/b$m" --owner=0 --group=0 $DELTA | gzip -9n > "$u/beelden-toon$m.tgz"; { echo "beeld$m=beelden-toon$m.tgz"; echo "beeldsom$m=$(sha256sum < "$u/beelden-toon$m.tgz" | cut -d' ' -f1)"; } >> "$u/versie.txt"; fi; done
  teken "$u/versie" "$W/sleutel.pem"; [ -n "${KAAL:-}" ] || UZ_FREETOON=$W/ft.sh bash "$H/maak-op-toon.sh" "$u" --beeld1 "$W/b1" --beeld2 "$W/b2" --proef --sleutel "$W/sleutel.pem" > "$W/maak.log" 2>&1 || { cat "$W/maak.log"; echo "maak-op-toon.sh mislukte"; exit 2; }
}
echo "Nep-uitgaven maken..."; KAAL=1 uitgave v4 4; cp -r "$W/b1" "$W/oud1"; cp -r "$W/b2" "$W/oud2"      # beelden van versie 4; versie 5 heeft een nieuwe stenen.jpg en nog twee
for m in 1 2; do ruis nieuw$m 31000 > "$W/b$m/stenen.jpg"; ruis erbij$m 9000 > "$W/b$m/ico_nieuweapp.jpg"; done; f1=l_rosummer_dagb.jpg; ruis nieuwro 41000 > "$W/b1/$f1"
DELTA="stenen.jpg ico_nieuweapp.jpg" uitgave v5 5; NAAM=0.6-proef uitgave stuk 6 "exit 1"
kopie() { cp -r "$G/v5" "$G/$1"; }
kopie valsversie; teken "$G/valsversie/versie" "$W/vals.pem"
kopie valspakket; echo "extra=1" >> "$G/valspakket/pakket.txt"
kopie gemengd; cp "$G/stuk/pakket.txt" "$G/stuk/pakket.sig" "$G/gemengd/"
kopie kapotbeeld; ruis x 5000 > "$G/kapotbeeld/volledig-toon1-dorp.tgz"
kopie kapotprog; printf x >> "$G/kapotprog/uitzicht-toon1.gz"
kopie kapotpwa; printf x >> "$G/kapotpwa/toon-pwa.tgz"
mkdir "$G/buien"; echo '[{"id":2759794,"name":"Amsterdam","alternatenames":["a"],"countrycode":"NL","location":{"lat":52.37403,"lon":4.88969},"altitude":0},{"id":1,"name":"Amsterdam","countrycode":"US","location":{"lat":42.9,"lon":-74.1}}]' > "$G/buien/ams"; echo '[]' > "$G/buien/leeg"
openssl req -x509 -newkey rsa:2048 -nodes -keyout "$W/k" -out "$W/c" -days 30 -subj /CN=github-nep -addext "subjectAltName=DNS:$S" 2>/dev/null; cat "$W/k" "$W/c" > "$G/tls/s.pem"; chmod -R a+rX "$G"
docker network create "$NET" >/dev/null; docker run -d --rm --name "$S" --network "$NET" -v "$G:/gh:ro" -v "$W/server.py:/s.py:ro" $IMG python3 /s.py >/dev/null; sleep 1

# ---------- hulpjes ----------
toon() {                                         # toon MODEL MB [leeg|freetoon|v4]: een verse namaak-Toon
  M=$1; docker rm -f "$C" >/dev/null 2>&1; docker run -d --name "$C" --network "$NET" -e TERUG3="${TERUG3:-}" --tmpfs "/mnt/data:size=$2m,exec" --tmpfs "/var/volatile/tmp:size=${RAM:-60}m,exec" -v "$G/v5/op-toon.sh:/op-toon.sh:ro" -v "$G:/gh:ro" -v "$W:/w:ro" $IMG >/dev/null
  d "[ $M = 1 ] && echo 'arch armv5e 19' > /etc/opkg/arch.conf || echo 'arch nxt 19' > /etc/opkg/arch.conf; printf 'id:3:initdefault:\n' > /etc/inittab"
  [ "${3:-freetoon}" = leeg ] && return 0
  d 'cd /mnt/data; printf "#!/bin/sh\n# gewone FreeToon\nwhile :; do sleep 1; done\n" > t; chmod 755 t; mv t toonui; printf "auto_dim_enabled=0\nauto_update_enabled=1\nweather_location=Geheimdorp\nweather_lat=53.22\nweather_lon=6.57\ncalendar_ics_url=https://voorbeeld.nl/geheim.ics\npin_code=4321\n" > toonui.cfg; echo tile=9,9,9 > toonui_layout.cfg'
  [ "${3:-}" = v4 ] || return 0
  d "cd /mnt/data; cp toonui toonui.origineel; cp toonui.cfg toonui.cfg.origineel; cp toonui_layout.cfg toonui_layout.cfg.origineel; gzip -dc /gh/v4/uitzicht-toon$M.gz > t; chmod 755 t; mv t toonui; cp /gh/v4/versie.txt uz_nieuw.txt; echo uitzicht-4 > toonui.tag; echo tile=5,5,5 > toonui_layout.cfg; mkdir wxart; cp /w/oud$M/*.* wxart/; [ $M = 2 ] || for p in g k ut dh gr ma ei ni tw; do rm -f wxart/l_\${p}winter* wxart/l_\${p}summer* wxart/mask_\${p}winter* wxart/mask_\${p}summer*; done; printf 'uitzicht=rotterdam\nregel=stroom\nregel=bus\nnaam=Jantje\nappweg=geen\nblok=klok,1,5,5\n' > pano.cfg; echo 'melk halen' > pano_note.txt; sed -i s/auto_update_enabled=1/auto_update_enabled=0/ toonui.cfg; echo wx_background=1 >> toonui.cfg; killall toonui 2>/dev/null; true"
}
d() { docker exec "$C" sh -c "$1"; }
op() { local b=$1; shift; docker exec -e UZ_BRON="http://$S:8000/$b" -e UZ_UNAME="$([ "$M" = 1 ] && echo armv5tejl || echo armv7l)" -e UZ_VAST=6 -e UZ_WACHT=1 -e UZ_STIL=15 -e UZ_RUIM=3 -e UZ_BUIEN="http://$S:8000/buien/${BUI:-ams}" ${ENVX:-} "$C" sh /op-toon.sh "$@" > "$W/uit" 2>&1; RC=$?; }
t() { local n=$1; shift; if "$@" >/dev/null 2>&1; then GOED=$((GOED + 1)); echo "    goed   $n"; else FOUT=$((FOUT + 1)); MISLUKT="$MISLUKT\n  $DEEL: $n"; echo "    FOUT   $n"; sed 's/^/        | /' "$W/uit" | tail -25; fi; }
rc() { [ "$RC" = "$1" ]; }; niet() { ! "$@"; }; ziet() { grep -qF -- "$1" "$W/uit"; }
stand() { d 'cd /mnt/data; find . -type f ! -name "uz_klaar.txt" ! -path "./uz_backup/*" | sort | xargs sha256sum' | sha256sum; }      # alles op de opslag
versie_is() { d "grep -aq 'versie $1 model $M' /mnt/data/toonui"; }; gewoon() { d 'grep -q "gewone FreeToon" /mnt/data/toonui'; }; draait() { d 'for i in 1 2 3 4 5 6; do pidof toonui && exit 0; sleep 1; done; exit 1'; }
schoon() { d '[ ! -e /mnt/data/uz_op_toon ] && [ ! -e /mnt/data/toonui.nw ] && [ ! -e /var/volatile/tmp/uz-op-toon ] && [ ! -e /var/volatile/tmp/uz-op-toon.slot ]'; }
beelden_goed() { d "cd /mnt/data/wxart && for f in \$(ls); do cmp -s \$f /w/${1:-b$M}/\$f || exit 1; done"; }
heeft() { d "ls /mnt/data/wxart | grep -q '$1'"; }; inh() { d "grep -qx '$2' /mnt/data/$1"; }
vol() { d "dd if=/dev/zero of=/mnt/data/vol bs=1024 count=\$((\$(df -k /mnt/data | awk 'NR>1{print \$(NF-2)}') - $1)) 2>/dev/null"; }
deel() { DEEL=$1; [ ${#KIES[@]} = 0 ] && { echo; echo "$1: $2"; return 0; }; local k; for k in "${KIES[@]}"; do case "$1" in "$k"*) echo; echo "$1: $2"; return 0 ;; esac; done; return 1; }
KIES=("$@")

# ---------- de tests ----------
if deel script "vormeisen"; then : > "$W/uit"
  t "geldig voor BusyBox 1.27.2" docker run --rm -v "$H/op-toon.sh:/o:ro" $IMG sh -n /o
  t "geen opties die op de Toon ontbreken" niet grep -nE '^[^#]*(head -c|od -N|tail -c|command -v|head -[0-9]|\[\[ |mktemp|--no-check-certificate|--insecure|curl [^|]*-k )' "$H/op-toon.sh"
  t "de ingebakken sleutel is de echte uitzicht.pub" sh -c "sed -n '/^-----BEGIN PUBLIC/,/^-----END PUBLIC/p' '$H/op-toon.sh' | cmp - '$H/../lvgl_ui_recovered/src/uitzicht.pub'"
  t "geen geheime sleutel of persoonsgegevens" niet grep -nE 'PRIVATE KEY' "$H/op-toon.sh"
  t "maakscript weigert een vreemde sleutel zonder --proef" niet bash "$H/maak-op-toon.sh" "$G/v5" --alleen-tekenen --sleutel "$W/vals.pem"
fi
if deel nieuw "Toon 1 en Toon 2 met alleen FreeToon"; then for m in 1 2; do toon $m 60; a=$(stand)
  op v5 --install --dry-run --ja; t "Toon $m: proefronde slaagt" rc 0; t "Toon $m: proefronde verandert niets" [ "$a" = "$(stand)" ]
  op v5 --install --ja --zonder-pwa; t "Toon $m: installeren slaagt" rc 0; t "versie 5 staat erop en draait" eval 'versie_is 5 && draait'; t "alle beelden kloppen" beelden_goed; t "alle beelden zijn er" eval "[ \$(d 'ls /mnt/data/wxart | wc -l') = \$(ls '$W/b$m' | grep -vcE '^(l_|mask_)?g(winter|summer)') ]"
  t "zonder Amsterdam, want niet in Noord-Holland" niet heeft '^\(l_\|mask_\)\?g\(winter\|summer\)'
  t "de oude thermostaattegel van FreeToon ligt niet over het scherm" d 'grep -q "^tile=1,0,.*,0,-1" /mnt/data/toonui_layout.cfg'; t "beginwaarden en de vijf vragen" eval 'inh pano.cfg start=1 && inh toonui.cfg wx_background=1 && inh toonui.cfg pin_code=4321'; t "back-up en origineel bewaard" d 'grep -q gewone /mnt/data/toonui.origineel && ls /mnt/data/uz_backup/*.tgz'; t "opgeruimd" schoon
  t "versie 5 nog niet dubbel op de opslag" d '[ ! -e /mnt/data/toonui.prev ]'; b=$(stand); op v5 --install --ja --zonder-pwa; t "tweede keer: er is niets te doen" eval 'rc 0 && ziet "Alles staat al goed"'; t "tweede keer verandert niets" [ "$b" = "$(stand)" ]
  op v5 --terug --ja; t "Toon $m: --terug slaagt" rc 0; t "gewone FreeToon draait, instellingen blijven" eval 'gewoon && draait && inh pano.cfg start=1 && inh toonui_layout.cfg tile=9,9,9 && inh toonui.cfg auto_update_enabled=1 && inh toonui.cfg wx_background=0'; t "beelden zijn weg" d '[ ! -e /mnt/data/wxart ]'
  d 'sed -i "s/start=1/start=0/; s/dier=kat/dier=uil/" /mnt/data/pano.cfg'; op v5 --install --ja --zonder-pwa; t "opnieuw installeren na --terug houdt je keuzes" eval 'rc 0 && versie_is 5 && inh pano.cfg dier=uil && inh pano.cfg start=0'
  op v5 --verwijder --ja; t "--verwijder slaagt" rc 0; t "niets van Uitzicht meer over, behalve de back-up" d 'cd /mnt/data; grep -q gewone toonui && [ -z "$(ls | grep -E "wxart|pano|uz_nieuw|uz_inhoud|origineel|op-toon")" ] && ls uz_backup/*.tgz'; done
  t "geen verboden opties gebruikt tijdens het draaien" d '[ ! -e /tmp/verboden ]'
fi
if deel freetoon "Toon zonder FreeToon"; then toon 2 60 leeg; op v5 --install --dry-run --ja; t "proefronde noemt FreeToon" eval 'rc 0 && ziet "komt er eerst op"'; op v5 --install --ja --zonder-pwa; t "eerst FreeToon, dan Uitzicht" eval 'rc 0 && versie_is 5 && d "grep -q gewone /mnt/data/toonui.origineel"'
  toon 2 60 leeg; op v5 --install --ja --offline /gh/v5; t "zonder internet: nette uitleg, niets gedaan" eval 'rc 1 && ziet "Zet eerst FreeToon erop" && d "[ ! -e /mnt/data/toonui ]"'; fi
if deel update "bijwerken vanaf versie 4"; then for m in 1 2; do toon $m 60 v4; d 'echo 9 > /mnt/data/toonui.good'
  op v5 --update --ja --zonder-pwa; t "Toon $m: bijwerken slaagt" rc 0; t "versie 5 draait" eval 'versie_is 5 && draait'; t "instellingen, indeling en briefje blijven" eval 'inh pano.cfg naam=Jantje && inh pano.cfg uitzicht=rotterdam && inh toonui_layout.cfg tile=5,5,5 && inh pano_note.txt "melk halen" && inh toonui.cfg weather_location=Geheimdorp && ! inh pano.cfg start=1'
  t "gewijzigde beelden vernieuwd" beelden_goed; t "het scherm meldt de nieuwe versie" inh uz_klaar.txt "ok 5"; t "de oorspronkelijke FreeToon blijft bewaard" d 'grep -q gewone /mnt/data/toonui.origineel'; [ $m = 2 ] || { t "Toon 1: geen uitzichten erbij die er niet waren" niet heeft '^l_ut'; sleep 4; t "Toon 1: vorige versie is later opgeruimd" d '[ ! -e /mnt/data/toonui.prev ]'; }
  op v5 --update --ja; t "nog eens: je bent bij" eval 'rc 0 && ziet "helemaal bij"'; done
  op v4 --update --ja; t "oude uitgave zonder pakketlijst: nette uitleg" eval 'rc 1 && ziet "nog geen bestanden"'; op stuk --status; t "--status" eval 'rc 0 && ziet "versie 0.5"'
  toon 1 60; op v5 --update --ja; t "--update zonder Uitzicht weigert" eval 'rc 1 && ziet "Gebruik --install" && gewoon'; toon 1 60 v4; d 'echo versie=9 > /mnt/data/uz_nieuw.txt'; op v5 --install --ja; t "nooit terug naar een oudere versie" eval 'rc 1 && ziet "versie 0.9, nieuwer dan uitgave 0.5"'
fi
if deel oudeupdater "de updater die al in versie 4 zit, met een uitgave die ook pakket.txt heeft"; then toon 1 60 v4; U="mkdir -p /tmp/uz; cp /w/uzbij.sh /w/sleutel.pub /tmp/uz/; UZ_WERK=/tmp/uz UZ_RUIM=1 UZ_BRON=http://$S:8000/v5 sh /tmp/uz/uzbij.sh"; cp "$H/../lvgl_ui_recovered/src/uzbij.sh" "$W/"; openssl pkey -in "$W/sleutel.pem" -pubout > "$W/sleutel.pub"
  d "$U kijk 1 4" > "$W/uit"; t "ziet versie 5" ziet "OK 5"; d "$U zet 1 4" > "$W/uit"; t "werkt gewoon bij" eval 'ziet "STAP klaar" && versie_is 5'; op v5 --herstel --ja --zonder-pwa; t "daarna maakt --herstel het compleet" eval 'rc 0 && beelden_goed'; fi
if deel echtheid "vervalst of beschadigd"; then
  for g in "valsversie:handtekening onder versie.txt" "valspakket:handtekening onder pakket.txt" "gemengd:niet bij dezelfde uitgave" "kapotprog:controlesom klopt niet"; do toon 1 60 v4; a=$(stand); op "${g%%:*}" --install --ja; t "${g%%:*}: geweigerd met uitleg" eval 'rc 1 && ziet "${g#*:}"'; t "${g%%:*}: niets veranderd, scherm draait" eval '[ "$a" = "$(stand)" ] && draait'; done
  toon 1 60; op kapotbeeld --install --ja; t "kapot beeldbestand: geweigerd" eval 'rc 1 && ziet "controlesom klopt niet"'; t "kapot beeldbestand: FreeToon draait gewoon" eval 'gewoon && draait && schoon'
fi
if deel tls "certificaten"; then toon 1 60 v4; a=$(stand); docker exec -e UZ_BRON="https://$S:8443/v5" -e UZ_UNAME=armv5tejl -e UZ_WACHT=1 "$C" sh /op-toon.sh --install --ja > "$W/uit" 2>&1; RC=$?; t "onbekend certificaat: geweigerd" eval 'rc 1 && ziet "niet te vertrouwen"'; t "niets veranderd" [ "$a" = "$(stand)" ]
  d "awk '/^# DigiCert Global Root G2/ { while ((getline l < \"/w/c\") > 0) print l } { print }' /op-toon.sh > /tmp/o.sh"; docker exec -e UZ_BRON="https://$S:8443/v5" -e UZ_UNAME=armv5tejl -e UZ_WACHT=1 "$C" sh /tmp/o.sh --install --dry-run --ja > "$W/uit" 2>&1; RC=$?; t "oude bundel op de Toon: meegeleverde certificaten, controle blijft aan" eval 'rc 0 && ziet "certificaten op deze Toon zijn verouderd"'; fi
if deel net "slechte verbinding"; then toon 1 60; op knip/v5 --install --ja --zonder-pwa; t "afgebroken downloads gaan verder waar ze waren" eval 'rc 0 && versie_is 5 && beelden_goed'; t "echt hervat (Range)" docker exec "$S" grep -q 'volledig.*bytes=' /tmp/verzoeken
  toon 1 60; op dood/v5 --install --ja; t "verbinding blijft wegvallen: stopt" eval 'rc 1 && gewoon && draait && schoon'; t "goede beelden bewaard" heeft leven.bin; op v5 --install --ja --zonder-pwa; t "opnieuw starten maakt het af" eval 'rc 0 && versie_is 5 && beelden_goed'
  toon 1 60 v4; d 'cd /mnt/data/wxart; echo stuk > l_winter_dagb.jpg; echo stuk > l_winter_storm.jpg'; a=$(stand); op dood/v5 --herstel --ja; t "herstel lukt niet: alles terug zoals het was" eval 'rc 1 && [ "$a" = "$(stand)" ] && draait'
  docker exec -e UZ_BRON=http://127.0.0.1:9/x -e UZ_UNAME=armv5tejl -e UZ_WACHT=0 "$C" sh /op-toon.sh --update --ja > "$W/uit" 2>&1; RC=$?; t "geen internet: duidelijke melding" eval 'rc 1 && ziet "geen verbinding met internet"'; fi
if deel ruimte "te weinig opslag of geheugen"; then toon 1 7 v4; a=$(stand); d 'dd if=/dev/zero of=/mnt/data/vol bs=1024 count=$(($(df -k /mnt/data | awk "NR>1{print \$(NF-2)}") - 1200)) 2>/dev/null'; op v5 --update --ja; t "vooraf gestopt met uitleg" eval 'rc 1 && ziet "Te weinig opslag" && ziet "minder-uitzichten"'; d 'rm /mnt/data/vol'; t "niets veranderd" [ "$a" = "$(stand)" ]
  toon 1 7 v4; d 'dd if=/dev/zero of=/mnt/data/vol bs=1024 count=$(($(df -k /mnt/data | awk "NR>1{print \$(NF-2)}") - 1800)) 2>/dev/null'; op v5 --update --ja; t "krap maar het past: bijwerken lukt, telefoon-app overgeslagen" eval 'rc 0 && versie_is 5 && beelden_goed && ziet "past niet"'
  toon 1 9; op v5 --install --ja; t "volle Toon 1: eerst dorp en je streek (Groningen), de rest niet" eval 'rc 0 && versie_is 5 && heeft l_gr && heeft l_winter && ziet "Past niet"'; t "er blijft 4 MB of meer vrij" eval '[ $(d "df -k /mnt/data | awk \"NR>1{print \\\$(NF-2)}\"") -gt 4000 ]'
  toon 1 60 v4; op v5 --install --ja --zonder-pwa --minder-uitzichten; t "--minder-uitzichten" eval 'rc 0 && heeft l_rosummer && heeft l_winter && ! heeft l_gwinter'
  toon 1 60 v4; a=$(stand); ENVX="-e UZ_GEHEUGEN=9000" op v5 --update --ja; t "te weinig geheugen: stopt vooraf" eval 'rc 1 && ziet werkgeheugen && [ "$a" = "$(stand)" ]'
  toon 1 60 v4; a=$(stand); ENVX="-e UZ_FS=ubifs" op v5 --update --dry-run --ja; t "opslag die zelf perst (ubifs) rekent mee" eval 'rc 0 && [ "$a" = "$(stand)" ]'; fi
if deel fout "een versie die niet start"; then for m in 1 2; do toon $m 60 v4; a=$(stand); op stuk --install --ja; t "Toon $m: gaat vanzelf terug" eval 'rc 1 && ziet "bleef niet draaien" && ziet "draait weer zoals daarvoor"'; t "toont de naam uit versie.txt" ziet "naar versie 0.6-proef"; t "alles precies zoals het was" [ "$a" = "$(stand)" ]; t "versie 4 draait, het scherm meldt het" eval 'versie_is 4 && draait && inh uz_klaar.txt "terug 6" && schoon'; done
  toon 1 60; a=$(stand); op stuk --install --ja; t "eerste installatie mislukt: gewone FreeToon precies terug" eval 'rc 1 && [ "$a" = "$(stand)" ] && gewoon && draait'
  TERUG3=1 toon 2 60 v4; op stuk --install --ja; t "opstartscript was eerder: ook goed" eval 'rc 1 && versie_is 4 && draait'; fi
if deel afbreken "stroom eraf, verbinding weg, twee tegelijk"; then toon 1 60 v4; d 'echo stuk > /mnt/data/wxart/l_winter_dagb.jpg; echo stuk > /mnt/data/wxart/l_summer_dagb.jpg; echo stuk > /mnt/data/wxart/l_rowinter_dagb.jpg'; a=$(stand)
  start() { docker exec -d -e UZ_BRON="http://$S:8000/traag/v5" -e UZ_UNAME=armv5tejl -e UZ_VAST=6 -e UZ_WACHT=1 "$C" sh -c "sh /op-toon.sh --herstel --ja --zonder-pwa > /tmp/uit 2>&1; echo \$? > /tmp/rc"; for i in $(seq 1 60); do d "grep -q '$1' /tmp/uit 2>/dev/null" && return; sleep .3; done; }
  start '2 van'; op v5 --status; t "een tweede tegelijk wordt geweigerd" eval 'rc 1 && ziet "al bezig"'; d 'kill -TERM $(cat /var/volatile/tmp/uz-op-toon.slot/pid)'; sleep 5; d 'cat /tmp/uit' > "$W/uit"; t "Ctrl-C of verbinding weg tijdens ophalen: alles terug" eval '[ "$a" = "$(stand)" ] && schoon && draait'
  d 'rm -f /tmp/uit'; start '2 van'; d 'kill -9 $(cat /var/volatile/tmp/uz-op-toon.slot/pid); killall curl'; t "stroom eraf: de oude versie staat er nog" versie_is 4; op v5 --status; t "--status meldt het" ziet "halverwege gestopt"; op v5 --herstel --ja --zonder-pwa; t "daarna --herstel maakt alles goed" eval 'rc 0 && versie_is 5 && beelden_goed && schoon'
  toon 1 60 v4; d 'rm -f /tmp/uit'; start 'Ik kijk of'; d 'kill -HUP $(cat /var/volatile/tmp/uz-op-toon.slot/pid)'; for i in $(seq 1 40); do d '[ -f /tmp/rc ]' && break; sleep 1; done; d 'cat /tmp/uit' > "$W/uit"; t "verbinding weg tijdens het overstappen: gaat gewoon door" eval 'd "grep -qx 0 /tmp/rc" && versie_is 5'; fi
if deel herstel "beschadigde bestanden"; then toon 2 60 v4; op v5 --update --ja --zonder-pwa; d 'cd /mnt/data; rm wxart/sky_zon.jpg; echo kapot > wxart/winter_storm_w0.jpg; : > pano.cfg; echo kapot >> toonui; killall toonui'; op v5 --herstel --ja --zonder-pwa; t "programma, beelden en instellingen hersteld" eval 'rc 0 && versie_is 5 && beelden_goed && heeft sky_zon && inh pano.cfg naam=Jantje && ! inh pano.cfg start=1'; fi
if deel keuzes "--plaats en --zonder"; then toon 1 60 v4; op v5 --install --ja --zonder-pwa --plaats Amsterdam --zonder formule,vertrek; t "woonplaats ingevuld, de rest blijft" eval 'rc 0 && inh toonui.cfg weather_location=Amsterdam && inh toonui.cfg weather_lat=52.37403 && inh toonui.cfg weather_location_id=2759794 && inh toonui.cfg pin_code=4321'
  t "apps weg, met hun plaatjes en de busregel" eval 'inh pano.cfg appweg=formule && inh pano.cfg appweg=vertrek && ! inh pano.cfg regel=bus && ! inh pano.cfg appweg=geen && inh pano.cfg regel=stroom && ! heeft formule && ! heeft vertrek && ! heeft haltes && heeft ico_weer'; t "Amsterdam mag nu mee" heeft l_gwinter; op v5 --herstel --ja --zonder-pwa; t "weggelaten apps blijven weg" eval 'rc 0 && ! heeft formule'
  op v5 --install --ja --zonder-pwa --zonder geen; t "--zonder geen zet ze terug" eval 'rc 0 && heeft ico_formule && heeft haltes && inh pano.cfg appweg=geen'; BUI=leeg op v5 --install --ja --plaats Nergenshuizen; t "onbekende plaats: melding, plaats blijft" eval 'rc 0 && ziet "vind ik niet" && inh toonui.cfg weather_location=Amsterdam'
  op v5 --install --zonder bestaatniet; t "onbekende app: uitleg" eval 'rc 2 && ziet "ken ik niet"'; op v5 --blabla; t "onbekende keuze" rc 2; op v5 --install --terug; t "twee opdrachten" rc 2; op v5 --help; t "--help" rc 0; toon 1 60; op v5 --install; t "zonder toetsenbord en zonder --ja: vraagt om --ja" eval 'rc 1 && ziet "--ja" && gewoon'
  tik() { (sleep 6; echo "$1"; sleep 45) | script -qec "docker exec -it -e UZ_BRON=http://$S:8000/v5 -e UZ_UNAME=armv5tejl -e UZ_VAST=6 -e UZ_WACHT=1 $C sh -c 'cat /op-toon.sh | sh -s -- --install --zonder-pwa'" /dev/null > "$W/uit" 2>&1; RC=$?; }
  a=$(stand); tik n; t "met toetsenbord, antwoord nee: niets veranderd" eval 'ziet "Zo doen?" && [ "$a" = "$(stand)" ]'; tik j; t "via een pijp (curl | sh), antwoord ja" eval 'ziet "Zo doen?" && versie_is 5'; fi
if deel offline "zonder internet"; then toon 2 60; docker network disconnect "$NET" "$C"; op nergens --install --ja --zonder-pwa --offline /gh/v5; t "alles uit een map" eval 'rc 0 && versie_is 5 && beelden_goed'; t "de map blijft heel" [ -s "$G/v5/uitzicht-toon2.gz" ]; op x --herstel --ja --offline /gh/kapotprog; t "ook daar geldt de handtekening" rc 0; op x --herstel --ja --offline /gh/valsversie; t "vervalste map geweigerd" rc 1
  toon 2 60; docker exec -e UZ_BRON="http://$S:8000/v5" "$C" sh /op-toon.sh --haal /tmp/haal --toon 2 > "$W/uit" 2>&1; RC=$?; t "--haal maakt zo'n map" rc 0; op x --install --ja --zonder-pwa --offline /tmp/haal; t "en die werkt" eval 'rc 0 && versie_is 5'; fi
if deel pwa "de telefoon-app"; then HT="-e TPWA_HTTPD=/usr/sbin/httpd"; toon 2 90; ENVX=$HT op v5 --install --ja; t "ruimte genoeg: komt er vanzelf bij" eval 'rc 0 && d "[ \$(cat /mnt/data/toon-pwa/app/version.txt) = $PV ]"'; t "webadres en opstartregel" d '[ -f /qmf/www/pwa/index.html ] && grep -q ^tpwa: /etc/inittab'; t "de webserver mag de bestanden lezen" d '[ "$(stat -c %a /mnt/data/toon-pwa/app/index.html)" = 644 ]'
  d 'echo eigen > /mnt/data/toon-pwa/proef'; ENVX=$HT op v5 --install --ja; t "gelijke versie blijft met rust" eval 'rc 0 && ziet "blijft zoals hij is"'; d 'echo v9.0.0 > /mnt/data/toon-pwa/app/version.txt'; ENVX=$HT op v5 --install --ja --pwa; t "nieuwere versie wordt nooit overschreven" eval 'rc 0 && d "[ \$(cat /mnt/data/toon-pwa/app/version.txt) = v9.0.0 ]"'
  d 'echo v3.6.1 > /mnt/data/toon-pwa/app/version.txt; sed -i s/checkHours:6/checkHours:12/ /mnt/data/toon-pwa/app/config.js'; ENVX=$HT op v5 --install --ja; t "oudere versie bijgewerkt, instellingen blijven" eval 'rc 0 && d "[ \$(cat /mnt/data/toon-pwa/app/version.txt) = $PV ] && grep -q checkHours:12 /mnt/data/toon-pwa/app/config.js"'
  ENVX=$HT op v5 --verwijder --ja --pwa; t "--verwijder --pwa haalt ook de app weg" eval 'rc 0 && gewoon && d "[ ! -e /qmf/www/pwa ] && ! grep -q ^tpwa: /etc/inittab"'
  toon 2 90; op v5 --install --ja; t "app werkt niet op deze Toon: weer weg, Uitzicht blijft" eval 'rc 0 && versie_is 5 && ziet "weer weggehaald" && d "[ ! -e /mnt/data/toon-pwa/app ]"'; toon 2 90; op kapotpwa --install --ja; t "kapotte som: niet gebruikt, Uitzicht blijft" eval 'rc 0 && versie_is 5 && ziet "controlesom klopt niet" && d "[ ! -e /mnt/data/toon-pwa ]"'
  toon 2 90; op v5 --install --ja --zonder-pwa; t "--zonder-pwa" d '[ ! -e /mnt/data/toon-pwa ]'; toon 1 15; ENVX=$HT op v5 --install --ja; t "Toon 1 met weinig ruimte: de app komt erbij" eval 'rc 0 && d "[ -e /mnt/data/toon-pwa/app ]"'
  toon 1 60 v4; ENVX= op v5 --install --ja --zonder-pwa; vol 1700; ENVX=$HT op v5 --alleen-pwa --ja; t "volle Toon 1: de app gaat voor, uitzichten van andere streken maken plaats" eval 'rc 0 && ziet "gaan deze uitzichten eraf" && d "[ -e /mnt/data/toon-pwa/app ]"'; t "het dorp blijft" eval 'heeft l_winter'
  t "Uitzicht zelf is niet aangeraakt" eval 'versie_is 5 && draait'; ENVX=$HT op v5 --alleen-pwa --ja; t "nog een keer: er verandert niets" eval 'rc 0 && ziet "blijft zoals hij is"'
  toon 1 60 v4; ENVX= op v5 --install --ja --zonder-pwa; d 'echo uitzicht-4 > /mnt/data/toonui.tag; rm -f /mnt/data/uz_nieuw.txt; printf "#!/bin/sh\n# /mnt/data/wxart\nexec sleep 100000\n" > /mnt/data/toonui'; vol 1700; ENVX=$HT op v5 --update --ja; t "ook bij gewoon bijwerken" eval 'rc 0 && versie_is 5 && d "[ -e /mnt/data/toon-pwa/app ]" && heeft l_winter'; fi
if deel wissel "heen en weer met FreeToon, en nooit twee tegelijk"; then X=$H/../lvgl_ui_recovered/src; sed 's/vast -ge 36/vast -ge 6/; s/^sleep 90/sleep 1/; s/^  sleep 60; done/  sleep 1; done/; s/-ge 3 \]; then sh/-ge 2 ]; then sh/' "$X/uzbij.sh" > "$W/wissel.sh"; cp "$W/wissel.sh" "$W/lang.sh"; echo 'echo gewist > /mnt/data/toonui' > "$W/staart"; for i in 1 2 3 4 5 6 7 8; do cat "$W/staart" "$W/staart" > "$W/st2"; mv "$W/st2" "$W/staart"; done; cat "$W/staart" "$W/staart" "$W/staart" >> "$W/lang.sh"
  U=/var/volatile/tmp/uz; uz() { docker exec -e UZ_BRON="http://$S:8000/v5" -e UZ_RUIM=${RUIM:-1} "$C" sh "$U/uzwerk.sh" "$@" > "$W/uit" 2>&1; RC=$?; }
  klaarzet() { d "mkdir -p $U; cp /w/wissel.sh $U/uzwerk.sh; cp /w/sleutel.pub $U/; cp /w/inittab_edit.sh /mnt/data/; chmod 755 /mnt/data/inittab_edit.sh; { echo id:5:initdefault:; echo si::sysinit:/etc/init.d/rcS; for i in 0 1 2 3 4 5 6; do echo l\$i:\$i:wait:/etc/init.d/rc \$i; done; for i in 1 2 3 4 5 6 7 8; do echo \"# regel \$i\"; done; } > /etc/inittab"; }; cp "$H/../scripts/inittab_edit.sh" "$W/"; cp "$H/toon.sh" "$W/toon.sh"; openssl pkey -in "$W/sleutel.pem" -pubout -out "$W/sleutel.pub" 2>/dev/null
  waak() { docker exec -d "$C" sh /mnt/data/uz-wacht.sh; }; over() { d 'cd /mnt/data; printf "#!/bin/sh\n# gewone FreeToon, nieuwer\nwhile :; do sleep 1; done\n" > t; chmod 755 t; mv t toonui; echo 1.0.99 > toonui.tag; touch /var/volatile/tmp/toonui_restart; killall toonui'; }
  toon 1 60 v4; klaarzet; ( RUIM=8 uz zet 1 4 ) & sleep 22; d "cat /w/lang.sh > $U/uzwerk.sh"; wait $!; t "een nieuwer script over het lopende heen: de update blijft staan" eval 'versie_is 5 && draait'
  klaarzet; uz wacht 1 5; t "de wachter staat klaar" d 'grep -q ^uzwa: /etc/inittab && [ -s /mnt/data/toonui.uitzicht ] && grep -qx uitzicht /mnt/data/uz_keuze'; d 'echo tile=5,5,5 > /mnt/data/toonui_layout.cfg'; waak; d 'mkdir -p /var/volatile/tmp/uz-bezig; echo 99999 > /var/volatile/tmp/uz-bezig/pid'; over; sleep 40
  t "FreeToon bijgewerkt: Uitzicht komt terug, ook met een oud slot" eval 'versie_is 5 && draait && d "grep -q nieuwer /mnt/data/toonui.origineel"'; t "de indeling is nog van jou" inh toonui_layout.cfg tile=5,5,5
  uz freetoon 1 5; sleep 12; t "voorgoed terug: de wachter laat FreeToon staan" eval 'gewoon && draait && inh uz_keuze freetoon'; d 'sh /mnt/data/uitzicht-terug.sh'; sleep 3; t "en weer terug, zonder internet" eval 'versie_is 5 && draait && inh toonui_layout.cfg tile=5,5,5 && inh uz_keuze uitzicht && inh toonui.cfg pin_code=4321'
  docker exec "$C" sh -c 'UZ_VAST=6 sh /w/toon.sh terug' > "$W/uit" 2>&1; sleep 12; t "terug vanaf de computer: ook dan blijft FreeToon" eval 'gewoon && inh uz_keuze freetoon && ! d "grep -q ^uzwa: /etc/inittab"'
  toon 1 60 v4; klaarzet; ENVX= op v5 --install --ja --zonder-pwa; uz wacht 1 5; d 'echo tile=5,5,5 > /mnt/data/toonui_layout.cfg'; over; op v5 --install --ja --zonder-pwa; t "opnieuw installeren over een nieuwere FreeToon: indeling blijft, FreeToon bewaard" eval 'rc 0 && versie_is 5 && inh toonui_layout.cfg tile=5,5,5 && d "grep -q nieuwer /mnt/data/toonui.origineel"'
  docker exec -d "$C" sh -c 'mkdir -p /var/volatile/tmp/uz-bezig; echo $$ > /var/volatile/tmp/uz-bezig/pid; sleep 25; exit'; sleep 1; a=$(stand); klaarzet; uz freetoon 1 5; t "bezig: de Toon wisselt niet" eval 'rc 1 && ziet "MIS bezig" && versie_is 5'; op v5 --terug --ja; t "bezig: het script ook niet" eval 'rc 1 && ziet "zelf al bezig" && [ "$a" = "$(stand)" ]'
  toon 1 60 v4; klaarzet; d 'cd /mnt/data; for i in $(seq 1 300); do echo "regel$i=waarde"; done >> toonui.cfg; echo laatste=ja >> toonui.cfg'; vol 12; uz freetoon 1 4; d 'rm -f /mnt/data/vol'; t "volle opslag: je instellingen blijven heel" eval 'inh toonui.cfg laatste=ja && inh toonui.cfg pin_code=4321 && draait'
  toon 1 60 v4; ENVX= op v5 --install --ja --zonder-pwa; vol 1700; a=$(d 'ls /mnt/data/wxart' | wc -l); ENVX="-e TPWA_HTTPD=/usr/sbin/httpd" op kapotpwa --alleen-pwa --ja; t "kapotte telefoon-app: geen uitzicht gewist" eval 'niet rc 0 && [ "$a" = "$(d "ls /mnt/data/wxart" | wc -l)" ]'; fi
if deel diagnose "verslag zonder persoonlijke gegevens"; then toon 1 60 v4; op v5 --update --ja --zonder-pwa --plaats Amsterdam; docker exec -e UZ_BRON="http://$S:8000/v5" -e UZ_UNAME=armv5tejl "$C" sh /op-toon.sh --diagnose > "$W/uit" 2>&1; RC=$?; t "verslag met versie en beelden" eval 'rc 0 && ziet "versie=0.5" && ziet "fout of weg=0" && ziet "github: bereikbaar"'
  t "geen plaats, naam, agenda, pincode, adres of coordinaten" niet grep -qiE 'geheim|amsterdam|jantje|4321|voorbeeld|52\.37|53\.22|([0-9]{1,3}\.){3}[0-9]' "$W/uit"; fi
if deel model "herkennen"; then toon 1 60; ENVX="-e UZ_UNAME=armv7l" ; docker exec -e UZ_BRON="http://$S:8000/v5" -e UZ_UNAME=armv7l "$C" sh /op-toon.sh --install --ja > "$W/uit" 2>&1; RC=$?; t "tegenstrijdig apparaat: niets doen" eval 'rc 1 && ziet tegen && gewoon'; docker exec "$C" sh /op-toon.sh --install --ja > "$W/uit" 2>&1; RC=$?; t "gewone pc: niets doen" eval 'rc 1 && ziet "geen Toon"'
  ENVX=""; d 'echo qt-gui > /mnt/data/ui_choice'; op v5 --install --ja; t "Toon op het Eneco-scherm: eerst FreeToon kiezen" eval 'rc 1 && ziet "Kies eerst FreeToon"'; fi
if [ -n "${UZ_ECHT:-}" ] && deel echt "ware grootte, met de bestanden van $(sed -n 's/^versie=/versie /p' "$UZ_ECHT/versie.txt")"; then u=$G/echt; mkdir "$u"; cp "$UZ_ECHT"/versie.txt "$UZ_ECHT"/uitzicht-toon?.gz "$UZ_ECHT"/beelden-toon?.tgz "$u/"; teken "$u/versie" "$W/sleutel.pem"
  UZ_FREETOON=$W/ft.sh bash "$H/maak-op-toon.sh" "$u" --beeld1 "$BEELD1" --beeld2 "$BEELD2" --proef --sleutel "$W/sleutel.pem" | sed 's/^/    /'; chmod -R a+rX "$u"; ev=$(sed -n 's/^versie=//p' "$u/versie.txt")
  echt_goed() { d "cd /mnt/data/wxart && sha256sum * > /tmp/s"; docker cp -q "$C:/tmp/s" "$W/s" && (cd "$1" && sha256sum -c --quiet "$W/s"); }
  toon 1 25; RAM=60 op echt --install --ja; cat "$W/uit"; t "Toon 1 met 25 MB: past zichzelf aan" eval 'rc 0 && draait && echt_goed "$BEELD1"'; d 'df -k /mnt/data'
  toon 1 19; op echt --install --ja; cat "$W/uit" | grep -E 'Past niet|Opslag'; t "Toon 1 met 19 MB" eval 'rc 0 && draait && echt_goed "$BEELD1"'; d 'rm -f /mnt/data/toonui.prev; echo x >> /mnt/data/wxart/haltes.txt'; op echt --herstel --ja; t "en daarna --herstel op de volle Toon" eval 'rc 0 && echt_goed "$BEELD1"'
  RAM=100 toon 2 400; s0=$(date +%s); op echt --install --ja --zonder-pwa; cat "$W/uit"; t "Toon 2 met alles" eval 'rc 0 && draait && echt_goed "$BEELD2"'; echo "    duurde $(($(date +%s) - s0)) s"; [ "$ev" -gt 4 ] || true; fi

echo; echo "Geslaagd: $GOED   Mislukt: $FOUT"; [ $FOUT = 0 ] || { printf "Mislukt:$MISLUKT\n"; exit 1; }
