# Wat is er veranderd

## 14, 1 januari 2027

Eerlijk rekenen met twee stroomtarieven, elke maand tegenover de verwachting, een weekscore voor je verwarming en een pas voor je ketel. Ideeën uit de tijd dat Toon nog van de energieleverancier kwam, helemaal opnieuw gebouwd.

### Nieuw
- **Normaal- en daltarief.** Heb je twee stroomprijzen, dan telt Uitzicht ze nu apart mee: in je kosten van vandaag, Energiestroom, Status verbruik, Maandbudget, Wat kost het? en Samen slim. Met de tellers van je eigen meter, daluren van 23 of 21 uur, het weekend en de feestdagen. Instellen: Energiestroom, Contract, tik op Stroomcontract.
- **Status verbruik per maand.** De laatste twaalf maanden naast elkaar: wat je gebruikte tegenover wat je leverancier verwacht, of tegenover dezelfde maand een jaar eerder. Ontbreken er metingen, dan staat dat erbij. Dat telt nooit als besparing.
- **Weekscore** bij Zuinig stoken: hoeveel procent van de tijd stond de verwarming zuinig? Twaalf weken op een rij, een cijfer voor het stookseizoen, en waar je het meeste kunt winnen. Elke maandag als bericht, als je dat aanzet.
- **Ketelpas**, een nieuwe app: merk, bouwjaar, laatste onderhoud en het nummer van je installateur. Met een bericht als het tijd is voor onderhoud, en als de ketel een storing meldt.
- **Warm water op tijden**, in de Ketelpas: de ketel houdt alleen water warm als jij het nodig hebt. Staat uit tot je het aanzet, en werkt alleen met een ketel die OpenTherm met de Toon praat.
- **Zonnepanelen per maand**: vul in wat er beloofd is, en zie of je panelen dat ook doen.

### Hersteld
- Wie een normaal- en daltarief heeft kon in 13 maar een prijs invullen. De bedragen in Status verbruik konden daardoor te hoog of te laag zijn. Vul je daltarief in, dan klopt het.

### Goed om te weten
- Heb je een vast contract met een prijs, of een dynamisch contract, dan verandert er niets aan je bedragen.
- Warm water op tijden verandert de temperatuur van het water niet. De meeste combiketels geven ook buiten die tijden warm water, het duurt alleen langer. Een boilervat koelt echt af: laat het elke dag lang genoeg aan om op 60 graden te komen. Minder dan twee uur per dag kan daarom niet.
- Zet je warm water op tijden uit, of ga je terug naar FreeToon, dan staat warm water weer zoals het stond.
- Warm water op tijden is getest in een nagebootste Toon, nog niet met een echte OpenTherm-ketel. Probeer het als je thuis bent, en laat het weten als er iets niet klopt.
- Hangt je ketel aan een andere thermostaat, dan krijg je geen weekscore. Een cijfer zou dan niet eerlijk zijn.

## 13, 1 januari 2027

Weten of je uitkomt met je termijnbedrag, zuiniger stoken, en een eenvoudig scherm voor wie dat fijn vindt.

### Nieuw
- **Status verbruik**, zoals de Toon het vroeger had: een duim of een uitroepteken. Krijg je straks geld terug of betaal je bij? Hier telt alles mee: stroom, gas, al je vaste kosten en de belastingvermindering. Zolang er iets ontbreekt zegt hij dat, in plaats van te gokken. Ook als tegel en als regel op je hoofdscherm.
- **Zuinig stoken**: een groen blaadje als de verwarming zuinig staat, en af en toe een kleine stap om te proberen. Jij zegt ja of nee, en terugzetten kan altijd.
- **Stookdagboek**: hoe lang de ketel de laatste tien dagen brandde, met een blaadje bij zuinige dagen. Ziet je Toon de ketel niet, dan staat er het gas uit je meter.
- **Slimme Weg-stand**: Weg wordt niet kouder dan je huis in 1, 2 of 3 uur weer kan opwarmen. Staat uit tot je het aanzet.
- **Raam open? Even wachten**: koelt het snel af terwijl de ketel brandt, dan wacht de verwarming hooguit een half uur. Ook zonder sensoren. Staat uit tot je het aanzet.
- **Schimmelwacht**: hoe vochtig is het tegen je koudste muur? Met een bericht als het dagen te vochtig blijft. Werkt met de vochtsensor van de Toon 2, of een sensor via Home Assistant.
- **Scherm op tijd**: 's avonds vanzelf uit en 's morgens vanzelf aan, met een eigen tijd voor het weekend. Op de klok, of met de zon mee: bijvoorbeeld een uur na zonsondergang. Staat uit tot je het aanzet: Mijn Toon, Klok, kleur en nacht, **Scherm op tijd**.
- **Eenvoudig scherm**, voor wie al het andere te veel is, bijvoorbeeld opa of oma: welke dag en welk dagdeel het is, een heel grote klok, de datum en twee grote knoppen voor warmer en kouder. Familie kan er een briefje op zetten met de telefoon.
- **Huischeck**: welke batterij is bijna leeg, welke sensor zwijgt, wordt de vriezer te warm? Met Home Assistant.
- **Albumhoes en artiest** bij de muziek die speelt, en de **ventilatiestand van je airco**. Ook met Home Assistant.

