# Uitzicht installeren

Er zijn twee routes. Ze doen hetzelfde en je kunt later altijd wisselen.

| | Route A: vanaf een computer | Route B: rechtstreeks op de Toon |
|---|---|---|
| Wat heb je nodig | een computer in hetzelfde netwerk | alleen de shell van de Toon |
| Wat gaat er over het netwerk | het hele pakket (228 MB) naar de computer | alleen wat jouw Toon nodig heeft (Toon 1 hoogstens ongeveer 17 MB, Toon 2 ongeveer 190 MB) |
| Handig als | je alles vooraf wilt kiezen, of een andere Toon wilt kopiëren | je geen computer hebt, of op een volle Toon iets wilt herstellen |

Voor allebei geldt:

- De Toon is al **geroot**. Dat hoort niet bij dit script.
- **Toon 1** of **Toon 2**, met of zonder FreeToon. Staat FreeToon er nog niet op, dan komt die er eerst op met het script van de makers. ReToon wordt nog niet ondersteund.
- Alles wat wordt opgehaald is ondertekend door de maker en wordt gecontroleerd. Klopt er iets niet, dan wordt het niet gebruikt.
- Start het nieuwe scherm niet goed, dan zet de Toon de oude versie terug. Je verwarming werkt intussen gewoon door.

Commando's met werken pas als er een uitgave online staat die deze bestanden heeft. Versie 4 en ouder hebben ze niet.

---

## Route A: vanaf een computer

Linux, macOS, of Windows met WSL of Git Bash. Het adres van je Toon staat op de Toon bij Instellingen, Internet. Vervang `192.168.1.50` door dat adres.

```bash
curl -fsSL https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/install.sh | bash -s -- 192.168.1.50 --ja
```

Het pakket blijft staan in `~/uitzicht-toon`. Daarna kan:

```bash
bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --instellen     # andere keuzes
bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --terug         # terug naar gewoon FreeToon
bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --ja --pwa      # telefoon-app erbij, ook als het krap wordt
bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --ja --zonder-pwa   # zonder telefoon-app
```

---

## Route B: rechtstreeks op de Toon

Log in op de shell van de Toon, als root. Dit haalt het script op en start het:

```sh
cd /var/volatile/tmp
curl -fL -o op-toon.sh https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/op-toon.sh
sh op-toon.sh
```

Het kijkt eerst wat er staat, laat zien wat er gaat gebeuren en vraagt dan of het mag. Na afloop staat het script voor later in `/mnt/data/op-toon.sh`.

