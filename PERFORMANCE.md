# Metingen

## Versie 10, 1 januari 2027

Versie 10 is een controleronde, geen snelheidsronde. Dit is de rust van drie minuten, 's nachts, scherm op het rustscherm (Toon 2: zwart, want op Slapen).

| | Toon 1 | Toon 2 |
|---|---|---|
| Processor, alles samen | 15,9% | 12,3% |
| Uitzicht zelf | 1,3% | 1,9% |
| Werkgeheugen van Uitzicht, kort na de start | 23,1 MB | 46,6 MB |
| Draden, open bestanden | 28, 12 | 28, 13 |
| Naar het flashgeheugen, alles samen | niet te meten | 384 kB/min, van de meetgeschiedenis van de fabriek. Uitzicht zelf: 100 bytes per tien minuten |
| Meekijken, een beeld aflezen | 15 ms | 32 ms |

**Geen vergelijking met versie 9.** Die is op oudejaarsavond gemeten terwijl het vuurwerk op het scherm stond (Toon 2: 17,9% voor Uitzicht zelf). Dat is geen eerlijke "voor". Uitzicht zelf is in rust al zo zuinig dat daar weinig meer te halen valt; de rest van de belasting komt van de fabriekssoftware en losse apps.

**Duurtest in de simulator:** alle 66 apps, 1.320 wissels, zes sessies. Geheugen, objecten, timers, draden en open bestanden bleven na de derde ronde gelijk.

**Streefwaarden die niet gehaald of niet gemeten zijn:** 40% minder processor, 25% minder geheugen, 30% snellere navigatie. Daar is in deze ronde niet aan gewerkt; starttijd, beelden per seconde en reactietijd zijn niet opnieuw gemeten.

## Eerdere versies

Alles hieronder is gemeten op twee echte Toons in een gewoon huis (Toon 1 aan een kabel, Toon 2 op wifi), op 30 en 31 december 2026. Wat niet gemeten kon worden staat er zo bij. Er is niets geschat.