### Goed om te weten
- Vaste kosten vul je in per maand, per jaar of per dag, zoals ze op je rekening staan. Ze tellen daarna ook mee bij Energiestroom.
- Status verbruik heeft minstens dertig dagen metingen nodig, en met zonnepanelen een heel jaar. Het blijft een schatting: je leverancier rekent af met de echte meterstanden.
- Zet je de slimme Weg-stand uit of ga je terug naar FreeToon, dan komt je eigen temperatuur terug.
- Het eenvoudige scherm verlaat je door het slotje drie tellen vast te houden. Het is een klok die helpt, geen medisch hulpmiddel.
- Weercode staat nu bij Elke dag.

## 12, 1 januari 2027

Je hoofdscherm inrichten vanaf SSH, strak neergezet. En de agenda waar je hem wilt.

### Nieuw
- **Hoofdscherm via SSH**: `sh /mnt/data/scherm.sh` geeft een menu met alle apps op je Toon, onderdelen, regels en uitzichten. Of in een regel, bijvoorbeeld `sh /mnt/data/scherm.sh zet energie,weer,timer`. Elke wijziging staat binnen een paar tellen op het scherm en is terug te draaien.
- **Weghalen en neerzetten**: `zonder thermostaat`, `met agenda`, `regels stroom,gas,afval`, `uitzicht rotterdam`. Een uitzicht dat er nog niet op staat wordt opgehaald.
- **Agenda op de plek van de thermostaat**: haal je die weg, dan komt de agenda daar, groot, met de eerste drie afspraken. Die drie staan ook op het dimscherm.
- **Altijd strak**: 1 tot 24 apps in een vast raster, met gelijke maten en tussenruimte, in lijn met de rest van het scherm. Ook met de vinger: Indelen, **Netjes**.
- **Toon op Afstand 4.0.0**: meldingen van de app zelf, wie is er thuis, waarom het duurder was, ketelwacht en rechten voor gezinsleden.

### Verbeterd
- Namen onder apps hebben overal dezelfde letter, en lange namen worden niet meer afgeknipt.
- Een nieuwe tegel heeft meteen tekst.
- **Tegels van FreeToon voor Uitzicht**: stond er nog een oude indeling, dan bleef het oude dimscherm of hoofdscherm staan, ook na opnieuw installeren. `sh /mnt/data/scherm.sh herstel` zet Uitzicht weer neer. "Standaard terugzetten" bij de indeling doet dat nu ook.

### Goed om te weten
- Vanaf zeven apps maakt de weerlijn plaats, boven de zestien ook je regels en de slimme kaart. Kies je minder, dan komen ze terug.
- Zonder thermostaat op je hoofdscherm werkt de verwarming gewoon door; bedienen kan via Apps, Verwarming.
- De afspraken staan op het gewone dimscherm met je uitzicht, niet op de andere rustschermen zoals de woordklok.

## 11, 1 januari 2027

Elke regel die je op het scherm ziet opnieuw gelezen. Ruim dertig fouten hersteld, geen nieuwe apps.

