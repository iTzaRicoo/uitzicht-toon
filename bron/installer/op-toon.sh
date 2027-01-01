#!/bin/sh
# =====================================================================================================
#  op-toon.sh: zet Uitzicht op een Toon, vanaf de Toon zelf. Er is geen computer bij nodig.
#  Voor een al geroote Toon 1 of Toon 2. Draai dit als root in de shell van de Toon.
#
#    sh op-toon.sh                     kijken wat er staat, en dan installeren of bijwerken (vraagt eerst)
#    sh op-toon.sh --install           installeren; staat het er al, dan wordt het aangevuld en bijgewerkt
#    sh op-toon.sh --update            alleen bijwerken als er een nieuwere versie is
#    sh op-toon.sh --herstel           alles nakijken en beschadigde of ontbrekende bestanden terugzetten
#    sh op-toon.sh --terug             terug naar de gewone FreeToon; je instellingen en briefjes blijven
#    sh op-toon.sh --verwijder         Uitzicht helemaal weg; FreeToon blijft (met --pwa ook de telefoon-app weg)
#    sh op-toon.sh --status            wat staat erop
#    sh op-toon.sh --diagnose          verslag om te delen, zonder plaats, namen, adressen of sleutels
#    sh op-toon.sh --haal MAP --toon 1 op een computer of Toon: alles binnenhalen voor gebruik zonder internet
#
#  Erbij te zetten:
#    --dry-run              laat zien wat er zou gebeuren en verandert niets
#    --ja                   geen vragen
#    --plaats Utrecht       woonplaats voor het weer en de zon
#    --zonder formule,vertrek   deze apps helemaal weglaten (--zonder geen: alles weer terug)
#    --alleen-pwa           alleen de telefoon-app erbij zetten of bijwerken
#    --pwa | --zonder-pwa   de telefoon-app Toon op Afstand wel of niet; zonder keuze: als er genoeg ruimte is
#    --minder-uitzichten    op een volle Toon: alleen jouw uitzicht, dat van je streek en het dorp houden
#    --offline MAP          alles uit een map halen in plaats van internet
#
#  Alles wat wordt opgehaald is ondertekend door de maker en wordt gecontroleerd. Bij een fout gaat de Toon terug.
# =====================================================================================================
# Geschreven voor BusyBox 1.27 (geen bash, geen head -c, od -N of tail -c). De UZ_-variabelen zijn er om te kunnen testen.
umask 077
D=${UZ_DATA:-/mnt/data}; R=${UZ_RUN:-/var/volatile/tmp}; W=$R/uz-op-toon; T=$D/uz_op_toon; ARCH=${UZ_ARCH:-/etc/opkg/arch.conf}
BRON_VAST=https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download; B=${UZ_BRON:-$BRON_VAST}
BUIEN=${UZ_BUIEN:-https://location.buienradar.nl/1.1/location/search}
LOG=$R/uz-op-toon.log
WAT=""; JA=0; DROOG=0; WPLAATS=""; WZONDER=""; PWA=vanzelf; OFF=""; MINDER=0; HMAP=""; HTOON=""
FASE=begin; CA=""; SLOT=""; SLOT2=""; MELD=""; BEWAAR_OUD=0; WERKMAP=$W

# ---------- praten ----------
log() { [ -n "$SLOT" ] && echo "$(date '+%F %T') $*" >> "$LOG"; return 0; }
zeg() { echo "  $*"; log "$*"; }
kop() { echo; echo "$*"; log "== $*"; }
goed() { echo "  [ok] $*"; log "ok: $*"; }
let_op() { echo "  [!]  $*"; log "let op: $*"; }
mis() { echo; echo "  [X]  $*" >&2; log "FOUT: $*"; exit 1; }
gebruik() { cat <<'T'
op-toon.sh: Uitzicht op een geroote Toon zetten, vanaf de Toon zelf.

  --install     installeren, of aanvullen en bijwerken
  --update      bijwerken als er een nieuwere versie is
  --herstel     alles nakijken en herstellen
  --terug       terug naar de gewone FreeToon (instellingen blijven)
  --verwijder   Uitzicht helemaal weg (met --pwa ook de telefoon-app)
  --status      wat staat erop
  --diagnose    verslag om te delen, zonder persoonlijke gegevens
  --haal MAP --toon 1|2    alles binnenhalen voor gebruik zonder internet

  --dry-run   --ja   --plaats X   --zonder app,app   --pwa   --zonder-pwa
  --minder-uitzichten   --offline MAP
T
}
mb() { awk -v k="$1" 'BEGIN { s = sprintf("%.1f", k / 1024); sub(/\./, ",", s); print s }'; }      # kB -> MB
vraag_jn() {                                     # vraag_jn "vraag": 0 = ja. Vragen gaan via het toetsenbord, ook als dit script zelf over de invoer binnenkomt
  [ $JA = 1 ] && return 0
  ( : < /dev/tty ) 2>/dev/null || mis "Ik kan hier niets vragen. Zet er --ja achter als je dit wilt."
  while :; do printf '  %s [j/n]: ' "$1"; IFS= read -r a < /dev/tty || exit 1; case "$a" in [JjYy]*) return 0 ;; [Nn]*) return 1 ;; esac; echo "  Typ j of n."; done
}

# ---------- kleine hulpjes ----------
heeft() { type "$1" > /dev/null 2>&1; }          # 'command' bestaat niet op elke Toon
som() { if heeft sha256sum; then sha256sum "$1"; else shasum -a 256 "$1"; fi 2>/dev/null | cut -d' ' -f1; }
maat() { [ -f "$1" ] && wc -c < "$1" | tr -d ' ' || echo 0; }
vrij_van() { df -k "$1" 2>/dev/null | awk 'NR > 1 && NF > 3 { f = $(NF-2) } END { print int(f) }'; }      # kB
fs_van() { [ -n "${UZ_FS:-}" ] && { echo "$UZ_FS"; return; }; awk -v p="$D" '$2 == p || $2 == "/" || (index(p, $2 "/") == 1) { if (length($2) >= l) { l = length($2); t = $3 } } END { print t }' /proc/mounts 2>/dev/null; }
geheugen() { [ -n "${UZ_GEHEUGEN:-}" ] && { echo "$UZ_GEHEUGEN"; return; }; awk '/^MemAvailable:/ { a = $2 } /^(MemFree|Buffers|Cached):/ { s += $2 } END { print int(a ? a : s) }' /proc/meminfo 2>/dev/null; }
in_lijst() { zoek=$1; shift; for y in "$@"; do [ "$zoek" = "$y" ] && return 0; done; return 1; }
sleutel() {                                      # sleutel <bestand> <naam> <waarde>: een regel vervangen of toevoegen
  [ -f "$1" ] || : > "$1"; r=$(($(grep -vc "^$2=" "$1") + 1))      # eerst een heel nieuw bestand, dan pas wisselen: een volle opslag kan je instellingen niet leegmaken
  K=$2 V=$3 awk 'BEGIN { k = ENVIRON["K"]; v = ENVIRON["V"]; n = 0 } { if (index($0, k "=") == 1) { if (!n) print k "=" v; n = 1 } else print } END { if (!n) print k "=" v }' "$1" > "$1.uz" 2>/dev/null; [ $(($(wc -l < "$1.uz"))) = $r ] && chmod 600 "$1.uz" && mv -f "$1.uz" "$1" && return 0; rm -f "${1:?}.uz"
}
cfg() { sed -n "s/^$1=//p" "$D/toonui.cfg" 2>/dev/null | head -n 1; }
pcfg() { sed -n "s/^$1=//p" "$D/pano.cfg" 2>/dev/null | head -n 1; }
nieuwer() { awk -v a="$1" -v b="$2" 'BEGIN { sub(/^[vV]/, "", a); sub(/^[vV]/, "", b); n = split(a, x, "."); m = split(b, y, "."); if (m > n) n = m; for (i = 1; i <= n; i++) { if (x[i]+0 > y[i]+0) exit 0; if (x[i]+0 < y[i]+0) exit 1 } exit 1 }'; }

