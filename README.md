# Uitzicht voor Toon

Een rustig, levend scherm voor een geroote **Toon 1** of **Toon 2**: een landschap dat meeleeft met de zon en het weer, een thermostaat die je begrijpt, en bijna vijftig apps. Gebouwd op [FreeToon](https://github.com/ToonzDev/freetoon-lvgl) (MIT). Geen product van Eneco of Ford.

![Hoofdscherm](beelden/hoofdscherm.png)

## Installeren in een regel

Op een computer in hetzelfde netwerk als de Toon (Linux, macOS, of Windows met WSL of Git Bash). Het adres van je Toon staat op de Toon bij Instellingen, Internet.

```bash
curl -fsSL https://github.com/iTzaRicoo/uitzicht-toon/releases/latest/download/install.sh | bash -s -- 192.168.1.50 --ja --plaats Borne
```

| Erachter zetten | Wat het doet |
|---|---|
| `--auto "Mustang Mach-E"` | app Auto: hoe vol, hoe ver, klaar om, goedkoopst laden |
| `--zonder formule,vertrek` | laat apps helemaal weg (hier Formule 1, en Vertrek met de bushaltes) |
| zonder `--ja` | stelt vragen in plaats van zelf te kiezen |

- Andere keuzes: `bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --instellen`
- Terug naar gewoon FreeToon: `bash ~/uitzicht-toon/uitzicht-toon.sh 192.168.1.50 --terug`

Nodig: een geroote Toon. Staat FreeToon er nog niet op, dan wordt die eerst opgehaald bij de makers. Start het nieuwe scherm niet goed, dan zet de Toon de oude versie terug. Gebruik op eigen risico.

## Bijwerken

Vanaf versie 2 kijkt de Toon eens per dag of hier een nieuwere versie staat. Je krijgt dan een melding, en in Mijn Toon staat "Nieuwe versie". Een tik op "Nu bijwerken" doet de rest: ongeveer drie minuten, je instellingen blijven. Er wordt nooit vanzelf iets geinstalleerd. De Toon neemt alleen versies aan die met de sleutel van de maker zijn ondertekend, en start een nieuwe versie niet goed, dan komt de vorige terug.

Heb je nog versie 1? Draai de regel hierboven dan een keer opnieuw.

## De auto

![Auto](beelden/auto-laadt.png)

Voor een Ford met FordPass, via de officiele [FordConnect Query API](https://developer.ford.com/apis/fordconnect-query): alleen lezen, met je eigen sleutel en toestemming. Sleutels blijven op je eigen Toon en waar de auto staat wordt niet bewaard. Koppelen: app Auto, Koppel je Ford. Dit is nog niet met een echte auto getest.

## Meer beelden

![Apps](beelden/apps.png)
![Overdag](beelden/overdag.png)
![Steden](beelden/steden.png)

## Bron

- `bron/uitzicht-op-freetoon-1.0.47.patch`: alle wijzigingen, tegen FreeToon tag 1.0.47
- `bron/installer`: het installatiescript zonder inhoud
- `bron/blender`: de scripts voor de landschappen, figuren en pictogrammen. Luchten: Poly Haven (CC0)

Licenties: MIT (`LICENSE`), lettertype Outfit onder OFL (`LICENTIE-Outfit.txt`).