### Hersteld
- **Herinneringen**: sloot iemand er een met het kruisje, dan bleven alle latere weg. Nu komt elke herinnering, ook als er twee op dezelfde tijd staan.
- **Lucht in huis en buiten**: zonder meting stond er soms een 10 of "Heel schoon". Nu staat er dat er nog niets gemeten is.
- **Weekrapport** vergeleek een halve dag vandaag met hele dagen, en leek daardoor elke ochtend zuinig. Nu vergelijkt het hele dagen.
- **Vandaag** zei soms 's middags nog "Autoruit krabben", door de kou van die ochtend.
- **Kalender**: voorbije maanden lieten geen feestdagen zien, en volgend jaar klopte de lijst niet.
- **Agenda**: een afspraak over middernacht telt nu op de juiste dag.
- **Vertrek** ververst meteen als je hem opent, en zegt overdag niet meer "Morgenvroeg weer".
- **Avondrondje** en het weerscherm verzinnen niets meer als er geen thermostaat of weerbericht is.
- Is een lijst vol, dan zegt de Toon dat. Eerst deed de knop niets.
- Tekstfoutjes: "-0 graden", "1 minuten", "om morgen", afgeknipte namen en huisnummers van vijf cijfers.
- Twee plekken waar de telefoonpagina en het scherm tegelijk in dezelfde gegevens schreven.
- **Toon op Afstand 3.9.1**: op + of - tikken voordat de app de thermostaat had gelezen zette hem op 6 graden. Boost gaat nu altijd terug.

### Zo is het gecontroleerd
- Alle apps geopend met gewone, lange, lege en kapotte gegevens, 54 bijzondere nachten nagespeeld, en gezocht naar programmadelen die elkaar in de weg zitten.
- Nieuw is een proef met drie herinneringen op een versnelde ochtend.

### Goed om te weten
- De tekenaar van de landschappen en de uitlezing van omvormers zijn met de bestaande proeven getest, maar deze keer niet regel voor regel gelezen.

## 10, 1 januari 2027

Een strenge controle van alles, met drie nieuwe hulpjes en meekijken op je telefoon.