# ---------- wat voor Toon is dit ----------
model() {
  [ -f /etc/retoon-version ] && { echo retoon; return; }
  mu=onbekend; case "${UZ_UNAME:-$(uname -m)}" in armv5*) mu=1 ;; armv7*) mu=2 ;; esac
  ma=onbekend; [ -f "$ARCH" ] && { grep -q nxt "$ARCH" 2>/dev/null && ma=2 || ma=1; }
  if [ $mu != onbekend ] && [ $ma != onbekend ]; then [ $mu = $ma ] && echo $mu || echo tegenstrijdig; elif [ $mu != onbekend ]; then echo geentoon; else echo geentoon; fi
}
naam_van() {                                    # naam_van <versie.txt> <nummer>: wat mensen zien. Het nummer telt door (5), de naam is 0.5; tot en met versie 4 waren ze gelijk
  n=$(sed -n 's/^naam=//p' "$1" 2>/dev/null | head -n 1 | tr -cd 'A-Za-z0-9.-'); if [ "$2" = 0 ]; then echo onbekend; elif [ -n "$n" ]; then echo "$n"; elif [ "$2" -ge 5 ]; then echo "0.$2"; else echo "$2"; fi
}
is_uitzicht() { [ -f "$1" ] && grep -q '/mnt/data/wxart' "$1" 2>/dev/null; }
kijk() {                                         # de stand van nu
  MODEL=$(model); VRIJ=$(vrij_van "$D"); MEM=$(geheugen); FS=$(fs_van)
  FREETOON=0; [ -x "$D/toonui" ] && [ -f "$D/toonui.cfg" ] && FREETOON=1; UIT=0; is_uitzicht "$D/toonui" && UIT=1
  NU=0; [ $UIT = 1 ] && { NU=$(sed -n 's/^versie=//p' "$D/uz_nieuw.txt" 2>/dev/null | head -n 1); [ -n "$NU" ] || NU=$(sed -n 's/^uitzicht-//p' "$D/toonui.tag" 2>/dev/null | head -n 1); case "$NU" in ''|*[!0-9]*) NU=0 ;; esac
    x=$(sed -n "s/^echt$MODEL=//p" "$D/uz_nieuw.txt" 2>/dev/null | head -n 1); [ -z "$x" ] || [ "$x" = "$(som "$D/toonui")" ] || NU=0; }; NUN=$(naam_van "$D/uz_nieuw.txt" "$NU")
  PWANU=""; for f in ${TPWA_DATA:-$D/toon-pwa}/app/version.txt ${TPWA_ROOT:-}/qmf/www/*/version.txt; do [ -f "$f" ] && [ -f "${f%/*}/cgi-common.sh" ] && { x=$(head -n 1 "$f" | tr -cd 'v0-9.'); [ -z "$PWANU" ] || nieuwer "$x" "$PWANU" && PWANU=$x; }; done
}

# ---------- ophalen: altijd met certificaatcontrole ----------
sleutel_pub() { cat <<'T'
-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEAqh9fizScq3i5fgNjZIL5
4M5IpE1LRmKkY5CmwCexPmskbRCFz6lzTZGMpjme3zupXg4ROR2A2pUFZkuEspXv
LP86pWqHnfoWl2hFs5xSZPyIQ5hyd198QYUW8f3iz7Kcikfx0rsxBF4DOFpEzLGU
3M5Q0SgZ6cx9j40gCVScKqtjBwJk4CMP9S0wEjN5Vg8tgmkzjqYy0WHl8wZ+8pBA
sIuRr6eyYhL/gUlu6rS+iRVDsvvdyP48SWp9FWrZTb25tUq9HPs5MDafKMom9/1E
XiDHeR1MUeyqn2IkreLKFpD/CgepMBsQWXb/EQL7fEAIxmDDhwemkY6gf019M3pS
koG9XA6Y82YriK8z1zYepJljwiulPzZhcwigxwR+1sQG/7l1RsniGxoZaskycM2e
iYiA4veGqbAvMArolTXsYyFB76p1lrAffrHWSb1/PuiHQVuOwPu9JFx3WIB7l4nA
M3OClNT2mt4NjRx91YdDklulrNmLqkA1k7q5Zd9o/mKtAgMBAAE=
-----END PUBLIC KEY-----
T
}
wortels() { cat <<'T'
# DigiCert Global Root G2
-----BEGIN CERTIFICATE-----
MIIDjjCCAnagAwIBAgIQAzrx5qcRqaC7KGSxHQn65TANBgkqhkiG9w0BAQsFADBh
MQswCQYDVQQGEwJVUzEVMBMGA1UEChMMRGlnaUNlcnQgSW5jMRkwFwYDVQQLExB3
d3cuZGlnaWNlcnQuY29tMSAwHgYDVQQDExdEaWdpQ2VydCBHbG9iYWwgUm9vdCBH
MjAeFw0xMzA4MDExMjAwMDBaFw0zODAxMTUxMjAwMDBaMGExCzAJBgNVBAYTAlVT
MRUwEwYDVQQKEwxEaWdpQ2VydCBJbmMxGTAXBgNVBAsTEHd3dy5kaWdpY2VydC5j
b20xIDAeBgNVBAMTF0RpZ2lDZXJ0IEdsb2JhbCBSb290IEcyMIIBIjANBgkqhkiG
9w0BAQEFAAOCAQ8AMIIBCgKCAQEAuzfNNNx7a8myaJCtSnX/RrohCgiN9RlUyfuI
2/Ou8jqJkTx65qsGGmvPrC3oXgkkRLpimn7Wo6h+4FR1IAWsULecYxpsMNzaHxmx
1x7e/dfgy5SDN67sH0NO3Xss0r0upS/kqbitOtSZpLYl6ZtrAGCSYP9PIUkY92eQ
q2EGnI/yuum06ZIya7XzV+hdG82MHauVBJVJ8zUtluNJbd134/tJS7SsVQepj5Wz
tCO7TG1F8PapspUwtP1MVYwnSlcUfIKdzXOS0xZKBgyMUNGPHgm+F6HmIcr9g+UQ
vIOlCsRnKPZzFBQ9RnbDhxSJITRNrw9FDKZJobq7nMWxM4MphQIDAQABo0IwQDAP
BgNVHRMBAf8EBTADAQH/MA4GA1UdDwEB/wQEAwIBhjAdBgNVHQ4EFgQUTiJUIBiV
5uNu5g/6+rkS7QYXjzkwDQYJKoZIhvcNAQELBQADggEBAGBnKJRvDkhj6zHd6mcY
1Yl9PMWLSn/pvtsrF9+wX3N3KjITOYFnQoQj8kVnNeyIv/iPsGEMNKSuIEyExtv4
NeF22d+mQrvHRAiGfzZ0JFrabA0UWTW98kndth/Jsw1HKj2ZL7tcu7XUIOGZX1NG
Fdtom/DzMNU+MeKNhJ7jitralj41E6Vf8PlwUHBHQRFXGU7Aj64GxJUTFy8bJZ91
8rGOmaFvE7FBcf6IKshPECBV1/MUReXgRPTqh5Uykw7+U0b6LJ3/iyK5S9kJRaTe
pLiaWN0bfVKfjllDiIGknibVb63dDcY3fe0Dkhvld1927jyNxF1WW6LZZm6zNTfl
MrY=
-----END CERTIFICATE-----
# DigiCert Global Root G3
-----BEGIN CERTIFICATE-----
MIICPzCCAcWgAwIBAgIQBVVWvPJepDU1w6QP1atFcjAKBggqhkjOPQQDAzBhMQsw
CQYDVQQGEwJVUzEVMBMGA1UEChMMRGlnaUNlcnQgSW5jMRkwFwYDVQQLExB3d3cu
ZGlnaWNlcnQuY29tMSAwHgYDVQQDExdEaWdpQ2VydCBHbG9iYWwgUm9vdCBHMzAe
Fw0xMzA4MDExMjAwMDBaFw0zODAxMTUxMjAwMDBaMGExCzAJBgNVBAYTAlVTMRUw
EwYDVQQKEwxEaWdpQ2VydCBJbmMxGTAXBgNVBAsTEHd3dy5kaWdpY2VydC5jb20x
IDAeBgNVBAMTF0RpZ2lDZXJ0IEdsb2JhbCBSb290IEczMHYwEAYHKoZIzj0CAQYF
K4EEACIDYgAE3afZu4q4C/sLfyHS8L6+c/MzXRq8NOrexpu80JX28MzQC7phW1FG
fp4tn+6OYwwX7Adw9c+ELkCDnOg/QW07rdOkFFk2eJ0DQ+4QE2xy3q6Ip6FrtUPO
Z9wj/wMco+I+o0IwQDAPBgNVHRMBAf8EBTADAQH/MA4GA1UdDwEB/wQEAwIBhjAd
BgNVHQ4EFgQUs9tIpPmhxdiuNkHMEWNpYim8S8YwCgYIKoZIzj0EAwMDaAAwZQIx
AK288mw/EkrRLTnDCgmXc/SINoyIJ7vmiI1Qhadj+Z4y3maTD/HMsQmP3Wyr+mt/
oAIwOWZbwmSNuJ5Q3KjVSaLtx9zRSX8XAbjIho9OjIgrqJqpisXRAL34VOKa5Vt8
sycX
-----END CERTIFICATE-----
# USERTrust RSA Certification Authority
-----BEGIN CERTIFICATE-----
MIIF3jCCA8agAwIBAgIQAf1tMPyjylGoG7xkDjUDLTANBgkqhkiG9w0BAQwFADCB
iDELMAkGA1UEBhMCVVMxEzARBgNVBAgTCk5ldyBKZXJzZXkxFDASBgNVBAcTC0pl
cnNleSBDaXR5MR4wHAYDVQQKExVUaGUgVVNFUlRSVVNUIE5ldHdvcmsxLjAsBgNV
BAMTJVVTRVJUcnVzdCBSU0EgQ2VydGlmaWNhdGlvbiBBdXRob3JpdHkwHhcNMTAw
MjAxMDAwMDAwWhcNMzgwMTE4MjM1OTU5WjCBiDELMAkGA1UEBhMCVVMxEzARBgNV
BAgTCk5ldyBKZXJzZXkxFDASBgNVBAcTC0plcnNleSBDaXR5MR4wHAYDVQQKExVU
aGUgVVNFUlRSVVNUIE5ldHdvcmsxLjAsBgNVBAMTJVVTRVJUcnVzdCBSU0EgQ2Vy
dGlmaWNhdGlvbiBBdXRob3JpdHkwggIiMA0GCSqGSIb3DQEBAQUAA4ICDwAwggIK
AoICAQCAEmUXNg7D2wiz0KxXDXbtzSfTTK1Qg2HiqiBNCS1kCdzOiZ/MPans9s/B
3PHTsdZ7NygRK0faOca8Ohm0X6a9fZ2jY0K2dvKpOyuR+OJv0OwWIJAJPuLodMkY
tJHUYmTbf6MG8YgYapAiPLz+E/CHFHv25B+O1ORRxhFnRghRy4YUVD+8M/5+bJz/
Fp0YvVGONaanZshyZ9shZrHUm3gDwFA66Mzw3LyeTP6vBZY1H1dat//O+T23LLb2
VN3I5xI6Ta5MirdcmrS3ID3KfyI0rn47aGYBROcBTkZTmzNg95S+UzeQc0PzMsNT
79uq/nROacdrjGCT3sTHDN/hMq7MkztReJVni+49Vv4M0GkPGw/zJSZrM233bkf6
c0Plfg6lZrEpfDKEY1WJxA3Bk1QwGROs0303p+tdOmw1XNtB1xLaqUkL39iAigmT
Yo61Zs8liM2EuLE/pDkP2QKe6xJMlXzzawWpXhaDzLhn4ugTncxbgtNMs+1b/97l
c6wjOy0AvzVVdAlJ2ElYGn+SNuZRkg7zJn0cTRe8yexDJtC/QV9AqURE9JnnV4ee
UB9XVKg+/XRjL7FQZQnmWEIuQxpMtPAlR1n6BB6T1CZGSlCBst6+eLf8ZxXhyVeE
Hg9j1uliutZfVS7qXMYoCAQlObgOK6nyTJccBz8NUvXt7y+CDwIDAQABo0IwQDAd
BgNVHQ4EFgQUU3m/WqorSs9UgOHYm8Cd8rIDZsswDgYDVR0PAQH/BAQDAgEGMA8G
A1UdEwEB/wQFMAMBAf8wDQYJKoZIhvcNAQEMBQADggIBAFzUfA3P9wF9QZllDHPF
Up/L+M+ZBn8b2kMVn54CVVeWFPFSPCeHlCjtHzoBN6J2/FNQwISbxmtOuowhT6KO
VWKR82kV2LyI48SqC/3vqOlLVSoGIG1VeCkZ7l8wXEskEVX/JJpuXior7gtNn3/3
ATiUFJVDBwn7YKnuHKsSjKCaXqeYalltiz8I+8jRRa8YFWSQEg9zKC7F4iRO/Fjs
8PRF/iKz6y+O0tlFYQXBl2+odnKPi4w2r78NBc5xjeambx9spnFixdjQg3IM8WcR
iQycE0xyNN+81XHfqnHd4blsjDwSXWXavVcStkNr/+XeTWYRUc+ZruwXtuhxkYze
Sf7dNXGiFSeUHM9h4ya7b6NnJSFd5t0dCy5oGzuCr+yDZ4XUmFF0sbmZgIn/f3gZ
XHlKYC6SQK5MNyosycdiyA5d9zZbyuAlJQG03RoHnHcAP9Dc1ew91Pq7P8yF1m9/
qS3fuQL39ZeatTXaw2ewh0qpKJ4jjv9cJ2vhsE/zB+4ALtRZh8tSQZXq9EfX7mRB
VXyNWQKV3WKdwrnuWih0hKWbt5DHDAff9Yk2dDLWKMGwsAvgnEzDHNb842m1R0aB
L6KCq9NjRHDEjf8tM7qtj3u1cIiuPhnPQCjY/MiQu12ZIvVS5ljFH4gxQ+6IHdfG
jjxDah2nGN59PRbxYvnKkKj9
-----END CERTIFICATE-----
# USERTrust ECC Certification Authority
-----BEGIN CERTIFICATE-----
MIICjzCCAhWgAwIBAgIQXIuZxVqUxdJxVt7NiYDMJjAKBggqhkjOPQQDAzCBiDEL
MAkGA1UEBhMCVVMxEzARBgNVBAgTCk5ldyBKZXJzZXkxFDASBgNVBAcTC0plcnNl
eSBDaXR5MR4wHAYDVQQKExVUaGUgVVNFUlRSVVNUIE5ldHdvcmsxLjAsBgNVBAMT
JVVTRVJUcnVzdCBFQ0MgQ2VydGlmaWNhdGlvbiBBdXRob3JpdHkwHhcNMTAwMjAx
MDAwMDAwWhcNMzgwMTE4MjM1OTU5WjCBiDELMAkGA1UEBhMCVVMxEzARBgNVBAgT
Ck5ldyBKZXJzZXkxFDASBgNVBAcTC0plcnNleSBDaXR5MR4wHAYDVQQKExVUaGUg
VVNFUlRSVVNUIE5ldHdvcmsxLjAsBgNVBAMTJVVTRVJUcnVzdCBFQ0MgQ2VydGlm
aWNhdGlvbiBBdXRob3JpdHkwdjAQBgcqhkjOPQIBBgUrgQQAIgNiAAQarFRaqflo
I+d61SRvU8Za2EurxtW20eZzca7dnNYMYf3boIkDuAUU7FfO7l0/4iGzzvfUinng
o4N+LZfQYcTxmdwlkWOrfzCjtHDix6EznPO/LlxTsV+zfTJ/ijTjeXmjQjBAMB0G
A1UdDgQWBBQ64QmG1M8ZwpZ2dEl23OA1xmNjmjAOBgNVHQ8BAf8EBAMCAQYwDwYD
VR0TAQH/BAUwAwEB/zAKBggqhkjOPQQDAwNoADBlAjA2Z6EWCNzklwBBHU6+4WMB
zzuqQhFkoJ2UOQIReVx7Hfpkue4WQrO/isIJxOzksU0CMQDpKmFHjFJKS04YcPbW
RNZu9YO6bVi9JNlWSOrvxKJGgYhqOkbRqZtNyWHa0V1Xahg=
-----END CERTIFICATE-----
# ISRG Root X1
-----BEGIN CERTIFICATE-----
MIIFazCCA1OgAwIBAgIRAIIQz7DSQONZRGPgu2OCiwAwDQYJKoZIhvcNAQELBQAw
TzELMAkGA1UEBhMCVVMxKTAnBgNVBAoTIEludGVybmV0IFNlY3VyaXR5IFJlc2Vh
cmNoIEdyb3VwMRUwEwYDVQQDEwxJU1JHIFJvb3QgWDEwHhcNMTUwNjA0MTEwNDM4
WhcNMzUwNjA0MTEwNDM4WjBPMQswCQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJu
ZXQgU2VjdXJpdHkgUmVzZWFyY2ggR3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBY
MTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAK3oJHP0FDfzm54rVygc
h77ct984kIxuPOZXoHj3dcKi/vVqbvYATyjb3miGbESTtrFj/RQSa78f0uoxmyF+
0TM8ukj13Xnfs7j/EvEhmkvBioZxaUpmZmyPfjxwv60pIgbz5MDmgK7iS4+3mX6U
A5/TR5d8mUgjU+g4rk8Kb4Mu0UlXjIB0ttov0DiNewNwIRt18jA8+o+u3dpjq+sW
T8KOEUt+zwvo/7V3LvSye0rgTBIlDHCNAymg4VMk7BPZ7hm/ELNKjD+Jo2FR3qyH
B5T0Y3HsLuJvW5iB4YlcNHlsdu87kGJ55tukmi8mxdAQ4Q7e2RCOFvu396j3x+UC
B5iPNgiV5+I3lg02dZ77DnKxHZu8A/lJBdiB3QW0KtZB6awBdpUKD9jf1b0SHzUv
KBds0pjBqAlkd25HN7rOrFleaJ1/ctaJxQZBKT5ZPt0m9STJEadao0xAH0ahmbWn
OlFuhjuefXKnEgV4We0+UXgVCwOPjdAvBbI+e0ocS3MFEvzG6uBQE3xDk3SzynTn
jh8BCNAw1FtxNrQHusEwMFxIt4I7mKZ9YIqioymCzLq9gwQbooMDQaHWBfEbwrbw
qHyGO0aoSCqI3Haadr8faqU9GY/rOPNk3sgrDQoo//fb4hVC1CLQJ13hef4Y53CI
rU7m2Ys6xt0nUW7/vGT1M0NPAgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNV
HRMBAf8EBTADAQH/MB0GA1UdDgQWBBR5tFnme7bl5AFzgAiIyBpY9umbbjANBgkq
hkiG9w0BAQsFAAOCAgEAVR9YqbyyqFDQDLHYGmkgJykIrGF1XIpu+ILlaS/V9lZL
ubhzEFnTIZd+50xx+7LSYK05qAvqFyFWhfFQDlnrzuBZ6brJFe+GnY+EgPbk6ZGQ
3BebYhtF8GaV0nxvwuo77x/Py9auJ/GpsMiu/X1+mvoiBOv/2X/qkSsisRcOj/KK
NFtY2PwByVS5uCbMiogziUwthDyC3+6WVwW6LLv3xLfHTjuCvjHIInNzktHCgKQ5
ORAzI4JMPJ+GslWYHb4phowim57iaztXOoJwTdwJx4nLCgdNbOhdjsnvzqvHu7Ur
TkXWStAmzOVyyghqpZXjFaH3pO3JLF+l+/+sKAIuvtd7u+Nxe5AW0wdeRlN8NwdC
jNPElpzVmbUq4JUagEiuTDkHzsxHpFKVK7q4+63SM1N95R1NbdWhscdCb+ZAJzVc
oyi3B43njTOQ5yOf+1CceWxG1bQVs5ZufpsMljq4Ui0/1lvh+wjChP4kqKOJ2qxq
4RgqsahDYVvTH9w7jXbyLeiNdd8XM2w9U/t7y0Ff/9yi0GE44Za4rF2LN9d11TPA
mRGunUHBcnWEvgJBQl9nJEiU0Zsnvgc/ubhPgXRR4Xq37Z0j4r7g1SgEEzwxA57d
emyPxgcYxn/eR44/KJ4EBs+lVDR3veyJm+kXQ99b21/+jh5Xos1AnX5iItreGCc=
-----END CERTIFICATE-----
# ISRG Root X2
-----BEGIN CERTIFICATE-----
MIICGzCCAaGgAwIBAgIQQdKd0XLq7qeAwSxs6S+HUjAKBggqhkjOPQQDAzBPMQsw
CQYDVQQGEwJVUzEpMCcGA1UEChMgSW50ZXJuZXQgU2VjdXJpdHkgUmVzZWFyY2gg
R3JvdXAxFTATBgNVBAMTDElTUkcgUm9vdCBYMjAeFw0yMDA5MDQwMDAwMDBaFw00
MDA5MTcxNjAwMDBaME8xCzAJBgNVBAYTAlVTMSkwJwYDVQQKEyBJbnRlcm5ldCBT
ZWN1cml0eSBSZXNlYXJjaCBHcm91cDEVMBMGA1UEAxMMSVNSRyBSb290IFgyMHYw
EAYHKoZIzj0CAQYFK4EEACIDYgAEzZvVn4CDCuwJSvMWSj5cz3es3mcFDR0HttwW
+1qLFNvicWDEukWVEYmO6gbf9yoWHKS5xcUy4APgHoIYOIvXRdgKam7mAHf7AlF9
ItgKbppbd9/w+kHsOdx1ymgHDB/qo0IwQDAOBgNVHQ8BAf8EBAMCAQYwDwYDVR0T
AQH/BAUwAwEB/zAdBgNVHQ4EFgQUfEKWrt5LSDv6kviejM9ti6lyN5UwCgYIKoZI
zj0EAwMDaAAwZQIwe3lORlCEwkSHRhtFcP9Ymd70/aTSVaYgLXTWNLxBo1BfASdW
tL4ndQavEi51mI38AjEAi/V3bNTIZargCyzuFJ0nN6T5U6VR5CmD1/iQMVtCnwr1
/q4AaOeMSQ+2b1tbFfLn
-----END CERTIFICATE-----
# Sectigo Public Server Authentication Root E46
-----BEGIN CERTIFICATE-----
MIICOjCCAcGgAwIBAgIQQvLM2htpN0RfFf51KBC49DAKBggqhkjOPQQDAzBfMQsw
CQYDVQQGEwJHQjEYMBYGA1UEChMPU2VjdGlnbyBMaW1pdGVkMTYwNAYDVQQDEy1T
ZWN0aWdvIFB1YmxpYyBTZXJ2ZXIgQXV0aGVudGljYXRpb24gUm9vdCBFNDYwHhcN
MjEwMzIyMDAwMDAwWhcNNDYwMzIxMjM1OTU5WjBfMQswCQYDVQQGEwJHQjEYMBYG
A1UEChMPU2VjdGlnbyBMaW1pdGVkMTYwNAYDVQQDEy1TZWN0aWdvIFB1YmxpYyBT
ZXJ2ZXIgQXV0aGVudGljYXRpb24gUm9vdCBFNDYwdjAQBgcqhkjOPQIBBgUrgQQA
IgNiAAR2+pmpbiDt+dd34wc7qNs9Xzjoq1WmVk/WSOrsfy2qw7LFeeyZYX8QeccC
WvkEN/U0NSt3zn8gj1KjAIns1aeibVvjS5KToID1AZTc8GgHHs3u/iVStSBDHBv+
6xnOQ6OjQjBAMB0GA1UdDgQWBBTRItpMWfFLXyY4qp3W7usNw/upYTAOBgNVHQ8B
Af8EBAMCAYYwDwYDVR0TAQH/BAUwAwEB/zAKBggqhkjOPQQDAwNnADBkAjAn7qRa
qCG76UeXlImldCBteU/IvZNeWBj7LRoAasm4PdCkT0RHlAFWovgzJQxC36oCMB3q
4S6ILuH5px0CMk7yn2xVdOOurvulGu7t0vzCAxHrRVxgED1cf5kDW21USAGKcw==
-----END CERTIFICATE-----
# Sectigo Public Server Authentication Root R46
-----BEGIN CERTIFICATE-----
MIIFijCCA3KgAwIBAgIQdY39i658BwD6qSWn4cetFDANBgkqhkiG9w0BAQwFADBf
MQswCQYDVQQGEwJHQjEYMBYGA1UEChMPU2VjdGlnbyBMaW1pdGVkMTYwNAYDVQQD
Ey1TZWN0aWdvIFB1YmxpYyBTZXJ2ZXIgQXV0aGVudGljYXRpb24gUm9vdCBSNDYw
HhcNMjEwMzIyMDAwMDAwWhcNNDYwMzIxMjM1OTU5WjBfMQswCQYDVQQGEwJHQjEY
MBYGA1UEChMPU2VjdGlnbyBMaW1pdGVkMTYwNAYDVQQDEy1TZWN0aWdvIFB1Ymxp
YyBTZXJ2ZXIgQXV0aGVudGljYXRpb24gUm9vdCBSNDYwggIiMA0GCSqGSIb3DQEB
AQUAA4ICDwAwggIKAoICAQCTvtU2UnXYASOgHEdCSe5jtrch/cSV1UgrJnwUUxDa
ef0rty2k1Cz66jLdScK5vQ9IPXtamFSvnl0xdE8H/FAh3aTPaE8bEmNtJZlMKpnz
SDBh+oF8HqcIStw+KxwfGExxqjWMrfhu6DtK2eWUAtaJhBOqbchPM8xQljeSM9xf
iOefVNlI8JhD1mb9nxc4Q8UBUQvX4yMPFF1bFOdLvt30yNoDN9HWOaEhUTCDsG3X
ME6WW5HwcCSrv0WBZEMNvSE6Lzzpng3LILVCJ8zab5vuZDCQOc2TZYEhMbUjUDM3
IuM47fgxMMxF/mL50V0yeUKH32rMVhlATc6qu/m1dkmU8Sf4kaWD5QazYw6A3OAS
VYCmO2a0OYctyPDQ0RTp5A1NDvZdV3LFOxxHVp3i1fuBYYzMTYCQNFu31xR13NgE
SJ/AwSiItOkcyqex8Va3e0lMWeUgFaiEAin6OJRpmkkGj80feRQXEgyDet4fsZfu
+Zd4KKTIRJLpfSYFplhym3kT2BFfrsU4YjRosoYwjviQYZ4ybPUHNs2iTG7sijbt
8uaZFURww3y8nDnAtOFr94MlI1fZEoDlSfB1D++N6xybVCi0ITz8fAr/73trdf+L
HaAZBav6+CuBQug4urv7qv094PPK306Xlynt8xhW6aWWrL3DkJiy4Pmi1KZHQ3xt
zwIDAQABo0IwQDAdBgNVHQ4EFgQUVnNYZJX5khqwEioEYnmhQBWIIUkwDgYDVR0P
AQH/BAQDAgGGMA8GA1UdEwEB/wQFMAMBAf8wDQYJKoZIhvcNAQEMBQADggIBAC9c
mTz8Bl6MlC5w6tIyMY208FHVvArzZJ8HXtXBc2hkeqK5Duj5XYUtqDdFqij0lgVQ
YKlJfp/imTYpE0RHap1VIDzYm/EDMrraQKFz6oOht0SmDpkBm+S8f74TlH7Kph52
gDY9hAaLMyZlbcp+nv4fjFg4exqDsQ+8FxG75gbMY/qB8oFM2gsQa6H61SilzwZA
Fv97fRheORKkU55+MkIQpiGRqRxOF3yEvJ+M0ejf5lG5Nkc/kLnHvALcWxxPDkjB
JYOcCj+esQMzEhonrPcibCTRAUH4WAP+JWgiH5paPHxsnnVI84HxZmduTILA7rpX
DhjvLpr3Etiga+kFpaHpaPi8TD8SHkXoUsCjvxInebnMMTzD9joiFgOgyY9mpFui
TdaBJQbpdqQACj7LzTWb4OE4y2BThihCQRxEV+ioratF4yUQvNs+ZUH7G6aXD+u5
dHn5HrwdVw1Hr8Mvn4dGp+smWg9WY7ViYG4A++MnESLn/pmPNPW56MORcr3Ywx65
LvKRRFHQV80MNNVIIb/bE/FmJUNS0nAiNs2fxBx1IK1jcmMGDw4nztJqDby1ORrp
0XZ60Vzk50lJLVU3aPAaOpg+VBeHVOmmJ1CJeyAvP/+/oYtKR5j/K3tJPsMpRmAY
QqszKbrAKbkTidOIijlBO8n9pu0f9GBj39ItVQGL
-----END CERTIFICATE-----
T
}
krul() {                                         # curl; kent de Toon de certificaten van GitHub niet (oude bundel), dan met de wortelcertificaten hieronder. Controle gaat nooit uit.
  case "$1" in https://*) PR="--proto =https --proto-redir =https" ;; *) PR="" ;; esac; adr=$1; shift
  if [ -n "$CA" ]; then curl -fsSL -4 $PR --cacert "$CA" --connect-timeout 15 --speed-limit 300 --speed-time 45 "$@" "$adr" 2>> "$W/curl.log"; return $?; fi
  curl -fsSL -4 $PR --connect-timeout 15 --speed-limit 300 --speed-time 45 "$@" "$adr" 2>> "$W/curl.log"; rc=$?
  case $rc in 35|60|77|83) wortels > "$W/wortels.pem"; curl -fsSL -4 $PR --cacert "$W/wortels.pem" --connect-timeout 15 --speed-limit 300 --speed-time 45 "$@" "$adr" 2>> "$W/curl.log"; r2=$?
    [ $r2 = 0 ] || return $rc; CA=$W/wortels.pem; export CURL_CA_BUNDLE="$CA"; let_op "De certificaten op deze Toon zijn verouderd. Ik gebruik de meegeleverde, de controle blijft aan."; return 0 ;; esac
  return $rc
}
netfout() {                                      # netfout <curl-code>: uitleg
  case "$1" in 6|7|28) echo "geen verbinding met internet, of GitHub geeft geen antwoord" ;; 22) echo "het bestand staat niet op GitHub" ;; 23) echo "geen ruimte om het op te slaan" ;;
    35|51|60|77|83) [ "$(date +%Y)" -ge 2026 ] && echo "de beveiligde verbinding is niet te vertrouwen; gebruik --offline (zie INSTALLATIE.md)" || echo "de klok van de Toon staat verkeerd ($(date '+%d-%m-%Y')), daardoor zijn certificaten ongeldig" ;; *) echo "de verbinding viel weg (code $1)" ;; esac
}
naam_ok() { case "$1" in ''|.*|*[!A-Za-z0-9._-]*) return 1 ;; esac; }
haal() {                                         # haal <naam> <sha256 of leeg> <bytes of 0>: het gecontroleerde bestand staat daarna in $BESTAND
  naam_ok "$1" || mis "De lijst van deze versie klopt niet."
  if [ -n "$OFF" ]; then BESTAND=$OFF/$1; [ -f "$BESTAND" ] || return 22; [ -z "$2" ] || [ "$(som "$BESTAND")" = "$2" ] || return 90; return 0; fi
  WERKMAP=$W; [ "$(vrij_van "$W")" -ge $(($3 / 1024 + 3000)) ] || { [ $FASE != begin ] && [ "$(vrij_van "$D")" -ge $(($3 / 1024 + 2000)) ] && WERKMAP=$T || return 23; }      # past het niet in het werkgeheugen, dan op de opslag
  BESTAND=$WERKMAP/$1; [ -n "$2" ] && [ -f "$BESTAND" ] && [ "$(som "$BESTAND")" = "$2" ] && return 0
  rm -f "${BESTAND:?}"; k=0; rc=1
  while [ $k -lt 4 ]; do k=$((k + 1)); [ $k = 1 ] || { sleep "${UZ_WACHT:-4}"; log "opnieuw: $1 (poging $k)"; }
    if [ -s "$BESTAND.deel" ]; then krul "$B/$1" -C - -o "$BESTAND.deel"; else krul "$B/$1" -o "$BESTAND.deel"; fi; rc=$?      # een onderbroken download gaat verder waar hij was
    if [ $rc = 0 ]; then if [ -z "$2" ] || [ "$(som "$BESTAND.deel")" = "$2" ]; then mv -f "$BESTAND.deel" "$BESTAND"; return 0; fi; rm -f "${BESTAND:?}.deel"; rc=90; [ $k -lt 2 ] || break; continue; fi
    case $rc in 22|51|60|77|23) rm -f "${BESTAND:?}.deel"; break ;; 33|36) rm -f "${BESTAND:?}.deel" ;; esac; done
  rm -f "${BESTAND:?}.deel"; return $rc
}
klaar_met() { [ -n "$OFF" ] || rm -f "${1:?}"; }     # ruimt een binnengehaald bestand op, nooit iets uit de map van --offline
haal_of_mis() { haal "$1" "$2" "$3"; rc=$?; [ $rc = 0 ] && return 0; [ $rc = 90 ] && mis "$4 kwam beschadigd binnen (de controlesom klopt niet). Dat bestand is niet gebruikt."; [ $rc = 23 ] && mis "$4: te weinig ruimte om het binnen te halen."; [ -n "$OFF" ] && mis "$4: $1 ontbreekt in $OFF."; mis "$4 ophalen lukte niet: $(netfout $rc)."; }
echt() { openssl dgst -sha256 -verify "$W/sleutel.pub" -signature "$2" "$1" > /dev/null 2>&1; }
v() { sed -n "s/^$1=//p" "$W/versie.txt" | head -n 1; }
p() { sed -n "s/^$1=//p" "$W/pakket.txt" | head -n 1; }
lijsten() {                                      # lijsten <model>: de ondertekende lijsten van deze uitgave
  sleutel_pub > "$W/sleutel.pub"
  for n in versie.txt versie.sig; do haal_of_mis $n "" 0 "De versielijst"; [ "$BESTAND" = "$W/$n" ] || cp "$BESTAND" "$W/$n"; done
  echt "$W/versie.txt" "$W/versie.sig" || mis "De handtekening onder versie.txt klopt niet. Er is niets veranderd."
  V=$(v versie); case "$V" in ''|*[!0-9]*) mis "versie.txt is niet te lezen." ;; esac; VN=$(naam_van "$W/versie.txt" "$V")
  haal pakket.txt "" 0; rc=$?; [ $rc != 22 ] || mis "Versie $VN heeft nog geen bestanden voor installeren op de Toon zelf. Gebruik zolang de route met een computer."
  [ $rc = 0 ] || mis "De pakketlijst ophalen lukte niet: $(netfout $rc)."; [ "$BESTAND" = "$W/pakket.txt" ] || cp "$BESTAND" "$W/pakket.txt"
  haal_of_mis pakket.sig "" 0 "De handtekening van de pakketlijst"; [ "$BESTAND" = "$W/pakket.sig" ] || cp "$BESTAND" "$W/pakket.sig"
  echt "$W/pakket.txt" "$W/pakket.sig" || mis "De handtekening onder pakket.txt klopt niet. Er is niets veranderd."
  [ "$(p pakket)" = 1 ] || mis "Dit script is te oud voor deze uitgave. Haal op-toon.sh opnieuw op."
  [ "$(p versiesom)" = "$(som "$W/versie.txt")" ] || mis "versie.txt en pakket.txt horen niet bij dezelfde uitgave. Er is niets veranderd."
  n=$(p tag); [ -n "$OFF" ] || [ "$B" != "$BRON_VAST" ] || ! naam_ok "$n" || B=${B%/latest/download}/download/$n      # vast op deze uitgave, ook als er intussen een nieuwe uitkomt; zonder tag vangen de sommen dat op
  haal_of_mis "$(p "inhoud$1")" "$(p "inhoudsom$1")" 500000 "De lijst met beelden"; gzip -dc "$BESTAND" > "$W/inhoud" 2>/dev/null; cp "$BESTAND" "$W/inhoud.gz" 2>/dev/null
  awk 'NF != 4 || $4 !~ /^[A-Za-z0-9_-][A-Za-z0-9._-]*$/ || length($1) != 64 { f = 1 } END { exit f || NR < 1 }' "$W/inhoud" || mis "De lijst met beelden is niet te lezen."
}

# ---------- woonplaats en streek ----------
noordholland() {                                 # Amsterdam is er alleen voor wie in Noord-Holland woont; dezelfde grens als in het programma
  [ -n "$LAT" ] && [ -n "$LON" ] || return 1; awk -v a="$LAT" -v o="$LON" 'BEGIN { n = split("52.31 4.40 52.60 4.55 52.97 4.66 53.22 4.65 53.22 4.98 52.98 4.98 52.93 5.11 52.80 5.13 52.77 5.32 52.66 5.33 52.62 5.10 52.50 5.12 52.44 5.16 52.37 5.07 52.34 5.10 52.315 5.25 52.27 5.265 52.258 5.245 52.20 5.215 52.185 5.13 52.185 5.05 52.24 5.045 52.29 5.01 52.285 4.93 52.24 4.87 52.225 4.80 52.245 4.71 52.24 4.66 52.205 4.57 52.225 4.55 52.29 4.605 52.312 4.595 52.312 4.50", p, " ") / 2; j = n; r = 0; for (i = 1; i <= n; i++) { y1 = p[i*2-1]; x1 = p[i*2]; y2 = p[j*2-1]; x2 = p[j*2]; if ((y1 > a) != (y2 > a) && o < (x2 - x1) * (a - y1) / (y2 - y1) + x1) r = !r; j = i } exit !r }'
}
streek() {                                       # hetzelfde lijstje als in het programma
  [ -n "$LAT" ] && [ -n "$LON" ] || { echo dorp; return; }
  if noordholland; then awk -v a="$LAT" -v o="$LON" 'BEGIN { n = split("53.07 4.80 15 52.96 4.76 6 52.37 4.52 5 52.62 4.62 4 52.67 4.64 3 52.80 4.68 5 52.46 4.58 3", t, " "); r = "amsterdam"; for (i = 1; i < n; i += 3) { x = (o - t[i+1]) * 68; y = (a - t[i]) * 111.2; if (sqrt(x*x + y*y) < t[i+2]) r = "kust" } if (r == "amsterdam") { n = split("52.86 4.83 9 52.73 4.93 7", t, " "); for (i = 1; i < n; i += 3) { x = (o - t[i+1]) * 68; y = (a - t[i]) * 111.2; if (sqrt(x*x + y*y) < t[i+2]) r = "bollen" } } print r }'; return; fi
  awk -v a="$LAT" -v o="$LON" 'BEGIN { n = split("51.92 4.48 30 rotterdam 52.08 4.31 28 denhaag 52.09 5.12 27 utrecht 52.29 6.75 27 twente 53.22 6.57 22 groningen 53.32 6.86 24 groningen 53.12 7.03 17 groningen 50.87 5.80 36 maastricht 51.20 5.98 18 maastricht 51.38 6.15 15 maastricht 51.44 5.48 26 eindhoven 51.69 5.30 14 eindhoven 51.57 5.07 17 eindhoven 51.58 4.78 15 eindhoven 51.84 5.86 21 nijmegen 51.98 5.91 19 nijmegen 51.50 3.61 34 kust 51.67 3.92 15 kust 52.24 4.43 7 kust 53.42 5.40 27 kust 53.46 6.05 20 kust 52.257 4.557 9 bollen 52.30 4.58 6 bollen 52.71 5.75 17 bollen 52.52 5.72 14 bollen", t, " "); b = 1; w = "dorp"; for (i = 1; i < n; i += 4) { x = (o - t[i+1]) * 68; y = (a - t[i]) * 111.2; d = sqrt(x*x + y*y) / t[i+2]; if (d < b) { b = d; w = t[i+3] } } print w }'
}
zoek_plaats() {                                  # woonplaats -> nummer en plek op de kaart, zoals FreeToon het zelf ook doet
  q=$(printf '%s' "$1" | tr -d '"\\&#?%\r\n' | sed "s/ /%20/g; s/'/%27/g"); [ -n "$q" ] || return 1
  krul "$BUIEN?query=$q" -m 20 -o "$W/plaats.json" || return 2
  r=$(tr -d '\n' < "$W/plaats.json" | sed 's/},{"id":/}\n{"id":/g' | grep -E '"countrycode":"(NL|BE)"' | sed -n 's/^[^0-9]*\([0-9][0-9]*\),"name":"\([^"]*\)".*"location":{"lat":\([0-9.-]*\),"lon":\([0-9.-]*\)}.*/\1|\3|\4|\2/p' | head -n 1)
  [ -n "$r" ] || return 1; P_ID=${r%%|*}; r=${r#*|}; LAT=${r%%|*}; r=${r#*|}; LON=${r%%|*}; P_NAAM=${r#*|}
}

