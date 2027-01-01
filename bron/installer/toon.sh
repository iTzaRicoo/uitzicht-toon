#!/bin/sh
# toon.sh: het deel dat op de Toon zelf draait. Wordt door uitzicht-toon.sh gestuurd en daarna opgeruimd.
#   toon.sh kijk              vertelt wat dit voor een Toon is
#   toon.sh zet  <map>        zet programma en beelden neer (met back-up), daarna de instellingen
#   toon.sh stel <map>        alleen de instellingen
#   toon.sh terug             de oorspronkelijke FreeToon terug
#   toon.sh pwa <map> [wil]   de telefoon-app Toon op Afstand, als hij past (met wil: ook als het krap wordt)
# UZ_DATA en UZ_PROEF zijn er om dit te kunnen testen zonder Toon.
umask 077                                        # hier kan de link van een agenda in staan
D=${UZ_DATA:-/mnt/data}; R=${UZ_RUN:-/var/volatile/tmp}; ARCH=${UZ_ARCH:-/etc/opkg/arch.conf}
zeg() { echo "$*"; }
fout() { echo "FOUT: $*"; exit 1; }
model() { if [ -f /etc/retoon-version ]; then echo retoon; elif [ -f "$ARCH" ] && ! grep -q nxt "$ARCH" 2>/dev/null; then echo 1; elif [ -f "$ARCH" ]; then echo 2; else echo onbekend; fi; }
vrij() { df -m "$D" 2>/dev/null | awk 'NR>1{f=$(NF-2)} END{print int(f)}'; }
herstart() { [ -n "$UZ_PROEF" ] && return 0; mkdir -p "$R"; touch "$R/toonui_restart"; killall toonui 2>/dev/null; return 0; }
sleutel() {                                      # sleutel <bestand> <naam> <waarde>: een regel vervangen of toevoegen
  [ -f "$1" ] || : > "$1"; r=$(($(grep -vc "^$2=" "$1") + 1))      # eerst een heel nieuw bestand, dan pas wisselen: een volle opslag kan je instellingen niet leegmaken
  K=$2 V=$3 awk 'BEGIN{k=ENVIRON["K"]; v=ENVIRON["V"]} BEGIN{n=0} { if (index($0, k "=") == 1) { if (!n) print k "=" v; n = 1 } else print } END { if (!n) print k "=" v }' "$1" > "$1.uz" 2>/dev/null; [ $(($(wc -l < "$1.uz"))) = $r ] && chmod 600 "$1.uz" && mv -f "$1.uz" "$1" && return 0; rm -f "$1.uz"
}
instellen() {
  m=$1; c=$D/toonui.cfg; [ -f "$c" ] || : > "$c"
  while IFS= read -r l; do case "$l" in agenda_erbij=*)     # erbij, niet in plaats van; tabs staan tussen de links
      nw=${l#*=}; oud=$(sed -n 's/^calendar_ics_url=//p' "$c" | head -n 1); case "$oud" in *"$nw"*) ;; '') sleutel "$c" calendar_ics_url "$nw" ;; *) sleutel "$c" calendar_ics_url "$oud	$nw" ;; esac ;; *=*) sleutel "$c" "${l%%=*}" "${l#*=}" ;; esac; done < "$m/toonui.zet"
  chmod 600 "$c"; p=$D/pano.cfg; [ ! -s "$m/pano.vol" ] || { cat "$m/pano.vol" > "$p"; return 0; }      # een kopie van een andere Toon: precies zo
  [ -f "$p" ] || : > "$p"         # alles waar je voor gekozen hebt vervangt het oude; je bushalte blijft
  awk -F= 'NR==FNR { weg[$1] = 1; if ($1 == "indeling") { weg["blok"] = 1; weg["kleineklok"] = 1 } next } !($1 in weg)' "$m/pano.zet" "$p" > "$p.uz"; grep -v '^wereld=$' "$m/pano.zet" >> "$p.uz"; mv -f "$p.uz" "$p"
}
extra_apps() {                                   # files, 112 en NL-Alert; mislukt er een, dan gaat de rest gewoon door
  s="$D/integrations-install.sh"; [ -f "$s" ] || return 0; pl=$(sed -n 's/^plaats=//p' "$1"); la=$(sed -n 's/^lat=//p' "$1"); lo=$(sed -n 's/^lon=//p' "$1")
  lijst=$(sed -n 's/^apps=//p' "$1"); for a in ${lijst:-verkeer p2000 nlalert}; do case "$a" in *[!a-z0-9_-]*) continue ;; esac
    if [ ! -d "$D/integrations/$a" ]; then [ "$(vrij)" -ge 3 ] || { zeg "Geen ruimte meer voor de app $a."; continue; }
      if sh "$s" install $a < /dev/null > /dev/null 2>&1 && [ -d "$D/integrations/$a" ]; then zeg "App $a staat erop."; else zeg "App $a ophalen lukte nu niet; dat kan later in de App-winkel."; continue; fi; fi
    case $a in p2000) [ -z "$pl" ] || printf 'city=%s\nsource=0\nnotify=0\n' "$pl" > "$D/integrations/p2000/p2000.conf" ;; nlalert) [ -z "$la" ] || printf 'lat=%s\nlon=%s\ndays=7\nfilter=1\n' "$la" "$lo" > "$D/integrations/nlalert/nlalert.conf" ;; esac; killall "freetoon-app-$a" "freetoon-app-$a.toon1" "freetoon-app-$a.toon2" 2>/dev/null; done; return 0
}
loopt() {                                        # draait het nieuwe programma, en blijft het draaien? Een oude Toon doet over het opstarten een minuut
  [ -n "$UZ_PROEF" ] && return ${UZ_STUK:-0}
  t=0; vast=0; oud=""; keer=0; sleep 5
  while [ $t -lt 300 ]; do
    p=""; for q in $(pidof toonui); do grep -q bootpick "/proc/$q/cmdline" 2>/dev/null || p=$q; done      # het keuzemenu van het opstarten telt niet mee
    if [ -n "$p" ] && [ "$p" = "$oud" ]; then vast=$((vast + 3)); [ $vast -ge 36 ] && return 0; else vast=0; [ -n "$p" ] && { oud=$p; keer=$((keer + 1)); [ $keer -gt 6 ] && return 1; }; fi
    sleep 3; t=$((t + 3)); done; return 1
}
bezet_slot() {                                   # hetzelfde slot als de Toon zelf gebruikt (uzbij.sh en de wachter): nooit twee tegelijk
  [ -z "${UZ_SLOT:-}" ] || return 0; s=$R/uz-bezig; if ! mkdir "$s" 2>/dev/null; then o=$(cat "$s/pid" 2>/dev/null)
    if [ -n "$o" ]; then tr '\0' ' ' < "/proc/$o/cmdline" 2>/dev/null | grep -q sh && return 1; else [ -n "$(find "$s" -maxdepth 0 -mmin +1 2>/dev/null)" ] || return 1; fi; rm -rf "${s:?}"; mkdir "$s" || return 1; fi; echo $$ > "$s/pid"; SLOT2=$s
}
wachter_weg() {                                  # FreeToon gekozen: niets zet Uitzicht nog vanzelf terug
  echo freetoon > "$D/uz_keuze"; [ ! -x "$D/inittab_edit.sh" ] || "$D/inittab_edit.sh" drop uzwa > /dev/null 2>&1; rm -f "${D:?}/uz-wacht.sh" "${D:?}/uzbij.sh" "${D:?}/toonui.uitzicht" "${D:?}/uitzicht-terug.sh" "${D:?}/uz_tag"; rm -rf "${D:?}/uz_bewaard"
}
slot() { bezet_slot || fout "de Toon is zelf al bezig (bijwerken of wisselen). Wacht tot dat klaar is"; trap '[ -z "${SLOT2:-}" ] || rm -rf "${SLOT2:?}"' EXIT; ! grep -q " $D/toonui " /proc/mounts 2>/dev/null || fout "de Toon laat nu een kwartier FreeToon zien. Wacht tot Uitzicht terug is"; }
is_uz() { grep -q '/mnt/data/wxart' "$1" 2>/dev/null; }
water_terug() {                                  # zette de Ketelpas warm water volgens de klok uit, dan gaat het weer aan: niemand blijft met koud water zitten
  z=$D/pano_ketelpas.cfg; [ -f "$z" ] && grep -q '^stand=0,[01],1$' "$z" || return 0; b=${UZ_BXT:-/qmf/bin/bxt}; [ -x "$b" ] || b=/HCBv2/bin/bxt; [ -x "$b" ] || return 0
  "$b" -d :happ_thermstat -s Thermostat -n SetDhwSettings -a dhwEnabled -v 1 > /dev/null 2>&1 & p=$!; i=0; while kill -0 $p 2>/dev/null && [ $i -lt 10 ]; do sleep 1; i=$((i+1)); done; kill $p 2>/dev/null || :
  sed 's/^stand=.*/stand=-1,0,-1/' "$z" > "$z.t" && mv -f "$z.t" "$z" || rm -f "$z.t"; return 0
}
weg_terug() {                                    # stuurde Uitzicht de Weg-stand (Zuinig stoken), dan komt je eigen temperatuur terug. Alleen als niemand hem intussen veranderde
  z=$D/pano_zuinig.cfg; [ -f "$z" ] || return 0; b=$(sed -n 's/^basis=\([0-9]*\),\([0-9]*\)$/\1/p' "$z" | head -n 1); o=$(sed -n 's/^basis=\([0-9]*\),\([0-9]*\)$/\2/p' "$z" | head -n 1); [ "${b:-0}" -ge 500 ] && [ "${b:-0}" -le 3000 ] && [ "${o:-0}" -ge 500 ] || return 0
  u=${UZ_THERM:-http://127.0.0.1}/happ_thermstat; n=$(curl -s -m 8 "$u?action=getStateValue&stateId=3" 2>/dev/null | sed -n 's/.*stateValue[^0-9]*\([0-9][0-9]*\).*/\1/p'); [ "$n" != "$o" ] || curl -s -m 8 "$u?action=updateStateValue&stateId=3&newValue=$b" > /dev/null 2>&1 || return 0
  sed 's/^basis=.*/basis=0,0/' "$z" > "$z.t" && mv -f "$z.t" "$z" || rm -f "$z.t"; return 0
}
terugzetten() {
  wachter_weg; weg_terug; water_terug
  cp -p "$D/toonui.origineel" "$D/toonui.uz" && chmod 755 "$D/toonui.uz" || return 1
  for f in toonui_layout.cfg toonui_dim_layout.cfg; do if [ -f "$D/$f.origineel" ]; then cp -p "$D/$f.origineel" "$D/$f"; elif [ -f "$D/toonui.origineel" ]; then rm -f "$D/$f"; fi; done
  mv -f "$D/toonui.uz" "$D/toonui"; for k in auto_update_enabled wx_background; do v=$(sed -n "s/^$k=//p" "$D/toonui.cfg.origineel" 2>/dev/null | head -n 1); sleutel "$D/toonui.cfg" $k "${v:-0}"; done; sync; herstart
}
pwa_erbij() {                                    # de telefoon-app, vaste versie; staat er al een gelijke of nieuwere, dan blijft die. Uitzicht staat hier los van
  m=$1; [ -s "$m/pwa.txt" ] && [ -s "$m/toon-pwa.tgz" ] || { zeg "De telefoon-app kwam niet over. Overgeslagen."; return 1; }; b=${TPWA_DATA:-$D/toon-pwa}; w() { sed -n "s/^$1=//p" "$m/pwa.txt" | head -n 1; }; nw=$(w pwaversie); nu=$(cat "$b/app/version.txt" 2>/dev/null)
  [ -z "$nu" ] || awk -v a="${nw#v}" -v b="${nu#v}" 'BEGIN { n = split(a, x, "."); m = split(b, y, "."); if (m > n) n = m; for (i = 1; i <= n; i++) { if (x[i]+0 > y[i]+0) exit 0; if (x[i]+0 < y[i]+0) exit 1 } exit 1 }' || { zeg "De telefoon-app $nu staat er al en blijft zoals hij is."; return 0; }
  n=$(w pwakb); busybox --list 2>/dev/null | grep -qx httpd || n=$((n + $(w pwahttpdkb))); if [ "$2" = wil ]; then r=1; elif [ "$(model)" = 1 ]; then r=1; else r=20; fi; n=$((n / 1024 + 1))
  [ "$(vrij)" -ge $((n + r)) ] || { zeg "De telefoon-app past niet: $((n + r)) MB nodig, $(vrij) MB vrij. Overgeslagen."; return 0; }
  [ "$(sha256sum "$m/toon-pwa.tgz" | cut -d' ' -f1)" = "$(w pwasom)" ] || { zeg "De telefoon-app kwam beschadigd over. Overgeslagen."; return 1; }
  mkdir -p "$m/uit" && gzip -dc "$m/toon-pwa.tgz" | ( umask 022; tar xf - -C "$m/uit" ) && ( umask 022; sh "$m/uit/public/install.sh" "$m/uit/public" ) > "$m/log" 2>&1 < /dev/null && { n=$(cat "$b/webname" 2>/dev/null | tr -cd 'A-Za-z0-9_-'); zeg "PWA_GELUKT ${n:-pwa}"; return 0; }
  grep -E 'FOUT|MISLUKT|mislukt|ontbreekt' "$m/log" | head -n 3; [ -n "$nu" ] || [ ! -f "$b/app/uninstall.sh" ] || sh "$b/app/uninstall.sh" > /dev/null 2>&1; zeg "De telefoon-app wilde niet op deze Toon. Uitzicht zelf staat goed."; return 1
}
case "$1" in
kijk)
  echo "MODEL=$(model)"; [ -x "$D/toonui" ] && [ -f "$D/toonui.cfg" ] && echo FREETOON=1 || echo FREETOON=0; echo "VRIJ=$(vrij)"; echo "BEELDMB=$(du -sm "$D/wxart" 2>/dev/null | awk '{print int($1)}')"; [ -f "$D/toonui.origineel" ] && echo EERDER=1 || echo EERDER=0
  w=""; for x in dorp: amsterdam:g kust:k rotterdam:ro twente:tw utrecht:ut denhaag:dh groningen:gr maastricht:ma eindhoven:ei nijmegen:ni bollen:bo; do p=${x#*:}; for s in winter summer snow; do if [ -f "$D/wxart/l_$p${s}_dagb.jpg" ] || [ -f "$D/wxart/$p${s}_dagb_w0.jpg" ]; then w="$w ${x%%:*}"; break; fi; done; done; echo "WERELDEN=${w# }"; [ -n "$w" ] && echo BEELDEN=1 || echo BEELDEN=0
  echo "PLAATS=$(sed -n 's/^weather_location=//p' "$D/toonui.cfg" 2>/dev/null | head -n 1)" ;;
zet)
  slot; m=$2; [ -s "$m/toonui" ] && [ -d "$m/wxart" ] && [ -s "$m/toonui.zet" ] && [ -s "$m/pano.zet" ] || fout "de zending is niet compleet"
  [ -x "$D/toonui" ] || fout "op deze Toon staat geen FreeToon"
  [ "$(model)" = "$(cat "$m/model")" ] || fout "deze zending is voor een andere Toon"
  ( cd "$m" && md5sum -c -s som.md5 ) || fout "onderweg beschadigd, probeer het nog eens"
  for f in toonui_layout.cfg toonui_dim_layout.cfg; do [ -f "$D/$f" ] && [ ! -f "$D/$f.origineel" ] && [ ! -f "$D/toonui.origineel" ] && cp -p "$D/$f" "$D/$f.origineel"; done
  [ -f "$D/toonui.cfg" ] && [ ! -f "$D/toonui.cfg.origineel" ] && cp -p "$D/toonui.cfg" "$D/toonui.cfg.origineel"
  [ -f "$D/toonui.origineel" ] && is_uz "$D/toonui" || { rm -f "$D/toonui.origineel"; cp -p "$D/toonui" "$D/toonui.origineel"; } || fout "back-up maken lukte niet"      # FreeToon intussen bijgewerkt: dan de nieuwe bewaren
  sync; zeg "De oude versie is bewaard."
  mkdir -p "$D/wxart"; mv -f "$m"/wxart/* "$D/wxart/" || fout "beelden neerzetten lukte niet"
  chown 0:0 "$m/toonui" 2>/dev/null; chmod 755 "$m/toonui"; mv -f "$m/toonui" "$D/toonui"; cp "$m/toonui_layout.cfg" "$m/toonui_dim_layout.cfg" "$D/"; rm -f "$D/toonui.good"; echo uitzicht > "$D/uz_keuze"; sync; [ ! -f "$m/versie.txt" ] || cp "$m/versie.txt" "$D/uz_nieuw.txt"; grep -q '^appweg=vertrek$' "$m/pano.zet" && [ -f "$D/wxart/haltes.txt" ] && rm -f "$D/wxart/haltes.txt"
  herstart; [ -n "$UZ_PROEF" ] || sleep 4; instellen "$m"; [ -f "$m/extra" ] && [ -z "$UZ_PROEF" ] && extra_apps "$m/extra"; [ ! -s "$m/eigen.tar" ] || { tar xf "$m/eigen.tar" -C "$D" && zeg "Eigen gegevens staan erop."; }; sync; herstart
  zeg "Het scherm start opnieuw. Even geduld, ik kijk of het goed gaat."
  if loopt; then rm -rf "$m"; zeg "GELUKT"; else zeg "Het nieuwe scherm bleef niet draaien. Ik zet de oude versie terug."; terugzetten; rm -rf "$m"; fout "teruggezet naar hoe het was"; fi ;;
stel)
  slot; m=$2; [ -s "$m/toonui.zet" ] && [ -s "$m/pano.zet" ] || fout "geen instellingen ontvangen"; [ -d "$m/wxart" ] && { mv -f "$m"/wxart/* "$D/wxart/" || fout "beelden neerzetten lukte niet"; }; instellen "$m"; rm -rf "$m"; sync; herstart; loopt || fout "het scherm start niet goed op"; zeg "GELUKT" ;;
terug)
  slot; [ -f "$D/toonui.origineel" ] || fout "er is geen oude versie bewaard"; terugzetten || fout "terugzetten lukte niet"; loopt || fout "het scherm start niet goed op"; rm -rf "$D/wxart"; sync; zeg "GELUKT" ;;
ruim)                                            # plaats maken: de beelden van genoemde werelden weg, nooit die van het dorp
  shift; [ "$1" != alles ] || { rm -f "$D"/wxart/*.jpg "$D"/wxart/*.bin "$D"/wxart/*.txt; sync; echo GELUKT; exit 0; }; for p in "$@"; do case "$p" in g|k|ro|tw|ut|dh|gr|ma|ei|ni) for s in winter snow spring summer autumn; do rm -f "$D/wxart/l_$p${s}_"*.jpg "$D/wxart/$p${s}_"*.jpg "$D/wxart/mask_$p$s.jpg"; done ;; esac; done; echo GELUKT ;;
pwa) slot; pwa_erbij "$2" "${3:-}"; r=$?; case "$2" in */uz-pwa) rm -rf "$2" ;; esac; exit $r ;;
*) echo "toon.sh kijk | zet <map> | stel <map> | terug"; exit 2 ;;
esac