### Nieuw
- **Kijk mee met je telefoon**: je ziet het echte scherm van je Toon en kunt erop tikken, alsof je ervoor staat. Zo regel je landschap, apps en instellingen vanaf de bank. Staat uit tot je het op de Toon zelf aanzet (Apps, Telefoon, Briefjes en foto's), werkt alleen thuis en met je wachtwoord, en op de Toon is te zien dat er iemand meekijkt.
- **De Toon is uit geweest**: na een stroomstoring staat er van wanneer tot wanneer, met de tip om de oven of de vriezer na te kijken.
- **Vorst in huis**: een waarschuwing bij 4 graden of minder, voordat leidingen bevriezen.
- **Vannacht gaat de klok om**: de avond ervoor, vooruit of terug.
- **Toon op Afstand 3.9.0**: donker als je telefoon donker is, rustiger op tablet en computer, grotere knoppen.

### Hersteld
- **Sterrenhemel** kon na een paar keer openen, of een nacht als rustscherm, vastlopen.
- **Landschap uitzetten** of het **lichte thema** kiezen kon het scherm laten herstarten.
- Zonder weerbericht of thermostaat stond er "0,0 graden" en soms "Lekker warm". Nu staat er "--".
- Onder nul stond de temperatuur binnen er verkeerd.
- De agenda liep bij veel afspraken onder de knoppen door. Lange namen worden netjes afgekort.
- De reservekopie neemt nu ook je briefjes, lijsten, namen en foto's mee.
- Een kapotte MQTT-server kan de Toon niet meer om te veel geheugen vragen.

### Zo is het gecontroleerd
- Elke app is rechtstreeks geopend, in totaal 1.320 wissels achter elkaar, en daarna met extreme, lege en beschadigde gegevens. Een eerdere test sloeg door een fout ongeveer de helft van de apps over; ook dat is hersteld.
- 54 bijzondere nachten zijn versneld nagespeeld: jaarwisseling, zomertijd, wintertijd en 29 februari.

### Goed om te weten
- Meekijken is uitgebreid getest in de simulator en een echte browser. Op echte Toons is het aflezen van het scherm gemeten (15 ms op een Toon 1, 32 ms op een Toon 2), nog niet de hele weg tot een telefoon.
- "Uit geweest" is zeker vanaf een kwartier. Korter dan vijf minuten wordt nooit gemeld.

## 9, 31 december 2026

### Nieuw
- **Maandbudget**: een bedrag voor stroom en een voor gas. Je ziet waar de maand op uitkomt en hoeveel je per dag nog hebt, en krijgt een seintje als het niet gaat lukken, als vier vijfde op is en als het op is.
- **Vorig jaar**: dit jaar naast vorig jaar. Het gas is gecorrigeerd voor het weer, met de temperaturen van het KNMI-station bij jou in de buurt.
- **Isolatierapport**: hoe traag je huis 's nachts afkoelt, en hoeveel gas er bij komt voor elke graad dat het kouder is. Schrijf op wat je aan je huis deed, dan zie je of het helpt. Pas als een verschil te groot is voor toeval, zegt de Toon dat het er is.
- **Pakketjes**: wat er onderweg is en wanneer het komt. Vanzelf met de integraties voor PostNL, DHL, DPD en andere in Home Assistant, of zelf ingevoerd.
- **Een kleur per gezinslid in de agenda**: per agenda, of vanzelf als de naam in de afspraak staat. Met een knop per persoon om alleen die te zien.
- **Samen slim, laadpaal en thuisbatterij**: laden in de goedkoopste uren en op tijd klaar. Voor een batterij kies je drie scripts uit Home Assistant. Kies je ze niet, dan bestaan ze niet en gebeurt er niets.
- **Lukt bijwerken niet?** Dan staat er in gewone woorden wat er misging en wat je kunt doen, ook na een herstart.

### Verbeterd
- Regels breken niet meer af midden in een getal.
- Bij het installeren kun je nu alle apps weglaten, ook die van na versie 0.5.

### Goed om te weten
- Het isolatierapport vergelijkt je huis met zichzelf. Het is geen energielabel. Voor een oordeel over een verbouwing zijn minstens tien bruikbare nachten ervoor en erna nodig, en vaak meer.
- Vorig jaar heeft een jaar gasmetingen op je Toon nodig. De berekening is uitgebreid nagerekend, maar nog niet gezien in een huis met jaren aan metingen.
- Laadpaal en batterij zijn getest met een proefhuis in Home Assistant, niet met een echte laadpaal of batterij. De Toon telt de tijd dat er geladen wordt, niet wat er echt in gaat.

## 8, 31 december 2026

Een uitgave zonder nieuwe apps. Alles van 7 is nog een keer nagelezen en op een echte Toon nagelopen, en wat niet klopte is hersteld.

### Hersteld: belangrijk
- **Kinderscherm**: het slot rechtsboven ging soms al na een korte tik open in plaats van na drie tellen vasthouden. Dit zat er sinds versie 6 in.
- **Alarm of vraag over een open bericht**: kwam er een rookalarm, wateralarm of tweede bericht terwijl er al een bericht stond, dan deden de knoppen niets meer.
- **Verkeerde alarmcode, of een opdracht die Home Assistant weigert**: de Toon zei daar niets over. Nu wel, met de naam van het apparaat.
- **Samen slim en wie er thuis is**: van iemand van wie Home Assistant niet weet waar die is, werd gedaan alsof die er niet was. Nu gebeurt er dan niets, en staat erbij waarom.

### Hersteld
- Samen slim: een apparaat dat door middernacht heen draaide, sloeg de volgende avond over. En "is aangezet" staat er nu pas als het echt aan is.
- Kamers: snel achter elkaar op plus of min tikken telde maar een stap. Een garagedeur half open zetten met de schuif werkte niet als er een code bij hoorde.
- Na het herladen van de integratie in Home Assistant was de Toon daar soms weg tot de verbinding opnieuw begon. Nu is hij er binnen een minuut weer.
- Vraagt Home Assistant om een app die al open staat, dan komt die nu gewoon. En het scherm valt dan niet meteen in rust.
- Sluipverbruik noemde twee verschillende bedragen: Energie rekende met je dynamische prijzen, de app Sluipverbruik, de regel op het hoofdscherm en het laden van de auto met een vast tarief.
- Kinderscherm: "Buiten is het ..." noemde de gevoelstemperatuur. En het is nu "1 graad", niet "1 graden".
- Sterrenhemel op een Toon 1: drie keer minder rekenwerk, en als rustscherm nog maar een keer in de tien minuten in plaats van elke minuut. Namen staan niet meer over elkaar.
- Indeling: Ongedaan maken draait nu ook een verandering van de regels terug.
- Home Assistant zoeken: de Toon vraagt nu ook hoe jouw Home Assistant heet, en toont die naam als hij antwoord krijgt.

### Nagelopen op een echte Toon 1
- Alle 62 apps geopend en bekeken. Het kinderscherm, met slot en herstart. Koppelen met Home Assistant van begin tot eind, met de browser van een telefoon nagespeeld. Berichten met knoppen, een alarm over een bericht heen, en loskoppelen.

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