# ---------- welke beelden ontbreken er, en wat past er ----------
WERELD="dorp rotterdam twente utrecht denhaag groningen maastricht eindhoven nijmegen bollen kust amsterdam"
is_pers() { case "$FS" in ubifs|jffs2|yaffs*) return 0 ;; esac; return 1; }      # deze bestandssystemen persen zelf samen
kb_van() { is_pers && c=1 || c=0; awk -v s="$1" -v c=$c '$3 == s { n = $2; if (c && $4 ~ /\.(txt|bin)$/) n = n / 2; t += n + 600 } END { print int(t / 1024) + (t > 0) }' "$W/anders"; }      # opslag (kB) die een set nog vraagt
set_veld() { sed -n "s/^set$MODEL=//p" "$W/pakket.txt" | awk -F'|' -v s="$1" -v k="$2" '$1 == s { print $k; exit }'; }      # naam|bestand|bytes|sha256
vergelijk() {                                    # $W/inhoud -> $W/wil (alles behalve weggelaten apps) en $W/anders (wat daarvan ontbreekt of niet klopt)
  if [ -n "$WZONDER" ]; then for x in $WZONDER; do echo "$x"; done; else sed -n 's/^appweg=//p' "$D/pano.cfg" 2>/dev/null; fi | grep -v '^geen$' > "$W/weg"
  awk -v wf="$W/weg" 'BEGIN { while ((getline l < wf) > 0) weg[l] = 1 } { g = $4; sub(/\.jpg$/, "", g); sub(/_a$/, "", g); if ($4 == "haltes.txt") g = "vertrek"; else if (g == "kam_formule1") g = "formule"; else sub(/^[^_]*_/, "", g); if (!(g in weg)) print }' "$W/inhoud" > "$W/wil"
  M=$D/wxart; [ -d "$M" ] || { mkdir -p "$W/leeg"; M=$W/leeg; }; ls "$M" > "$W/er"
  awk -v ef="$W/er" 'BEGIN { while ((getline l < ef) > 0) er[l] = 1 } $4 in er' "$W/wil" > "$W/nakijken"
  awk '{ print $1 "  " $4 }' "$W/nakijken" > "$W/nakijken.som"; ( cd "$M" && sha256sum -c "$W/nakijken.som" 2>/dev/null ) | sed -n 's/: FAILED.*$//p' > "$W/fout"
  awk -v ef="$W/er" -v ff="$W/fout" 'BEGIN { while ((getline l < ef) > 0) er[l] = 1; while ((getline l < ff) > 0) fo[l] = 1 } !($4 in er) || ($4 in fo)' "$W/wil" > "$W/anders"
  HEEFT=$(awk '{ print $3 }' "$W/nakijken" | sort -u | tr '\n' ' '); ALLE=$(awk '{ print $3 }' "$W/inhoud" | sort -u | tr '\n' ' ')
}
maak_plaats() {                                  # maak_plaats <kB>: laat uitzichten van andere streken weg (WEGSETS) tot er zoveel is, of tot alleen het dorp, het gekozen uitzicht en dat van de streek over zijn
  for s in $HEEFT; do [ "$PLEK" -lt "$1" ] || return 0; in_lijst $s basis dorp "$KEUZE" "$STREEK" $WEGSETS && continue; WEGSETS="$WEGSETS $s"; PWAWEG="$PWAWEG $s"; n=$(awk -v s=$s '$3 == s { t += $2 } END { print int(t / 1024) }' "$W/nakijken"); PLEK=$((PLEK + n)); done; [ "$PLEK" -ge "$1" ]
}
plan() {                                         # rekent uit wat er moet gebeuren en of het past; stopt voordat er iets veranderd is
  LAT=${LAT:-$(cfg weather_lat)}; LON=${LON:-$(cfg weather_lon)}; KEUZE=$(pcfg uitzicht); STREEK=$(streek); vergelijk
  DOEL=$(v "echt$MODEL"); PROG=0; [ "$(som "$D/toonui")" = "$DOEL" ] || PROG=1
  NIEUW=0; { [ $UIT = 1 ] && [ -s "$D/pano.cfg" ]; } || NIEUW=1      # nog geen Uitzicht: dan horen de begininstellingen erbij
  ZET=0; { [ $NIEUW = 1 ] || [ -n "$WZONDER$WPLAATS" ]; } && ZET=1
  KRAP=700; EXTRA=20480; [ "$MODEL" = 2 ] || { EXTRA=4096; [ $UIT = 1 ] || EXTRA=6144; }      # wat er minstens vrij blijft (kB); voor uitzichten die er nog niet staan ruimer
  PLEK=$VRIJ; progkb=0; if [ $PROG = 1 ]; then n=$(set_veld programma 3); progkb=$((${n:-6000000} / 1024)); is_pers && progkb=$((progkb * 6 / 10))
    [ -f "$D/toonui.prev" ] && [ "$(ls -l "$D/toonui.prev" | awk '{ print $2 }')" = 1 ] && { n=$(($(maat "$D/toonui.prev") / 1024)); is_pers && n=$((n / 2)); PLEK=$((PLEK + n)); }; fi      # de versie daarvoor mag weg
  WEGSETS=""; if [ $MINDER = 1 ]; then for s in $HEEFT; do in_lijst $s basis dorp "$KEUZE" "$STREEK" || { WEGSETS="$WEGSETS $s"; n=$(awk -v s=$s '$3 == s { t += $2 } END { print int(t / 1024) }' "$W/nakijken"); PLEK=$((PLEK + n)); }; done; fi
  PWAKB=0; PWAWEG=""; if [ "$MODEL" = 1 ] && [ "$PWA" != niet ]; then pwa_nodig; if [ -n "$PWAV" ] && { [ -z "$PWANU" ] || nieuwer "$PWAV" "$PWANU"; }; then      # op een Toon 1 gaat de telefoon-app voor op uitzichten van andere streken
    n=$(awk -v h=" $HEEFT basis " 'index(h, " " $3 " ") { t += $2 } END { print int(t / 1024) + 1 }' "$W/anders"); maak_plaats $((PWAPLEK + progkb + n + KRAP + 1000)); fi; fi
  PLEK=$((PLEK - progkb)); [ "$PWA" != wil ] && [ -z "$PWAWEG" ] || { pwa_nodig; [ -n "$PWANU" ] && ! nieuwer "$PWAV" "$PWANU" || PWAKB=$PWAPLEK; PLEK=$((PLEK - PWAKB)); }
  MEE=""; LAAT=""; BIJ=0; for s in $(for x in basis $HEEFT; do echo $x; done | sort -u); do in_lijst $s $WEGSETS && continue; n=$(kb_van $s); [ $n = 0 ] || { MEE="$MEE $s"; BIJ=$((BIJ + n)); }; done
  # eerst wat er al staat gezond maken; past het naast de oude beelden, dan kunnen die bij een fout terug
  if [ $((PLEK - BIJ)) -ge $KRAP ]; then BEWAAR_OUD=1; PLEK=$((PLEK - BIJ)); else BEWAAR_OUD=0      # krap: dan tellen de nieuwe bestanden, en van de vervangen bestanden de grootste set
    n=$(awk -v ef="$W/er" -v m=" $MEE " 'BEGIN { while ((getline l < ef) > 0) er[l] = 1 } index(m, " " $3 " ") { if ($4 in er) { a[$3] += $2; if (a[$3] > g) g = a[$3] } else t += $2 } END { print int((t + g) / 1024) + 1 }' "$W/anders")
    [ $((PLEK - n)) -ge $KRAP ] || { TEKORT=$((KRAP + n - PLEK)); return 1; }; PLEK=$((PLEK - n)); fi
  if [ "$WAT" != update ] || [ "$MODEL" = 2 ]; then for s in $KEUZE $STREEK $WERELD; do in_lijst $s $ALLE || continue; in_lijst $s $MEE $HEEFT $LAAT $WEGSETS && continue; [ $MINDER = 0 ] || in_lijst $s dorp "$KEUZE" "$STREEK" || continue; [ $s != amsterdam ] || noordholland || continue
    n=$(kb_van $s); if [ $((PLEK - n)) -ge $EXTRA ]; then MEE="$MEE $s"; PLEK=$((PLEK - n)); else LAAT="$LAAT $s"; fi; done; fi
  STAAT=0; for s in $HEEFT; do [ $s = basis ] || in_lijst $s $WEGSETS || STAAT=1; done; for s in $MEE; do [ $s = basis ] || STAAT=1; done
  [ $STAAT = 1 ] || { TEKORT=$((EXTRA + $(kb_van dorp) - PLEK)); return 1; }      # zonder een enkel landschap heeft het geen zin
  return 0
}
pwa_nodig() { PWAV=$(p pwaversie); PWAPLEK=$(($(p pwakb) + 0)); busybox --list 2>/dev/null | grep -qx httpd || PWAPLEK=$((PWAPLEK + $(p pwahttpdkb) + 0)); }      # kB opslag; zonder httpd in BusyBox komt er een tweede kopie van de webserver bij
pwa_plan() {                                     # pwa_plan <kB vrij> -> PWAWAT: ja | nee, en waarom
  PWAWAT=nee; pwa_nodig; [ "$PWA" != niet ] || { PWAZEG="overgeslagen (--zonder-pwa)"; return; }
  [ -n "$PWAV" ] || { PWAZEG="zit niet in deze uitgave"; return; }
  if [ -n "$PWANU" ] && ! nieuwer "$PWAV" "$PWANU"; then PWAZEG="$PWANU staat er al, die blijft zoals hij is"; return; fi
  marge=$KRAP; [ "$PWA" = wil ] || [ "$MODEL" = 1 ] || marge=$EXTRA      # op een Toon 1 gaat hij voor
  if [ $(($1 - PWAPLEK)) -ge $marge ]; then PWAWAT=ja; PWAZEG="$PWAV komt erbij${PWANU:+ (nu $PWANU)}"
  else PWAZEG="past niet: $(mb $PWAPLEK) MB nodig en daarna nog $(mb $marge) MB vrij, er is $(mb "$1") MB"; fi
}
toon_plan() {
  kop "Dit gaat er gebeuren"
  if [ $FREETOON = 0 ]; then zeg "FreeToon       $(p freetoon) komt er eerst op, met het installatiescript van de makers"; fi
  if [ $PROG = 0 ]; then zeg "Programma      versie $VN staat er al goed op"; elif [ $UIT = 1 ]; then zeg "Programma      van versie $NUN naar versie $VN"; else zeg "Programma      Uitzicht versie $VN, de gewone FreeToon wordt bewaard"; fi
  n=0; for s in $MEE; do x=$(set_veld $s 3); n=$((n + ${x:-0} / 1024)); done; if [ -n "$MEE" ]; then zeg "Beelden       $MEE (hoogstens $(mb $n) MB ophalen)"; else zeg "Beelden        alles staat er goed op"; fi
  [ -z "$WEGSETS" ] || zeg "Gaan eraf     $WEGSETS"; [ -z "$LAAT" ] || zeg "Past niet     $LAAT"
  [ $NIEUW = 0 ] && zeg "Instellingen   blijven zoals ze zijn$([ -z "$WZONDER" ] || echo ", behalve weggelaten apps: $WZONDER")" || zeg "Instellingen   beginwaarden voor wat er nog niet is"
  pwa_plan $((PLEK + PWAKB)); zeg "Telefoon-app   $PWAZEG"
  zeg "Opslag         $(mb "$VRIJ") MB vrij, na afloop ongeveer $(mb $PLEK) MB"; [ $BEWAAR_OUD = 1 ] || let_op "Het is krap: vervangen beelden kunnen bij een fout niet terug, het programma en je instellingen wel."
}
iets_te_doen() { [ $PROG = 1 ] || [ -n "$MEE" ] || [ $ZET = 1 ] || [ -n "$WEGSETS" ]; }

