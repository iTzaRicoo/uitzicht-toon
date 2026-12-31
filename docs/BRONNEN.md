# Bronnen van de dagelijkse functies

Alles gecontroleerd op 30-12-2026 met losse leesverzoeken voor een algemene plaats (Utrecht, 52.09 / 5.12). Geen enkele bron vraagt een sleutel; er gaat geen naam, adres of e-mail mee, alleen de plaats op twee decimalen (ongeveer een kilometer).

| Bron | Waarvoor | Verzoek | Voorwaarden |
|---|---|---|---|
| Open-Meteo weer, `api.open-meteo.com/v1/forecast` | temperatuur, dauwpunt, gevoel, regen, wind, UV, grondtemperatuur per uur | hooguit 1x per uur, alleen als er iemand kijkt | gratis voor niet-commercieel gebruik (apps zonder abonnement of reclame), minder dan 10.000 verzoeken per dag, CC BY 4.0: bron noemen met verwijzing (open-meteo.com/en/terms en /licence) |
| Open-Meteo lucht, `air-quality-api.open-meteo.com/v1/air-quality` | luchtindex, PM2,5, pollen (els, berk, gras, bijvoet, ambrosia) | direct na het weer | als hierboven, en CAMS (Copernicus) noemen. Pollen alleen in Europa en in het seizoen |
| Open-Meteo dagen, `daily=precipitation_sum,et0_fao_evapotranspiration` | tuin water geven | 1x per 12 uur, april t/m september | als hierboven |
| Rijksoverheid, `opendata.rijksoverheid.nl/v1/infotypes/schoolholidays` | schoolvakanties t/m 2029-2030 | niet door de Toon: de tabel staat in `vrij_hart.h` | CC0 1.0 (veld `license` in het antwoord). Het adres met `/v1/sources/rijksoverheid/...` geeft nu 404 |
| MeteoSwiss, "Threshold values for pollen load classes" (PDF, 10-01-2024) | indeling weinig / matig / veel per plant | alleen de grenswaarden, staan in `buiten_hart.h` | openbare publicatie, bron staat op het scherm |
| Buienradar (bestond al) | regen de komende uren, kleding, weer morgen | ongewijzigd | ongewijzigd |

De bron staat onderaan de app Buiten: "open-meteo.com (CC BY 4.0), lucht en pollen: CAMS".

**Let op voor wie Uitzicht verspreidt:** zodra er reclame, een abonnement of verkoop bij komt, is het gratis gebruik van Open-Meteo niet meer toegestaan.

## Bekeken en niet gebruikt
- **Luchtmeetnet / RIVM** (`api.luchtmeetnet.nl/open_api/concentrations?formula=LKI`): werkt zonder sleutel (100 verzoeken per 5 minuten), maar geeft geen pollen of UV. De licentiepagina was niet te lezen. Een tweede bron met een andere index zou twee antwoorden op een vraag geven.
- **Files, NDW** (`opendata.ndw.nu/actueel_beeld.xml.gz`): werkt, CC0. Het bestand is 112 kB, uitgepakt 1,5 MB XML, en noemt plaatsen met AlertC-codes en coordinaten in plaats van wegnummers. Een bruikbare zin ("A28 bij Amersfoort") vraagt de landelijke codetabel erbij. Dat past niet bij een Toon 1. De bestaande koppeling Verkeer uit de winkel blijft de weg.
- **Files, ANWB**: geen openbare voorwaarden gevonden die gebruik in een eigen app toestaan. Dus niet.
- **OV-storingen**: de app Vertrek gebruikt al OVapi (`v0.ovapi.nl/tpc/<halte>`). Datzelfde antwoord heeft een veld `GeneralMessages` met haltemeldingen, maar dat was leeg bij alle drie de geteste haltes. Zonder echt voorbeeld is het niet te bouwen en te testen. NS-storingen vragen een sleutel.
