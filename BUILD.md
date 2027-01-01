# Zelf bouwen

Uitzicht is een patch op [FreeToon](https://github.com/ToonzDev/freetoon-lvgl), tag `1.0.52`.

```bash
git clone --recursive -b 1.0.52 https://github.com/ToonzDev/freetoon-lvgl
cd freetoon-lvgl
git apply ../uitzicht-toon/bron/uitzicht-op-freetoon-1.0.52.patch
make -C lvgl_ui_recovered/src TC_ROOT=/pad/naar/toolchains BUILD_VERSION=1.0.52                 # Toon 2
make -C lvgl_ui_recovered/src TC_ROOT=/pad/naar/toolchains BUILD_VERSION=1.0.52 TARGET=toon1    # Toon 1
```

De twee cross-compilers staan beschreven in de README van FreeToon. `make TARGET=toon1 abi-check` controleert of het programma alleen functies gebruikt die de Toon heeft.

## In de simulator
`make TARGET=sim` (Toon 2) en `TARGET=sim1` (Toon 1) maken een programma dat zonder Toon schermafdrukken maakt.

## Tests
```bash
make -C lvgl_ui_recovered/src test-dagelijks test-energie-reken test-onderweg test-ha test-plan test-dertien test-veertien      # rekenharten en onlinebronnen
bash lvgl_ui_recovered/tests/omvormers/test.sh                        # omvormers tegen een namaakserver
python3 lvgl_ui_recovered/tests/zon_dag_test.py                       # dagwissel van de zonneteller
bash installer/test-op-toon.sh                                          # installer op de Toon, in een container (zet eerst bron/installer en bron/pwa in de FreeToon-map)
```

## Meten op een echte Toon
`bench/meet_toon.sh SECONDEN STAP` draait op de Toon zelf en leest alleen `/proc`. `bench/tabel.py BESTAND` maakt er gemiddelde, mediaan, P95 en P99 van. `bench/scenario.py` doet vaste handelingen en stopt als het setpoint verandert.

## Nummering
`UZ_VERSIE` is een heel getal dat altijd omhoog gaat: daar kijken Toons naar. `UZ_NAAM` is wat mensen zien. Versie 5 heette naar buiten 0.5; vanaf 6 zijn ze weer gelijk.
