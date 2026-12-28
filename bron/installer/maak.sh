#!/bin/bash
# maak.sh: een bestand van alles: kop.sh + tar met toon.sh, instellingen, beide programma's en beide beeldsets
J=${J:-$PWD}; P=$J/inst/pak; UIT=${1:-$J/inst/uitzicht-toon.sh}; rm -rf "$P"; mkdir -p "$P/toon1" "$P/toon2"
cp $J/dev/toonui "$P/toon2/toonui"; cp $J/ft/src/lvgl_ui_recovered/build-toon1/toonui-toon1 "$P/toon1/toonui"; cp -r $J/wxart "$P/toon2/wxart"; cp -r $J/wxart1 "$P/toon1/wxart"; cp $J/inst/toon.sh "$P/"; printf 'tile=1,0,0,2,4,4,0,-1\n' > "$P/toonui_layout.cfg"; cp ~/freetoon-weer/toonui_dim_layout.cfg ~/freetoon-weer/toonui_layout.cfg "$P/"; cp $J/ft/LICENSE "$P/LICENTIE-FreeToon.txt" 2>/dev/null || cp $J/ft/src/LICENSE "$P/LICENTIE-FreeToon.txt"; cp $J/fonts/OFL.txt "$P/LICENTIE-Outfit.txt"
rm -f "$P"/toon?/wxart/*.png; ( cd "$P"; for m in 1 2; do [ -s toon$m/toonui ] && [ -s toon$m/wxart/leven.bin ] || { echo "toon$m niet compleet"; exit 1; }; done ) || exit 1
if grep -rlaE --exclude=haltes.txt 'JOUW-EIGEN-GEGEVENS' "$P" | head -3 | grep .; then echo "PERSOONSGEGEVENS, gestopt"; exit 1; fi
[ -z "${UZ_LIJST:-}" ] || cp "$UZ_LIJST" "$P/versie.txt"
sed "s/@VERSIE@/versie ${UZ_NR:-proef} van $(date +%Y.%m.%d)/" $J/inst/kop.sh > "$UIT"; tar cf - --owner=0 --group=0 --sort=name -C "$P" . >> "$UIT"; chmod 755 "$UIT"; du -sh "$P/toon1" "$P/toon2"; ls -la "$UIT"
