# Uitzicht voor Toon

![Toon 2 aan de muur, met Rotterdam bij zonsondergang](beelden/hero.jpg)

**Je oude Toon wordt het mooiste ding in je woonkamer.** Een levend landschap dat meebeweegt met de echte zon, het weer en de seizoenen. Een thermostaat die je in een oogopslag begrijpt. En meer dan veertig apps voor het hele gezin, zonder abonnement en zonder reclame.

Voor een geroote **Toon 1** of **Toon 2**. Nog niet geroot? [Dat doe ik voor je](https://toonrootentwente.nl). Gratis, open source, gebouwd op [FreeToon](https://github.com/ToonzDev/freetoon-lvgl).

![Links Toon 2, rechts Toon 1](beelden/toon2-en-toon1.jpg)

*Links Toon 2, rechts Toon 1.*

En zo hangt het bij de maker thuis, op twee echte Toons:

![Foto van een echte Toon 2 en Toon 1](beelden/in-het-echt.jpg)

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

## Installeren in een regel

Op een computer in hetzelfde netwerk als de Toon (Linux, macOS, of Windows met WSL of Git Bash). Het adres van je Toon staat op de Toon bij Instellingen, Internet. Vervang `192.168.1.50` door dat adres.

```bash
curl -fsSL https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/install.sh | bash -s -- 192.168.1.50 --ja
```

Daarna stelt je Toon vijf korte vragen. Eenmaal beantwoord komen die nooit meer terug.

![De startvragen](beelden/startvragen.jpg)

Nodig: een geroote Toon. Staat FreeToon er nog niet op, dan haalt het script die eerst op bij de makers. Gebruik op eigen risico.

| Meer keuzes | |
|---|---|
| `--plaats Utrecht` | zet de woonplaats alvast goed |
| `--zonder formule,vertrek` | laat apps helemaal weg |
| zonder `--ja` | kies zelf of je de vragen hier of op de Toon beantwoordt |
| `bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --terug` | terug naar gewoon FreeToon |

## Bijwerken met een tik

De Toon kijkt eens per dag of hier een nieuwere versie staat en meldt dat op het scherm. Een tik op "Nu bijwerken" doet de rest, en je instellingen blijven. Er wordt nooit vanzelf iets geinstalleerd. Hij neemt alleen versies aan die door de maker zijn ondertekend, en start een nieuwe versie niet goed, dan komt de vorige terug.

## Zonnepanelen: welke omvormers

SolarEdge, GoodWe, SMA, Huawei, Sungrow, Fronius, Enphase, Solis, Deye, Sofar, Omnik, Zeversolar, APsystems, Hoymiles (OpenDTU of AhoyDTU), Kostal, Growatt (met Modbus), SAJ (R5, Sununo, Suntrio, H1, H2, AS1), Solax X1 en Victron. Of een HomeWizard- of Shelly-meter, daarmee werkt elk merk. De Toon leest alleen en verandert nooit iets aan je omvormer.

Eerlijk is eerlijk: dit is getest met nagebootste omvormers, nog niet met elk echt merk. Werkt de jouwe niet, of juist wel? Laat het weten bij [Issues](https://github.com/iTzaRicoo/uitzicht-toon/issues).

## Afval: welke gemeenten

Getest met echte adressen in alle 342 gemeenten: in bijna 290 komt de kalender vanzelf. Lukt het bij jou niet, plak dan de kalenderlink van je gemeente bij Instellingen, Afval.

## Privacy

Geen account en geen meetgegevens naar ons. Je adres gaat alleen naar het adressenregister van het Kadaster en naar je afvalinzamelaar, je woonplaats naar Buienradar. De rest blijft op je Toon.

## Bron

- `bron/uitzicht-op-freetoon-1.0.47.patch`: alle wijzigingen, tegen FreeToon tag 1.0.47
- `bron/installer`: het installatiescript zonder inhoud
- `bron/blender`: de scripts voor de landschappen, figuren en pictogrammen. Luchten: Poly Haven (CC0)

De Toons in de lichte kamer zijn nagetekend naar de echte apparaten; wat erop staat zijn echte schermafdrukken, met voorbeeldgegevens. Geen product van Eneco. Licenties: MIT (`LICENSE`), lettertype Outfit onder OFL (`LICENTIE-Outfit.txt`). Afvalbronnen met dank aan [homeassistant-afvalwijzer](https://github.com/xirixiz/homeassistant-afvalwijzer) (MIT).
