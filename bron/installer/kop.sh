#!/usr/bin/env bash
# =====================================================================================================
#  Uitzicht voor Toon: een rustig, levend scherm op je Toon 1 of Toon 2, helemaal naar je eigen smaak.
#
#    bash uitzicht-toon.sh                         vragen beantwoorden en installeren
#    bash uitzicht-toon.sh 192.168.1.50            hetzelfde, het adres van de Toon is al bekend
#    bash uitzicht-toon.sh 192.168.1.50 --ja       in een keer, zonder vragen, met verstandige keuzes
#    bash uitzicht-toon.sh 192.168.1.50 --ja --plaats Borne --auto "Mustang Mach-E"
#                                                  idem, met woonplaats en de app voor een elektrische auto
#         ... --zonder formule,vertrek             laat deze apps helemaal weg (Formule 1, en Vertrek met de bushaltes)
#    bash uitzicht-toon.sh 192.168.1.50 --kopie 192.168.1.40
#                                                  in een keer een kopie: alles van de Toon op .40 komt ook op de Toon op .50
#    bash uitzicht-toon.sh --instellen             alleen je keuzes veranderen (bladeren in je oude antwoorden)
#    bash uitzicht-toon.sh --terug                 terug naar de gewone FreeToon
#    bash uitzicht-toon.sh --config mijn-toon.conf --ja    zonder vragen, met eerder bewaarde antwoorden
#         ... --pwa of --zonder-pwa                de telefoon-app Toon op Afstand er wel of niet bij; anders: als er ruimte genoeg is
#    bash uitzicht-toon.sh --uitpakken map         alleen uitpakken, niets installeren
#
#  Nodig: een Toon waar je met ssh op kunt (geroot) en een computer met Linux, macOS of Windows (WSL of Git Bash).
#  Gemaakt bovenop FreeToon van ToonzDev (MIT-licentie, https://github.com/ToonzDev/freetoon-lvgl).
#  Het root-wachtwoord is bij geroote Toons bijna altijd toon; dat wordt eerst vanzelf geprobeerd. Is het anders, dan vraagt
#  ssh erom, of zet TOON_WACHTWOORD=... voor de regel.
#  Er gaan geen gegevens naar anderen: je woonplaats wordt opgezocht bij Buienradar, zoals FreeToon zelf doet. De link van je
#  agenda gaat alleen naar je eigen Toon en wordt op deze computer niet bewaard.
# =====================================================================================================
set -u
VERSIE="@VERSIE@"; FT_VERSIE="1.0.52"
HIER=$(cd "$(dirname "$0")" && pwd); ZELF="$HIER/$(basename "$0")"
IP=""; CONF=""; JA=0; WAT=installeer; UITPAK=""; KOPIE=""; WPLAATS=""; WAUTO=""; WZONDER=""; START=""; GEENVRAAG=0; PWA=vanzelf
gebruik() { sed -n '3,27p' "$ZELF" | sed 's/^#//'; }
while [ $# -gt 0 ]; do case "$1" in
  --pwa) PWA=wil ;; --zonder-pwa) PWA=niet ;;
  --terug) WAT=terug ;; --instellen) WAT=instellen ;; --ja|-j) JA=1 ;; --geen-vragen) JA=1; GEENVRAAG=1 ;; --help|-h) gebruik; exit 0 ;; --versie) echo "$VERSIE"; exit 0 ;;
  --config) [ $# -gt 1 ] || { echo "Na --config hoort een bestand."; exit 2; }; CONF=$2; shift ;;
  --plaats) [ $# -gt 1 ] || { echo "Na --plaats hoort een woonplaats."; exit 2; }; WPLAATS=$2; shift ;;
  --zonder) [ $# -gt 1 ] || { echo "Na --zonder horen namen van apps, bijvoorbeeld formule,vertrek."; exit 2; }; WZONDER=$(printf '%s' "$2" | tr ',' ' '); shift ;;
  --auto) WAUTO="Elektrische auto"; if [ $# -gt 1 ]; then case "$2" in -*|[0-9]*.*.*.*) ;; *) WAUTO=$2; shift ;; esac; fi ;;
  --kopie) [ $# -gt 1 ] || { echo "Na --kopie hoort het adres van de Toon die je wilt kopieren."; exit 2; }; KOPIE=$2; JA=1; shift ;;
  --uitpakken) [ $# -gt 1 ] || { echo "Na --uitpakken hoort een map."; exit 2; }; WAT=uitpakken; UITPAK=$2; shift ;;
  -*) echo "Onbekende keuze: $1"; gebruik; exit 2 ;; *) IP=$1 ;; esac; shift; done

if [ -t 1 ]; then V=$'\033[1m'; Z=$'\033[2m'; G=$'\033[32m'; O=$'\033[33m'; RD=$'\033[31m'; N=$'\033[0m'; else V=; Z=; G=; O=; RD=; N=; fi
kop() { printf '\n%s%s%s\n' "$V" "$1" "$N"; }
goed() { printf '  %s✓%s %s\n' "$G" "$N" "$1"; }
let_op() { printf '  %s!%s %s\n' "$O" "$N" "$1"; }
stop() { printf '\n  %s✗ %s%s\n\n' "$RD" "$1" "$N" >&2; exit 1; }
WERK=$(mktemp -d "${TMPDIR:-/tmp}/uitzicht.XXXXXX") || exit 1
CM=""
opruimen() { local h; [ -n "$CM" ] && for h in "$IP" "$KOPIE"; do [ -n "$h" ] && ssh -o ControlPath="$CM" -O exit "root@$h" >/dev/null 2>&1; done; case "$WERK" in */uitzicht.*) rm -rf "$WERK" ;; esac; }
trap opruimen EXIT; trap 'echo; exit 130' INT TERM

# ---------- vragen ----------
lees() { local a; if [ $JA = 1 ]; then REPLY=""; return; fi; if ! IFS= read -r a; then echo; stop "De vragen zijn afgebroken."; fi; REPLY=$a; }
# vraag_keuze "vraag" standaard "keuze 1" "keuze 2" ...   -> REPLY is het nummer
vraag_keuze() {
  local q=$1 st=$2 i=1 k; shift 2; kop "$q"; for k in "$@"; do if [ "$i" = "$st" ]; then printf '  %s%2d%s  %s %s(nu)%s\n' "$V" "$i" "$N" "$k" "$Z" "$N"; else printf '  %2d  %s\n' "$i" "$k"; fi; i=$((i + 1)); done
  while :; do printf '  Jouw keuze [%s]: ' "$st"; lees; REPLY=${REPLY:-$st}; [ $JA = 1 ] && echo "$REPLY"; case "$REPLY" in ''|*[!0-9]*) ;; *) [ "$REPLY" -ge 1 ] 2>/dev/null && [ "$REPLY" -lt "$i" ] && return ;; esac; [ $JA = 1 ] && { REPLY=$st; return; }; echo "  Typ een nummer van 1 tot en met $((i - 1))."; done
}
vraag_jn() { local st=$2 h; [ "$st" = 1 ] && h="J/n" || h="j/N"; while :; do printf '  %s [%s]: ' "$1" "$h"; lees; [ $JA = 1 ] && echo; case "$REPLY" in '') REPLY=$st; return ;; [JjYy]*) REPLY=1; return ;; [Nn]*) REPLY=0; return ;; esac; echo "  Typ j of n."; done; }
vraag_tekst() { printf '  %s%s: ' "$1" "${2:+ [$2]}"; lees; REPLY=${REPLY:-$2}; [ $JA = 1 ] && echo "$REPLY"; return 0; }

