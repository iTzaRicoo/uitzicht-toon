#!/bin/bash
# maak-op-toon.sh: maakt van een klaargezette uitgave (versie.txt + versie.sig + programma's) ook de bestanden voor installeren op de Toon zelf.
#
#   bash maak-op-toon.sh UITGAVEMAP --beeld1 wxart1 --beeld2 wxart [--layout LAY --dimlayout DIM] [--geen-pwa] --sleutel sleutel.pem
#   bash maak-op-toon.sh UITGAVEMAP --alleen-tekenen --sleutel sleutel.pem        ondertekenen kan ook later, en op een andere computer
#   ... --tag v0.5    de naam van de uitgave op GitHub; dan komt alles uit precies die uitgave, ook als er tijdens het installeren een nieuwe verschijnt
#   ... --proef       voor tests: een eigen wegwerpsleutel mag; de openbare helft komt dan in op-toon.sh
#
# De sleutel wordt alleen hier gelezen, om te tekenen; hij komt nergens in terecht. Zonder --sleutel ontstaat er geen pakket.sig en neemt geen Toon het aan.
# Erbij komen (versie.txt en versie.sig blijven precies zoals ze zijn, dus Toons met versie 2 tot en met 4 merken hier niets van):
#   pakket.txt + pakket.sig        de tweede ondertekende lijst; zit met versiesom vast aan deze versie.txt
#   inhoud-toonN.gz                van elk beeld: sha256, maat, set en naam
#   volledig-toonN-SET.tgz         alle beelden, per landschap een bestand (en 'basis' voor wat iedereen nodig heeft)
#   toon-pwa.tgz                   de telefoon-app, vaste versie
#   freetoon-install.sh            het installatiescript van FreeToon, ongewijzigd, voor een Toon die FreeToon nog niet heeft
#   op-toon.sh                     het script voor op de Toon
# In nieuwe-versie.sh hoort dit direct na het maken van versie.sig (publiceren.sh zet daarna vanzelf alles uit 'uploaden' online):
#   bash BRON/installer/maak-op-toon.sh "$U" --beeld1 "$J/wxart1" --beeld2 "$J/wxart" --tag "$T" --sleutel "$K"
# Een regel naam=0.5 in versie.txt is wat mensen te zien krijgen (oudere updaters slaan die regel over); zonder die regel maakt op-toon.sh van 5 zelf 0.5.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); FT=1.0.52
U=""; B1=""; B2=""; K=""; PROEF=0; TEKEN=0; PWA=1; LAY=""; TAG=""; DIM="dim=0,4,3,4,3,0"
while [ $# -gt 0 ]; do case "$1" in --beeld1) B1=$2; shift ;; --beeld2) B2=$2; shift ;; --sleutel) K=$2; shift ;; --layout) LAY=$(tr '\n' '~' < "$2" | sed 's/~*$//'); shift ;; --dimlayout) DIM=$(tr '\n' '~' < "$2" | sed 's/~*$//'); shift ;; --tag) TAG=$2; shift ;; --proef) PROEF=1 ;; --alleen-tekenen) TEKEN=1 ;; --geen-pwa) PWA=0 ;; -*) echo "Onbekend: $1"; exit 2 ;; *) U=$1 ;; esac; shift; done
fout() { echo "FOUT: $*" >&2; exit 1; }; som() { sha256sum < "$1" | cut -d' ' -f1; }; maat() { stat -c %s "$1"; }
[ -n "$U" ] && [ -s "$U/versie.txt" ] && [ -s "$U/versie.sig" ] || { sed -n '2,9p' "$0"; exit 2; }
ECHT=$H/../lvgl_ui_recovered/src/uitzicht.pub
tekenen() {
  [ -n "$K" ] || { echo "Nog niet ondertekend. Bij het uitbrengen: bash maak-op-toon.sh $U --alleen-tekenen --sleutel sleutel.pem"; return 0; }
  pub=$(openssl pkey -in "$K" -pubout 2>/dev/null) || fout "de sleutel is niet te lezen"
  if [ $PROEF = 0 ]; then [ "$pub" = "$(openssl pkey -pubin -in "$ECHT" -pubout)" ] || fout "deze sleutel hoort niet bij uitzicht.pub; geen enkele Toon zou de uitgave aannemen"; fi
  openssl dgst -sha256 -verify <(echo "$pub") -signature "$U/versie.sig" "$U/versie.txt" >/dev/null || fout "versie.sig past niet bij versie.txt en deze sleutel"
  grep -qx "versiesom=$(som "$U/versie.txt")" "$U/pakket.txt" || fout "pakket.txt hoort niet bij deze versie.txt"
  openssl dgst -sha256 -sign "$K" -out "$U/pakket.sig" "$U/pakket.txt"; openssl dgst -sha256 -verify <(echo "$pub") -signature "$U/pakket.sig" "$U/pakket.txt" >/dev/null; echo "Ondertekend: pakket.sig"
}
[ $TEKEN = 0 ] || { [ -n "$K" ] || fout "geef --sleutel"; tekenen; exit 0; }
[ -d "$B1" ] && [ -d "$B2" ] || fout "geef --beeld1 en --beeld2 (de mappen wxart1 en wxart)"
V=$(sed -n 's/^versie=//p' "$U/versie.txt"); echo "Uitgave $V"
[ -n "$LAY" ] || LAY="tile=1,0,0,2,4,4,0,-1~tile=12,1,0,0,4,2,1,4~tile=12,1,4,0,4,2,1,5~tile=12,1,8,0,4,2,1,6~tile=12,1,0,2,6,2,1,7~tile=12,1,6,2,6,2,1,8~tile=12,2,0,0,5,3,1,21"
find "$U" -maxdepth 1 \( -name 'volledig-toon*' -o -name 'inhoud-toon*' -o -name 'pakket.*' -o -name toon-pwa.tgz -o -name freetoon-install.sh -o -name op-toon.sh \) -delete
T=$(mktemp -d); trap 'rm -rf "${T:?}"' EXIT
set_van() {                                      # bestandsnaam -> set. Dezelfde verdeling als beelden_van in kop.sh
  awk '{ s = "basis"; if (match($0, /^(l_|mask_)?(g|k|ro|tw|ut|dh|gr|ma|ei|ni|bo)?(winter|snow|spring|summer|autumn)(_.*)?\.jpg$/)) { n = $0; sub(/^(l_|mask_)/, "", n); sub(/(winter|snow|spring|summer|autumn).*/, "", n); s = m[n] } else if ($0 ~ /^(l_)?wiek_/) s = "dorp"; print s, $0 }
       BEGIN { m[""] = "dorp"; m["g"] = "amsterdam"; m["k"] = "kust"; m["ro"] = "rotterdam"; m["tw"] = "twente"; m["ut"] = "utrecht"; m["dh"] = "denhaag"; m["gr"] = "groningen"; m["ma"] = "maastricht"; m["ei"] = "eindhoven"; m["ni"] = "nijmegen"; m["bo"] = "bollen" }'
}
{ echo "pakket=1"; echo "versie=$V"; echo "versiesom=$(som "$U/versie.txt")"; [ -z "$TAG" ] || echo "tag=$TAG"; echo "layout=$LAY"; echo "dimlayout=$DIM"; } > "$T/pakket.txt"
for m in 1 2; do [ $m = 1 ] && B=$B1 || B=$B2; grep -q "^echt$m=" "$U/versie.txt" || fout "versie.txt kent geen programma voor Toon $m"
  ( cd "$B"; find . -maxdepth 1 -type f ! -name '*.png' -printf '%f\n' | LC_ALL=C sort ) > "$T/namen"; ! grep -vE '^[A-Za-z0-9_-][A-Za-z0-9._-]*$' "$T/namen" || fout "vreemde bestandsnaam in $B"
  grep -qx leven.bin "$T/namen" || fout "$B is niet compleet (leven.bin ontbreekt)"
  set_van < "$T/namen" > "$T/sets"; ( cd "$B"; xargs -d '\n' sha256sum -- < "$T/namen" ) | awk '{ print $1 }' > "$T/sommen"; ( cd "$B"; xargs -d '\n' stat -c %s -- < "$T/namen" ) > "$T/maten"
  paste -d' ' "$T/sommen" "$T/maten" "$T/sets" > "$T/inhoud"; gzip -9nc "$T/inhoud" > "$U/inhoud-toon$m.gz"
  { echo "inhoud$m=inhoud-toon$m.gz"; echo "inhoudsom$m=$(som "$U/inhoud-toon$m.gz")"; echo "set$m=programma||$(gzip -dc "$U/$(sed -n "s/^prog$m=//p" "$U/versie.txt")" | wc -c)|"; } >> "$T/pakket.txt"
  for s in basis $(awk '{ print $1 }' "$T/sets" | sort -u | grep -vx basis); do awk -v s="$s" '$1 == s { print $2 }' "$T/sets" > "$T/l"; [ -s "$T/l" ] || continue; f=volledig-toon$m-$s.tgz
    tar cf - --format=ustar --owner=0 --group=0 --numeric-owner --mtime=@0 --mode=644 -C "$B" -T "$T/l" | gzip -9n > "$U/$f"; echo "set$m=$s|$f|$(maat "$U/$f")|$(som "$U/$f")" >> "$T/pakket.txt"; done
  echo "Toon $m: $(wc -l < "$T/namen") beelden, $(du -cb "$U"/volledig-toon$m-*.tgz | awk 'END { printf "%.0f MB", $1 / 1048576 }')"; done
if [ $PWA = 1 ]; then P=$H/../pwa; [ "$(sed -n 's/^pwasom=//p' "$P/pwa.txt")" = "$(som "$P/toon-pwa.tgz")" ] || fout "pwa/toon-pwa.tgz past niet bij pwa/pwa.txt"; cp "$P/toon-pwa.tgz" "$U/"; { echo "pwa=toon-pwa.tgz"; grep '^pwa' "$P/pwa.txt"; } >> "$T/pakket.txt"; fi
FTS=05280950e21a78340853c13e55422f5eede22b7b1754ca45a94840daf2c3f008      # install.sh van FreeToon, tag 1.0.52
if [ "$(som "$H/../install.sh")" = $FTS ]; then cp "$H/../install.sh" "$U/freetoon-install.sh"; elif [ $PROEF = 0 ]; then fout "install.sh in deze map is niet het ongewijzigde script van FreeToon $FT"; fi
[ $PROEF = 0 ] || [ -z "${UZ_FREETOON:-}" ] || cp "$UZ_FREETOON" "$U/freetoon-install.sh"
{ echo "freetoon=$FT"; echo "freetoonscript=freetoon-install.sh"; echo "freetoonsom=$(som "$U/freetoon-install.sh")"; } >> "$T/pakket.txt"
if [ $PROEF = 1 ]; then [ -n "$K" ] || fout "--proef vraagt --sleutel"; openssl pkey -in "$K" -pubout > "$T/pub"; else openssl pkey -pubin -in "$ECHT" -pubout > "$T/pub"; fi
awk -v f="$T/pub" '/^-----BEGIN PUBLIC KEY-----/ { while ((getline l < f) > 0) print l; over = 1 } !over { print } /^-----END PUBLIC KEY-----/ { over = 0 }' "$H/op-toon.sh" > "$U/op-toon.sh"; chmod 755 "$U/op-toon.sh"; sh -n "$U/op-toon.sh"
echo "scriptsom=$(som "$U/op-toon.sh")" >> "$T/pakket.txt"
if grep -rlaE --include='*.txt' --include='*.sh' "${UZ_PRIVE:-PRIVATE KEY}" "$U" | grep .; then fout "persoonsgegevens"; fi
cp "$T/pakket.txt" "$U/pakket.txt"; tekenen; du -ch "$U"/volledig-* "$U"/inhoud-* "$U"/pakket.* "$U"/op-toon.sh "$U"/toon-pwa.tgz 2>/dev/null | tail -1
