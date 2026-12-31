# Omvormers

Welke zonnepanelen de Toon kan lezen, hoe, en waar die kennis vandaan komt.

**Er is nog niets op echte omvormers getest.** Alles hieronder is geschreven naar documentatie en open source, en gecontroleerd met namaak-omvormers die volgens diezelfde bronnen antwoorden. Een fout in een bron, of afwijkende firmware, zie je daarmee niet. De eerste echte metingen vergelijk je dus met het scherm of de app van de omvormer.

De Toon leest alleen. Hij gebruikt Modbus-functie 3 en 4, GET-verzoeken en een MQTT-verbinding die alleen abonneert. De SolaX Pocket krijgt zijn leesvraag per POST, omdat hij niets anders kent. `tests/omvormers/alleenlezen.sh` bewaakt dit in de broncode.

## De statussen

- **Getest met simulator**: gelezen van een namaak-omvormer, waarden vergeleken.
- **Geimplementeerd, nog niet praktisch getest**: de code is er, maar ook de simulator dekt dit niet.
- **Ondersteund via externe meter of koppeling**: niet rechtstreeks, wel met een HomeWizard kWh-meter, een Shelly, Home Assistant of MQTT.
- **Nog niet ondersteund**.

## Per merk

"0" als poort betekent: geen eigen poort. "dag" en "totaal" zijn kWh. Zegt een omvormer geen dagopbrengst, dan rekent de Toon die uit het totaal of telt hij zelf op.

