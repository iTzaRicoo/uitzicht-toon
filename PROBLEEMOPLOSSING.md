# Problemen oplossen

Begin altijd hiermee, op de Toon: `sh /mnt/data/op-toon.sh --status`. Beschadigde of ontbrekende bestanden, een zwart landschap of lege plaatjes los je meestal op met `sh /mnt/data/op-toon.sh --herstel`. (Staat het script er niet, zie [INSTALLATIE.md](INSTALLATIE.md), route B.)

## Meldingen van op-toon.sh

| Melding | Wat het betekent | Wat je doet |
|---|---|---|
| De handtekening klopt niet | De bestanden zijn niet van de maker, of beschadigd | Niets forceren. Later opnieuw proberen; blijft het, meld het dan bij Issues |
| De controlesom klopt niet | Een bestand kwam beschadigd binnen | Nog eens starten |
| versie.txt en pakket.txt horen niet bij dezelfde uitgave | Er kwam net een nieuwe versie uit, of je map is een mengsel | Even wachten, of de map opnieuw maken met `--haal` |
| Versie … heeft nog geen bestanden voor installeren op de Toon zelf | Die uitgave is van voor deze route | Gebruik de route met een computer |
| De beveiligde verbinding is niet te vertrouwen | De Toon of iets in je netwerk zit tussen de verbinding | Gebruik `--offline`. Zet de controle nooit uit |
| De klok van de Toon staat verkeerd | Certificaten lijken dan ongeldig | Laat de Toon de tijd ophalen of zet de klok goed, en probeer opnieuw |
| Geen verbinding met internet | GitHub is niet bereikbaar | Wifi nakijken; anders `--offline` |
| Te weinig opslag | Er is uitgerekend dat het niet past; er is niets veranderd | Op een Toon 1: `--minder-uitzichten`. Helpt dat niet: foto's of winkel-apps opruimen |
| Te weinig werkgeheugen | Er draait te veel | De Toon herstarten en meteen opnieuw proberen |
| Het nieuwe scherm bleef niet draaien | De nieuwe versie startte niet; de oude staat er weer op | `--diagnose` draaien en het verslag bij Issues zetten |
| Een vorige keer is halverwege gestopt | De stroom of de verbinding viel weg | `--herstel` |
| De Toon staat nu ingesteld op het oude Eneco-scherm | FreeToon draait nu niet, dus er valt niets te controleren | De Toon herstarten, in het keuzemenu FreeToon kiezen, en opnieuw beginnen |
| Dit script is al bezig | Er draait er nog een | Wachten. Na een herstart van de Toon is dat vanzelf over |

## De verbinding viel weg tijdens het installeren

- Tijdens het ophalen: je oude scherm draait nog. Start het script opnieuw; wat goed binnen is wordt bij een eerste installatie niet nog eens gehaald.
- Tijdens "Overstappen": het script maakt het zelf af. Wacht twee minuten en kijk met `--status`.

## De telefoon-app

- **"Past niet"**: de app heeft ongeveer 12 MB nodig. Op een Toon 1 is dat er zelden. `--install --pwa` probeert het toch en laat dan nieuwe landschappen voor.
- **"Werkte niet op deze Toon en is weer weggehaald"**: de zelftest van de app mislukte. Uitzicht heeft daar geen last van.
- **Pagina opent niet**: staat je telefoon op hetzelfde netwerk? `sh /mnt/data/toon-pwa/app/selftest.sh` vertelt wat er mis is.

## Terug naar hoe het was

- Naar gewoon FreeToon: `sh /mnt/data/op-toon.sh --terug`
- Naar het oude Eneco-scherm: herstart de Toon en kies dat in het keuzemenu
- Instellingen: bij elke wijziging komt er een back-up in `/mnt/data/uz_backup`; de laatste drie blijven. Terugzetten: `cd /mnt/data && gzip -dc uz_backup/instellingen-DATUM.tgz | tar xf -` en daarna de Toon herstarten

## Hulp vragen

Draai `sh /mnt/data/op-toon.sh --diagnose` en plak de uitvoer bij [Issues](https://github.com/iTzaRicoo/uitzicht-toon/issues). Er staan geen woonplaats, namen, netwerkadressen, wachtwoorden of agendalinks in. Lees het voor de zekerheid zelf even door. Deel nooit `toonui.cfg` of een back-up: daar staan die wel in.
