#!/bin/bash
# pwa/maak.sh toon-op-afstand-vX.Y.Z.tgz SHA256: legt het uitgegeven bestand van github.com/iTzaRicoo/pwa ongewijzigd vast als pwa/toon-pwa.tgz,
# met versie, som en maten in pwa/pwa.txt. De SHA256 staat bij de uitgave in SHA256SUMS; klopt hij niet, dan gebeurt er niets.
set -euo pipefail
F=${1:?Geef het tgz van de uitgave}; S=${2:?Geef de sha256 uit SHA256SUMS}; P=$(cd "$(dirname "$0")" && pwd)
[ "$(sha256sum < "$F" | cut -d' ' -f1)" = "$S" ] || { echo "De som klopt niet."; exit 1; }
! tar tzf "$F" | grep -vE '^public/' || { echo "Er zit iets buiten public/ in."; exit 1; }
V=$(tar xzOf "$F" public/version.txt | tr -d ' \r\n'); HT=$(tar tzvf "$F" public/bin/tpwa-httpd-armv5 | awk '{ print $3 }'); [ -n "$V" ] && [ -n "$HT" ] && tar tzf "$F" public/install.sh > /dev/null
cp "$F" "$P/toon-pwa.tgz"; chmod 644 "$P/toon-pwa.tgz"
{ echo "# gemaakt door pwa/maak.sh; bron: github.com/iTzaRicoo/pwa/releases/tag/$V, ${F##*/} ongewijzigd"; echo "pwaversie=$V"; echo "pwasom=$S"; echo "pwamaat=$(stat -c %s "$F")"
  echo "pwakb=$(tar tzvf "$F" | awk '/^-/ { t += int($3 / 4096 + 1) * 4 } END { print t }')"; echo "pwahttpdkb=$((HT / 1024 + 4))"; } > "$P/pwa.txt"; cat "$P/pwa.txt"
. /dev/stdin <<T
$(grep '^pwa' "$P/pwa.txt")
T
printf '/* gemaakt door pwa/maak.sh */\n#define PWA_V "%s"\n#define PWA_KB %s\n' "$pwaversie" $((pwakb + pwahttpdkb)) > "$P/../lvgl_ui_recovered/src/pwa_versie.h"