| Merk | Aansluiting | Protocol | Poort | Wat aanzetten | Meetwaarden | Bron | Status |
|---|---|---|---|---|---|---|---|
| ABB en Fimer | SunSpec (`sunspec`) | Modbus TCP, SunSpec | 1502/502 | Modbus TCP op de omvormer | W, totaal; batterij W en % met model 802, 124 of 713, en bij SolarEdge | sunspec/models (101-103, 111-113, 124, 701, 713, 802) | Getest met simulator |
| Afore | Afore (`afore`) | Solarman V5 of Modbus TCP | 8899/502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal | ha-solarman: afore_2mppt.yaml | Getest met simulator |
| Afore | Afore met batterij (`afore_accu`) | Solarman V5 of Modbus TCP | 8899/502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: afore-hybrid.yaml | Getest met simulator |
| Alpha ESS | Alpha ESS (`alphaess`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, batterij W, batterij % | evcc: alpha-ess-smile.yaml | Getest met simulator |
| Anker SOLIX | Anker SOLIX X1 (`anker_x1`) | Modbus TCP | 502 | Modbus TCP in de app | W, batterij W, batterij % | evcc: anker-solix-x1.yaml | Getest met simulator |
| Anker SOLIX | Solarbank | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| APsystems | APsystems EZ1 (`ez1`) | http, JSON | 8050 | lokale modus in AP EasyPower | W, dag, totaal | evcc: apsystems-ez1.yaml | Getest met simulator |
| APsystems | APsystems ECU (`ecu`) | APsystems over TCP | 8899 | netwerk op de ECU | W, dag, totaal | homeassistant-apsystems_ecur | Getest met simulator |
| Autarco | alle modellen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Canadian Solar | alle modellen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Chint | Chint CPS (`chint_cps`) | Solarman V5 of Modbus TCP | 8899/502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal | ha-solarman: chint_cps-scetl.yaml | Getest met simulator |
| Chint | Chint ECH (`chint_ech`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, batterij % | evcc: chint-ech-hybrid.yaml | Getest met simulator |
| Danfoss | alle modellen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Delta | alle modellen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Deye | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| Deye | Deye via Modbus (`deye_net`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: deye-string.yaml; ha-solarman: deye_p3.yaml | Getest met simulator |
| Deye | Wifistick met webpagina (`stick`) | webpagina van de stick | 80 | niets | W, dag, totaal | omnikinverter (klaasnicolaas) | Getest met simulator |
| EcoFlow | EcoFlow PowerOcean (`powerocean`) | Modbus TCP | 502 | Modbus, door installateur | W, totaal, batterij W, batterij % | evcc: ecoflow-powerocean-modbus.yaml | Getest met simulator |
| EcoFlow | PowerStream, Stream (alleen cloud) | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Enphase | Enphase (`enphase`) | http, vanaf versie 7 https met sleutel | 80/443 | niets; vanaf versie 7 een sleutel (gratis bij Enphase, 1 jaar geldig) | W, dag, totaal | evcc: enphase.yaml | Getest met simulator |
| FoxESS | FoxESS H1 (`fox_h1`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, batterij W, batterij % | evcc: fox-ess-h1.yaml | Getest met simulator |
| FoxESS | FoxESS H3 (`fox_h3`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, batterij W, batterij % | evcc: fox-ess-h3.yaml | Getest met simulator |
| FoxESS | FoxESS H3 Pro en Smart (`fox_h3pro`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, batterij W, batterij % | evcc: fox-ess-h3-smart.yaml | Getest met simulator |
| FoxESS | FoxESS Avocado en MQ2200 (`fox_avo`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, totaal, batterij W, batterij % | evcc: fox-ess-avocado.yaml | Getest met simulator |
| Fronius | Fronius (`fronius`) | Solar API v1 | 80 | Solar API, menu Communicatie | W, dag, totaal, batterij W, batterij % | evcc: fronius-solarapi-v1.yaml | Getest met simulator |
| Fronius | SunSpec (`sunspec`) | Modbus TCP, SunSpec | 1502/502 | Modbus TCP op de omvormer | W, totaal; batterij W en % met model 802, 124 of 713, en bij SolarEdge | sunspec/models (101-103, 111-113, 124, 701, 713, 802) | Getest met simulator |
| GoodWe | GoodWe (`goodwe`) | GoodWe over UDP | 8899 | niets | W, dag, totaal; ET/EH ook batterij W en % | goodwe (marcelblijleven), et.py, dt.py, es.py | Getest met simulator |
| GoodWe | GoodWe met batterij, via Modbus (`goodwe_net`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: goodwe-hybrid.yaml | Getest met simulator |
| GoodWe | GoodWe DT, via Modbus (`goodwe_dt`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, totaal | evcc: goodwe-dt.yaml | Getest met simulator |
| Growatt | Growatt (`growatt`) | Modbus TCP | 502 | ShineWiLan-X2 of Modbus-adapter | W, dag, totaal | evcc: growatt-min-tlxe.yaml | Getest met simulator |
| Growatt | Growatt met batterij (`growatt_accu`) | Modbus TCP | 502 | ShineWiLan-X2 of Modbus-adapter | W, dag, totaal, batterij % | evcc: growatt-hybrid.yaml; evcc: growatt-hybrid-tlxh.yaml | Getest met simulator |
| Growatt | Growatt met OpenInverterGateway (`oig`) | http, JSON | 80 | eigen firmware OpenInverterGateway | W, dag, totaal | OpenInverterGateway, Growatt*.cpp | Getest met simulator |
| HomeWizard | HomeWizard-meter (`homewizard`) | http, JSON | 80 | lokale API | W, totaal | api-documentation.homewizard.com, v1 | Getest met simulator |
| HomeWizard | HomeWizard P1 (`p1`) | http, JSON | 80 | lokale API | alleen teruglevering: W en totaal | api-documentation.homewizard.com, v1 | Getest met simulator |
| Hosola | Wifistick met webpagina (`stick`) | webpagina van de stick | 80 | niets | W, dag, totaal | omnikinverter (klaasnicolaas) | Getest met simulator |
| Hosola | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| Hoymiles | Hoymiles met OpenDTU (`opendtu`) | http, JSON | 80 | niets | W, dag, totaal | evcc: hoymiles-opendtu.yaml | Getest met simulator |
| Hoymiles | Hoymiles met AhoyDTU (`ahoy`) | http, JSON | 80 | niets | W, dag, totaal | evcc: hoymiles-ahoydtu.yaml | Getest met simulator |
| Hoymiles | Hoymiles met dtuGateway (`dtugateway`) | http, JSON | 80 | ESP32 met dtuGateway | W, dag, totaal | evcc: hoymiles-dtugateway.yaml | Getest met simulator |
| Hoymiles | Hoymiles DTU-Pro (`hoymiles_dtu`) | Modbus TCP | 502 | Modbus TCP op de DTU-Pro | W, dag, totaal | hoymiles_modbus (wasilukm); evcc, hoymiles-dtu-mbtcp.go | Getest met simulator |
| Huawei | Huawei SUN2000 (`huawei`) | Modbus TCP | 502/6607 | Modbus TCP zonder beperking (FusionSolar, Inbedrijfstelling) | W, dag, totaal | huawei-solar-lib; evcc: huawei-sun2000-inverter.yaml | Getest met simulator |
| Huawei | Huawei met batterij (`huawei_accu`) | Modbus TCP | 502/6607 | Modbus TCP zonder beperking | W, totaal, batterij W, batterij % | evcc: huawei-sun2000-hybrid.yaml | Getest met simulator |
| Huawei | Huawei EMMA (`emma`) | Modbus TCP | 502 | Modbus TCP, met installateursaccount | W, totaal, batterij W, batterij % | evcc: huawei-emma.yaml | Getest met simulator |
| Huawei | Huawei SmartLogger (`smartlogger`) | Modbus TCP | 502 | Modbus TCP | W, totaal | evcc: huawei-smartlogger.yaml | Getest met simulator |
| Kostal | Kostal Plenticore en Piko IQ (`plenticore`) | Modbus TCP | 1502 | Modbus/SunSpec (TCP) | W, dag, totaal, batterij % | KOSTAL Interface MODBUS (TCP) & SunSpec, 2025 | Getest met simulator |
| Kostal | Kostal Piko (vanaf 2014) (`piko2`) | http, JSON | 80 | niets | W, dag, totaal | evcc: kostal-piko-pv.yaml; openhab-addons, binding kostalinverter | Getest met simulator |
| Kostal | Kostal Piko (ouder) (`piko`) | webpagina | 80 | niets | W, dag, totaal | evcc: kostal-piko-legacy.yaml | Getest met simulator |
| Kostal | SunSpec (`sunspec`) | Modbus TCP, SunSpec | 1502/502 | Modbus TCP op de omvormer | W, totaal; batterij W en % met model 802, 124 of 713, en bij SolarEdge | sunspec/models (101-103, 111-113, 124, 701, 713, 802) | Getest met simulator |
| KSTAR | KSTAR met batterij (`kstar`) | Solarman V5 of Modbus TCP | 8899/502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij % | ha-solarman: kstar_hybrid.yaml | Getest met simulator |
| Marstek | Marstek (`marstek`) | Open API over UDP | 30000 | Open API in de app | W, totaal, batterij W en % | Marstek Device Open API, Rev 2.0 | Getest met simulator |
| Marstek | modellen zonder Open API of zonder panelen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Mastervolt | alle modellen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Omnik | Wifistick met webpagina (`stick`) | webpagina van de stick | 80 | niets | W, dag, totaal | omnikinverter (klaasnicolaas) | Getest met simulator |
| Omnik | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| SAJ | SAJ (`saj`) | Modbus TCP of webpagina | 502/80 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal | home-assistant-saj-modbus; saj-h2-modbus; pysaj | Getest met simulator |
| Shelly | Shelly-meter (`shelly`) | http, JSON (Gen1 tot en met Gen4) | 80 | niets | W, totaal | shelly-api-docs.shelly.cloud; evcc, meter/shelly | Getest met simulator |
| Sigenergy | Sigenergy (`sigenergy`) | Modbus TCP | 502 | Modbus TCP, door installateur | W, batterij W, batterij % | evcc: sigenergy.yaml | Getest met simulator |
| SMA | SMA (`sma`) | Modbus TCP | 502 | Modbus TCP-server | W, dag, totaal | evcc: sma-inverter-modbus.yaml | Getest met simulator |
| SMA | SMA met batterij (`sma_accu`) | Modbus TCP | 502 | Modbus TCP-server | W, batterij % | evcc: sma-hybrid.yaml | Getest met simulator |
| SMA | SunSpec (`sunspec`) | Modbus TCP, SunSpec | 1502/502 | Modbus TCP op de omvormer | W, totaal; batterij W en % met model 802, 124 of 713, en bij SolarEdge | sunspec/models (101-103, 111-113, 124, 701, 713, 802) | Getest met simulator |
| Sofar | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| Sofar | Sofar via Modbus (`sofar_net`) | Modbus TCP | 502/8899 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: sofarsolar-g3.yaml; ha-solarman: sofar_string.yaml | Getest met simulator |
| SolarEdge | SunSpec (`sunspec`) | Modbus TCP, SunSpec | 1502/502 | Modbus TCP op de omvormer | W, totaal; batterij W en % met model 802, 124 of 713, en bij SolarEdge | sunspec/models (101-103, 111-113, 124, 701, 713, 802) | Getest met simulator |
| Solar-Log | Solar-Log (`solarlog`) | Modbus TCP | 502 | Modbus TCP | W, totaal | evcc: solarlog.yaml | Getest met simulator |
| SolarMax | SolarMax (`solarmax`) | MaxComm over TCP | 12345 | netwerkadres in het menu | W, dag, totaal | openhab-addons, binding solarmax | Getest met simulator |
| SolarMax | SolarMax SMT (`solarmax_smt`) | Modbus TCP | 502 | Modbus TCP | W | evcc: solarmax-inverter-smt.yaml | Getest met simulator |
| SolaX | SolaX Pocket WiFi (`solax`) | http, JSON | 80 | niets, soms registratienummer als wachtwoord | W, dag, totaal; hybride ook batterij % | solax (squishykid) | Getest met simulator |
| SolaX | SolaX met batterij (`solax_net`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: solax.yaml; homeassistant-solax-modbus | Getest met simulator |
| SolaX | SolaX X3-MIC en X3-PRO G2 (`solax_mic`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal | evcc: solax-g2.yaml | Getest met simulator |
| Solinteg | Solinteg (`solinteg`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: solinteg-gen3.yaml; homeassistant-solax-modbus | Getest met simulator |
| Solis | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| Solis | Solis via Modbus (`solis_net`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: solis.yaml; ha-solarman: solis_hybrid.yaml | Getest met simulator |
| Solis | Wifistick met webpagina (`stick`) | webpagina van de stick | 80 | niets | W, dag, totaal | omnikinverter (klaasnicolaas) | Getest met simulator |
| Solplanet | Solplanet-dongle (`solplanet`) | http of https, JSON | 8484/443 | niets | W, dag, totaal; hybride ook batterij W en % | home-assistant-solplanet (calvinbui) | Getest met simulator |
| Solplanet | Solplanet via Modbus (`solplanet_net`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, totaal, batterij W, batterij % | evcc: solplanet-modbus.yaml | Getest met simulator |
| Sungrow | Sungrow (`sungrow`) | Modbus TCP | 502 | niets, of Modbus in de WiNet-S | W, dag, totaal, batterij W, batterij % | SunGather, registers-sungrow.yaml | Getest met simulator |
| Sunsynk | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| Sunsynk | Deye via Modbus (`deye_net`) | Modbus TCP | 502 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: deye-string.yaml; ha-solarman: deye_p3.yaml | Getest met simulator |
| Tigo | alle modellen | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Trannergy | Wifistick met webpagina (`stick`) | webpagina van de stick | 80 | niets | W, dag, totaal | omnikinverter (klaasnicolaas) | Getest met simulator |
| Trannergy | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| TSUN | TSUN (`tsun`) | Solarman V5 | 8899 | niets | W, dag | ha-solarman: tsun_tsol-ms.yaml | Getest met simulator |
| Victron | Victron (`victron`) | Modbus TCP | 502 | Modbus TCP bij Diensten | W, batterij W, batterij % | evcc: victron-energy.yaml | Getest met simulator |
| ZCS Azzurro | Solis, Deye, Sofar (`solarman`) | Solarman V5 | 8899 | niets | W, dag, totaal, batterij W, batterij % | pysolarmanv5; ha-solarman: *.yaml | Getest met simulator |
| ZCS Azzurro | Sofar via Modbus (`sofar_net`) | Modbus TCP | 502/8899 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal, batterij W, batterij % | evcc: sofarsolar-g3.yaml; ha-solarman: sofar_string.yaml | Getest met simulator |
| Zendure | Zendure SolarFlow (`zendure`) | http, JSON | 80 | niets | W, batterij W, batterij % | Zendure/zenSDK | Getest met simulator |
| Zendure | oudere modellen (alleen cloud) | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |
| Zeversolar | Zeversolar (`zeversolar`) | webpagina | 80 | niets | W, dag | zeversolar (kvanzuijlen) | Getest met simulator |
| Zonneplan ONE | SAJ (`saj`) | Modbus TCP of webpagina | 502/80 | staat niet in de bron; zo nodig een Modbus-adapter | W, dag, totaal | home-assistant-saj-modbus; saj-h2-modbus; pysaj | Getest met simulator |
| Zonneplan ONE | zonder Modbus-adapter | eigen meter, Home Assistant of MQTT | - | een eigen meter op de zonnegroep | W, totaal | geen controleerbare lokale beschrijving gevonden, of alleen via de cloud | Ondersteund via externe meter of koppeling |

## Voor elk merk

| Weg | Protocol | Poort | Meetwaarden | Bron | Status |
|---|---|---|---|---|---|
| SunSpec (`sunspec`) | Modbus TCP, SunSpec | 1502/502 | W, totaal; batterij W en % met model 802, 124 of 713, en bij SolarEdge | sunspec/models (101-103, 111-113, 124, 701, 713, 802) | Getest met simulator |
| Zelf instellen (Modbus) (`zelf`) | Modbus TCP, RTU over TCP of Solarman-stick | 502 | W, dag, totaal (naar keuze) | eigen invoer | Getest met simulator |
| MQTT (`mqtt`) | MQTT 3.1.1, alleen abonneren | 1883 | W, dag, totaal (naar keuze) | OASIS MQTT 3.1.1 | Getest met simulator |
| Home Assistant (`ha`) | de koppeling met Home Assistant | 0 | W, dag, totaal (naar keuze) | developers.home-assistant.io, REST | Getest met simulator |
| HomeWizard-meter (`homewizard`) | http, JSON | 80 | W, totaal | api-documentation.homewizard.com, v1 | Getest met simulator |
| Shelly-meter (`shelly`) | http, JSON (Gen1 tot en met Gen4) | 80 | W, totaal | shelly-api-docs.shelly.cloud; evcc, meter/shelly | Getest met simulator |
| HomeWizard P1 (`p1`) | http, JSON | 80 | alleen teruglevering: W en totaal | api-documentation.homewizard.com, v1 | Getest met simulator |

De P1 ziet alleen wat er teruggaat naar het net, niet wat je zelf meteen verbruikt. De app zegt dat erbij, en telt hem niet mee als opwek in de rest van de Toon.

## Wat er wel staat, maar niet is nagebootst

| Onderdeel | Status |
|---|---|
| Solplanet-dongle over https (poort 443); alleen http op 8484 is nagebootst | Geimplementeerd, nog niet praktisch getest |
| MQTT-server met een naam in plaats van een adres | Geimplementeerd, nog niet praktisch getest |
| Batterijen in SunSpec-model 802 en 124 (713 is wel nagebootst) | Geimplementeerd, nog niet praktisch getest |

## Wat niet kan

| Wat | Waarom | Status |
|---|---|---|
| SolaX G6 via Modbus | telt in andere eenheden, niet veilig te herkennen | Nog niet ondersteund |
| HomeWizard API v2 | vraagt een sleutel; v1 werkt wel | Nog niet ondersteund |
| Shelly met wachtwoord | aanmelden zit er niet in | Nog niet ondersteund |
| Danfoss ComLynx, Tigo CCA en Mastervolt rechtstreeks | geen netwerkweg, op slot, of niet beschreven gevonden | Nog niet ondersteund |
| MQTT met TLS | de Toon spreekt hier gewoon MQTT | Nog niet ondersteund |
| Batterijvermogen bij SMA, Kostal, KSTAR, Chint ECH en Growatt | de richting was niet zeker genoeg, of het zit in twee registers | Nog niet ondersteund |
| Totaalstand van TSUN | het beschreven register loopt al bij 655 kWh vol | Nog niet ondersteund |

## Bronnen

Bekeken op 30 december 2026.

- evcc: https://github.com/evcc-io/evcc
- ha-solarman: https://github.com/davidrapan/ha-solarman
- homeassistant-solax-modbus: https://github.com/wills106/homeassistant-solax-modbus
- SunGather: https://github.com/bohdan-s/SunGather
- SunSpec-modellen: https://github.com/sunspec/models
- solax: https://github.com/squishykid/solax
- hoymiles_modbus: https://github.com/wasilukm/hoymiles_modbus
- dtuGateway: https://github.com/ohAnd/dtuGateway
- OpenInverterGateway: https://github.com/OpenInverterGateway/OpenInverterGateway
- openHAB (SolarMax, Kostal): https://github.com/openhab/openhab-addons
- Solplanet: https://github.com/calvinbui/home-assistant-solplanet
- Zendure: https://github.com/Zendure/zenSDK
- Omnik: https://github.com/klaasnicolaas/python-omnikinverter
- Zeversolar: https://github.com/kvanzuijlen/zeversolar
- Kostal: "Interface description MODBUS (TCP) & SunSpec", KOSTAL Solar Electric, 2025
- Marstek: "Device Open API", Rev 2.0
- HomeWizard: https://api-documentation.homewizard.com

Al in Uitzicht 4 gebruikt en daaruit overgenomen, nu niet opnieuw nagelezen: goodwe, pysolarmanv5, huawei-solar-lib, home-assistant-saj-modbus, saj-h2-modbus, pysaj en homeassistant-apsystems_ecur.

## Een omvormer toevoegen

1. Zet zijn registers als een `ov_set` in `lvgl_ui_recovered/src/omv_tabel.inc` (of zijn velden als `ov_json`), met de bron.
2. Voeg een rij toe aan `OMV[]` en zet de sleutel bij het merk in `MERK[]`.
3. Maak een namaakapparaat in `tests/omvormers/nep.py`, met de verwachte waarden in `test.c`, en een regel hier.
4. Draai `lvgl_ui_recovered/tests/omvormers/test.sh`. Die leest alles twee keer: gewoon, en met ASan en UBSan.