# ---------- back-up en terugdraaien ----------
EIGEN="uz_keuze toonui.cfg toonui_layout.cfg toonui_dim_layout.cfg toonui.tag pano.cfg uz_nieuw.txt uz_inhoud.gz"
backup() {                                       # de instellingen, briefjes en lijstjes, in een klein bestand; de laatste drie blijven
  mkdir -p "$D/uz_backup" || return 1; chmod 700 "$D/uz_backup"; b="$D/uz_backup/instellingen-$(date +%Y%m%d-%H%M%S).tgz"
  ( cd "$D" && L=""; for f in toonui.cfg toonui_layout.cfg toonui_dim_layout.cfg toonui.tag ui_choice pano*.cfg pano*.txt pano*.bin uz_nieuw.txt integrations/*/*.conf; do [ -f "$f" ] && L="$L $f"; done; [ -z "$L" ] || tar cf - $L ) | gzip -c > "$b.deel"
  gzip -t "$b.deel" 2>/dev/null && [ "$(gzip -dc "$b.deel" | tar tf - 2>/dev/null | wc -l)" -ge 1 ] && mv -f "$b.deel" "$b" || { rm -f "${b:?}.deel"; return 1; }
  ls "$D"/uz_backup/instellingen-*.tgz | sort -r | awk 'NR > 3' | while IFS= read -r f; do rm -f "${f:?}"; done; sync; BACKUP=$b
}
uit_backup() {                                   # uit_backup <bestand>: een kwijtgeraakt of leeg instelbestand uit de nieuwste back-up waar het in zit
  mkdir -p "$W/ub"; for f in $(ls "$D"/uz_backup/instellingen-*.tgz 2>/dev/null | sort -r); do gzip -dc "$f" 2>/dev/null | tar tf - 2>/dev/null | grep -qx "$1" || continue
    gzip -dc "$f" | tar xf - -C "$W/ub" "$1" && [ -s "$W/ub/$1" ] && cp "$W/ub/$1" "$D/$1" && return 0; done; return 1
}
herstart() { mkdir -p "$R"; touch "$R/toonui_restart"; killall toonui 2>/dev/null; return 0; }
loopt() {                                        # draait het programma, en blijft het draaien? Een oude Toon doet over het opstarten een minuut
  lang=${UZ_VAST:-36}; t=0; vast=0; oud=""; keer=0; stil=0; sleep "${UZ_WACHT:-5}"
  while [ $t -lt 300 ]; do
    q0=""; for q in $(pidof toonui); do grep -q bootpick "/proc/$q/cmdline" 2>/dev/null || q0=$q; done      # het keuzemenu van het opstarten telt niet mee
    [ "$1" != nieuw ] || [ -f "$D/toonui.prev" ] || return 1      # het opstartscript zette na drie snelle crashes zelf de vorige versie al terug
    if [ -n "$q0" ]; then stil=0; else stil=$((stil + 3)); [ $stil -lt "${UZ_STIL:-150}" ] || return 1; fi
    if [ -n "$q0" ] && [ "$q0" = "$oud" ]; then vast=$((vast + 3)); [ $vast -ge "$lang" ] && return 0; else vast=0; [ -n "$q0" ] && { oud=$q0; keer=$((keer + 1)); [ $keer -gt 6 ] && return 1; }; fi
    sleep 3; t=$((t + 3)); done; return 1
}
zet_vast() { mkdir -p "$T/cfg" && for f in $EIGEN; do [ ! -f "$D/$f" ] || cp -p "$D/$f" "$T/cfg/$f" || return 1; done; : > "$T/cfg/klaar"; }
beelden_terug() {
  [ ! -f "$T/nieuw" ] || while IFS= read -r f; do case "$f" in ''|*/*) ;; *) rm -f "${D:?}/wxart/${f:?}" ;; esac; done < "$T/nieuw"
  [ ! -d "$T/oud" ] || for f in "$T"/oud/*; do [ ! -f "$f" ] || mv -f "$f" "$D/wxart/"; done; rmdir "$D/wxart" 2>/dev/null; return 0
}
terugdraaien() {
  echo; echo "  Ik zet alles terug zoals het was."; log "terugdraaien vanaf $FASE"; rm -f "${D:?}/toonui.nw"
  if [ $FASE = wissel ]; then
    if [ $PROG = 1 ]; then [ ! -f "$D/toonui.prev" ] || mv -f "$D/toonui.prev" "$D/toonui"; rm -f "${D:?}/toonui.prev"; fi      # alleen als deze keer het programma wisselde; is hij er niet, dan ging het opstartscript zelf al terug
    if [ -f "$T/cfg/klaar" ]; then for f in $EIGEN; do if [ -f "$T/cfg/$f" ]; then cp -p "$T/cfg/$f" "$D/$f.uz" && mv -f "$D/$f.uz" "$D/$f"; else rm -f "${D:?}/${f:?}"; fi; done; fi
    for f in $ORIG; do rm -f "${D:?}/${f:?}"; done
    [ $UIT = 0 ] || [ "$V" = 0 ] || echo "terug $V" > "$D/uz_klaar.txt"; fi
  if [ $FASE = wissel ] || [ $UIT = 1 ]; then beelden_terug; else let_op "Beelden die al binnen en goed zijn blijven staan; de volgende keer gaat het daar verder."; fi
  sync; [ $FASE != wissel ] || { herstart; loopt && echo "  De Toon draait weer zoals daarvoor." || echo "  Het scherm start nog niet. Herstart de Toon via de shell met: /sbin/reboot"; }
}
einde() {
  rc=$?; trap '' HUP INT TERM; trap - EXIT
  [ $rc = 0 ] || case $FASE in beelden|wissel) terugdraaien ;; esac
  [ -z "${SLOT2:-}" ] || rm -rf "${SLOT2:?}"
  [ -z "$SLOT" ] || { [ $FASE = begin ] || rm -rf "${T:?}"; rm -rf "${W:?}" "${SLOT:?}"; }; [ -z "$HMAP" ] || rm -rf "${W:?}"
  exit $rc
}
bezet_slot() {                                   # hetzelfde slot als de Toon zelf gebruikt (uzbij.sh en de wachter): nooit twee tegelijk
  [ -z "${UZ_SLOT:-}" ] || return 0; s=$R/uz-bezig; if ! mkdir "$s" 2>/dev/null; then o=$(cat "$s/pid" 2>/dev/null)
    if [ -n "$o" ]; then tr '\0' ' ' < "/proc/$o/cmdline" 2>/dev/null | grep -q sh && return 1; else [ -n "$(find "$s" -maxdepth 0 -mmin +1 2>/dev/null)" ] || return 1; fi; rm -rf "${s:?}"; mkdir "$s" || return 1; fi; echo $$ > "$s/pid"; SLOT2=$s
}
wachter_weg() {                                  # FreeToon gekozen: niets zet Uitzicht nog vanzelf terug
  echo freetoon > "$D/uz_keuze"; [ ! -x "$D/inittab_edit.sh" ] || "$D/inittab_edit.sh" drop uzwa > /dev/null 2>&1; rm -f "${D:?}/uz-wacht.sh" "${D:?}/uzbij.sh" "${D:?}/toonui.uitzicht" "${D:?}/uitzicht-terug.sh" "${D:?}/uz_tag"; rm -rf "${D:?}/uz_bewaard"
}
start_werk() {                                   # een tegelijk, en opruimen wat een vorige keer (stroom eraf) bleef liggen
  mkdir -p "$R"; s=$R/uz-op-toon.slot; if ! mkdir "$s" 2>/dev/null; then x=$(cat "$s/pid" 2>/dev/null); [ -n "$x" ] && kill -0 "$x" 2>/dev/null && mis "Dit script is al bezig (proces $x)."; rm -rf "${s:?}"; mkdir "$s" || mis "Kan niet beginnen in $R."; fi
  echo $$ > "$s/pid"; SLOT=$s; rm -rf "${W:?}"; mkdir -p "$W" || mis "Kan $W niet maken."; chmod 700 "$W"; : >> "$LOG"
  { [ $FASE != begin ] || [ $DROOG = 1 ]; } || bezet_slot || mis "De Toon is zelf al bezig (bijwerken of wisselen). Wacht tot dat klaar is."
  ! grep -q " $D/toonui " /proc/mounts 2>/dev/null || mis "De Toon laat nu een kwartier FreeToon zien. Wacht tot Uitzicht terug is, of haal hem even van de stroom."
  ps w 2>/dev/null | grep -v grep > "$W/ps"; grep -q 'uzbij.sh zet' "$W/ps" && ! grep -q "sleep ${UZ_RUIM:-600}" "$W/ps" && mis "De Toon is zelf al aan het bijwerken. Wacht tot dat klaar is."; return 0      # versies voor 6 kennen het slot niet; slaapt hij, dan is hij klaar
}
vorige_keer() {
  [ -d "$T" ] || return 0; [ $DROOG = 0 ] || { let_op "Een vorige keer is halverwege gestopt; dat wordt eerst opgeruimd."; return 0; }
  let_op "Een vorige keer is halverwege gestopt. Dat ruim ik eerst op."; [ "$(cat "$T/fase" 2>/dev/null)" != beelden ] || [ ! -f "$T/was_uitzicht" ] || beelden_terug; rm -f "${D:?}/toonui.nw"; rm -rf "${T:?}"; sync
}

# ---------- controle vooraf ----------
controle() {
  kop "Controle vooraf"; kijk
  case "$MODEL" in 1|2) goed "Dit is een Toon $MODEL (${UZ_UNAME:-$(uname -m)})" ;; retoon) mis "Deze Toon draait ReToon. Dat wordt nog niet ondersteund." ;; tegenstrijdig) mis "Dit apparaat spreekt zichzelf tegen: de processor hoort niet bij $ARCH. Voor de zekerheid doe ik niets." ;; *) mis "Dit is geen Toon 1 of Toon 2. Dit script draait op de Toon zelf; vanaf een computer gebruik je install.sh." ;; esac
  [ "$(id -u)" = 0 ] || mis "Draai dit als root."
  x=""; for c in awk sed grep tar gzip openssl sha256sum df pidof killall sort cut tr wc ln; do heeft $c || x="$x $c"; done; [ -n "$OFF" ] || heeft curl || x="$x curl"; [ -z "$x" ] || mis "Op deze Toon ontbreekt:$x"
  [ $DROOG = 1 ] || ( : > "$D/.uz_proef" ) 2>/dev/null && rm -f "${D:?}/.uz_proef" || mis "Op $D kan niet geschreven worden."
  [ "$MEM" -ge 16000 ] || mis "Er is te weinig werkgeheugen vrij ($(mb "$MEM") MB, 16 MB nodig). Herstart de Toon en probeer het opnieuw."
  goed "$(mb "$VRIJ") MB opslag en $(mb "$MEM") MB geheugen vrij"
  if [ $FREETOON = 0 ]; then let_op "FreeToon staat nog niet op deze Toon. Uitzicht is daar bovenop gebouwd."; elif [ $UIT = 1 ]; then goed "Uitzicht staat erop, versie $NUN"; else goed "FreeToon staat erop, Uitzicht nog niet"; fi
  case "$(cat "$D/ui_choice" 2>/dev/null | tr -d ' \t\r\n')" in qt-gui|qtgui|stock|wasm*|master*) [ $FREETOON = 0 ] || mis "De Toon staat nu ingesteld op het oude Eneco-scherm. Kies eerst FreeToon (keuzemenu bij het opstarten) en start dit daarna opnieuw." ;; esac
}
online() { [ -n "$OFF" ] && goed "Uitgave $VN uit de map, handtekening klopt" || goed "Uitgave $VN, handtekening klopt"; }

# ---------- neerzetten ----------
freetoon_erbij() {
  [ -z "$OFF" ] || mis "FreeToon ophalen gaat niet zonder internet. Zet eerst FreeToon erop (github.com/ToonzDev/freetoon-lvgl)."
  [ "$VRIJ" -ge 14000 ] || mis "Te weinig opslag voor FreeToon: $(mb "$VRIJ") MB vrij, 14 MB nodig."
  kop "FreeToon $(p freetoon) installeren"; haal_of_mis "$(p freetoonscript)" "$(p freetoonsom)" 200000 "Het script van FreeToon"; zeg "Dit duurt een paar minuten."
  ( umask 022; FREETOON_TAG=$(p freetoon) sh "$BESTAND" --download < /dev/null ) > "$W/ft.log" 2>&1; rc=$?; sed -n 's/^@@STEP /  stap /p; s/^@@FAIL /  mislukt: /p' "$W/ft.log"
  [ $rc = 0 ] && [ -x "$D/toonui" ] || { tail -n 5 "$W/ft.log"; mis "FreeToon installeren lukte niet. Aan Uitzicht is nog niets gedaan."; }
  x=0; while [ ! -f "$D/toonui.cfg" ] && [ $x -lt 60 ]; do sleep 3; x=$((x + 3)); done; [ -f "$D/toonui.cfg" ] || : > "$D/toonui.cfg"; goed "FreeToon staat erop"
}
zet_set() {                                      # zet_set <tgz> <lijst met regels uit inhoud>: uitpakken, elk bestand nakijken, dan pas neerzetten
  [ -s "$2" ] || return 0; rm -rf "${T:?}/b"; mkdir -p "$T/b" "$D/wxart" || return 23; awk '{ print $1 "  " $4 }' "$2" > "$W/set.som"
  gzip -dc "$1" 2>/dev/null | tar xf - -C "$T/b" $(awk '{ print $4 }' "$2") 2>> "$W/tar.log"
  n=$( (cd "$T/b" && sha256sum -c "$W/set.som" 2>/dev/null) | grep -c ': OK$'); [ "$n" = "$(awk 'END { print NR }' "$2")" ] || { n=$(vrij_van "$D"); rm -rf "${T:?}/b"; [ "$n" -lt 300 ] && return 23; return 90; }
  awk '{ print $4 }' "$2" > "$W/set.namen"; [ $BEWAAR_OUD = 0 ] || mkdir -p "$T/oud"
  while IFS= read -r f; do if [ -e "$D/wxart/$f" ]; then [ $BEWAAR_OUD = 0 ] || [ -e "$T/oud/$f" ] || mv "$D/wxart/$f" "$T/oud/$f"; else echo "$f" >> "$T/nieuw"; fi; done < "$W/set.namen"
  mv -f "$T"/b/* "$D/wxart/" || return 23; sync; return 0
}
beelden() {
  [ -n "$MEE$WEGSETS" ] || return 0; kop "Beelden"
  for s in $WEGSETS; do awk -v s=$s '$3 == s { print $4 }' "$W/nakijken" | while IFS= read -r f; do rm -f "${D:?}/wxart/${f:?}"; done; goed "$s is eraf"; done
  awk -v m=" $MEE " 'index(m, " " $3 " ")' "$W/anders" > "$W/doen"
  if [ $UIT = 1 ] && [ -n "$(v "beeld$MODEL")" ] && [ -s "$W/doen" ]; then      # bijwerken: eerst het kleine bestand met alleen de verschillen
    if haal "$(v "beeld$MODEL")" "$(v "beeldsom$MODEL")" 3000000; then gzip -dc "$BESTAND" | tar tf - 2>/dev/null > "$W/bt"; awk -v bf="$W/bt" 'BEGIN { while ((getline l < bf) > 0) b[l] = 1 } $4 in b' "$W/doen" > "$W/klein"
      if zet_set "$BESTAND" "$W/klein"; then [ ! -s "$W/klein" ] || goed "$(awk 'END { print NR }' "$W/klein") vernieuwde beelden"; awk -v bf="$W/bt" 'BEGIN { while ((getline l < bf) > 0) b[l] = 1 } !($4 in b)' "$W/doen" > "$W/doen2"; mv -f "$W/doen2" "$W/doen"; fi; klaar_met "$BESTAND"; fi; fi
  a=0; i=0; for s in $MEE; do awk -v s=$s '$3 == s { f = 1 } END { exit !f }' "$W/doen" && a=$((a + 1)); done
  for s in $MEE; do awk -v s=$s '$3 == s' "$W/doen" > "$W/set"; [ -s "$W/set" ] || continue; i=$((i + 1)); n=$(set_veld $s 3); zeg "$i van $a: $s ($(mb $((n / 1024))) MB)"
    haal_of_mis "$(set_veld $s 2)" "$(set_veld $s 4)" "$n" "Beelden $s"; zet_set "$BESTAND" "$W/set"; rc=$?; klaar_met "$BESTAND"
    case $rc in 0) ;; 23) mis "Tijdens het neerzetten van $s raakte de opslag vol." ;; *) mis "De beelden van $s zijn beschadigd en niet gebruikt." ;; esac; done
  goed "Beelden staan goed"
}
instellen() {                                    # je eigen keuzes blijven; alleen bij een nieuwe installatie komen er beginwaarden
  c=$D/toonui.cfg; [ -f "$c" ] || : > "$c"; q=$D/pano.cfg
  if [ $UIT = 0 ]; then for x in wx_background=1 weather_anim_enabled=1 anim_enabled=1 auto_dim_enabled=1 auto_dim_seconds=60 dim_sleep_away_black=1 auto_update_enabled=0; do sleutel "$c" "${x%%=*}" "${x#*=}"; done; fi
  if [ -n "$P_ID" ]; then sleutel "$c" weather_location "$P_NAAM"; sleutel "$c" weather_location_id "$P_ID"; sleutel "$c" weather_lat "$LAT"; sleutel "$c" weather_lon "$LON"; fi; chmod 600 "$c"
  if [ ! -s "$q" ]; then { echo uitzicht=vanzelf; echo dim=0; echo regio=0; echo dorp=1; echo zuinig=0; echo dier=kat; echo indeling=1; echo start=1; echo auto=0; echo dieraan=1; echo agendaaan=0; echo ketelaan=0; echo regel=stroom; [ "$MODEL" = 1 ] && echo regel=kosten || echo regel=lucht; echo regel=belangrijk; echo appuit=geen; echo appweg=geen; } > "$q"; fi
  if [ -n "$WZONDER" ]; then in_lijst vertrek $WZONDER && x='^\(appweg=.*\|regel=bus\)$' || x='^appweg='; { grep -v "$x" "$q"; for y in $WZONDER; do echo "appweg=$y"; done; } > "$q.uz" && mv -f "$q.uz" "$q"; fi
}
indeling() {                                     # stond Uitzicht er eerder, dan jouw indeling van toen; anders die van een nieuwe Uitzicht
  if [ -s "$D/pano.cfg" ] && [ -f "$D/uz_bewaard/toonui_layout.cfg" ]; then for f in toonui_layout.cfg toonui_dim_layout.cfg; do [ ! -f "$D/uz_bewaard/$f" ] || cp -p "$D/uz_bewaard/$f" "$D/$f"; done
  elif [ -s "$D/pano.cfg" ] && [ -s "$D/toonui_layout.cfg" ] && [ "$(cat "$D/uz_keuze" 2>/dev/null)" = uitzicht ]; then :      # FreeToon is er buiten Uitzicht om overheen gezet
  else p layout | tr '~' '\n' > "$D/toonui_layout.cfg"; p dimlayout | tr '~' '\n' > "$D/toonui_dim_layout.cfg"; fi
}
weglaten() {                                     # de plaatjes en gegevens van weggelaten apps
  while IFS= read -r x; do for f in "ico_$x.jpg" "ico_${x}_a.jpg" "kam_$x.jpg" "gr_$x.jpg" "gr_${x}_a.jpg"; do rm -f "${D:?}/wxart/${f:?}"; done; case $x in vertrek) rm -f "${D:?}/wxart/haltes.txt" ;; formule) rm -f "${D:?}/wxart/kam_formule1.jpg" ;; esac; done < "$W/weg"
}
bewaar_origineel() {                             # de gewone FreeToon; dezelfde namen als de installatie vanaf een computer, dus --terug werkt van beide kanten
  ! is_uitzicht "$D/toonui" || return 1
  ORIG=toonui.origineel; rm -f "${D:?}/toonui.origineel"; ln "$D/toonui" "$D/toonui.origineel" 2>/dev/null || cp -p "$D/toonui" "$D/toonui.origineel" || return 1
  for f in toonui.cfg toonui_layout.cfg toonui_dim_layout.cfg toonui.tag; do [ -f "$D/$f" ] && [ ! -f "$D/$f.origineel" ] || continue; cp -p "$D/$f" "$D/$f.origineel" || return 1; ORIG="$ORIG $f.origineel"; done
}
programma() {
  kop "Overstappen"; zeg "Het scherm gaat even uit en start opnieuw. De verwarming werkt gewoon door."
  x=0; ! is_uitzicht "$D/toonui" || x=1; [ $x = $UIT ] || mis "De Toon is intussen zelf gewisseld. Er is niets veranderd; begin opnieuw."
  if [ $PROG = 1 ]; then rm -f "${D:?}/toonui.prev" "${D:?}/toonui.nw"; gzip -dc "$PROGGZ" > "$D/toonui.nw" 2>/dev/null; sync
    if [ "$(som "$D/toonui.nw")" != "$DOEL" ] && [ $UIT = 0 ] && [ -f "$D/toonui.uitzicht" ]; then rm -f "${D:?}/toonui.uitzicht" "${D:?}/uitzicht-terug.sh" "${D:?}/toonui.nw"; sync; sleep "${UZ_WACHT:-4}"; gzip -dc "$PROGGZ" > "$D/toonui.nw" 2>/dev/null; sync; fi      # de bewaarde vorige Uitzicht pas opgeven als het anders niet past
    [ "$(som "$D/toonui.nw")" = "$DOEL" ] || mis "Het programma past niet op de opslag."; chmod 755 "$D/toonui.nw"; chown 0:0 "$D/toonui.nw" 2>/dev/null; klaar_met "$PROGGZ"; fi
  zet_vast || mis "De instellingen veiligstellen lukte niet."; trap '' HUP INT TERM PIPE; echo wissel > "$T/fase"; FASE=wissel; ORIG=""      # vanaf hier niet meer halverwege stoppen, ook niet als de verbinding wegvalt
  if [ $PROG = 1 ]; then ln "$D/toonui" "$D/toonui.prev" 2>/dev/null || cp -p "$D/toonui" "$D/toonui.prev" || mis "Te weinig ruimte om de vorige versie te bewaren."; fi
  if [ $UIT = 0 ]; then bewaar_origineel || mis "De gewone FreeToon bewaren lukte niet."; indeling; fi
  if [ $PROG = 1 ]; then mv -f "$D/toonui.nw" "$D/toonui" || mis "Het programma neerzetten lukte niet."; rm -f "${D:?}/toonui.good"; fi
  echo uitzicht > "$D/uz_keuze"; echo "uitzicht-$V" > "$D/toonui.tag"; cp "$W/versie.txt" "$D/uz_nieuw.txt"; cp "$W/inhoud.gz" "$D/uz_inhoud.gz" 2>/dev/null; sync
  if [ $ZET = 1 ]; then [ $PROG = 0 ] || { herstart; sleep "${UZ_WACHT:-4}"; }; instellen || mis "De instellingen schrijven lukte niet."; weglaten; sync; fi
  herstart; zeg "Ik kijk of het goed blijft draaien (ongeveer een minuut)."
  loopt "$([ $PROG = 0 ] || echo nieuw)" || mis "Het nieuwe scherm bleef niet draaien."
  FASE=klaar; rm -f "${D:?}/toonui.uitzicht" "${D:?}/uitzicht-terug.sh"; rm -rf "${D:?}/uz_bewaard"; [ $UIT = 0 ] || [ $PROG = 0 ] || echo "ok $V" > "$D/uz_klaar.txt"; rm -rf "${T:?}"; sync; trap 'exit 130' HUP INT TERM; goed "Uitzicht versie $VN draait"
  if [ $PROG = 1 ]; then if [ $UIT = 0 ]; then rm -f "${D:?}/toonui.prev"; elif [ "$MODEL" = 1 ]; then      # Toon 1 is klein: draait hij straks nog, dan mag de vorige versie weg
    nohup sh -c 'sleep "$1"; [ -d "/proc/$2" ] && [ "$(cat "$3/toonui.tag")" = "$4" ] && rm -f "${3:?}/toonui.prev"; sync' uz "${UZ_RUIM:-600}" "$oud" "$D" "uitzicht-$V" > /dev/null 2>&1 < /dev/null & fi; fi
}
pwa_erbij() {                                    # als laatste, en los van de rest: gaat dit mis, dan blijft Uitzicht gewoon staan
  kijk; pwa_plan "$VRIJ"; [ $PWAWAT = ja ] || { zeg "Telefoon-app: $PWAZEG"; return 0; }
  kop "Telefoon-app Toon op Afstand $PWAV"; haal "$(p pwa)" "$(p pwasom)" "$(p pwamaat)"; rc=$?; [ $rc = 0 ] || { let_op "Ophalen lukte niet$([ $rc = 90 ] && echo " (controlesom klopt niet)"). Uitzicht zelf staat goed; probeer later opnieuw met --pwa"; return 1; }
  [ "$(vrij_van "$W")" -ge $(($(p pwakb) + 2000)) ] || { let_op "Te weinig werkgeheugen om de telefoon-app uit te pakken. Uitzicht zelf staat goed."; klaar_met "$BESTAND"; return 1; }
  w=$W/pwa; mkdir -p "$w"; gzip -dc "$BESTAND" | (umask 022; tar xf - -C "$w"); klaar_met "$BESTAND"; [ "$(cat "$w/public/version.txt" 2>/dev/null)" = "$PWAV" ] || { let_op "De telefoon-app was niet uit te pakken."; return 1; }
  had=$PWANU; ( umask 022; sh "$w/public/install.sh" "$w/public" ) > "$W/pwa.log" 2>&1 < /dev/null; rc=$?; rm -rf "${w:?}"; x=${TPWA_DATA:-$D/toon-pwa}
  if [ $rc = 0 ]; then n=$(cat "$x/webname" 2>/dev/null | tr -cd 'A-Za-z0-9_-'); goed "Staat erop. Open op je telefoon: http://ADRES-VAN-DE-TOON/${n:-pwa}/"; return 0; fi
  grep -E 'FOUT|MISLUKT|mislukt|ontbreekt' "$W/pwa.log" | head -n 3; if [ -z "$had" ] && [ -f "$x/app/uninstall.sh" ]; then sh "$x/app/uninstall.sh" > /dev/null 2>&1; let_op "De telefoon-app werkte niet op deze Toon en is weer weggehaald. Uitzicht zelf staat goed."; else let_op "De telefoon-app bijwerken lukte niet. Uitzicht zelf staat goed."; fi; return 1
}
script_bewaren() { haal op-toon.sh "$(p scriptsom)" 100000 && cp "$BESTAND" "$D/op-toon.sh.uz" && chmod 700 "$D/op-toon.sh.uz" && mv -f "$D/op-toon.sh.uz" "$D/op-toon.sh"; klaar_met "$BESTAND"; [ -f "$D/op-toon.sh" ]; }

# ---------- de opdrachten ----------
te_krap() { x=""; [ "$MODEL" != 1 ] || [ $MINDER = 1 ] || [ -z "$HEEFT" ] || x=" Met --minder-uitzichten maak je plaats: dan blijven alleen het dorp, je gekozen uitzicht en dat van je streek."; mis "Te weinig opslag: er is $(mb "$VRIJ") MB vrij, en er komt ongeveer $(mb "$TEKORT") MB tekort. Er is niets veranderd.$x"; }
installeer() {
  controle; [ $WAT != update ] || [ $UIT = 1 ] || mis "Uitzicht staat nog niet op deze Toon. Gebruik --install."
  kop "Uitgave ophalen"; lijsten "$MODEL"; online; [ "$NU" -le "$V" ] || mis "Op deze Toon staat versie $NUN, nieuwer dan uitgave $VN. Ik zet nooit een oudere versie terug."
  if [ $WAT = update ] && [ "$NU" = "$V" ] && [ -z "$WZONDER$WPLAATS" ] && [ $MINDER = 0 ]; then kop "Je bent helemaal bij: versie $VN."; [ "$PWA" != wil ] || [ $DROOG = 1 ] || { KRAP=700; EXTRA=4096; pwa_erbij; }; return 0; fi
  vorige_keer; kijk
  if [ $WAT = herstel ] && [ $DROOG = 0 ] && [ $UIT = 1 ]; then for f in toonui.cfg pano.cfg; do [ -s "$D/$f" ] || { uit_backup $f && { goed "$f was leeg of weg en komt uit de back-up"; HERSTELD=1; }; }; done; kijk; fi
  if [ -n "$WPLAATS" ]; then zoek_plaats "$WPLAATS"; case $? in 0) goed "Woonplaats: $P_NAAM" ;; 1) let_op "Die woonplaats vind ik niet; de plaats blijft zoals hij was." ;; *) let_op "De woonplaats opzoeken lukt nu niet; dat kan straks op de Toon." ;; esac; [ -n "$P_ID" ] || WPLAATS=""; fi
  if [ $FREETOON = 0 ]; then [ -z "$OFF" ] || mis "FreeToon staat nog niet op deze Toon, en dat gaat niet zonder internet. Zet eerst FreeToon erop (github.com/ToonzDev/freetoon-lvgl)."
    if [ $DROOG = 1 ]; then VRIJ=$((VRIJ - 12000)); plan || te_krap; toon_plan; kop "Proefronde: er is niets veranderd."; return 0; fi
    zeg "FreeToon vervangt het Eneco-scherm; bij het opstarten kun je altijd terug naar het oude."; vraag_jn "FreeToon $(p freetoon) installeren, met het script van de makers?" || { echo "  Er is niets veranderd."; return 0; }; freetoon_erbij; kijk; fi
  plan || te_krap; [ $HERSTELD = 0 ] || ZET=1; toon_plan
  [ $DROOG = 0 ] || { kop "Proefronde: er is niets veranderd."; return 0; }
  if ! iets_te_doen; then kop "Alles staat al goed: versie $VN."; pwa_erbij; [ -f "$D/op-toon.sh" ] || script_bewaren; return 0; fi
  vraag_jn "Zo doen?" || { echo "  Er is niets veranderd."; return 0; }
  kop "Voorbereiden"; backup && goed "Back-up van je instellingen: $BACKUP" || mis "De back-up maken lukte niet. Er is niets veranderd."
  PROGGZ=""; if [ $PROG = 1 ]; then haal_of_mis "$(v "prog$MODEL")" "$(v "som$MODEL")" "$(v "maat$MODEL")" "Het programma"; PROGGZ=$BESTAND; goed "Programma opgehaald en gecontroleerd"; fi
  if [ -n "$PWAWEG" ]; then haal "$(p pwa)" "$(p pwasom)" "$(p pwamaat)" || { let_op "De telefoon-app ophalen lukt nu niet. Dan blijven je uitzichten gewoon staan."; PWA=niet; plan || te_krap; }; fi      # eerst binnen, dan pas uitzichten weg
  mkdir -p "$T" || mis "Kan $T niet maken."; [ $UIT = 0 ] || : > "$T/was_uitzicht"; echo beelden > "$T/fase"; FASE=beelden; beelden; programma
  pwa_erbij; script_bewaren && zeg "Dit script staat voor later in $D/op-toon.sh"
  kop "Klaar. Veel plezier met je Toon!"; [ "$(pcfg start)" != 1 ] || [ $NIEUW = 0 ] || zeg "Loop nu naar de Toon: daar staan vijf korte vragen klaar."
}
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
naar_freetoon() {                                # de bewaarde FreeToon terug; lukt dat niet, dan blijft Uitzicht staan
  wachter_weg
  o=$D/toonui.origineel; if [ ! -f "$o" ]; then
    let_op "De gewone FreeToon is op deze Toon niet bewaard. Ik haal hem opnieuw op bij de makers."; lijsten "$MODEL"; n=$(som "$D/toonui"); freetoon_erbij; [ "$(som "$D/toonui")" != "$n" ] || mis "FreeToon terugzetten lukte niet."; else
    rm -f "${D:?}/toonui.uz" "${D:?}/toonui.prev"; ln "$o" "$D/toonui.uz" 2>/dev/null || cp -p "$o" "$D/toonui.uz" || mis "Te weinig ruimte om FreeToon terug te zetten."; chmod 755 "$D/toonui.uz"
    zet_vast || mis "De instellingen veiligstellen lukte niet."; ln "$D/toonui" "$D/toonui.prev" 2>/dev/null || cp -p "$D/toonui" "$D/toonui.prev" || mis "Te weinig ruimte."; ORIG=""; V=0; trap '' HUP INT TERM PIPE; FASE=wissel; mv -f "$D/toonui.uz" "$D/toonui"; fi
  for f in toonui_layout.cfg toonui_dim_layout.cfg toonui.tag; do if [ -f "$D/$f.origineel" ]; then cp -p "$D/$f.origineel" "$D/$f"; else rm -f "${D:?}/${f:?}"; fi; done
  for x in auto_update_enabled wx_background; do n=$(sed -n "s/^$x=//p" "$D/toonui.cfg.origineel" 2>/dev/null | head -n 1); sleutel "$D/toonui.cfg" $x "${n:-0}"; done; rm -f "${D:?}/uz_nieuw.txt" "${D:?}/uz_klaar.txt"; sync
  weg_terug; water_terug; herstart; zeg "Ik kijk of FreeToon goed start."; loopt || mis "FreeToon bleef niet draaien."
  FASE=klaar; rm -f "${D:?}/toonui.prev" "${D:?}/uz_inhoud.gz"; rm -rf "${T:?}" "${D:?}/wxart"; sync; trap 'exit 130' HUP INT TERM; goed "De gewone FreeToon is terug"
}
terug() {
  controle; [ $UIT = 1 ] || mis "Uitzicht staat niet op deze Toon; er is niets terug te zetten."; kop "$([ $WAT = verwijder ] && echo "Uitzicht helemaal verwijderen" || echo "Terug naar de gewone FreeToon")"
  if [ $WAT = verwijder ]; then zeg "Het programma, de beelden, je indeling, briefjes en lijstjes van Uitzicht gaan weg."; zeg "Een back-up daarvan blijft in $D/uz_backup. Foto's en tekeningen blijven ook."; else zeg "Je instellingen, briefjes en lijstjes blijven, voor als je Uitzicht later weer wilt."; fi
  [ $DROOG = 0 ] || { kop "Proefronde: er is niets veranderd."; return 0; }
  vraag_jn "Doorgaan?" || { echo "  Er is niets veranderd."; return 0; }; vorige_keer; backup && goed "Back-up: $BACKUP" || mis "De back-up maken lukte niet. Er is niets veranderd."; naar_freetoon
  if [ $WAT = verwijder ]; then for f in "$D"/pano*.cfg "$D"/pano*.txt "$D"/pano*.bin "$D"/uz_*.txt "$D"/toonui*.origineel "$D/op-toon.sh"; do [ ! -f "$f" ] || rm -f "${f:?}"; done
    if [ -n "$PWANU" ]; then x=${TPWA_DATA:-$D/toon-pwa}/app/uninstall.sh; if [ "$PWA" = wil ] && [ -f "$x" ]; then cp "$x" "$W/pwa-weg.sh"; sh "$W/pwa-weg.sh" > /dev/null 2>&1 && goed "De telefoon-app is ook weg (de instellingen ervan blijven in $D/toon-pwa)"; else zeg "De telefoon-app $PWANU blijft staan. Ook weg: sh $x"; fi; fi; sync; kop "Uitzicht is van deze Toon af."
  else kop "Klaar. Opnieuw Uitzicht: sh op-toon.sh --install"; fi
}
beelden_tel() { x=onbekend; HEEFT=onbekend; [ -f "$D/uz_inhoud.gz" ] || return 0; gzip -dc "$D/uz_inhoud.gz" > "$W/inhoud" 2>/dev/null; vergelijk; x=$(awk -v h=" $HEEFT " 'index(h, " " $3 " ") { n++ } END { print n + 0 }' "$W/anders"); }
status() {
  kijk; kop "Uitzicht op deze Toon"; zeg "Toon           $MODEL"; zeg "FreeToon       $([ $FREETOON = 1 ] && echo ja || echo nee)"
  zeg "Uitzicht       $([ $UIT = 1 ] && { [ "$NU" = 0 ] && echo "ja, versie onbekend" || echo "versie $NUN"; } || echo nee)"; zeg "Telefoon-app   ${PWANU:-nee}"; zeg "Opslag         $(mb "$VRIJ") MB vrij"; zeg "Geheugen       $(mb "$MEM") MB vrij"
  [ ! -d "$D/wxart" ] || zeg "Beelden        $(ls "$D/wxart" | wc -l | tr -d ' ') bestanden, $(mb "$(du -sk "$D/wxart" | awk '{ print $1 }')") MB"
  zeg "Terug kan      $([ $UIT = 0 ] && echo "niet nodig" || { [ -f "$D/toonui.origineel" ] && echo "ja, naar de bewaarde FreeToon" || echo "alleen door FreeToon opnieuw op te halen"; })"; zeg "Back-ups       $(ls "$D"/uz_backup/instellingen-*.tgz 2>/dev/null | wc -l | tr -d ' ')"
  [ ! -d "$T" ] || let_op "Een vorige keer is halverwege gestopt. Draai: sh op-toon.sh --herstel"; zeg "Draait nu      $([ -n "$(pidof toonui)" ] && echo ja || echo nee)"
}
kuis() { sed -E 's/([0-9]{1,3}\.){3}[0-9]{1,3}/<adres>/g; s/([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}/<mac>/g; s/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/<mail>/g; s/[0-9A-Fa-f]{32,}/<code>/g'; }
diagnose() {                                     # alleen vaste vragen met een kort antwoord; nooit de inhoud van instelbestanden
  kijk; jn() { "$@" > /dev/null 2>&1 && echo ja || echo nee; }
  { echo; echo "Diagnose Uitzicht (zonder plaats, namen, adressen en sleutels)"; echo "toon=$MODEL processor=$(uname -m) kernel=$(uname -r | cut -d- -f1)"; echo "busybox=$(busybox 2>&1 | sed -n 's/^BusyBox v\([0-9.]*\).*/\1/p' | head -n 1) curl=$(curl -V 2>/dev/null | awk 'NR == 1 { print $2 }') openssl=$(openssl version 2>/dev/null | awk '{ print $2 }')"
    x=""; for c in awk sed grep tar gzip openssl sha256sum curl df pidof killall nohup; do heeft $c || x="$x $c"; done; echo "ontbrekende programma's:${x:- geen}"
    echo "klok goed=$([ "$(date +%Y)" -ge 2026 ] && echo ja || echo nee)"; echo "opslag: vrij=$(mb "$VRIJ") MB soort=$FS beschrijfbaar=$(jn test -w "$D")"; echo "geheugen: vrij=$(mb "$MEM") MB, tijdelijke opslag=$(mb "$(vrij_van "$R")") MB"
    echo "freetoon=$FREETOON uitzicht=$UIT versie=$NUN programma=$(som "$D/toonui" | cut -c1-12) maat=$(maat "$D/toonui")"; echo "draait=$([ -n "$(pidof toonui)" ] && echo ja || echo nee) keuze=$(cat "$D/ui_choice" 2>/dev/null | tr -cd 'a-z-')"
    echo "bewaard: origineel=$(jn test -f "$D/toonui.origineel") vorige=$(jn test -f "$D/toonui.prev") backups=$(ls "$D"/uz_backup/instellingen-*.tgz 2>/dev/null | wc -l | tr -d ' ') halverwege=$(jn test -d "$T")"
    echo "instellingen: toonui.cfg=$(maat "$D/toonui.cfg") bytes, pano.cfg=$(maat "$D/pano.cfg") bytes, plaats ingevuld=$([ -n "$(cfg weather_lat)" ] && echo ja || echo nee)"
    if [ -d "$D/wxart" ]; then beelden_tel; echo "beelden: aantal=$(ls "$D/wxart" | wc -l | tr -d ' ') soorten=$(echo $HEEFT | wc -w | tr -d ' ') fout of weg=$x"; fi
    echo "telefoon-app=${PWANU:-nee}"
    if [ -n "$OFF" ]; then echo "internet: niet bekeken (--offline)"; elif krul "$B/versie.txt" -m 30 -o "$W/proef" > /dev/null; then echo "github: bereikbaar, certificaten van de Toon $([ -n "$CA" ] && echo "verouderd, de meegeleverde werken" || echo goed), nieuwste versie=$(sed -n 's/^versie=//p' "$W/proef" | head -n 1 | tr -cd 0-9)"; else echo "github: niet bereikbaar ($(netfout $rc))"; fi
    echo "laatste regels van dit script:"; grep -viE 'woonplaats|dorp|amsterdam|kust|rotterdam|twente|utrecht|denhaag|groningen|maastricht|eindhoven|nijmegen|bollen|lisse|hillegom' "$LOG" 2>/dev/null | tail -n 12 | sed 's/^/  /'; } 2>/dev/null | kuis
}
alleen_pwa() {                                   # alleen de telefoon-app; Uitzicht zelf blijft zoals het is. 3 = past niet
  controle; [ $UIT = 1 ] || mis "Uitzicht staat nog niet op deze Toon. Gebruik --install."; kop "Uitgave ophalen"; lijsten "$MODEL"; online; KRAP=1000; EXTRA=1000; pwa_plan "$VRIJ"
  case "$PWAZEG" in "past niet"*) if [ "$MODEL" = 1 ]; then      # een paar uitzichten van andere streken gaan er dan af
    LAT=$(cfg weather_lat); LON=$(cfg weather_lon); KEUZE=$(pcfg uitzicht); STREEK=$(streek); vergelijk; PLEK=$VRIJ; WEGSETS=""; PWAWEG=""; if maak_plaats $((PWAPLEK + KRAP)); then zeg "Om plaats te maken gaan deze uitzichten eraf:$WEGSETS"; if [ $DROOG = 0 ]; then haal "$(p pwa)" "$(p pwasom)" "$(p pwamaat)" || { let_op "De telefoon-app ophalen lukt nu niet. Er is niets veranderd."; exit 4; }; for s in $WEGSETS; do awk -v s=$s '$3 == s { print $4 }' "$W/nakijken" | while IFS= read -r f; do rm -f "${D:?}/wxart/${f:?}"; done; done; sync; sleep 2; VRIJ=$(vrij_van "$D"); else VRIJ=$PLEK; fi; pwa_plan "$VRIJ"; fi; fi ;; esac
  if [ $PWAWAT != ja ]; then zeg "Telefoon-app: $PWAZEG"; case "$PWAZEG" in *"staat er al"*) return 0 ;; *) exit 3 ;; esac; fi
  [ $DROOG = 0 ] || { zeg "Telefoon-app: $PWAZEG"; kop "Proefronde: er is niets veranderd."; return 0; }; pwa_erbij || exit 4
}
haal_alles() {                                   # op een computer of Toon: alles voor een Toon in een map
  case "$HTOON" in 1|2) ;; *) mis "Zeg voor welke Toon: --haal MAP --toon 1 of --toon 2" ;; esac; MODEL=$HTOON; for c in curl openssl awk gzip; do heeft $c || mis "Hier ontbreekt $c."; done
  mkdir -p "$HMAP" || mis "Kan $HMAP niet maken."; HMAP=$(cd "$HMAP" && pwd); W=$HMAP/.uz-tijdelijk; mkdir -p "$W"; kop "Alles voor een Toon $HTOON ophalen naar $HMAP"; lijsten "$HTOON"; online
  { sed -n "s/^set$HTOON=//p" "$W/pakket.txt" | grep -v '^programma|' | awk -F'|' '{ print $2, $4 }'; echo "$(v "prog$HTOON") $(v "som$HTOON")"; [ -z "$(v "beeld$HTOON")" ] || echo "$(v "beeld$HTOON") $(v "beeldsom$HTOON")"; echo "$(p "inhoud$HTOON") $(p "inhoudsom$HTOON")"; echo "op-toon.sh $(p scriptsom)"; [ "$PWA" = niet ] || [ -z "$(p pwa)" ] || echo "$(p pwa) $(p pwasom)"; } > "$W/lijst"
  a=$(awk 'END { print NR }' "$W/lijst"); i=0; while read -r f x; do i=$((i + 1)); if [ -f "$HMAP/$f" ] && [ "$(som "$HMAP/$f")" = "$x" ]; then echo "  $i van $a: $f staat er al"; continue; fi; echo "  $i van $a: $f"; haal_of_mis "$f" "$x" 0 "$f"; mv -f "$BESTAND" "$HMAP/$f"; done < "$W/lijst"
  for f in versie.txt versie.sig pakket.txt pakket.sig; do cp "$W/$f" "$HMAP/$f"; done; kop "Klaar. Zet deze map op de Toon en draai daar: sh MAP/op-toon.sh --install --offline MAP"
}

