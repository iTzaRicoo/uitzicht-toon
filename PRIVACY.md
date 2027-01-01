# Privacy

Uitzicht is gratis en open source. Er is geen account, geen abonnement, geen reclame en geen telemetrie: de makers krijgen niets van je Toon te horen.

## Wat er op je Toon blijft
Verbruik, temperaturen, boodschappen, briefjes, klusjes, foto's, tekeningen, agenda-adressen, sleutels, de Ketelpas met het nummer van je installateur, en instellingen staan alleen in `/mnt/data` op je eigen Toon.

## Meekijken met je telefoon
Staat uit tot je het op de Toon zelf aanzet. Het beeld gaat rechtstreeks van de Toon naar jouw telefoon, binnen je eigen netwerk en alleen na inloggen; er wordt niets bewaard of doorgestuurd. Zolang er iemand kijkt, zie je dat op de Toon. Let op: wie meekijkt ziet alles wat op het scherm staat.

## Welke adressen je Toon wel bezoekt

| Waarvoor | Waarheen | Wat er meegaat |
|---|---|---|
| Weer en regen | Buienradar | je plaats, als coordinaat |
| App Buiten: lucht, pollen, zonkracht | Open-Meteo | je plaats, afgerond |
| Isolatierapport: hoe koud het de afgelopen nachten was | Open-Meteo | je plaats, afgerond |
| Vorig jaar en Isolatierapport: temperaturen per dag | de server van FreeToon (cijfers van het KNMI) | alleen het nummer van het weerstation, niet je plaats |
| Afvalkalender | adressenregister van het Kadaster en je afvalinzamelaar | postcode en huisnummer |
| Stroomprijzen | EnergyZero of easyEnergy | niets persoonlijks |
| Weercodes | MeteoAlarm | niets |
| Nieuws | de nieuwsbron die je kiest | niets |
| Bustijden en OV-storingen | OVapi | de halte die je kiest; storingen: niets |
| Files | NDW | niets, je wegen blijven op de Toon |
| Kamers, meldingen, de Toon als apparaat | jouw eigen Home Assistant, in huis | wat je op de Toon doet, en de stand van de Toon; alleen als je hem koppelt |
| Waterstanden | Rijkswaterstaat | het meetpunt dat je bekijkt |
| Is er een nieuwe FreeToon? | GitHub, als je de app FreeToon opent | niets |
| Agenda | de link die jij zelf koppelt | die link |
| Nieuwe versie | GitHub, eens per dag | niets |
| Kaart en plaatsnaam bij de buienradar | OpenStreetMap | je plaats |
| Voetbal, Formule 1 | ESPN en Jolpica | niets |
| Auto (alleen na koppelen) | Ford | jouw eigen toestemming |
| Is er internet? (app Netwerk) | 1.1.1.1 en 9.9.9.9 | niets |

Elke server ziet, zoals altijd op internet, het adres van je aansluiting. Een app die je niet gebruikt of uitzet, haalt niets op.

## Omvormers en meters
Die leest de Toon rechtstreeks in je eigen netwerk uit. Hij leest alleen en verandert er nooit iets aan.

## Diagnose
In Apps, Toon, Systeem kun je een diagnose maken. Daarin staan versies, belasting, geheugen, opslag en of internet werkt. Er staan geen namen, adressen, wachtwoorden, codes of verbruiksgegevens in. Hij wordt nergens heen gestuurd: je haalt hem zelf op via `/diagnose` op je eigen netwerk, en na een herstart is hij weg.

De FreeToon-basis maakt daarnaast een eigen supportrapport (`/freetoon-diag.txt`) dat iedereen op je thuisnetwerk kan openen. Uitzicht ververst dat nog een keer per dag in plaats van elke minuut.

## Bijwerken
Een nieuwe versie wordt nooit vanzelf geinstalleerd. De Toon neemt alleen bestanden aan die met de sleutel van de maker zijn ondertekend.

## Van buitenshuis
De telefoon-app werkt standaard alleen thuis. Zet je Buitenshuis aan, dan loopt dat via Tailscale en je eigen account daar. Zet nooit poorten van je Toon open in je router.

## Home Assistant

De Toon praat rechtstreeks met jouw Home Assistant, binnen je eigen netwerk. Je naam en wachtwoord typ je bij Home Assistant zelf; de Toon krijgt een eigen sleutel met de naam "Toon Uitzicht". Die staat op de Toon in `/mnt/data/ha.cfg` en is alleen voor de beheerder van de Toon te lezen. Intrekken: in Home Assistant, je profiel, Beveiliging. Van de code voor sloten bewaart de Toon alleen een vingerafdruk.

Bij Files, OV-storingen en Waterstanden noemt de Toon de naam en het webadres van dit project, omdat OVapi wil weten wie zijn gegevens gebruikt. Niets over jou of je huis.