Geeft `curl` een fout over het certificaat, zie dan [Zonder internet](#zonder-internet-of-met-een-verouderde-toon). Zet de controle nooit uit met `-k`.

### Opdrachten

| | |
|---|---|
| `--install` | installeren; staat het er al, dan aanvullen en bijwerken |
| `--update` | alleen bijwerken als er een nieuwere versie is |
| `--herstel` | alles nakijken en beschadigde of ontbrekende bestanden terugzetten |
| `--terug` | terug naar gewoon FreeToon; je instellingen en briefjes blijven bewaard |
| `--verwijder` | Uitzicht helemaal weg; FreeToon, foto's, tekeningen en een back-up blijven |
| `--status` | wat staat erop |
| `--diagnose` | verslag om te delen, zonder plaats, namen, adressen of sleutels |

### Erbij te zetten

| | |
|---|---|
| `--dry-run` | laat zien wat er zou gebeuren en verandert niets |
| `--ja` | geen vragen |
| `--plaats Utrecht` | woonplaats voor het weer en de zon (wordt opgezocht bij Buienradar) |
| `--zonder formule,vertrek` | deze apps helemaal weglaten; `--zonder geen` zet ze terug |
| `--pwa` / `--zonder-pwa` | telefoon-app wel of niet |
| `--minder-uitzichten` | op een volle Toon: alleen het dorp, jouw uitzicht en dat van je streek houden |
| `--offline MAP` | alles uit een map halen in plaats van internet |

Voorbeeld in een keer, zonder vragen: `sh op-toon.sh --install --ja --plaats Utrecht --zonder formule,vertrek`

### Hoeveel ruimte

Het script rekent dit vooraf uit en stopt voordat er iets verandert als het niet past.

- **Toon 1:** het programma en de basis nemen ongeveer 10 MB, elk landschap ongeveer 1 MB. Past niet alles, dan komen eerst het dorp en het landschap van je streek; de rest wordt genoemd bij "Past niet".
- **Toon 2:** alles samen ongeveer 175 MB.
- **Een landschap erbij (vanaf versie 6):** Mijn Toon, Uitzicht, Kies. Wat nog niet op je Toon staat is daar grijs. Tik er twee keer op, dan haalt de Toon alleen dat landschap op (Toon 1 ongeveer 1 MB, Toon 2 ongeveer 20 MB) en zet hem aan. Is er te weinig ruimte, dan zegt hij dat en verandert er niets.
- **Telefoon-app:** ongeveer 12 MB extra. Op een Toon 1 past dat meestal niet; dat wordt dan gemeld en overgeslagen. Met `--pwa` gaat de app voor op extra landschappen.

### Zonder internet, of met een verouderde Toon

Oude Toons kennen soms de certificaten van GitHub niet meer. Het script heeft zelf de paar certificaten bij zich die daarvoor nodig zijn. Lukt alleen het eerste `curl`-commando niet, zet dan het script op een andere manier op de Toon, bijvoorbeeld met `scp`. De rest gaat daarna vanzelf goed.

Heeft de Toon helemaal geen internet, haal dan eerst op een andere computer (Linux, macOS of WSL) alles binnen:

```bash
curl -fLO https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/op-toon.sh
sh op-toon.sh --haal uitzicht-map --toon 1        # of --toon 2
```

Zet de map op de Toon (bijvoorbeeld `scp -r uitzicht-map root@192.168.1.50:/var/volatile/tmp/`; de Toon 2-map is te groot voor het werkgeheugen, zet die op `/mnt/data`) en draai daar:

```sh
sh /var/volatile/tmp/uitzicht-map/op-toon.sh --install --offline /var/volatile/tmp/uitzicht-map
```

Ook dan worden de handtekening en alle controlesommen nagekeken. FreeToon moet er in dit geval al op staan.

---

## De telefoon-app

Bij Uitzicht hoort de app [Toon op Afstand](https://github.com/iTzaRicoo/pwa), in een vaste versie (nu v3.8.0, 1,4 MB). Hij komt er vanzelf bij. Op een Toon 1 gaat hij voor: is het krap, dan gaan er uitzichten van andere streken af. Het dorp, je gekozen uitzicht en dat van je eigen streek blijven altijd. Liever niet? Gebruik `--zonder-pwa`.

Staat er al een gelijke of nieuwere versie, dan blijft die staan zoals hij is. Een oudere wordt bijgewerkt en houdt zijn instellingen.

Daarna: op de Toon Apps, Toon, Telefoon, en scan de code. Of open op je telefoon `http://ADRES-VAN-DE-TOON/pwa/`.

Er weer af: `sh /mnt/data/toon-pwa/app/uninstall.sh`

## Home Assistant koppelen

1. Op de Toon: Apps, Toon, **Home Assistant**, Zoek Home Assistant. Tik op de jouwe.
2. Scan de code met je telefoon, op de wifi van thuis, en log in op Home Assistant.
3. Klaar. Open Apps, Huis en geld, **Kamers**.

Staat er weinig in Kamers? Geef je apparaten in Home Assistant een ruimte (Instellingen, Ruimtes). De Toon volgt vanzelf.

Wil je sloten, een garage of een poort openen, kies dan eerst een code in dezelfde app. Zonder code doet de Toon dat niet.

Vindt de Toon niets, dan kun je op `http://ADRES-VAN-DE-TOON:10081/ha` het adres en een sleutel zelf invullen.

**De Toon ook in Home Assistant:** zie [uitzicht-homeassistant](https://github.com/iTzaRicoo/uitzicht-homeassistant).

## FreeToon bijwerken, of terug naar FreeToon

Alles staat in Apps, Toon, FreeToon:

- **Een kwartier proberen.** Je ziet de gewone FreeToon. Daarna, of na een herstart, staat Uitzicht er weer.
- **Terug naar FreeToon.** Werkt zonder internet. Uitzicht blijft bewaard; terug kan in de shell met `sh /mnt/data/uitzicht-terug.sh`.
- **FreeToon bijwerken.** Het installatiescript van de makers haalt de nieuwste stabiele FreeToon op. Uitzicht zet zich er daarna weer bovenop. Je ziet intussen een paar minuten het scherm van FreeToon.

Werk je FreeToon op een andere manier bij, dan komt Uitzicht ook terug, meestal binnen vijf minuten. Daar zorgt een klein script voor (`/mnt/data/uz-wacht.sh`, dat eens per minuut kijkt). Heb je voor FreeToon gekozen, of staat de Toon op het Eneco-scherm, dan doet het niets.

Gaat er iets mis, kijk dan in [PROBLEEMOPLOSSING.md](PROBLEEMOPLOSSING.md).
