# Uitzicht voor Toon

![Toon 2 aan de muur, met Rotterdam bij zonsondergang](beelden/hero.jpg)

**Je oude Toon wordt het mooiste ding in je woonkamer.** Een levend landschap dat meebeweegt met de echte zon, het weer en de seizoenen. Een thermostaat die je in een oogopslag begrijpt. En vijftig apps voor het hele gezin, zonder abonnement en zonder reclame.

Voor een geroote **Toon 1** of **Toon 2**. Nog niet geroot? [Dat doe ik voor je](https://toonrootentwente.nl). Gratis, open source, gebouwd op [FreeToon](https://github.com/ToonzDev/freetoon-lvgl).

![Links Toon 2, rechts Toon 1](beelden/toon2-en-toon1.jpg)

*Links Toon 2, rechts Toon 1.*

En zo hangt het bij de maker thuis, op twee echte Toons:

![Foto van een echte Toon 2 en Toon 1](beelden/in-het-echt.jpg)

## Nieuw in 0.5

**Sneller en zuiniger.** Een Toon 1 in rust heeft 18,6% in plaats van 42,9% van zijn processor nodig, een Toon 2 12,3% in plaats van 21,5%. Gemeten op twee echte Toons, een kwartier lang. [Alle metingen](PERFORMANCE.md).

![Energiestroom, Buiten, Vakanties en Systeem](beelden/nieuw05.jpg)

- **Slimme kaart:** een ding tegelijk dat er nu toe doet. 's Ochtends wat je aantrekt en welke container, 's avonds het weer van morgen
- **Energiestroom:** zie waar je stroom vandaan komt en heen gaat, wat de maand gaat kosten, en wat het einde van salderen voor jou betekent
- **Buiten:** hoe lang blijft het droog, pollen, zonkracht, schone lucht, en het beste uur om te wandelen of te fietsen
- **Vakanties, vier kookwekkers, een avondrondje** en op tijd de deur uit
- **Zonnepanelen van 48 merken**, tot vier omvormers tegelijk. [Welke, en hoe getest](OMVORMERS.md)
- **Levende landschappen:** de lucht volgt de echte zon, lampen gaan een voor een aan, maan en heldere sterren staan op hun plek, en elke dag loopt er iets anders langs. Met bijzondere dagen, van Koningsdag tot 4 mei

![Zes bijzondere dagen](beelden/dagen05.jpg)

- **Systeem:** hoe gaat het met je Toon, en hoeveel mag hij tekenen: Eco, Gebalanceerd, Premium of vanzelf
- **De telefoon-app [Toon op Afstand](https://github.com/iTzaRicoo/pwa) zit erbij**
- **Installeren kan nu ook op de Toon zelf**, zonder computer

[Alles wat er veranderd is](CHANGELOG.md)

## Kijk hoe een dag voorbijkomt

![Van nacht tot nacht](beelden/dag.webp)

De lucht kleurt op het moment dat hij buiten kleurt. Lampen gaan aan als het donker wordt. Regent het, dan regent het op je scherm.

## Jouw stad aan de muur

![Negen steden](beelden/steden.jpg)

Rotterdam, Utrecht, Den Haag, Groningen, Maastricht, Eindhoven, Nijmegen, Amsterdam, Twente, de kust of een Hollands dorp. De klok schuift achter de Domtoren, in de winter ligt er sneeuw, en op oudejaarsavond telt hij af met vuurwerk.

![Aftellen naar het nieuwe jaar](beelden/oudjaar.jpg)

## Apps waar je echt iets aan hebt

![Alle apps](beelden/apps.jpg)

![Weer, zonnepanelen, energie en binnenklimaat](beelden/schermen.jpg)

- **Weer en Buienradar:** veertien dagen vooruit, en wanneer het droog is
- **Afval:** vul je postcode in, de Toon vindt zelf je inzamelaar
- **Zonnepanelen:** leest je omvormer rechtstreeks uit, zonder cloud
- **Energie en ketel:** wat kost het nu, en wat gebruikt er stiekem stroom
- **Gezin:** agenda van Google, iPhone of Outlook, boodschappen, klusjes, briefjes, wat eten we
- **Kinderen:** tafels oefenen, memory, tekenen, en een ochtendlijstje met plaatjes
- **En meer:** foto's, sterrenhemel, voetbal, timer, slaapritme van de baby

## Zes klokken voor als niemand kijkt

![Zes klokken](beelden/klokken.jpg)

## Is je Toon nog niet geroot?

Uitzicht werkt op een geroote Toon. Dat rooten kan ik voor je doen: kom langs in Borne of stuur hem op. Ook als hij vastloopt of om een activatiecode vraagt.

- **[toonrootentwente.nl](https://toonrootentwente.nl)**: uitleg, prijzen en je Toon aanmelden
- **[Mijn advertentie op Marktplaats](https://www.marktplaats.nl/v/doe-het-zelf-en-verbouw/thermostaten/m2425790586-toon-rooten-of-activeren-betrouwbare-service)**

Rooten is een betaalde dienst. Uitzicht zelf is en blijft gratis.

## Installeren

Nodig: een geroote Toon. Staat FreeToon er nog niet op, dan wordt die eerst opgehaald bij de makers. Gebruik op eigen risico. Alle keuzes staan in [INSTALLATIE.md](INSTALLATIE.md), en gaat er iets mis: [PROBLEEMOPLOSSING.md](PROBLEEMOPLOSSING.md).

### 1. Vanaf een computer
In hetzelfde netwerk als de Toon (Linux, macOS, of Windows met WSL of Git Bash). Het adres staat op de Toon bij Instellingen, Internet. Vervang `192.168.1.50` door dat adres. **Voer dit uit op je computer, niet op de Toon.**

```bash
curl -fsSL https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/install.sh | bash -s -- 192.168.1.50 --ja
```

### 2. Rechtstreeks op de Toon
Log met SSH in op je Toon en voer uit:

```sh
cd /var/volatile/tmp
curl -fL -o op-toon.sh https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/op-toon.sh
sh op-toon.sh
```

Beide manieren maken eerst een reservekopie, controleren de handtekening van de maker en gaan vanzelf terug als er iets misgaat. Daarna stelt je Toon vijf korte vragen.

![De startvragen](beelden/startvragen.jpg)

## Verschil tussen Toon 1 en Toon 2

| | Toon 1 | Toon 2 |
|---|---|---|
| Alle apps | ja | ja |
| Bewegend water, overgangen | stil water, geen overgangen | ja |
| Landschappen | zoveel als er past | alle |
| Telefoon-app erbij | alleen met genoeg vrije ruimte | ja |

## Bijwerken met een tik

De Toon kijkt eens per dag of hier een nieuwere versie staat en meldt dat op het scherm. Een tik op "Nu bijwerken" doet de rest, en je instellingen blijven. Er wordt nooit vanzelf iets geinstalleerd. Hij neemt alleen versies aan die door de maker zijn ondertekend, en start een nieuwe versie niet goed, dan komt de vorige terug.

## Zonnepanelen

SolarEdge, GoodWe, SMA, Huawei, Sungrow, Fronius, Enphase, Growatt, Solis, Deye, Sofar, SolaX, FoxESS, Kostal, SAJ, Victron, Hoymiles, APsystems en nog dertig andere. Staat je merk er niet bij, dan werkt het met een HomeWizard- of Shelly-meter, Home Assistant, MQTT of eigen Modbus-registers. De Toon leest alleen en verandert nooit iets aan je omvormer.

Eerlijk is eerlijk: dit is getest met nagebootste omvormers, nog niet met echte. Per merk staat dat in [OMVORMERS.md](OMVORMERS.md). Werkt de jouwe niet, of juist wel? Laat het weten bij [Issues](https://github.com/iTzaRicoo/uitzicht-toon/issues).

## Afval: welke gemeenten

Getest met echte adressen in alle 342 gemeenten: in bijna 290 komt de kalender vanzelf. Lukt het bij jou niet, plak dan de kalenderlink van je gemeente bij Instellingen, Afval.

## Privacy

Geen account, geen reclame en geen meetgegevens naar ons. [Precies welke adressen je Toon bezoekt en waarom](PRIVACY.md).

## Veelgestelde vragen

**Blijft mijn verwarming gewoon werken?** Ja. De regeling van de Toon zelf blijft zoals hij is; Uitzicht is het scherm ervoor.

**Waarom meldt mijn Toon "versie 5"?** Dat is 0.5. Vanbinnen telt hij in hele getallen door, zodat oudere versies hem herkennen.

**Kan ik terug?** Ja, met `--terug`. Je instellingen blijven bewaard.

**Kost het iets?** Nee. Alleen het rooten is een betaalde dienst, als je dat niet zelf wilt doen.

## Bron

- `bron/uitzicht-op-freetoon-1.0.47.patch`: alle wijzigingen, tegen FreeToon tag 1.0.47
- `bron/installer`: beide installatiescripts en hun test
- `bron/pwa`: de telefoon-app, vaste versie
- `bench`: de meetsoftware. Zelf bouwen: [BUILD.md](BUILD.md)
- `bron/blender`: de scripts voor de landschappen, figuren en pictogrammen. Luchten: Poly Haven (CC0)

De Toons in de lichte kamer zijn nagetekend naar de echte apparaten; wat erop staat zijn echte schermafdrukken, met voorbeeldgegevens. Geen product van Eneco. Licenties: MIT (`LICENSE`), lettertype Outfit onder OFL (`LICENTIE-Outfit.txt`). Afvalbronnen met dank aan [homeassistant-afvalwijzer](https://github.com/xirixiz/homeassistant-afvalwijzer) (MIT).
