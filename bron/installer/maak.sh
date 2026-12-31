#!/bin/bash
# maak.sh: een bestand van alles: kop.sh + tar met toon.sh, instellingen, beide programma's en beide beeldsets
J=${J:-$PWD}; P=$J/inst/pak; UIT=${1:-$J/inst/uitzicht-toon.sh}; rm -rf "$P"; mkdir -p "$P/toon1" "$P/toon2"
cp $J/dev/toonui "$P/toon2/toonui"; cp $J/ft/src/lvgl_ui_recovered/build-toon1/toonui-toon1 "$P/toon1/toonui"; cp -rL $J/wxart "$P/toon2/wxart"; cp -rL $J/wxart1 "$P/toon1/wxart"; cp $J/inst/toon.sh "$P/"; printf 'tile=1,0,0,2,4,4,0,-1\n' > "$P/toonui_layout.cfg"; cp ~/freetoon-weer/toonui_dim_layout.cfg ~/freetoon-weer/toonui_layout.cfg "$P/"; cp $J/ft/LICENSE "$P/LICENTIE-FreeToon.txt" 2>/dev/null || cp $J/ft/src/LICENSE "$P/LICENTIE-FreeToon.txt"; cp $J/fonts/OFL.txt "$P/LICENTIE-Outfit.txt"
HIER=$(cd "$(dirname "$0")" && pwd); PW=${UZ_PWA:-$HIER/../pwa}; [ -s "$PW/toon-pwa.tgz" ] || { echo "de map pwa/ met toon-pwa.tgz ontbreekt (zet UZ_PWA)"; exit 1; }; mkdir -p "$P/pwa"; cp "$PW/toon-pwa.tgz" "$PW/pwa.txt" "$P/pwa/"
rm -f "$P"/toon?/wxart/*.png; ( cd "$P"; for m in 1 2; do [ -s toon$m/toonui ] && [ -s toon$m/wxart/leven.bin ] || { echo "toon$m niet compleet"; exit 1; }; done ) || exit 1
if grep -rlaE --exclude=haltes.txt "${UZ_PRIVE:-geen-lijst-opgegeven}" "$P" | head -3 | grep .; then echo "PERSOONSGEGEVENS, gestopt"; exit 1; fi
[ -z "${UZ_LIJST:-}" ] || cp "$UZ_LIJST" "$P/versie.txt"
NM=${UZ_NR:-proef}; case "$NM" in [1-4]|*[!0-9]*) ;; *) NM=0.$NM ;; esac; [ -z "${UZ_LIJST:-}" ] || ! grep -q "^naam=" "$UZ_LIJST" || NM=$(sed -n "s/^naam=//p" "$UZ_LIJST" | tr -cd "A-Za-z0-9.-")      # nummer 5 heet naar buiten 0.5
sed "s/@VERSIE@/versie $NM van $(date +%Y.%m.%d)/" $J/inst/kop.sh > "$UIT"; tar cf - --owner=0 --group=0 --sort=name -C "$P" . >> "$UIT"; chmod 755 "$UIT"; du -sh "$P/toon1" "$P/toon2"; ls -la "$UIT"
