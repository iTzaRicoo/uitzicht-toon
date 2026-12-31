# Wat is er veranderd

## 7, 31 december 2026

### Nieuw
- **Indeling, helemaal opnieuw**: elke app kan op het hoofdscherm, hoogstens zestien, in elke maat en vier vormen. Slepen, een bolletje om de maat te veranderen, voorbeelden, en Ongedaan maken. Wat niet past gaat terug.
- **Home Assistant koppelen zonder typen**: de Toon zoekt hem op het netwerk, je scant een code en logt in op Home Assistant zelf.
- **Kamers**: je huis zoals het in Home Assistant is ingedeeld, live. Sloten, garage, poort en alarm vragen een code.
- **Slimme kaart en meldingen**: raam open tijdens het stoken, was klaar, niemand thuis en lampen aan, garage open. Water, rook, koolmonoxide en gas komen altijd schermvullend.
- **De Toon in Home Assistant**, met de integratie [uitzicht-homeassistant](https://github.com/iTzaRicoo/uitzicht-homeassistant): thermostaat, sensoren, scherm, berichten met knoppen, camera in beeld.
- **Samen slim**: de prijs van elk uur, het beste moment, en drie regels en vier apparaten die je kunt aanzetten.

### Hersteld
- Bij een nieuwe installatie op de Toon zelf (0.5 en 6) lag een oude thermostaattegel van FreeToon over het hoofdscherm. Na bijwerken is hij weg.
- Files, OV-storingen en Waterstanden controleren nu het certificaat van de bron. In versie 6 gebeurde dat niet.
- Een regel erbij op het hoofdscherm kon over een ander blok heen vallen.
- Een camerabeeld dat de Toon niet kan lezen gaf eeuwig "Bezig met verbinden".

### Goed om te weten
- Kamers werkt met het gewone adres van Home Assistant in huis (http). Heb je alleen https, dan kan het nog niet.
- Apparaten zonder kamer in Home Assistant staan niet in Kamers; geef ze daar een ruimte.
- De regels van Samen slim voor de verwarming zijn uitgebreid nagespeeld, maar nog niet een winter lang in een huis gebruikt.

## 6, 31 december 2026

### Nieuw
- **Telefoon**: de app Toon op Afstand openen met een code, zien of hij werkt, en hem met een tik op je Toon zetten of bijwerken. Versie 3.8.0 is vijf keer zo klein en past nu ook op een Toon 1, waar hij voorrang heeft op uitzichten van andere steden.
- **Files** (NDW), **OV-storingen** (OVapi) en **Waterstanden** (Rijkswaterstaat), en een kaart op het hoofdscherm als jouw weg of lijn geraakt wordt.
- **Kinderen**: een eigen scherm met gekozen apps, speeltijd per dag en een slot.
- **De Bollenstreek**, een nieuw 3D-landschap.
- **FreeToon**: een kwartier proberen, voorgoed terug, of FreeToon bijwerken. Na een update van FreeToon komt Uitzicht vanzelf terug, zolang je voor Uitzicht hebt gekozen.

### Anders
- Gebouwd op FreeToon 1.0.52 (was 1.0.47).
- Dagboek en Rekenen staan nu onder Gezin.
- Naar buiten en vanbinnen heet deze versie weer hetzelfde: 6.

### Goed om te weten
- Files en OV-storingen vertellen wat er gemeld is; losse vertragingen per trein zitten er niet bij.
- De tabellen met wegen, stations en meetpunten zijn van december 2026.

## 0.5 (bouw 5), 31 december 2026

### Sneller en zuiniger
- De Toon zocht elke drie seconden in dertig dagen geschiedenis naar een keteldruk die veel ketels nooit doorgeven. Dat kostte een Toon 1 13% van zijn processor. Hij wacht nu steeds langer, tot een kwartier. Een ketel die wel een druk geeft merkt hier niets van.
- Het supportrapport van FreeToon werd elke minuut gemaakt, bekeken of niet: 11% van een Toon 1. Nu eens per dag, en op verzoek altijd vers.
- Het rustscherm tekent bij regen minder vaak.
- Profielen Eco, Gebalanceerd, Premium en Automatisch. Automatisch schakelt pas terug na drie drukke minuten en pas weer op na een rustig kwartier.
- Metingen: PERFORMANCE.md.

### Nieuw
- **Slimme kaart** op het hoofdscherm: tips, afval, agenda, weer en energie, gewogen naar het moment van de dag. Vegen voor de volgende, vasthouden voor de instellingen.
- **Buiten**: droog of niet, wandelen, fietsen, was, zonkracht, pollen, schone lucht, ventileren, gladheid en de tuin.
- **Vakanties** per regio tot en met schooljaar 2029-2030, vrije dagen, en waar een extra dag een lang weekend oplevert.
- **Vier kookwekkers** tegelijk, **Avondrondje**, **Op tijd de deur uit**, en een herinnering om de container binnen te halen.
- **Energiestroom**: stroomdiagram, vergelijken tot hetzelfde tijdstip, vooruitzicht met marge, doel per maand, en een contract met de tarieven van 2026 en 2027 en het einde van salderen.
- **Zonnepanelen**: 48 merken, SunSpec, eigen Modbus-registers, MQTT, Home Assistant, HomeWizard, Shelly en P1. Tot vier tegelijk, met zoeken op merk, een proefmeting en uitleg als het niet lukt.
- **Levende landschappen**: licht naar de echte zonnestand, lampen die een voor een aangaan, maan en heldere sterren op hun plek, regen, hagel en sneeuw die van elkaar verschillen, dieren die elke dag anders zijn, en bijzondere dagen. Op 4 mei hangt de vlag halfstok en is het om 20:00 stil.
- **Systeem**: processor, geheugen, opslag, temperatuur, verbinding, en een diagnose zonder persoonsgegevens.
- **Telefoon-app Toon op Afstand** 3.7.1 zit in het pakket, als er genoeg ruimte is.
- **Installeren op de Toon zelf** met `op-toon.sh`: installeren, bijwerken, herstellen, terug, verwijderen, status, diagnose, proefronde en zonder internet.
- Grotere tekst en meer contrast voor de nieuwe schermen.

### Hersteld
- De app Zonnepanelen verdween na een herstart.
- Een omvormer die nog nooit antwoordde verstoorde de dagtelling van de andere.
- De berichtenknop lag over de knop Apps heen.
- Bij onweer flitst niet meer het hele scherm.

### Anders
- Apps heeft vijf tabbladen: Elke dag, Huis en geld, Gezin, Toon en Meer.
- Op het scherm heet deze versie 0.5; vanbinnen is het nummer 5, zodat versie 2 tot en met 4 hem als nieuwer herkennen. Die melden dus "versie 5".

### Goed om te weten
- De omvormers zijn getest met nagebootste omvormers, niet met echte.
- "Vandaag in geld" en het weekrapport tellen teruglevering niet mee; Energiestroom wel.
- Files en storingen in het openbaar vervoer zitten er niet in: er is geen gratis bron gevonden die bruikbaar en toegestaan is.

## v4, 29 december 2026
SAJ-omvormers.

## v3, 29 december 2026
Startvragen, afvalzoeker op postcode, app Zonnepanelen.

## v1 en v2, 28 december 2026
Eerste uitgaven, met bijwerken vanaf het scherm.
