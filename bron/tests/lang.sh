cd /tmp/nik; rm -f pano.cfg.x
printf '1 0 0 0 0 0 Maximiliaan-Alexander\n0 1 0 0 0 0 Wilhelmina Johanna\n0 0 0 0 0 0 Christiaan-Willem\n1 0 0 0 0 0 Geertruida-Margaretha\n0 0 0 0 0 0 Bartholomeus van Zuylen\n0 0 0 0 0 0 Annemarie-Louise\n' > pano_beurt.txt
printf '8 2 Maximiliaan-Alexander\n10 0 Wilhelmina Johanna\n0 99 Christiaan-Willem\n10 999 Geertruida-Margaretha\n' > pano_klus.txt
printf '888dbf\nGlutenvrije volkoren spaghetti\nBiologische halfvolle melk (2 liter)\nAfwasmachinetabletten citroenfris\nWWWWWWWWWWWWWWWWWWWWWWWW\n' > pano_boodschap.txt
printf '1798402558\nWWWW De loodgieter komt tussen acht en twaalf, laat de achterdeur open en zet de hond in de bijkeuken aub\n' > pano_note.txt
printf '13 20814 0 Rookmelders op zolder en in de kelder testen\n9 10000 0 Afzuigkapfilter en vaatwasserfilter reinigen\n26 20714 1 Mechanische ventilatie ventielen schoonmaken\n9 20756 1 Wasmachine\n4 20790 0 Vaatwasser: filter en zout\n9 20774 0 Koelkast\n13 20744 0 Druk\n52 20614 0 Radiatoren\n' > pano_onderhoud.txt
printf '4817 1 Oude Amerikaanse koelvriescombinatie\n12 1 WWWWWWWWWWWWWWWWWWWW\n9999 0 Elektrische vloerverwarming badkamer\n3 0 x\n80 1 a\n80 1 b\n80 1 c\n' > pano_sluip.txt
printf 'pl=52.3014,6.7482,Westerhaar-Vriezenveensewijk\nstad=Westerhaar-Vriezenveensewijk\n' >> pano.cfg
printf 'stroom=9995\ngas=9995\n' > pano_budget.cfg
printf '3SABCDEFGHIJKLMNOP|1|Internationaal Verzendhuis Zuidoost-Nederland BV|0\n' > pano_pakket.txt