**Hoe:** `bench/meet_toon.sh` leest op de Toon elke 10 seconden (scenario's: elke 5) de tellers van Linux uit `/proc` en stuurt ze door; er wordt niets op de Toon bewaard. De meting zelf kost zo'n 2 procentpunt op een Toon 1 en 1,5 op een Toon 2, bij beide versies evenveel. "Processor" is de hele Toon, dus ook het deel van Eneco en andere programma's. Rust is 15 minuten zonder aanraken. Versie 4 en 0.5 zijn in dezelfde nacht na elkaar gemeten, met dezelfde instellingen. Bij versie 4 is het oorspronkelijke supportscript van FreeToon gebruikt, zoals iedereen het had. De app-test opent en sluit veertien keer Energie; de landschapstest kiest elke zes seconden een ander seizoen of ander weer.

## Toon 1

| Meetwaarde | Versie 4 | Versie 0.5 | Verschil |
|---|---|---|---|
| Processor in rust, gemiddeld | 42,9% | 18,6% | -57% |
| Processor in rust, mediaan | 34,4% | 15,3% | -55% |
| Processor in rust, P95 | 91,6% | 32,9% | -64% |
| Processor in rust, P99 | 100,0% | 48,8% | -51% |
| Uitzicht zelf in rust | 2,7% | 3,3% | +23% |
| Processor, scherm steeds gewekt | 58,2% | 39,1% | -33% |
| Processor, apps openen en sluiten | 66,2% | 46,7% | -29% |
| Processor, landschappen wisselen | 77,4% | 62,5% | -19% |
| Hoogste piek tijdens apps openen (per 5 s) | 100,0% | 98,6% | -1% |
| Langste keer dat het scherm niet reageerde, apps openen | 3727 ms | 1886 ms | -49% |
| Werkgeheugen Uitzicht, na alle scenario's | 24,3 MB | 26,7 MB | +10% |
| Vrij werkgeheugen, na alle scenario's | 67,1 MB | 65,2 MB | -3% |
| Netwerk in en uit | 317 kB/min | 312 kB/min | -2% |

## Toon 2

| Meetwaarde | Versie 4 | Versie 0.5 | Verschil |
|---|---|---|---|
| Processor in rust, gemiddeld | 21,5% | 12,3% | -43% |
| Processor in rust, mediaan | 15,1% | 11,6% | -24% |
| Processor in rust, P95 | 54,6% | 18,6% | -66% |
| Processor in rust, P99 | 60,1% | 20,4% | -66% |
| Uitzicht zelf in rust | 0,8% | 0,9% | +10% |
| Processor, scherm steeds gewekt | 37,2% | 29,2% | -21% |
| Processor, apps openen en sluiten | 39,3% | 29,9% | -24% |
| Processor, landschappen wisselen | 50,8% | 46,1% | -9% |
| Hoogste piek tijdens apps openen (per 5 s) | 95,7% | 61,1% | -36% |
| Langste keer dat het scherm niet reageerde, apps openen | 200 ms | 192 ms | -4% |
| Overgang bij openen, tijd per beeld | niet gemeten | 11,0 ms | |
| Werkgeheugen Uitzicht, na alle scenario's | 66,8 MB | 69,5 MB | +4% |
| Vrij werkgeheugen, na alle scenario's | 305,8 MB | 304,3 MB | -0% |
| Netwerk in en uit | 466 kB/min | 459 kB/min | -1% |
| Schrijven naar flash (hele Toon) | 340 kB/min | 365 kB/min | +7% |
| Temperatuur processor | 50,3 °C | 49,5 °C | -2% |


## Overdag en 's avonds

's Nachts staat het scherm van deze Toon 2 uit. Daarom is ook 's avonds gemeten, met een rustscherm dat aan staat en regen buiten: versie 4 tegenover een tussenversie met alleen de twee grote besparingen.

| Rust, 15 minuten, 's avonds | Versie 4 | Tussenversie | Verschil |
|---|---|---|---|
| Toon 1 | 43,5% | 17,8% | -59% |
| Toon 2 | 26,6% | 17,7% | -33% |

## Waar kwam het door

| Oorzaak | Aandeel op Toon 1 | Oplossing |
|---|---|---|
| Elke 3 seconden dertig dagen geschiedenis doorzoeken naar een keteldruk die er niet is | 13,3% van de processor | steeds langer wachten, tot een kwartier; nu 0,2% |
| Elke minuut een supportrapport maken dat niemand leest | 11,3% van de processor | eens per dag, en op verzoek |

Beide zitten in de FreeToon-basis en gelden voor elke Toon met FreeToon waarvan de ketel geen druk doorgeeft.

## Twee uur achter elkaar

Een voorlaatste bouw van 0.5 draaide twee uur zonder ingreep, 's nachts. Geen van beide Toons startte opnieuw. Het geheugen van Uitzicht groeide op Toon 1 20 kB en op Toon 2 52 kB, allemaal in het eerste uur; daarna bleef het gelijk. Langer dan twee uur is niet gemeten.

## Wat niet beter is
- Het streven was 20% minder werkgeheugen. Dat is niet gehaald: 0.5 bewaart juist drie achtergronden en de pictogrammen, zodat apps vlotter openen. Zakt het vrije geheugen onder 36 MB, dan doet hij dat niet.
- Nieuwe landschappen inladen kost op beide Toons een korte piek, net als in versie 4.

## Versie 6

De voorlaatste bouw van versie 6 is op een Toon 1 acht minuten in rust gemeten: mediaan 15,0% processor (0.5: 15,3%), gemiddeld 19,3% (0.5: 18,6%), en Uitzicht zelf 2,5% (0.5: 3,3%). Dat verschil valt binnen de ruis: versie 6 is even zuinig. Op een Toon 2 is versie 6 niet opnieuw gemeten.

## Versie 7, met Home Assistant

Op een Toon 1, vier minuten in rust, direct na elkaar gemeten. Met een Home Assistant die elke twee seconden een nieuwe meterwaarde stuurt: 19,2% processor (mediaan). Zonder Home Assistant: 19,4%. De verbinding kost dus niets merkbaars. Het geheugen groeide in acht minuten niet, en na het wegvallen van Home Assistant kwam alles vanzelf terug.

## Niet gemeten
- Reactietijd vanaf de vinger tot het beeld, en opstarttijd na het aanzetten.
- Temperatuur op Toon 1: dat model heeft geen meter die uit te lezen is.
- Schrijven naar flash op Toon 1: de kernel houdt het niet bij.
- Sneeuw, onweer en hagel zijn alleen in de simulator gemeten.
- Uitval van internet en een omvormer die niet antwoordt zijn in tests nagebootst, niet met een belastingmeting op een echte Toon.

## De telefoon-app

| Toon op Afstand | v3.7.0 | v3.7.1 |
|---|---|---|
| Naar flash schrijven bij doorgeven van P1-standen | elke minuut | eens per kwartier |
| Automatische tests | 380 | 381 |
| Laadtijd, geheugen, processor | niet gemeten | niet gemeten |