hoofd() {
  opdracht() { [ -z "$WAT" ] || [ "$WAT" = "$1" ] || { echo "Kies een opdracht: --$WAT of --$1."; exit 2; }; WAT=$1; }
  while [ $# -gt 0 ]; do case "$1" in
    --install|--installeer) opdracht install ;; --update|--bijwerken) opdracht update ;; --herstel) opdracht herstel ;; --verwijder) opdracht verwijder ;; --terug) opdracht terug ;; --status) opdracht status ;; --diagnose) opdracht diagnose ;; --alleen-pwa) opdracht pwa; PWA=wil ;;
    --haal) [ $# -gt 1 ] || { echo "Na --haal hoort een map."; exit 2; }; opdracht haal; HMAP=$2; shift ;; --toon) [ $# -gt 1 ] || { echo "Na --toon hoort 1 of 2."; exit 2; }; HTOON=$2; shift ;;
    --dry-run|--proef) DROOG=1 ;; --ja|-j) JA=1 ;; --pwa) PWA=wil ;; --zonder-pwa) PWA=niet ;; --minder-uitzichten) MINDER=1 ;; --help|-h) gebruik; exit 0 ;;
    --plaats) [ $# -gt 1 ] && [ -n "$2" ] || { echo "Na --plaats hoort een woonplaats."; exit 2; }; WPLAATS=$2; shift ;;
    --zonder) [ $# -gt 1 ] && [ -n "$2" ] || { echo "Na --zonder horen namen van apps, bijvoorbeeld formule,vertrek."; exit 2; }; WZONDER=$(printf '%s' "$2" | tr ',' ' '); shift ;;
    --offline) [ $# -gt 1 ] || { echo "Na --offline hoort een map."; exit 2; }; [ -d "$2" ] || { echo "De map $2 bestaat niet."; exit 2; }; OFF=$(cd "$2" && pwd); shift ;;
    *) echo "Onbekende keuze: $1"; echo; gebruik; exit 2 ;; esac; shift; done
  for x in $WZONDER; do in_lijst "$x" $APPS geen || { echo "Een app met de naam $x ken ik niet. Kies uit: $APPS"; exit 2; }; done
  P_ID=""; LAT=""; LON=""; ORIG=""; BACKUP=""; HERSTELD=0; V=0; VN=""; NUN=""
  trap einde EXIT; trap 'exit 130' HUP INT TERM; echo; echo "  Uitzicht voor Toon"
  [ "$WAT" != haal ] || { haal_alles; exit 0; }
  start_werk; if [ -z "$WAT" ]; then status; case "$MODEL" in 1|2) ;; *) exit 1 ;; esac; WAT=install; fi
  case "$WAT" in install|update|herstel) installeer ;; terug|verwijder) terug ;; status) status ;; diagnose) diagnose ;; pwa) alleen_pwa ;; esac; exit 0
}
APPS="vandaag weer radar agenda aftel vertrek boodschap timer herinner brief nieuws klus ballon reken eten verwarming ketel energie sluip kosten week klimaat slim onderhoud baby code wifi voetbal formule routine beurt dier teken foto memory vier tafels score dobbel sterren rust woord buiten files ovstoring water pakket stroom slimplan budget vorigjaar isolatie kamers zonnepaneel dagboek kind telefoon status zuinig schimmel huischeck eenvoudig"
hoofd "$@"
