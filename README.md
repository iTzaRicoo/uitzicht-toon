# Uitzicht voor Toon

![Toon 2 aan de muur, met Rotterdam bij zonsondergang](beelden/hero.jpg)

**Je oude Toon wordt het mooiste ding in je woonkamer.** Een levend landschap dat meebeweegt met de echte zon, het weer en de seizoenen. Een thermostaat die je in een oogopslag begrijpt. En ruim zeventig apps voor het hele gezin, zonder abonnement en zonder reclame.

Voor een geroote **Toon 1** of **Toon 2**. Nog niet geroot? [Dat doe ik voor je](https://toonrootentwente.nl). Gratis, open source, gebouwd op [FreeToon](https://github.com/ToonzDev/freetoon-lvgl).

![Links Toon 2, rechts Toon 1](beelden/toon2-en-toon1.jpg)

*Links Toon 2, rechts Toon 1.*

En zo hangt het bij de maker thuis, op twee echte Toons:

![Foto van een echte Toon 2 en Toon 1](beelden/in-het-echt.jpg)

## Nieuw in 14

![Status verbruik per maand, normaal- en daltarief, de weekscore en de ketelpas](beelden/nieuw14.jpg)

- **Normaal- en daltarief.** Twee stroomprijzen? Ze tellen nu overal apart mee, met de tellers van je eigen meter. Zo klopt je bedrag.
- **Status verbruik per maand.** Twaalf maanden naast elkaar: wat je gebruikte tegenover wat er verwacht was. Ontbreekt er een meting, dan zegt hij dat.
- **Weekscore.** Hoe zuinig stond je verwarming deze week? Met een cijfer voor het hele stookseizoen, en waar je het meeste wint.
- **Ketelpas.** Merk, bouwjaar, laatste onderhoud en het nummer van je installateur. Met een bericht bij onderhoud of een storing.
- **Warm water op tijden.** De ketel houdt alleen water warm als jij het nodig hebt. Voor ketels met OpenTherm, en uit tot jij het aanzet.
- **Zonnepanelen per maand.** Doen ze wat er op de offerte stond?

## Nieuw in 13

![Status verbruik op het hoofdscherm en als app, Zuinig stoken en het eenvoudige scherm](beelden/nieuw13.jpg)

- **Status verbruik.** Een duim of een uitroepteken: kom je uit met je termijnbedrag? Alles telt mee, ook al je vaste kosten en de belastingvermindering. Als app, als tegel en als regel op je hoofdscherm.
- **Zuinig stoken.** Een groen blaadje, af en toe een kleine stap om te proberen, en een stookdagboek.
- **Twee dingen die de Toon zelf kan doen**, als jij ze aanzet: Weg nooit te koud laten worden, en even wachten als er een raam openstaat.
- **Schimmelwacht.** Waarschuwt als het dagen te vochtig is tegen koude muren.
- **Scherm op tijd.** 's Avonds vanzelf uit, 's morgens vanzelf aan, op de klok of met de zon mee. Ook via SSH: `sh /mnt/data/scherm.sh tijd 22:30 7:00 8:30`, of `tijd zon+1:00 zon`.
- **Eenvoudig scherm.** Alleen de dag, een heel grote klok en twee grote knoppen. Voor wie al het andere te veel is.
- **Huischeck, albumhoezen en de ventilatie van je airco**, met Home Assistant.

## Nieuw in 12

![Hoofdscherm zonder thermostaat, met de agenda op die plek, en met 8 en 12 apps](beelden/scherm12.jpg)

**Richt je hoofdscherm in via SSH.** Log in op je Toon en typ:

```
sh /mnt/data/scherm.sh                          een menu met alles wat er te kiezen is
sh /mnt/data/scherm.sh zet energie,weer,timer   precies deze apps
sh /mnt/data/scherm.sh zonder thermostaat       iets weghalen
sh /mnt/data/scherm.sh met agenda               iets neerzetten; zonder thermostaat komt hij op die plek
sh /mnt/data/scherm.sh regels stroom,gas,afval  de regels onder de klok
sh /mnt/data/scherm.sh uitzicht rotterdam       het landschap
sh /mnt/data/scherm.sh terug                    laatste verandering ongedaan maken
sh /mnt/data/scherm.sh herstel                  staan er nog tegels van FreeToon? Dan komt Uitzicht weer terug
```

Alles komt vanzelf strak te staan: 1 tot 24 apps, gelijke maten, gelijke tussenruimte. Met de vinger kan het ook: Indelen, **Netjes**. De eerste drie afspraken staan op het hoofdscherm en op het dimscherm.

## Nieuw in 11

- **Elke regel op het scherm nagelopen:** ruim dertig fouten hersteld
- **Herinneringen komen altijd,** ook als je er eerder een wegklikte
- **Geen cijfers zonder meting:** is er niets gemeten, dan staat dat er
- **Eerlijk vergelijken:** het weekrapport telt alleen hele dagen

[Alles wat er veranderd is](CHANGELOG.md)

## Nieuw in 10

![Je Toon op je telefoon: meekijken en tikken](beelden/meekijken.jpg)

- **Kijk mee met je telefoon:** het echte scherm van je Toon, en tik erop alsof je ervoor staat
- **Waakzaam:** een seintje bij vorst in huis, na een stroomstoring, en als vannacht de klok verspringt
- **Toon op Afstand** is donker als je telefoon donker is
- **Steviger:** alle apps zijn samen 1.320 keer gewisseld, en geopend met kapotte en lege gegevens. Twee oorzaken van vastlopen zijn weg

[Alles wat er veranderd is](CHANGELOG.md)

## Nieuw in 9

![Maandbudget, vorig jaar, isolatierapport, pakketjes en de agenda met kleuren](beelden/nieuw9.jpg)

- **Maandbudget** voor stroom en gas, met een seintje op tijd
- **Isolatierapport:** hoe goed houdt je huis zijn warmte vast, en helpt dat nieuwe glas?
- **Vorig jaar:** gebruik je minder gas, of was het gewoon minder koud?
- **Pakketjes:** wat er vandaag komt, met Home Assistant of zelf ingevoerd
- **Een kleur per gezinslid** in de agenda
- **Samen slim** kent nu ook een laadpaal en een thuisbatterij, als je die hebt en kiest
- **Lukt bijwerken niet?** Dan staat er waarom, en wat je kunt doen

[Alles wat er veranderd is](CHANGELOG.md)

## Nieuw in 8

Geen nieuwe apps, wel een grondige controle: alles van 7 is nagelezen en op een echte Toon nagelopen. Het slot van het kinderscherm, alarmen over een open bericht, codes, Samen slim en meer zijn verbeterd. [De hele lijst](CHANGELOG.md).

## Nieuw in 7

![Een zelf ingedeeld hoofdscherm, en hoe je dat maakt](beelden/indelen.jpg)

- **Je hoofdscherm, helemaal van jou:** zet elke app erop, zo groot als je wilt, en rond, zacht, recht of zonder rand
- **Je hele huis op de Toon:** koppel Home Assistant door een code te scannen, en je kamers staan er
- **Je Toon in Home Assistant:** als thermostaat, met sensoren, berichten met knoppen en je deurbelcamera in beeld
- **Samen slim:** het goedkoopste moment van de dag, en verwarming die meedenkt als er niemand thuis is
- **Hersteld:** bij een nieuwe installatie op de Toon zelf lag er een oude tegel van FreeToon over het scherm

[Alles wat er veranderd is](CHANGELOG.md)

## Zelf indelen, zonder iets te hoeven weten

Hou je vinger op het landschap. Dan kan alles:

1. **Tik op App erbij** en kies uit alle apps
2. **Sleep** hem naar zijn plek
3. **Trek aan het gele bolletje** om hem groter of kleiner te maken, en kies een vorm

Een kleine tegel is een plaatje. Maak hem groter en hij vertelt iets: de temperatuur, je volgende afspraak, wat de stroom nu doet. Past iets niet, dan kleurt het rood en gaat het vanzelf terug. Foutje? **Ongedaan maken.** Liever snel klaar? Kies een van de voorbeelden.

## Je hele huis, met Home Assistant

![Kamers, een kamer, een lamp en een bericht](beelden/kamers.jpg)

Open op de Toon Apps, Toon, **Home Assistant**. De Toon zoekt hem op je netwerk, jij scant een code en logt in op Home Assistant zelf. De Toon ziet je wachtwoord nooit en krijgt een eigen sleutel, die je altijd kunt intrekken.

- **Kamers:** lampen, gordijnen, muziek, ventilatoren, sloten, camera's en sensoren, vanzelf ingedeeld zoals in Home Assistant, en live
- **Een seintje als het ertoe doet:** raam open terwijl je stookt, de was is klaar, lampen aan terwijl er niemand is, garage nog open. Water, rook en gas komen altijd groot in beeld
- **Een code** voor alles waarmee iemand binnenkomt: sloten, garage, poort en alarm
- **Valt Home Assistant uit?** Dan werken je thermostaat en je programma gewoon door

De Toon maakt geen geluid bij een alarm. Hij komt erbij, en vervangt je rookmelder niet.

### Je Toon in Home Assistant

Met de gratis integratie **[Uitzicht voor Home Assistant](https://github.com/iTzaRicoo/uitzicht-homeassistant)** verschijnen je Toons daar vanzelf. Laat een bericht met knoppen zien en doe iets met het antwoord, zet de deurbelcamera in beeld, of gebruik de thermostaat in je automatiseringen.

## Samen slim

![Samen slim: de prijs van elk uur en het beste moment](beelden/samenslim.jpg)

Wat kost stroom vandaag, wanneer schijnt de zon op je panelen, wie is er thuis? Samen slim zet het op een rij. En als jij het aanzet, doet hij ook iets:

- niemand thuis: de verwarming naar Weg, en terug zodra de eerste thuiskomt
- een raam open: de verwarming wacht even
- een apparaat op het goedkoopste moment aan, en daarna weer uit
- je auto laden in de goedkoopste uren, en op tijd klaar
- een thuisbatterij laden als stroom goedkoop is, en laten leveren als hij duur is

Alles staat uit tot jij het aanzet, en koos je zelf een temperatuur, dan blijft hij ervan af.

## Bedien je Toon met je telefoon

![Toon op Afstand: bedienen, grafieken, uurprijzen, slim schakelen, stekkers en meldingen](beelden/telefoon-app.jpg)

De app **[Toon op Afstand](https://github.com/iTzaRicoo/pwa)** staat op je Toon zelf. Geen account, geen winkel: open op je Toon Apps, Toon, Telefoon en scan de code. Zet de pagina op je beginscherm en het is een app.

- Thermostaat, weekprogramma, vakantie en boost
- Grafieken van stroom, gas en water, en wat het kost
- Uurprijzen, en stekkers die vanzelf aangaan op goedkope uren of eigen zonnestroom
- Een melding bij rook, ketelstoring, een lage waterdruk of kou in huis
- Ook onderweg, veilig via Tailscale, zonder iets open te zetten in je router

Hij is 1,4 MB en heeft op een Toon 1 voorrang: is er te weinig ruimte, dan gaat er een uitzicht van een andere stad af.

## Een scherm voor de kinderen

![Het kinderscherm](beelden/kinderen.jpg)

Tafels, memory, tekenen, sterren kijken: jij kiest wat mag en hoe lang. De thermostaat en de instellingen zijn dan niet te bereiken. NL-Alert en wekkers komen er wel door. Eruit? Hou het slot drie tellen vast, en als je wilt los je ook nog een rekensom op.

## Snel en zuinig

Sinds 0.5 heeft een Toon 1 in rust 18,6% in plaats van 42,9% van zijn processor nodig, een Toon 2 12,3% in plaats van 21,5%. Gemeten op twee echte Toons. [Alle metingen](PERFORMANCE.md)

## Nieuw landschap: de Bollenstreek

![De Bollenstreek in lente, zomer, herfst en winter](beelden/bollen.jpg)

Tulpen in de lente, graan in de zomer, geploegde velden in de herfst en schaatsijs in de winter. Op een Toon 2 komt hij vanzelf mee. Op een Toon 1 haal je hem met twee tikken op in Mijn Toon, Uitzicht, als er ruimte is.

## Kijk hoe een dag voorbijkomt

![Van nacht tot nacht](beelden/dag.webp)

De lucht kleurt op het moment dat hij buiten kleurt. Lampen gaan aan als het donker wordt. Regent het, dan regent het op je scherm.

## Jouw stad aan de muur

![Negen steden](beelden/steden.jpg)

Rotterdam, Utrecht, Den Haag, Groningen, Maastricht, Eindhoven, Nijmegen, Amsterdam, Twente, de kust of een Hollands dorp. De klok schuift achter de Domtoren, in de winter ligt er sneeuw, en op oudejaarsavond telt hij af met vuurwerk.

![Aftellen naar het nieuwe jaar](beelden/oudjaar.jpg)

## Apps waar je echt iets aan hebt

![Alle apps](beelden/apps.jpg)

![Files, OV-storingen, Waterstanden, Kinderen, Telefoon en FreeToon](beelden/nieuw6.jpg)

![Energiestroom, Buiten en Systeem](beelden/nieuw05.jpg)

![Weer, zonnepanelen, energie en binnenklimaat](beelden/schermen.jpg)

- **Onderweg:** files op jouw wegen, storingen op jouw lijn of station, en de bus bij jou voor de deur
- **Buiten:** hoe lang blijft het droog, pollen, zonkracht, schone lucht en waterstanden
- **Weer en Buienradar:** veertien dagen vooruit, en wanneer het droog is
- **Afval:** vul je postcode in, de Toon vindt zelf je inzamelaar
- **Zonnepanelen:** leest je omvormer rechtstreeks uit, zonder cloud
- **Energie en ketel:** waar komt je stroom vandaan, kom je uit met je termijnbedrag, wat gebruikt er stiekem stroom, en wanneer moet de ketel een beurt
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

## Terug naar FreeToon

![De app FreeToon](beelden/freetoon.jpg)

Uitzicht is een laag over FreeToon heen. In Apps, Toon, FreeToon kun je:

- **een kwartier gewoon FreeToon bekijken.** Daarna komt Uitzicht vanzelf terug, ook als je de stekker eruit haalt
- **voorgoed terug.** Dat kan zonder internet, en je instellingen, briefjes en foto's blijven bewaard. Bedenk je je, dan is het in de shell een regel: `sh /mnt/data/uitzicht-terug.sh`
- **FreeToon bijwerken.** Uitzicht zet zichzelf er daarna weer bovenop, met alles zoals het was

Dat laatste gebeurt ook als je FreeToon op een andere manier bijwerkt. Heb je voor FreeToon gekozen, dan blijft Uitzicht weg.

## Verschil tussen Toon 1 en Toon 2

| | Toon 1 | Toon 2 |
|---|---|---|
| Alle apps | ja | ja |
| Bewegend water, overgangen | stil water, geen overgangen | ja |
| Landschappen | zoveel als er past | alle |
| Telefoon-app erbij | ja, gaat voor op uitzichten van andere steden | ja |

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

**Mag ik FreeToon gewoon bijwerken?** Ja. Uitzicht komt daarna vanzelf terug.

**Kan ik terug?** Ja, met `--terug`. Je instellingen blijven bewaard.

**Kost het iets?** Nee. Alleen het rooten is een betaalde dienst, als je dat niet zelf wilt doen.

## Bron

- `bron/uitzicht-op-freetoon-1.0.52.patch`: alle wijzigingen, tegen FreeToon tag 1.0.52
- `bron/installer`: beide installatiescripts en hun test
- `bron/pwa`: de telefoon-app, vaste versie
- `bench`: de meetsoftware. Zelf bouwen: [BUILD.md](BUILD.md)
- `bron/blender`: de scripts voor de landschappen, figuren en pictogrammen. Luchten: Poly Haven (CC0)

De Toons in de lichte kamer zijn nagetekend naar de echte apparaten; wat erop staat zijn echte schermafdrukken, met voorbeeldgegevens. Geen product van Eneco. Licenties: MIT (`LICENSE`), lettertype Outfit onder OFL (`LICENTIE-Outfit.txt`). Afvalbronnen met dank aan [homeassistant-afvalwijzer](https://github.com/xirixiz/homeassistant-afvalwijzer) (MIT).