# ---------- antwoorden, met verstandige beginwaarden ----------
PLAATS=""; PLAATS_ID=""; LAT=""; LON=""; UITZICHT=vanzelf; AGENDA=0; INDELING=1; REGELS="stroom lucht belangrijk"; DIER=kat; DORP=1; RUST=0; RUST_NA=60; NACHT=1; REGIO=0
TARIEF_STROOM=""; TARIEF_GAS=""; DYNAMISCH=0; P1=""; OTGW=""; KETEL=0; EXTRA=1; ZUINIG=0; APPS_UIT=""; UPDATES=0; AUTO=""; ZONDER=""
VELDEN="PLAATS PLAATS_ID LAT LON UITZICHT AGENDA KETEL EXTRA INDELING REGELS DIER DORP RUST RUST_NA NACHT REGIO TARIEF_STROOM TARIEF_GAS DYNAMISCH P1 OTGW ZUINIG APPS_UIT UPDATES AUTO ZONDER"
lees_conf() {                                    # bewust niet "source": een instelbestand mag geen opdrachten uitvoeren
  local l k v f; while IFS= read -r l || [ -n "$l" ]; do l=${l%$'\r'}; case "$l" in ''|\#*) continue ;; *=*) ;; *) continue ;; esac; k=${l%%=*}; v=${l#*=}; case "$v" in \"*\") v=${v#\"}; v=${v%\"} ;; esac
    case "$v" in *[\`\$\\\"]*) let_op "$k overgeslagen: vreemde tekens"; continue ;; esac
    for f in $VELDEN; do [ "$f" = "$k" ] && printf -v "$k" '%s' "$v"; done; [ "$k" = TOON ] && [ -z "$IP" ] && IP=$v; done < "$1"
}
schrijf_conf() { { echo "# Antwoorden voor uitzicht-toon.sh. Aanpassen mag; opnieuw gebruiken: bash uitzicht-toon.sh --config $(basename "$1")"; echo "TOON=\"$IP\""; for f in $VELDEN; do echo "$f=\"${!f}\""; done; } > "$1"; }
RK=(stroom lucht belangrijk kosten gas binnen vocht regen bus afval morgen aftellen nieuws zon nachtverbruik agenda ketel waterdruk voetbal auto status)
RN=("Stroom nu" "Frisse lucht (alleen Toon 2)" "Het belangrijkste van dit moment" "Kosten vandaag" "Gas vandaag" "Temperatuur binnen" "Vocht in huis" "Regen: droog tot hoe laat" "Bus of trein" "Afval" "Het weer van morgen" "Aftellen naar een feestdag" "Nieuws" "Zon op en onder" "Nachtverbruik: wat staat altijd aan" "Agenda: je volgende afspraak" "Ketel: vermogen, of aanvoer en retour" "Waterdruk van de ketel" "Voetbal: jouw club" "Je elektrische auto: hoe vol en hoe ver" "Status verbruik: kom je uit met je termijnbedrag")
AK=(vandaag weer radar agenda aftel vertrek boodschap timer herinner brief nieuws klus ballon reken eten verwarming ketel energie sluip kosten week klimaat slim onderhoud baby code wifi uitzicht voetbal formule routine beurt dier teken foto memory vier tafels score dobbel sterren rust woord buiten files ovstoring water pakket stroom slimplan budget vorigjaar isolatie kamers zonnepaneel dagboek kind telefoon status zuinig schimmel huischeck eenvoudig)
AN=("Vandaag" "Weer" "Buienradar" "Agenda" "Kalender" "Vertrek" "Boodschappen" "Timer" "Herinneringen" "Briefje" "Nieuws" "Klusjes" "Aftellen" "Rekenen" "Wat eten we?" "Verwarming" "Ketel" "Energie" "Sluipverbruik" "Wat kost het?" "Weekrapport" "Binnenklimaat" "Slim thuis" "Onderhoud" "Baby" "Weercode" "Gasten" "Uitzicht" "Voetbal" "Formule 1" "Ochtend en avond" "Wie is aan de beurt?" "Huisdier" "Tekenbord" "Foto's" "Memory" "Vier op een rij" "Tafels" "Scorebord" "Dobbelstenen" "Sterrenhemel" "Tot rust" "Woordklok" "Buiten" "Files" "OV-storingen" "Waterstanden" "Pakketjes" "Energiestroom" "Samen slim" "Maandbudget" "Vorig jaar" "Isolatierapport" "Kamers" "Zonnepanelen" "Dagboek" "Kinderen" "Telefoon" "Status verbruik" "Zuinig stoken" "Schimmelwacht" "Huischeck" "Eenvoudig scherm")
UK=(vanzelf elkedag dorp kust rotterdam twente utrecht denhaag groningen maastricht eindhoven nijmegen bollen amsterdam)
UN=("Vanzelf, passend bij je woonplaats" "Elke dag een ander" "Hollands dorp met een molen" "De kust met een vuurtoren" "Rotterdam: Euromast, Erasmusbrug en de koopgoot" "Twente: kasteel Twickel en Saksische boerderijen" "Utrecht: Domtoren en Oudegracht" "Den Haag: Hofvijver en Mauritshuis" "Groningen: Martinitoren en Hoge der A" "Maastricht: Sint Servaasbrug" "Eindhoven: Evoluon en Lichttoren" "Nijmegen en Arnhem: de Waalbrug" "Bollenstreek: tulpenvelden, poldermolen en ophaalbrug" "Amsterdam: de gracht")
noordholland() {                                 # Amsterdam is er alleen voor wie in Noord-Holland woont; dezelfde grens als in het programma
  [ -n "$LAT" ] && [ -n "$LON" ] || return 1; awk -v a="$LAT" -v o="$LON" 'BEGIN { n = split("52.31 4.40 52.60 4.55 52.97 4.66 53.22 4.65 53.22 4.98 52.98 4.98 52.93 5.11 52.80 5.13 52.77 5.32 52.66 5.33 52.62 5.10 52.50 5.12 52.44 5.16 52.37 5.07 52.34 5.10 52.315 5.25 52.27 5.265 52.258 5.245 52.20 5.215 52.185 5.13 52.185 5.05 52.24 5.045 52.29 5.01 52.285 4.93 52.24 4.87 52.225 4.80 52.245 4.71 52.24 4.66 52.205 4.57 52.225 4.55 52.29 4.605 52.312 4.595 52.312 4.50", p, " ") / 2; j = n; r = 0; for (i = 1; i <= n; i++) { y1 = p[i*2-1]; x1 = p[i*2]; y2 = p[j*2-1]; x2 = p[j*2]; if ((y1 > a) != (y2 > a) && o < (x2 - x1) * (a - y1) / (y2 - y1) + x1) r = !r; j = i } exit !r }'
}
IN=("Standaard: klok links, thermostaat rechts" "Gespiegeld: thermostaat links" "Thermostaat in het midden" "Vrij uitzicht: klok, datum en weer" "Alleen de klok")
getal() { case "$1" in ''|*[!0-9.]*|*.*.*|.|.*|*.) return 1 ;; esac; }
in_lijst() { local x=$1; shift; local y; for y in "$@"; do [ "$x" = "$y" ] && return 0; done; return 1; }
controleer() {                                   # onzin uit een instelbestand nooit naar de Toon
  AUTO=$(printf "%s" "$AUTO" | tr -cd "A-Za-z0-9 ._-" | cut -c1-39)
  local r n="" k; in_lijst "$UITZICHT" "${UK[@]}" || UITZICHT=vanzelf; [ "$UITZICHT" != amsterdam ] || [ -z "$LAT" ] || noordholland || UITZICHT=vanzelf; case "$INDELING" in [1-5]) ;; *) INDELING=1 ;; esac; in_lijst "$DIER" kat hond uil geen || DIER=geen
  case "$RUST" in 0|1|2|4) ;; *) RUST=0 ;; esac; case "$REGIO" in [0-3]) ;; *) REGIO=0 ;; esac; case "$RUST_NA" in ''|*[!0-9]*) RUST_NA=60 ;; esac; [ "$RUST_NA" -ge 10 ] && [ "$RUST_NA" -le 3600 ] || RUST_NA=60
  for k in AGENDA KETEL EXTRA DORP NACHT DYNAMISCH ZUINIG UPDATES; do case "${!k}" in 0|1) ;; *) printf -v "$k" 0 ;; esac; done
  k=0; for r in $REGELS; do in_lijst "$r" "${RK[@]}" && [ $k -lt 5 ] && { n="$n $r"; k=$((k + 1)); }; done; REGELS=${n# }; n=""; for r in $ZONDER; do in_lijst "$r" "${AK[@]}" && [ "$r" != uitzicht ] && n="$n $r"; done; ZONDER=${n# }; case " $ZONDER " in *" vertrek "*) n=""; for r in $REGELS; do [ "$r" = bus ] || n="$n $r"; done; REGELS=${n# } ;; esac; n=""; for r in $APPS_UIT; do in_lijst "$r" "${AK[@]}" && n="$n $r"; done; APPS_UIT=${n# }
  [ -z "$TARIEF_STROOM" ] || getal "$TARIEF_STROOM" || TARIEF_STROOM=""; [ -z "$TARIEF_GAS" ] || getal "$TARIEF_GAS" || TARIEF_GAS=""; case "$P1" in *[!0-9.]*) P1="" ;; esac; case "$OTGW" in *[!A-Za-z0-9.-]*) OTGW="" ;; esac; case "$PLAATS_ID" in *[!0-9]*) PLAATS_ID="" ;; esac
  case "$LAT$LON" in *[!0-9.-]*) LAT=""; LON="" ;; esac
}
zoek_plaats() {                                  # woonplaats -> nummer en plek op de kaart, zoals FreeToon het zelf ook doet
  local q uit; command -v curl >/dev/null 2>&1 || return 2; q=$(printf '%s' "$1" | sed "s/ /%20/g; s/'/%27/g"); uit=$(curl -fsS -m 12 "https://location.buienradar.nl/1.1/location/search?query=$q" 2>/dev/null) || return 2
  local nl=$'\n' knip='},{"id":' l re='^[^0-9]*([0-9]+),"name":"([^"]*)".*"countrycode":"(NL|BE)".*"location":\{"lat":([0-9.-]+),"lon":([0-9.-]+)\}'
  while IFS= read -r l; do [[ $l =~ $re ]] && { PLAATS_ID=${BASH_REMATCH[1]}; PLAATS=${BASH_REMATCH[2]}; LAT=${BASH_REMATCH[4]}; LON=${BASH_REMATCH[5]}; return 0; }; done <<< "${uit//"$knip"/$nl}"
  return 1
}
nummer_van() { local x=$1 i=1; shift; local y; for y in "$@"; do [ "$x" = "$y" ] && { echo $i; return; }; i=$((i + 1)); done; echo 1; }
lijstje() {                                      # twee kolommen met nummers
  local n=$# i=0 h; h=$(( (n + 1) / 2 )); local a=("$@"); while [ $i -lt $h ]; do if [ $((i + h)) -lt $n ]; then printf '  %2d  %-36s %2d  %s\n' $((i + 1)) "${a[$i]}" $((i + h + 1)) "${a[$((i + h))]}"; else printf '  %2d  %s\n' $((i + 1)) "${a[$i]}"; fi; i=$((i + 1)); done
}
vraag_alles() {
  local i r uit k m="$1"
  printf '\n%sEnter houdt steeds wat tussen haakjes staat. Alles is later op de Toon zelf te veranderen.%s\n' "$Z" "$N"
  kop "Waar staat je Toon? (voor het weer, de zon en de sterren)"
  while :; do local oud=$PLAATS; vraag_tekst "Woonplaats" "$PLAATS"; [ -z "$REPLY" ] && { let_op "Overgeslagen. Kiezen kan straks op de Toon: Mijn Toon, Woonplaats."; break; }; [ "$REPLY" = "$oud" ] && [ -n "$PLAATS_ID" ] && break
    zoek_plaats "$REPLY"; case $? in 0) goed "$PLAATS"; break ;; 2) PLAATS=""; PLAATS_ID=""; let_op "Opzoeken lukt nu niet (geen internet?). Kiezen kan straks op de Toon: Mijn Toon, Woonplaats."; break ;; esac; PLAATS=""; PLAATS_ID=""; let_op "Die plaats vind ik niet. Probeer een grotere plaats in de buurt, of druk op Enter om over te slaan."; [ $JA = 1 ] && break; done
  k=${#UK[@]}; noordholland || k=$((k - 1))
  vraag_keuze "Welk uitzicht wil je? Kies je Vanzelf, dan krijgt Rotterdam de Euromast en Enschede Twente." "$(nummer_van "$UITZICHT" "${UK[@]}")" "${UN[@]:0:$k}"; UITZICHT=${UK[$((REPLY - 1))]}
  kop "Hoe wil je het hoofdscherm ingedeeld hebben?"
  cat <<'T'

     1 Standaard          2 Gespiegeld         3 Midden             4 Vrij uitzicht      5 Alleen klok
    ┌────────────────┐   ┌────────────────┐   ┌────────────────┐   ┌────────────────┐   ┌────────────────┐
    │12:30 weer  ( ) │   │ ( )  weer 12:30│   │12:30 ( )  weer │   │12:30 weer      │   │12:30           │
    │datum      (21°)│   │(21°)     datum │   │datum(21°)      │   │datum           │   │datum           │
    │regels      ( ) │   │ ( )      regels│   │regels( )       │   │                │   │                │
    │~~~~daglijn~~~~~│   │~~~~daglijn~~~~~│   │~~~~daglijn~~~~~│   │~~~~daglijn~~~~~│   │                │
    └────────────────┘   └────────────────┘   └────────────────┘   └────────────────┘   └────────────────┘
T
  while :; do printf '\n  Jouw keuze [%s]: ' "$INDELING"; lees; REPLY=${REPLY:-$INDELING}; [ $JA = 1 ] && echo "$REPLY"; case "$REPLY" in [1-5]) INDELING=$REPLY; break ;; esac; [ $JA = 1 ] && break; echo "  Typ een nummer van 1 tot en met 5."; done
  printf '  %sSchuiven kan daarna met je vinger: houd je vinger op het landschap.%s\n' "$Z" "$N"
  if [ "$INDELING" -le 3 ]; then
    kop "Welke regels wil je onder de datum? Kies er hoogstens vijf, in jouw volgorde."; lijstje "${RN[@]}"; uit=""; for r in $REGELS; do uit="$uit $(nummer_van "$r" "${RK[@]}")"; done
    while :; do vraag_tekst "Nummers met een spatie ertussen" "${uit# }"; k=""; i=0; m=1; for r in $(printf '%s' "$REPLY" | tr ',' ' '); do case "$r" in ''|*[!0-9]*) m=0 ;; *) if [ "$r" -ge 1 ] && [ "$r" -le ${#RK[@]} ]; then k="$k ${RK[$((r - 1))]}"; i=$((i + 1)); else m=0; fi ;; esac; done; [ $m = 1 ] && [ $i -le 5 ] && { REGELS=${k# }; break; }; [ $JA = 1 ] && break; echo "  Hoogstens vijf nummers uit de lijst."; done; m=$1
  fi
  vraag_agenda
  kop "Je ketel op het hoofdscherm"; echo "  Met OpenTherm zie je aanvoer, retour en waterdruk. Anders laat de Toon via de gasmeter zien hoe hard de ketel brandt."; vraag_jn "Een blok met je ketel op het hoofdscherm?" $KETEL; KETEL=$REPLY
  if [ "$KETEL" = 1 ]; then vraag_tekst "Adres van een OpenTherm Gateway (OTGW), leeg als je die niet hebt" "$OTGW"; case "$REPLY" in *[!A-Za-z0-9.-]*) let_op "Dat is geen adres, overgeslagen." ;; *) OTGW=$REPLY ;; esac; fi
  local kz; kz=(kat hond uil geen); vraag_keuze "Wil je een huisdier op je scherm? Het vertelt je wat je nu moet weten." "$(nummer_van "$DIER" "${kz[@]}")" "Kat" "Hond" "Uil" "Geen dier"; DIER=${kz[$((REPLY - 1))]}
  kop "Leven in het uitzicht"; vraag_jn "Fietsers, wandelaars en boten laten langskomen?" $DORP; DORP=$REPLY
  kz=(0 4 1 2); vraag_keuze "Wat staat er op het scherm als niemand kijkt?" "$(nummer_van "$RUST" "${kz[@]}")" "Het uitzicht met een grote klok" "Wijzerklok" "Woordklok" "Sterrenhemel"; RUST=${kz[$((REPLY - 1))]}
  while :; do vraag_tekst "Na hoeveel seconden rust" "$RUST_NA"; case "$REPLY" in ''|*[!0-9]*) ;; *) [ "$REPLY" -ge 10 ] && [ "$REPLY" -le 3600 ] && { RUST_NA=$REPLY; break; } ;; esac; [ $JA = 1 ] && break; echo "  Tussen 10 en 3600."; done
  vraag_jn "Helemaal zwart als de thermostaat op Slapen of Weg staat?" $NACHT; NACHT=$REPLY
  vraag_keuze "Schoolvakanties van welke regio?" $((REGIO + 1)) "Zelf bepalen uit de woonplaats" "Noord" "Midden" "Zuid"; REGIO=$((REPLY - 1))
  kop "Energie (mag je overslaan)"; vraag_jn "Heb je een dynamisch stroomcontract?" $DYNAMISCH; DYNAMISCH=$REPLY
  if [ "$DYNAMISCH" = 0 ]; then vraag_tekst "Stroomprijs in euro per kWh, bijvoorbeeld 0,28" "$TARIEF_STROOM"; r=$(printf '%s' "$REPLY" | tr ',' '.'); if [ -z "$r" ] || getal "$r"; then TARIEF_STROOM=$r; else let_op "Dat is geen bedrag, overgeslagen."; fi; fi
  vraag_tekst "Gasprijs in euro per m3, bijvoorbeeld 1,30" "$TARIEF_GAS"; r=$(printf '%s' "$REPLY" | tr ',' '.'); if [ -z "$r" ] || getal "$r"; then TARIEF_GAS=$r; else let_op "Dat is geen bedrag, overgeslagen."; fi
  vraag_tekst "Adres van een HomeWizard P1-meter, leeg als de Toon zelf meet" "$P1"; case "$REPLY" in *[!0-9.]*) let_op "Dat is geen adres, overgeslagen." ;; *) P1=$REPLY ;; esac
  kop "Rondom je huis"; echo "  Files, 112-meldingen uit je woonplaats en NL-Alert op de tweede pagina. De Toon haalt deze drie apps op bij FreeToon."; vraag_jn "Deze apps erbij zetten?" $EXTRA; EXTRA=$REPLY
  kop "Apps"; vraag_jn "Wil je apps verbergen die je niet gebruikt?" "$([ -n "$APPS_UIT" ] && echo 1 || echo 0)"
  if [ "$REPLY" = 1 ]; then lijstje "${AN[@]}"; uit=""; for r in $APPS_UIT; do uit="$uit $(nummer_van "$r" "${AK[@]}")"; done; vraag_tekst "Nummers die weg mogen" "${uit# }"; k=""; for r in $(printf '%s' "$REPLY" | tr ',' ' '); do case "$r" in ''|*[!0-9]*) ;; *) [ "$r" -ge 1 ] && [ "$r" -le ${#AK[@]} ] && k="$k ${AK[$((r - 1))]}" ;; esac; done; APPS_UIT=${k# }; else APPS_UIT=""; fi
  kop "Elektrische auto"; vraag_jn "Heb je een elektrische auto?" "$([ -n "$AUTO" ] && echo 1 || echo 0)"; if [ "$REPLY" = 1 ]; then vraag_tekst "Hoe heet hij" "${AUTO:-Elektrische auto}"; AUTO=$REPLY; echo "  Een Ford koppel je straks op de Toon, in de app Auto."; else AUTO=""; fi
  if [ "$m" = 2 ]; then kop "Tekenen"; vraag_jn "Zuinig tekenen? Het water staat dan stil en de Toon heeft minder werk" $ZUINIG; ZUINIG=$REPLY; fi
}
# ---------- agenda: de link is een sleutel, dus hij komt nooit in mijn-toon.conf en nergens in beeld ----------
AGENDALINK=""
open_pagina() { local p; for p in open xdg-open wslview; do command -v $p >/dev/null 2>&1 && { "$p" "$1" >/dev/null 2>&1 & return 0; }; done; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) cmd //c start "" "$1" >/dev/null 2>&1; return 0 ;; esac; return 1; }
keur_link() {                                    # klopt de geplakte link? zo niet: wat heeft iemand waarschijnlijk gekopieerd?
  local u=$1 b n; case "$u" in webcal://*) u="https://${u#webcal://}" ;; esac
  case "$u" in *@*) case "$u" in *://*) ;; *) let_op "Dat is een e-mailadres. Je hebt het geheime adres uit stap 3 nodig."; return 1 ;; esac ;; esac
  case "$u" in https://*) ;; *) let_op "Dat is geen link. Hij begint met https."; return 1 ;; esac
  case "$u" in *[!A-Za-z0-9:/?\&=._%+@~#-]*) let_op "In de link staat een vreemd teken. Kopieer hem nog een keer."; return 1 ;; esac
  case "$u" in *calendar.google.*/calendar/u/*|*calendar.google.*/r/*) let_op "Dat is het adres van de pagina zelf. Je hebt het adres nodig dat OP die pagina staat, bij Geheim adres in iCal-indeling."; return 1 ;; *calendar.google.*embed*|*calendar.google.*cid=*) let_op "Dat is de link om te delen. Je hebt Geheim adres in iCal-indeling nodig, iets lager op de pagina."; return 1 ;; esac
  command -v curl >/dev/null 2>&1 || { AGENDALINK=$u; return 0; }
  b=$(printf 'url = "%s"\n' "$u" | curl -fsSL -m 40 -K - 2>/dev/null | tr -d '\000'); case "$b" in *BEGIN:VCALENDAR*) ;; *) case "$u" in */public/*) let_op "Dat is het openbare adres, en je agenda is niet openbaar. Neem het adres eronder: Geheim adres in iCal-indeling." ;; *) let_op "Achter deze link vind ik geen agenda. Is hij helemaal gekopieerd?" ;; esac; return 1 ;; esac
  n=$(printf '%s\n' "$b" | grep -c '^BEGIN:VEVENT'); goed "Gelukt: $n afspraken gevonden"; AGENDALINK=$u
}
vraag_agenda() {
  kop "Je agenda op de Toon (Google, iPhone of Outlook)"; vraag_jn "Je afspraken op het hoofdscherm zetten?" $AGENDA; AGENDA=$REPLY; [ "$AGENDA" = 1 ] || return 0; [ $JA = 1 ] && return 0
  vraag_keuze "Wanneer wil je hem koppelen?" 2 "Nu, ik help je stap voor stap" "Straks op de Toon: scan een code met je telefoon en volg de plaatjes"; [ "$REPLY" = 1 ] || { goed "Prima. Tik straks op de Toon op Agenda, dan wijst hij je de weg."; return 0; }
  cat <<'T'

  Google Agenda, op deze computer:
    1. Er gaat zo een pagina open: de instellingen van Google Agenda.
    2. Klik links op je eigen naam, en daarna op "Agenda integreren".
    3. Zoek "Geheim adres in iCal-indeling" en klik op het kopieer-teken ernaast.
    4. Kom terug naar dit venster en plak hem (rechtermuisknop, Plakken).

  iPhone: app Agenda, Agenda's, de (i) achter je agenda, Openbare agenda aan, Deel koppeling.
  Outlook: Instellingen, Gedeelde agenda's, Een agenda publiceren, de link bij ICS.
T
  vraag_jn "Zal ik de pagina van Google openen?" 1; [ "$REPLY" = 1 ] && { open_pagina "https://calendar.google.com/calendar/u/0/r/settings" || echo "  Open zelf in je browser: https://calendar.google.com/calendar/u/0/r/settings"; }
  while :; do printf '\n  Plak de link, of druk op Enter om dit later te doen: '; lees; REPLY=$(printf '%s' "$REPLY" | tr -d ' \r\t'); [ -z "$REPLY" ] && { goed "Dat kan straks ook op de Toon, bij Agenda."; return 0; }; keur_link "$REPLY" && { REPLY=""; return 0; }; done
}
toon_keuzes() {
  local r n="" i=0; kop "Dit wordt het"; printf '  %-14s %s\n' "Woonplaats" "${PLAATS:-later op de Toon}" "Uitzicht" "${UN[$(( $(nummer_van "$UITZICHT" "${UK[@]}") - 1 ))]}" "Indeling" "${IN[$((INDELING - 1))]}"
  for r in $REGELS; do n="$n, ${RN[$(( $(nummer_van "$r" "${RK[@]}") - 1 ))]}"; done; [ "$INDELING" -le 3 ] && printf '  %-14s %s\n' "Regels" "${n#, }"; printf '  %-14s %s\n' "Huisdier" "$DIER" "Auto" "${AUTO:-nee}" "Agenda" "$([ "$AGENDA" = 0 ] && echo nee || { [ -n "$AGENDALINK" ] && echo "gekoppeld" || echo "op het hoofdscherm"; })" "Ketelblok" "$([ "$KETEL" = 1 ] && echo ja || echo nee)" "Mensen, boten" "$([ "$DORP" = 1 ] && echo ja || echo nee)"
  [ -n "$APPS_UIT" ] && printf '  %-14s %s\n' "Verborgen" "$APPS_UIT"; [ -n "$ZONDER" ] && printf '  %-14s %s\n' "Weggelaten" "$ZONDER"; return 0
}
maak_zet() {                                     # de antwoorden in de taal van de Toon
  local m=$1 r; {
    [ -n "$PLAATS_ID" ] && { echo "weather_location=$PLAATS"; echo "weather_location_id=$PLAATS_ID"; echo "weather_lat=$LAT"; echo "weather_lon=$LON"; }
    echo wx_background=1; echo weather_anim_enabled=1; echo anim_enabled=1; echo auto_dim_enabled=1; echo "auto_dim_seconds=$RUST_NA"; echo "dim_sleep_away_black=$NACHT"; echo "auto_update_enabled=$UPDATES"
    [ "$DYNAMISCH" = 1 ] && echo dyn_elec=1; [ "$DYNAMISCH" = 0 ] && [ -n "$TARIEF_STROOM" ] && { echo dyn_elec=0; echo "rate_elec_kwh=$TARIEF_STROOM"; }; [ -n "$TARIEF_GAS" ] && echo "rate_gas_m3=$TARIEF_GAS"; [ -n "$P1" ] && { echo enable_p1_elec=1; echo "p1_elec_host=$P1"; echo energy_source=1; }; [ -n "$OTGW" ] && echo "otgw_host=$OTGW"
    [ -n "$AGENDALINK" ] && echo "agenda_erbij=$AGENDALINK"
  } > "$m/toonui.zet"; chmod 600 "$m/toonui.zet"
  if [ "$wat" = zet ] && [ "$EXTRA" = 1 ]; then { echo "plaats=$PLAATS"; echo "lat=$LAT"; echo "lon=$LON"; } > "$m/extra"; fi
  { echo "uitzicht=$UITZICHT"; echo wereld=; echo "dim=$RUST"; echo "regio=$REGIO"; echo "dorp=$DORP"; echo "zuinig=$ZUINIG"; echo "dier=$([ "$DIER" = geen ] && echo kat || echo "$DIER")"; echo "indeling=$INDELING"
    [ -z "$START" ] || echo "start=$START"
    if [ -n "$AUTO" ]; then echo auto=1; echo "autonaam=$AUTO"; else echo auto=0; fi
    [ "$DIER" = geen ] && echo "dieraan=0" || echo "dieraan=1"; echo "agendaaan=$AGENDA"; echo "ketelaan=$KETEL"; if [ -n "$REGELS" ]; then for r in $REGELS; do echo "regel=$r"; done; else echo regel=leeg; fi; if [ -n "$APPS_UIT" ]; then for r in $APPS_UIT; do echo "appuit=$r"; done; else echo appuit=geen; fi; if [ -n "$ZONDER" ]; then for r in $ZONDER; do echo "appweg=$r"; done; else echo appweg=geen; fi; } > "$m/pano.zet"
}

# ---------- verbinding ----------
SSHO=()
ssh_klaar() {
  command -v ssh >/dev/null 2>&1 || stop "Het programma ssh ontbreekt op deze computer."
  SSHO=(-o StrictHostKeyChecking=accept-new -o ConnectTimeout=10 -o ServerAliveInterval=15); local k
  for k in HostKeyAlgorithms=+ssh-rsa PubkeyAcceptedAlgorithms=+ssh-rsa PubkeyAcceptedKeyTypes=+ssh-rsa KexAlgorithms=+diffie-hellman-group14-sha1,diffie-hellman-group1-sha1 Ciphers=+aes128-cbc,3des-cbc MACs=+hmac-sha1; do ssh -G -o "$k" localhost >/dev/null 2>&1 && SSHO+=(-o "$k"); done      # oude Toons kennen alleen oude sleutels
  case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) let_op "Op Windows vraagt ssh het wachtwoord een paar keer." ;; *) CM="$WERK/s-%h"; SSHO+=(-o ControlMaster=auto -o "ControlPath=$CM" -o ControlPersist=600) ;; esac
}
op_toon() { ssh "${SSHO[@]}" "root@$IP" "$@"; }
op_bron() { ssh "${SSHO[@]}" "root@$KOPIE" "$@"; }
adres_ok() { case "$1" in ''|-*|*[!A-Za-z0-9.-]*) return 1 ;; esac; }
sleutelbos() {                                   # sleutelbos <adres>: past het gewone wachtwoord (of TOON_WACHTWOORD), dan vraagt ssh nergens om
  printf '#!/bin/sh\nprintf "%%s\\n" "${TOON_WACHTWOORD:-toon}"\n' > "$WERK/w.sh"; chmod 700 "$WERK/w.sh"; export TOON_WACHTWOORD="${TOON_WACHTWOORD:-toon}"
  if SSH_ASKPASS="$WERK/w.sh" SSH_ASKPASS_REQUIRE=force DISPLAY="${DISPLAY:-:0}" ssh "${SSHO[@]}" -o NumberOfPasswordPrompts=1 "root@$1" true < /dev/null > /dev/null 2>&1; then
    export SSH_ASKPASS="$WERK/w.sh" SSH_ASKPASS_REQUIRE=force DISPLAY="${DISPLAY:-:0}"; return 0; fi
  unset SSH_ASKPASS SSH_ASKPASS_REQUIRE; printf '  %sHet wachtwoord van %s is niet het gebruikelijke. ssh vraagt er zo om.%s\n' "$Z" "$1" "$N"; return 1
}
# ---------- alles van een andere Toon meenemen: inrichting, winkel-apps, woonplaats, agenda, briefjes, tekeningen en foto's ----------
# Niet mee: wat bij dat ene apparaat hoort (aanraakscherm, ketelaansluiting, stand van de thermostaat, metingen) en sleutels waar maar een Toon tegelijk mee kan (inlog, pincode, Telegram, MQTT).
haal_kopie() {
  local k v l; adres_ok "$KOPIE" || stop "$KOPIE is geen geldig adres."; kop "Kopie maken van de Toon op $KOPIE"; sleutelbos "$KOPIE"; mkdir -p "$WERK/kopie"
  [ "$(op_bron 'sh -s kijk' < "$WERK/in/toon.sh" | sed -n 's/^FREETOON=//p')" = 1 ] || stop "Geen verbinding met $KOPIE, of daar staat geen FreeToon."
  op_bron 'cat /mnt/data/toonui.cfg' > "$WERK/kopie/alles.cfg" && [ -s "$WERK/kopie/alles.cfg" ] || stop "De instellingen van $KOPIE zijn niet te lezen."
  op_bron 'cat /mnt/data/pano.cfg 2>/dev/null' > "$WERK/kopie/pano.vol"; [ -s "$WERK/kopie/pano.vol" ] || stop "Op $KOPIE staat Uitzicht nog niet. Kopieer van een Toon waar het al op staat."
  op_bron 'cat /mnt/data/toonui_layout.cfg 2>/dev/null' > "$WERK/kopie/toonui_layout.cfg"; op_bron 'cat /mnt/data/toonui_dim_layout.cfg 2>/dev/null' > "$WERK/kopie/toonui_dim_layout.cfg"
  APPS=$(op_bron 'ls /mnt/data/integrations 2>/dev/null' | tr -cd 'a-z0-9_\n-' | tr '\n' ' ')
  op_bron 'cd /mnt/data && L=""; for f in pano_note.txt pano_rem.txt pano_dagen.txt pano_boodschap.txt pano_klus.txt pano_eten.txt fotos tekening integrations/*/*.conf; do [ -e "$f" ] && L="$L $f"; done; [ -z "$L" ] || tar cf - $L' > "$WERK/kopie/eigen.tar" 2>/dev/null
  grep -vE '^(touch_|boost_|holiday_|pin_|pwa_login_|vnc_|boiler_|ot_bridge|otgw_|client_mode|master_|energy_|enable_p1_|src_|p1_|toonwater_|water_|nilm_|update_|auto_update_enabled|boot_picker|enable_zwave|hw_|telegram_|mqtt_)|^[^=]*=$' "$WERK/kopie/alles.cfg" | grep -E '^[a-z0-9_]+=' > "$WERK/kopie/toonui.zet"
  v() { sed -n "s/^$1=//p" "$WERK/kopie/alles.cfg" | head -n 1; }
  [ "$(v enable_p1_elec)" = 1 ] && [ -n "$(v p1_elec_host)" ] && grep -E '^(enable_p1_elec|p1_elec_host|energy_source|src_power|src_elec|src_gas)=' "$WERK/kopie/alles.cfg" >> "$WERK/kopie/toonui.zet"      # een meter in het netwerk werkt voor elke Toon
  PLAATS=$(v weather_location); PLAATS_ID=$(v weather_location_id); LAT=$(v weather_lat); LON=$(v weather_lon); UITZICHT=$(sed -n 's/^uitzicht=//p' "$WERK/kopie/pano.vol" | head -n 1); RUST_NA=$(v auto_dim_seconds); rm -f "$WERK/kopie/alles.cfg"
  goed "Instellingen en indeling"; [ -z "$APPS" ] || goed "Winkel-apps: $APPS"; [ ! -s "$WERK/kopie/eigen.tar" ] || goed "Eigen gegevens"
}
verbind() {
  kop "Verbinden met de Toon"
  if [ -z "$IP" ]; then [ $JA = 1 ] && stop "Geef het adres van de Toon mee, bijvoorbeeld: bash uitzicht-toon.sh 192.168.1.50"; echo "  Het adres staat op de Toon bij Instellingen, Internet. Het lijkt op 192.168.1.50."; while :; do vraag_tekst "Adres van de Toon" ""; IP=$REPLY; case "$IP" in ''|-*|*[!A-Za-z0-9.-]*) echo "  Dat is geen adres." ;; *) break ;; esac; done; fi
  case "$IP" in -*|*[!A-Za-z0-9.-]*) stop "$IP is geen geldig adres." ;; esac
  sleutelbos "$IP"
  KIJK=$(op_toon 'sh -s kijk' < "$WERK/in/toon.sh") || stop "Geen verbinding met $IP. Klopt het adres, en is de Toon geroot?"
  MODEL=$(printf '%s\n' "$KIJK" | sed -n 's/^MODEL=//p'); FREETOON=$(printf '%s\n' "$KIJK" | sed -n 's/^FREETOON=//p'); VRIJ=$(printf '%s\n' "$KIJK" | sed -n 's/^VRIJ=//p'); EERDER=$(printf '%s\n' "$KIJK" | sed -n 's/^EERDER=//p'); BEELDEN=$(printf '%s\n' "$KIJK" | sed -n 's/^BEELDEN=//p'); BEELDMB=$(printf '%s\n' "$KIJK" | sed -n 's/^BEELDMB=//p'); BEELDMB=${BEELDMB:-0}; ECHTVRIJ=$VRIJ; OUDEPLAATS=$(printf '%s\n' "$KIJK" | sed -n 's/^PLAATS=//p')
  WERELDEN=$(printf '%s\n' "$KIJK" | sed -n 's/^WERELDEN=//p')
  case "$MODEL" in 1|2) goed "Verbonden met een Toon $MODEL" ;; retoon) stop "Deze Toon draait ReToon. Dat wordt nog niet ondersteund." ;; *) stop "Dit apparaat lijkt geen Toon." ;; esac
}
freetoon_erbij() {
  [ "$FREETOON" = 1 ] && return 0; let_op "Op deze Toon staat FreeToon nog niet. Uitzicht is daar bovenop gebouwd."; echo "  FreeToon vervangt het Eneco-scherm; je kunt bij het opstarten altijd terug naar het oude."; vraag_jn "FreeToon $FT_VERSIE nu eerst installeren, met het officiële script van de makers?" 1; [ "$REPLY" = 1 ] || stop "Installeer eerst FreeToon en start dit script daarna opnieuw."
  command -v curl >/dev/null 2>&1 || stop "Daarvoor is curl nodig op deze computer."; curl -fsSL -m 60 -o "$WERK/freetoon.sh" "https://raw.githubusercontent.com/ToonzDev/freetoon-lvgl/$FT_VERSIE/install.sh" && [ "$(wc -c < "$WERK/freetoon.sh")" -gt 20000 ] || stop "Het script van FreeToon was niet op te halen."
  echo "  De Toon haalt FreeToon nu zelf op en zet het neer. Dat duurt een paar minuten."      # op de Toon zelf: dan is er op deze computer niets extra's nodig
  op_toon "cat > /var/volatile/tmp/ft_install.sh && FREETOON_TAG=$FT_VERSIE sh /var/volatile/tmp/ft_install.sh --download < /dev/null; r=\$?; rm -f /var/volatile/tmp/ft_install.sh; [ \$r = 0 ] && [ -x /mnt/data/toonui ] && echo FT_GELUKT" < "$WERK/freetoon.sh" 2>&1 | tee "$WERK/ft.log" | sed -n 's/^@@STEP /    stap /p; s/^@@FAIL /    mislukt: /p'
  grep -q FT_GELUKT "$WERK/ft.log" || { tail -n 6 "$WERK/ft.log"; stop "FreeToon installeren lukte niet. Aan Uitzicht is nog niets gedaan."; }
  goed "FreeToon staat erop"; KIJK=$(op_toon 'sh -s kijk' < "$WERK/in/toon.sh"); VRIJ=$(printf '%s\n' "$KIJK" | sed -n 's/^VRIJ=//p'); ECHTVRIJ=$VRIJ; OUDEPLAATS=$(printf '%s\n' "$KIJK" | sed -n 's/^PLAATS=//p')
}
# ---------- welke beelden gaan mee? Alles als het past; op een volle of oude Toon eerst jouw uitzicht en dat van je streek ----------
voorvoegsel() { case "$1" in dorp) echo - ;; amsterdam) echo g ;; kust) echo k ;; rotterdam) echo ro ;; twente) echo tw ;; utrecht) echo ut ;; denhaag) echo dh ;; groningen) echo gr ;; maastricht) echo ma ;; eindhoven) echo ei ;; nijmegen) echo ni ;; bollen) echo bo ;; esac; }
streek() {                                       # hetzelfde lijstje als in het programma
  [ -n "$LAT" ] && [ -n "$LON" ] || { echo dorp; return; }
  if noordholland; then awk -v a="$LAT" -v o="$LON" 'BEGIN { n = split("53.07 4.80 15 52.96 4.76 6 52.37 4.52 5 52.62 4.62 4 52.67 4.64 3 52.80 4.68 5 52.46 4.58 3", t, " "); r = "amsterdam"; for (i = 1; i < n; i += 3) { x = (o - t[i+1]) * 68; y = (a - t[i]) * 111.2; if (sqrt(x*x + y*y) < t[i+2]) r = "kust" } if (r == "amsterdam") { n = split("52.86 4.83 9 52.73 4.93 7", t, " "); for (i = 1; i < n; i += 3) { x = (o - t[i+1]) * 68; y = (a - t[i]) * 111.2; if (sqrt(x*x + y*y) < t[i+2]) r = "bollen" } } print r }'; return; fi
  awk -v a="$LAT" -v o="$LON" 'BEGIN { n = split("51.92 4.48 30 rotterdam 52.08 4.31 28 denhaag 52.09 5.12 27 utrecht 52.29 6.75 27 twente 53.22 6.57 22 groningen 53.32 6.86 24 groningen 53.12 7.03 17 groningen 50.87 5.80 36 maastricht 51.20 5.98 18 maastricht 51.38 6.15 15 maastricht 51.44 5.48 26 eindhoven 51.69 5.30 14 eindhoven 51.57 5.07 17 eindhoven 51.58 4.78 15 eindhoven 51.84 5.86 21 nijmegen 51.98 5.91 19 nijmegen 51.50 3.61 34 kust 51.67 3.92 15 kust 52.24 4.43 7 kust 53.42 5.40 27 kust 53.46 6.05 20 kust 52.257 4.557 9 bollen 52.30 4.58 6 bollen 52.71 5.75 17 bollen 52.52 5.72 14 bollen", t, " "); b = 1; w = "dorp"; for (i = 1; i < n; i += 4) { x = (o - t[i+1]) * 68; y = (a - t[i]) * 111.2; d = sqrt(x*x + y*y) / t[i+2]; if (d < b) { b = d; w = t[i+3] } } print w }'
}
beelden_van() { local p s f; p=$(voorvoegsel "$1"); [ "$p" = - ] && p=""; for s in winter snow spring summer autumn; do for f in "$2/$p${s}_"*.jpg "$2/l_$p${s}_"*.jpg "$2/mask_$p$s.jpg"; do [ -f "$f" ] && printf '%s\n' "$f"; done; done; [ "$1" != dorp ] || for f in "$2"/wiek_* "$2"/l_wiek_*; do [ -f "$f" ] && printf '%s\n' "$f"; done; return 0; }
groot() { local t=0 f n; while IFS= read -r f; do n=$(wc -c < "$f"); t=$((t + n)); done; echo $((t / 1024 + 1)); }                    # in kB
kies_beelden() {                                 # kies_beelden <van> <naar>: zet klaar wat er past
  local van=$1 naar=$2 w lijst="" mee="" laat="" nh=0 plek n; noordholland && nh=1; [ "$UITZICHT" = vanzelf ] || [ "$UITZICHT" = elkedag ] || lijst=$UITZICHT; lijst="$lijst $(streek) dorp rotterdam twente utrecht denhaag groningen maastricht eindhoven nijmegen bollen kust"; [ $nh = 0 ] || lijst="$lijst amsterdam"
  mkdir -p "$naar"; for w in dorp amsterdam kust rotterdam twente utrecht denhaag groningen maastricht eindhoven nijmegen bollen; do mkdir -p "$WERK/w/$w"; beelden_van "$w" "$van" | while IFS= read -r n; do mv "$n" "$WERK/w/$w/"; done; done; mv "$van"/* "$naar/"
  plek=$(((VRIJ - RESERVE) * 1024 + 700 - $(find "$naar" -type f | groot)));      # haltes.txt krimpt op de Toon tot een derde
  for w in $lijst; do in_lijst "$w" $mee $laat && continue; ls "$WERK/w/$w"/* >/dev/null 2>&1 || continue; n=$(ls -d "$WERK/w/$w"/* | groot); if [ "$plek" -ge "$n" ]; then mv "$WERK/w/$w"/* "$naar/"; plek=$((plek - n)); mee="$mee $w"; else laat="$laat $w"; fi; done
  [ -n "$mee" ] || stop "Te weinig ruimte op de Toon: $VRIJ MB vrij."; [ -z "$laat" ] || let_op "Er is niet genoeg ruimte voor alles. Mee gaan:$mee. Een ander uitzicht kan later met --instellen."
}
stuur() {                                        # stuur zet|stel
  local wat=$1 m="$WERK/zending" t uit wil n w weg=""; t="/mnt/data/uitzicht.tmp"; rm -rf "$m"; mkdir -p "$m"
  if [ "$wat" = zet ]; then cp "$WERK/in/toon$MODEL/toonui" "$WERK/in/toonui_layout.cfg" "$WERK/in/toonui_dim_layout.cfg" "$m/"; kies_beelden "$WERK/in/toon$MODEL/wxart" "$m/wxart"; for n in $ZONDER; do for uit in "$m/wxart/ico_$n.jpg" "$m/wxart/ico_${n}_a.jpg" "$m/wxart/kam_$n.jpg" "$m/wxart/gr_$n.jpg" "$m/wxart/gr_${n}_a.jpg"; do [ ! -f "$uit" ] || unlink "$uit"; done; case $n in vertrek) [ ! -f "$m/wxart/haltes.txt" ] || unlink "$m/wxart/haltes.txt" ;; formule) [ ! -f "$m/wxart/kam_formule1.jpg" ] || unlink "$m/wxart/kam_formule1.jpg" ;; esac; done; echo "$MODEL" > "$m/model"; [ ! -f "$WERK/in/versie.txt" ] || cp "$WERK/in/versie.txt" "$m/"; fi
  if [ "$wat" = stel ]; then wil=$UITZICHT; [ "$wil" != vanzelf ] || wil=$(streek); if [ "$wil" != elkedag ] && ! in_lijst "$wil" $WERELDEN; then      # een uitzicht dat nog niet op de Toon staat gaat alsnog mee
    mkdir -p "$m/wxart"; beelden_van "$wil" "$WERK/in/toon$MODEL/wxart" | while IFS= read -r uit; do cp "$uit" "$m/wxart/"; done; n=$(ls -d "$m/wxart"/* 2>/dev/null | groot); if [ "$VRIJ" -lt $((n / 1024 + 5)) ]; then for w in $WERELDEN; do [ "$w" = dorp ] || [ "$w" = "$wil" ] || weg="$weg $(voorvoegsel "$w")"; done; [ -z "$weg" ] || { let_op "Om plaats te maken gaan andere uitzichten van de Toon af."; op_toon "sh -s ruim$weg" < "$WERK/in/toon.sh" >/dev/null; }; fi; goed "Het nieuwe uitzicht gaat mee"; fi; fi
  cp "$WERK/in/toon.sh" "$m/"; maak_zet "$m"
  if [ -n "$KOPIE" ] && [ "$wat" = zet ]; then cat "$WERK/kopie/toonui.zet" >> "$m/toonui.zet"; if [ "$MODEL" = 1 ]; then sed 's/^regel=lucht$/regel=kosten/; s/^zuinig=.*/zuinig=0/' "$WERK/kopie/pano.vol" > "$m/pano.vol"; else cp "$WERK/kopie/pano.vol" "$m/"; fi
    for uit in toonui_layout.cfg toonui_dim_layout.cfg; do [ -s "$WERK/kopie/$uit" ] && cp "$WERK/kopie/$uit" "$m/"; done; [ ! -s "$WERK/kopie/eigen.tar" ] || cp "$WERK/kopie/eigen.tar" "$m/"; echo "apps=$APPS" >> "$m/extra"; fi; if [ "$wat" = zet ]; then ( cd "$m" && if command -v md5sum >/dev/null 2>&1; then md5sum toonui toonui.zet pano.zet toon.sh wxart/leven.bin; else for f in toonui toonui.zet pano.zet toon.sh wxart/leven.bin; do echo "$(md5 -q $f)  $f"; done; fi > som.md5 ); fi
  [ "$wat" = zet ] && printf '  Alles gaat naar de Toon, ongeveer %s MB. Dat duurt een paar minuten.\n' "$(du -sm "$m" | awk '{print $1}')"
  [ "$wat" = zet ] && [ "$BEELDMB" -gt 0 ] && [ "$ECHTVRIJ" -lt $(($(du -sm "$m" | awk '{print $1}') + 9)) ] && op_toon 'sh -s ruim alles' < "$WERK/in/toon.sh" >/dev/null      # een kleine Toon: de oude beelden maken eerst plaats voor de nieuwe
  uit=$( (cd "$m" && COPYFILE_DISABLE=1 tar cf - .) | op_toon "rm -rf $t && mkdir -p $t && tar xf - -C $t && sh $t/toon.sh $wat $t" 2>&1 | tee /dev/stderr ); case "$uit" in *GELUKT*) return 0 ;; esac; return 1
}

pwa_erbij() {                                    # de telefoon-app, als laatste en los van de rest; de Toon beslist zelf of hij past en of er al een nieuwere staat
  [ "$PWA" != niet ] && [ -s "$WERK/in/pwa/toon-pwa.tgz" ] || return 0; kop "Telefoon-app Toon op Afstand"
  local uit t=/var/volatile/tmp/uz-pwa; cp "$WERK/in/toon.sh" "$WERK/in/pwa/"; uit=$( (cd "$WERK/in/pwa" && COPYFILE_DISABLE=1 tar cf - toon-pwa.tgz pwa.txt toon.sh) | op_toon "rm -rf $t && mkdir -p $t && tar xf - -C $t && sh $t/toon.sh pwa $t $PWA" 2>&1 )
  case "$uit" in *"PWA_GELUKT "*) goed "Open op je telefoon: http://$IP/${uit##*PWA_GELUKT }/" ;; *) let_op "$uit" ;; esac; return 0
}
# ---------- aan het werk ----------
printf '\n%s  Uitzicht voor Toon%s  %s%s%s\n' "$V" "$N" "$Z" "$VERSIE" "$N"
REGEL=$(grep -an '^__INHOUD__$' "$ZELF" | tail -n 1 | cut -d: -f1); [ -n "$REGEL" ] || stop "Dit bestand is niet compleet. Haal het opnieuw op."
uitpakken() { mkdir -p "$1" && tail -n +$((REGEL + 1)) "$ZELF" | tar xf - -C "$1" || stop "Uitpakken lukte niet. Is het bestand helemaal binnengehaald, en is er genoeg ruimte?"; }
if [ "$WAT" = uitpakken ]; then uitpakken "$UITPAK"; goed "Uitgepakt in $UITPAK"; exit 0; fi
uitpakken "$WERK/in"; [ -s "$WERK/in/toon.sh" ] || stop "Dit bestand is niet compleet. Haal het opnieuw op."
[ -n "$CONF" ] && { [ -r "$CONF" ] || stop "$CONF is niet te lezen."; lees_conf "$CONF"; }
[ -z "$CONF" ] && [ -r "$HIER/mijn-toon.conf" ] && [ "$WAT" != terug ] && { lees_conf "$HIER/mijn-toon.conf"; goed "Je vorige antwoorden staan klaar (mijn-toon.conf)"; }
ssh_klaar; [ -z "$KOPIE" ] || [ "$WAT" != installeer ] || { [ -n "$IP" ] || stop "Geef eerst het adres van de nieuwe Toon: bash uitzicht-toon.sh NIEUW --kopie OUD"; haal_kopie; }; controleer; verbind
if [ "$WAT" = terug ]; then
  [ "$EERDER" = 1 ] || stop "Op deze Toon is geen oudere versie bewaard."; [ $JA = 1 ] || { vraag_jn "De gewone FreeToon terugzetten? Je tekeningen, briefjes en foto's blijven bewaard" 0; [ "$REPLY" = 1 ] || exit 0; }
  case "$(op_toon 'sh -s terug' < "$WERK/in/toon.sh" 2>&1 | tee /dev/stderr)" in *GELUKT*) kop "Klaar. De gewone FreeToon is terug."; exit 0 ;; esac; stop "Terugzetten lukte niet."
fi
[ "$WAT" = instellen ] && { [ "$BEELDEN" = 1 ] && [ "$EERDER" = 1 ] || stop "Uitzicht staat nog niet op deze Toon. Start het script zonder --instellen."; }
freetoon_erbij
if [ "$WAT" = installeer ]; then VRIJ=$((${VRIJ:-0} + BEELDMB)); RESERVE=$([ "$MODEL" = 1 ] && { [ "$EERDER" = 1 ] && echo 4 || echo 6; } || echo 20); [ "$MODEL" != 1 ] || [ "$PWA" = niet ] || [ ! -s "$WERK/in/pwa/toon-pwa.tgz" ] || RESERVE=$((RESERVE + 2))      # op een Toon 1 gaat de telefoon-app voor op uitzichten van andere streken
[ "${VRIJ:-0}" -ge $((RESERVE + 6)) ] || stop "Te weinig ruimte op de Toon: $VRIJ MB vrij, $((RESERVE + 6)) MB nodig."; goed "$VRIJ MB te gebruiken op de Toon"; fi
[ -z "$WPLAATS" ] || { PLAATS=$WPLAATS; PLAATS_ID=""; }; [ -z "$WZONDER" ] || ZONDER=$WZONDER; [ -z "$WAUTO" ] || { AUTO=$WAUTO; [ "$REGELS" = "stroom lucht belangrijk" ] && REGELS="stroom auto belangrijk"; }
[ "$MODEL" = 1 ] && [ "$REGELS" = "stroom lucht belangrijk" ] && REGELS="stroom kosten belangrijk"      # een Toon 1 meet geen luchtkwaliteit
[ -z "$PLAATS" ] && [ -n "$OUDEPLAATS" ] && PLAATS=$OUDEPLAATS
# De eerste keer stelt de Toon zelf zijn vijf vragen (start=1), tenzij ze hier al beantwoord zijn. Bij een Toon die Uitzicht al had komen ze nooit.
if [ "$WAT" = installeer ] && [ "$EERDER" = 0 ] && [ -z "$KOPIE" ]; then
  if [ "$GEENVRAAG" = 1 ] || [ -n "$CONF" ]; then START=0; elif [ $JA = 1 ]; then START=1; else kop "Een paar vragen"; vraag_keuze "Waar wil je ze beantwoorden?" 1 "Straks op de Toon zelf, vijf korte vragen" "Nu hier, met wat meer keuzes"; if [ "$REPLY" = 1 ]; then START=1; JA=1; else START=0; fi; fi
fi
if [ $JA = 1 ]; then [ -n "$PLAATS" ] && [ -z "$PLAATS_ID" ] && { zoek_plaats "$PLAATS" || let_op "Woonplaats niet gevonden; die blijft zoals hij was."; }; else vraag_alles "$MODEL"; fi
[ "$MODEL" = 1 ] && ZUINIG=0
controleer; [ -n "$KOPIE" ] || toon_keuzes
if [ $JA = 0 ]; then echo; vraag_jn "$([ "$WAT" = installeer ] && echo "Zo installeren?" || echo "Zo instellen?")" 1; [ "$REPLY" = 1 ] || { echo "  Er is niets veranderd."; exit 0; }; fi
[ -n "$KOPIE" ] || { schrijf_conf "$HIER/mijn-toon.conf" 2>/dev/null && goed "Antwoorden bewaard in mijn-toon.conf"; }
kop "$([ "$WAT" = installeer ] && echo Installeren || echo Instellen)"
if stuur "$([ "$WAT" = installeer ] && echo zet || echo stel)"; then
  if [ "$WAT" = installeer ] || [ "$PWA" = wil ]; then pwa_erbij; fi
  kop "Klaar. Veel plezier met je Toon!"
  cat <<T
$([ "$START" = 1 ] && echo "  • Loop nu naar de Toon: daar staan vijf korte vragen klaar. Die komen maar een keer.")
  • Rechtsboven, de vier vierkantjes: alle apps. Mijn Toon is de plek om alles te veranderen.
  • Je agenda koppelen of er een bij zetten: de app Agenda, dan een code scannen en de plaatjes volgen.
  • Houd je vinger op het landschap: dan schuif je klok, thermostaat en regels waar je ze wilt.
  • Komt er een nieuwe versie van Uitzicht, dan zie je dat vanzelf op de Toon. Bijwerken is een tik.
  • Andere keuzes:  bash $(basename "$ZELF") $IP --instellen
  • Terug:          bash $(basename "$ZELF") $IP --terug

T
else stop "Het is niet gelukt. Hierboven staat waarom; de Toon draait zijn oude versie of is ongewijzigd."; fi
exit 0
__INHOUD__
