# Webshade Mail 0.6.138

Dit is een testversie. De wijzigingen voor alle platformen staan in [ci/perf138.patch](ci/perf138.patch), inclusief de Windows-reparatie uit 0.6.137. Pas de patch één keer toe op de broncode van 0.6.136. De twee patches zijn afzonderlijke versies en horen niet na elkaar te worden toegepast.

## Wat verandert er?

- Windows neemt de resource-index en de gecompileerde XAML-bestanden mee in de MSI. WinUI bereidt WebView2 en de lokale server tegelijk voor. Het venster opent de app pas als de lokale server en de profielidentiteit kloppen. De Windows-client reageert op systeemgebeurtenissen in plaats van vier keer per seconde te controleren of hij opnieuw moet openen.
- De eerste weergave laadt 38 in plaats van 47 scripts. Agenda, contacten, notities en QR-codefuncties laden op aanvraag. Ze blijven deel van de offline cache. De QR-codelezer en -generator werken lokaal.
- Alle inboxen vraagt per account kleinere groepen berichtkoppen op en haalt bij drukke accounts meer op. Een controle op wijzigingen voorkomt onnodig herladen van de inboxen en To Do. Bij het openen van een bericht blijven ongewijzigde regels staan.
- De app hergebruikt de lokale berichttekst als identiteit en beveiligingsgegevens nog kloppen. Bij een gewijzigd profiel, gewijzigde mapidentiteit of afwijkende veiligheidsinformatie gelden de bestaande controles.
- De versleutelde mapindex bewaart kleine wijzigingen apart. Een zoekfilter per lokaal opgeslagen berichttekst sluit onmogelijke treffers uit. De app controleert mogelijke treffers altijd tegen de originele tekst. Bij oudere profielen wordt het filter tijdens het zoeken opgebouwd. Een eerste zoekopdracht kan daar langer duren. Korte zoekwoorden en zeer grote teksten kunnen een volledige controle vereisen.
- Bij geschikte IMAP-berichten worden grote bijlagen vanaf 64 KiB gecodeerde omvang pas gedownload wanneer ze nodig zijn. Afbeeldingen in de mail, agenda-uitnodigingen en gedeelde notities blijven beschikbaar. Bij ongeschikte berichtstructuren en volledige offline synchronisatie blijft de volledige download in gebruik.
- De desktopserver plant de volgende synchronisatie van gedeelde notities op het volgende benodigde tijdstip. De intervallen van 10 seconden voor een geopende notitie en 60 seconden op de achtergrond blijven behouden.

## Profiel en installatie

De Windows-profielmap, profielkeuze, sleutels en MSI-upgradefamilie blijven gelijk. Sluit een oudere installatie volledig af voor een upgrade. Maak vóór een praktijktest een versleutelde profielkopie.

Bij de overstap van de browser naar WinUI blijven de voorkeuren die alleen in Chrome of Edge staan in dat browserprofiel. Kies via het systeemvak **Browserinstellingen overnemen**, exporteer uit het juiste browserprofiel en importeer in het WinUI-venster. Meld opnieuw aan en geef zo nodig opnieuw toestemming voor meldingen. Cookies en sessies worden niet geëxporteerd.

De Windows-MSI en de Android-testbouw zijn niet ondertekend. De Android-testbouw is daarom niet geschikt om over een bestaande ondertekende installatie te installeren. Verwijder de bestaande app niet.

## Meetresultaten

| Proef | 0.6.137 met startreparatie | 0.6.138 |
|---|---:|---:|
| Windows-herstart tot bruikbaar aanmeldscherm, mediaan van zes | 1,88 s | 1,55 s |
| Eerste volledige lokale lijst, 50 van 30.000 | 33,2 ms | 44,7 ms |
| Zoeken in tekst, geen treffers | 159,4 ms | 5,3 ms |
| Zoeken in tekst, 20 treffers | 157,5 ms | 13,9 ms |
| Eén ster aanpassen en index opslaan | 45,8 ms | 6,9 ms |
| Lokale koppen voor 100 berichten, acht gelijk verdeelde inboxen | 800 | 128 |
| Volledige lijstvervangingen bij acht berichten openen en acht sterren zetten | 24 | 0 |

De Windows-metingen zijn gedaan met lege testprofielen op twee Windows Server 2025-machines. De testvolgorde is omgedraaid. De eerste start is sterk afhankelijk van de machine en van eerdere WebView2-starts. De doelen van 3 seconden voor de eerste start en 1 seconde voor opnieuw starten zijn niet aangetoond. De andere tijdmetingen zijn medianen van vijf Linux-proeven met synthetische gegevens, 30.000 koppen en 2.000 lokaal bewaarde teksten. De tekstcache was leeg bij de eerste zoekactie na het openen van de inbox. Het snellere zoeken heeft een meetbare keerzijde bij de eerste volledige lijst. De koppen en lijstvervangingen zijn aantallen in simulaties. Er is geen batterijduur gemeten.

## Controles op GitHub

- [WinUI 0.6.137, installatie en upgrade](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52129557822)
- [WinUI 0.6.138, installatie, upgrade, ChromeOS en Linux](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52129992806)
- [Windows-tijden, eerst 0.6.137](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130547782) en [eerst 0.6.138](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130936421)
- [Acht testaccounts van 0.6.136 naar 0.6.137 en 0.6.138 en terug, plus zoekproef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130892067)
- [Automatische tests en Chromium](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130046490), [offline onderdelen](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130435155) en [gecombineerde inbox met acht testaccounts](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52131467491)
- [Android ARM64 en x86-64](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130006351)
- [macOS 15 Intel](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130173965), [macOS 15 Apple Silicon](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52130406776) en [macOS 26 Apple Silicon](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52131045343)

## Zelf testen met Node 24 op Linux

Voer deze opdrachten uit in een schone map vanuit de uitgecheckte testbranch.

```bash
set -euo pipefail
curl -fLsS https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.136/webshade-mail-0.6.136.zip -o source.zip
echo 'd747e6cec457a135cf8e1804600c09d22b75039cc7636c267cba6ee0fd5e04e8  source.zip' | sha256sum -c -
unzip -q source.zip
cd webshade-mail
patch -p1 --fuzz=0 < ../ci/perf138.patch
npm ci --ignore-scripts --no-audit --no-fund
npm run check
npm test
node scripts/benchmark-offline-search.mjs
```
