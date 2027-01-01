# Bronnen van de dagelijkse functies

Alles gecontroleerd op 30-12-2026 met losse leesverzoeken voor een algemene plaats (Utrecht, 52.09 / 5.12). Geen enkele bron vraagt een sleutel; er gaat geen naam, adres of e-mail mee, alleen de plaats op twee decimalen (ongeveer een kilometer).

| Bron | Waarvoor | Verzoek | Voorwaarden |
|---|---|---|---|
| Open-Meteo weer, `api.open-meteo.com/v1/forecast` | temperatuur, dauwpunt, gevoel, regen, wind, UV, grondtemperatuur per uur | hooguit 1x per uur, alleen als er iemand kijkt | gratis voor niet-commercieel gebruik (apps zonder abonnement of reclame), minder dan 10.000 verzoeken per dag, CC BY 4.0: bron noemen met verwijzing (open-meteo.com/en/terms en /licence) |
| Open-Meteo lucht, `air-quality-api.open-meteo.com/v1/air-quality` | luchtindex, PM2,5, pollen (els, berk, gras, bijvoet, ambrosia) | direct na het weer | als hierboven, en CAMS (Copernicus) noemen. Pollen alleen in Europa en in het seizoen |
| Open-Meteo dagen, `daily=precipitation_sum,et0_fao_evapotranspiration` | tuin water geven | 1x per 12 uur, april t/m september | als hierboven |
| Open-Meteo uren terug, `hourly=temperature_2m&past_days=31` | Isolatierapport: buiten in de afgelopen nachten | 1x per dag, hooguit 1x per uur als het niet lukt | als hierboven |
| KNMI-dagtemperaturen, via de server van FreeToon | Vorig jaar, Isolatierapport | hooguit 1x per uur, alleen als er iemand kijkt | KNMI |
| Rijksoverheid, `opendata.rijksoverheid.nl/v1/infotypes/schoolholidays` | schoolvakanties t/m 2029-2030 | niet door de Toon: de tabel staat in `vrij_hart.h` | CC0 1.0 (veld `license` in het antwoord). Het adres met `/v1/sources/rijksoverheid/...` geeft nu 404 |
| MeteoSwiss, "Threshold values for pollen load classes" (PDF, 10-01-2024) | indeling weinig / matig / veel per plant | alleen de grenswaarden, staan in `buiten_hart.h` | openbare publicatie, bron staat op het scherm |
| Buienradar (bestond al) | regen de komende uren, kleding, weer morgen | ongewijzigd | ongewijzigd |
| Daluren: werkdagen vanaf 23 uur (sommige netten 21 uur) tot 7 uur, het weekend, 1 januari, tweede paasdag, Koningsdag, Hemelvaartsdag, tweede pinksterdag en beide kerstdagen | Normaal en dal | niet door de Toon: staat in `energie_reken.c` | dezelfde uren als de originele software van de Toon; je netbeheerder is leidend |
| callmepower.be, en de seizoenen van Zonneplan | hoe een zonnejaar over de maanden verdeeld is | niet door de Toon: twaalf getallen in `veertien_hart.h` | feiten, bron genoemd in de code |
| NDW, `opendata.ndw.nu/actueel_beeld.xml.gz` (DATEX II v3) | Files, ongelukken, afsluitingen | elke 5 min als de app open is; voor de kaart elke 10 min tussen 6-10 en 15-20 uur, alleen met gekozen wegen | CC0 1.0 (docs.ndw.nu/algemeen/data-gebruiksvoorwaarden): vrij, bronvermelding niet verplicht maar gewaardeerd |
| NDW, `VILD6.14.A.zip` (locatietabel) | weg en plaatsnaam bij de nummers in het bestand; wordt `wegen.txt` (195 kB) | niet door de Toon | als hierboven, voor de tabel geldt niets afwijkends |
| OVapi, `gtfs.ovapi.nl/nl/alerts.pb` (GTFS-realtime, protobuf) | OV-storingen | elke 5 min als de app open is; voor de kaart elke 20 min, alleen als er iets gekozen is | vrij te gebruiken, geen garantie, niet doen alsof je de vervoerder bent. Gevraagd: een User-Agent, gzip, niet vaker dan een keer per minuut (daarboven volgt 429) |
| OVapi, `stops.txt` en `routes.txt` uit `gtfs-nl.zip` | `ov_stations.txt`, `ov_lijnen.txt`, `ov_haltes.bin` (samen 210 kB) | niet door de Toon | CC0 1.0 (`licenses.txt` in het bestand) |
| Rijkswaterstaat Waterwebservices, `ddapi20-waterwebservices.rijkswaterstaat.nl` (OphalenWaarnemingen) | Waterstanden: metingen en verwachting | elke 10 min als de app open is; voor de kaart elk uur, alleen als dat aanstaat | open, zonder sleutel. rijkswaterstaatdata.nl vraagt de bron en de datum te noemen; geen garantie op juistheid. Beide staan op het scherm |

**User-Agent.** De Toon noemt zich bij NDW, OVapi en Rijkswaterstaat `Uitzicht/7 (+https://github.com/iTzaRicoo/uitzicht-toon)`: het programma en waar je de maker vindt, zoals OVapi vraagt. Niets over het huis. Certificaten worden gecontroleerd (tot en met versie 6 niet).

De bron staat onderaan de app Buiten: "open-meteo.com (CC BY 4.0), lucht en pollen: CAMS".

**Let op voor wie Uitzicht verspreidt:** zodra er reclame, een abonnement of verkoop bij komt, is het gratis gebruik van Open-Meteo niet meer toegestaan.

## Bekeken en niet gebruikt
- **Luchtmeetnet / RIVM** (`api.luchtmeetnet.nl/open_api/concentrations?formula=LKI`): werkt zonder sleutel (100 verzoeken per 5 minuten), maar geeft geen pollen of UV. De licentiepagina was niet te lezen. Een tweede bron met een andere index zou twee antwoorden op een vraag geven.
- **Files, ANWB**: geen openbare voorwaarden gevonden die gebruik in een eigen app toestaan. Dus niet.
- **NDW, de andere bestanden**: snelheden, reistijden en matrixborden zijn 1 tot 13 MB per keer en geven losse meetpunten, geen files. `srti` (ongelukken en obstakels) zit al in het actuele beeld.
- **Koppeling Verkeer uit de winkel van FreeToon**: gebruikt hetzelfde NDW-bestand, dus dat mag. De app Files heeft haar niet nodig. Verschil: de koppeling telt ook "kans op file" bij wegwerkzaamheden als file, Files niet.
- **Haltemeldingen via `v0.ovapi.nl/tpc/<halte>`**: het veld `GeneralMessages` was leeg bij acht haltes, ook bij haltes waar `alerts.pb` op dat moment wel een melding voor had. Daarom komen ook die uit `alerts.pb`.
- **Vertraging per trein** (`trainUpdates.pb`): niet gebruikt; dat zijn alle ritten van het land. De app zegt dat losse vertragingen er niet bij staan.

De tabellen maak je opnieuw met `tools/maak_tabellen.py`. OVapi en NDW wijzigen nummers bij een nieuwe dienstregeling of tabel; stations en lijnen worden dan nog wel aan hun naam in de tekst herkend, een halte en een nieuwe wegcode niet.
