# Teststatus — Webshade Mail 0.6.10

## Controlebereik

Deze wijziging betreft de kleinere iconen zonder zichtbare labels in de vaste onderbalk, de subtiele actieve markering en de native browsertooltips met knopnamen. De controles richten zich op bereikbare Mail-, Agenda- en Instellingenknoppen, bruikbare tikvlakken, toegankelijke namen, contrast en knopnamen bij dynamisch toegevoegde of gewijzigde bediening. Daarnaast wordt de desktop-/ChromeOS-indeling aangepast: consistente actie-iconen en knopafmetingen, voldoende ruimte in de knoppenbalk bij geopende mail en uitlijning van de zijbalknavigatie met de berichtenteller onder de lijst.

## Geautomatiseerde tests en broncontrole

De gezamenlijke gerichte testrun is geslaagd: **52 tests, 52 geslaagd, 0 mislukt en 0 overgeslagen**. Daarvan controleren 7 tests de knopnamenhelper, 4 tests de weergavevoorkeuren en 41 tests de lijstnavigatie. De run duurde 1,688 seconden; de vastgelegde uitvoer staat in `build-tmp-0610/interface-tests.log`.

```sh
node --test --test-concurrency=1 test/button-labels.test.mjs test/appearance.test.mjs test/list-navigation.test.mjs
```

Na het verwijderen van de tijdelijke QA-bestanden is ook `node scripts/check.mjs` geslaagd: **91 JavaScriptbestanden**, plus de HTML- en manifestcontroles. De genoemde 52 tests zijn één gezamenlijke run; resultaten van eerdere versies of overlappende runs zijn niet opgeteld.

## Vastgelegde browserresultaten

De onderstaande metingen zijn uitgevoerd in de browser met gesimuleerde schermformaten. Ze controleren de indeling voor desktop, ChromeOS en mobiel; ze zijn geen metingen op een fysieke Chromebook.

### Desktop en onderbalk

| Scherm en weergave | Actieknoppen bij geopende mail | Uitlijning onderaan |
| --- | --- | --- |
| 1440 × 640 px, standaardweergave | Alle 7 knoppen zijn 44 × 44 px, met SVG-iconen van 20 px. Ze passen volledig binnen de knoppenbalk van 57 px hoog. | De navigatie en de berichtenteller beginnen beide op y = 574 px. De navigatie en het paneel eindigen beide op y = 624 px. |
| 1440 × 640 px, Extra leesbaar: extra grote interfaceletters, ruime indeling, donker en hoog contrast | Alle 7 knoppen zijn 52 × 52 px, met SVG-iconen van 26,25 px. Ze passen volledig binnen de knoppenbalk van 65 px hoog. | De navigatie en de berichtenteller beginnen beide op y = 559,625 px, ook wanneer de tellertekst over meerdere regels loopt. De navigatie en het paneel eindigen beide op y = 624 px. |

### Smal mobiel scherm

Bij **320 × 640 px**, met extra grote interfaceletters, donker thema en hoog contrast, is de gemeten `scrollWidth` van de app 320 px: er is geen horizontale overloop. De onderbalk is 57 px hoog; de drie navigatieknoppen hebben een tikvlak van 52 px en iconen van 26,25 px. De vier actieknoppen in de mobiele berichtlezer zijn 52 px en passen volledig binnen de knoppenbalk van 61 px hoog.

Bij **390 × 640 px**, met de automatische indeling en het lichte thema, is de `scrollWidth` van de app 390 px. De onderbalk is 49 px hoog, met drie tikvlakken van 44 px en iconen van 20 px. De zichtbare labeltekst is leeg; de navigatieknoppen hebben de juiste `title`- en `aria-label`-namen. De vier actieknoppen in de mobiele berichtlezer zijn 44 × 44 px, passen volledig binnen de knoppenbalk en veroorzaken geen overloop.

De voorleesknop heeft in rust dezelfde transparante, neutrale achtergrond als de andere actieknoppen. Dit is ook visueel gecontroleerd.

### Knopnamen voor tooltips

Bij de volgende gecontroleerde knoppen is een niet-leeg `title`-attribuut aangetroffen:

| Onderdeel | Gecontroleerde knoppen |
| --- | ---: |
| Instellingen, inclusief weergavevoorinstellingen en herstellen | 14 |
| Bericht opstellen | 15 |
| Agenda | 39 |
| Agendadialoog | 3 |

Ook bij de controle op 390 × 640 px hadden alle zichtbare appknoppen een niet-leeg `title`-attribuut. Deze controles bevestigen de aanwezigheid van de tekst voor de gewone browsertooltip bij de onderzochte knoppen. De weergave van de native tooltip door elk besturingssysteem is hiermee niet afzonderlijk getest.

## Pakketcontrole

De definitieve pakketten zijn samengesteld uit de vastgezette broncommit `0ba284b57dc2205932e50be7b62c356f7bc21a70`. De build- en verpakkingscontroles zijn geslaagd; de bron bleef ongewijzigd. De bouwbewijzen zijn vastgelegd in `build-tmp-0610/verification-0.6.10.json`, `v0610-windows-final-verified.json` en `distribution-final-receipt.json`.

### Android

De APK heeft app-identiteit `nl.webshade.mail`, versie **0.6.10** en versiecode **6010**. De v2-ondertekening is geldig, met hetzelfde certificaat als de vorige uitgave: SHA-256 `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De APK is niet als debugversie gemarkeerd.

Alle **3.088 meegeleverde programmabestanden** komen exact overeen met de vastgezette bron en productieafhankelijkheden. De **20 native bestanden** voor `arm64-v8a` en `x86_64` zijn bytegelijk aan 0.6.9; de APK-uitlijning op **16 KiB** is gecontroleerd. De native Android-app is tijdens deze controle niet uitgevoerd.

### Windows

Alle **3.146 uitgepakte bestanden** komen overeen met het pakketmanifest en de bron. De installer heeft PE-versie **0.6.10.0**; ook de versie in de launcher en de vastgelegde Node-runtime zijn gecontroleerd. De installer en launcher hebben geen digitaal uitgeverscertificaat. De Windows-app en installer zijn tijdens deze controle niet op Windows uitgevoerd.

### Bronpakket en Chromebook/Linux

Het bron-ZIP bevat **240 bestanden**, allemaal bytegelijk aan de vastgezette bron. Het Chromebook/Linux-ZIP bevat dezelfde 240 bronbestanden en de aanvullende gebruiksaanwijzing: **241 archiefonderdelen**. De controles bevestigen dat persoonlijke bestanden en tijdelijke QA-bestanden niet zijn opgenomen. De losse gebruiksaanwijzingen komen overeen met de definitieve pakketversies.

### Bestandsgroottes en SHA-256

De onderstaande waarden zijn gecontroleerd tegen de definitief voorbereide bestanden. `SHA256SUMS.txt` bevat de controlecodes van de zes releasebestanden; de controlecode van het checksum-bestand zelf staat hier ook vermeld.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.10-x64.exe` | 29.109.842 | `6b0dd0b7474c1e1e0cd3209e26d466bf2c57d29d6d760e6942837ca5704baa11` |
| `Webshade-Mail-0.6.10-Android.apk` | 77.115.106 | `a1721805046f9abb29e4987d74e0fcf28a129fb23b2e65de45a3f987ed71e58c` |
| `Webshade-Mail-ChromeOS-0.6.10.zip` | 1.856.822 | `44b7f49e64a3270ccff9be17e693d96bafd782660f3e5c18f9cd069916b08f15` |
| `webshade-mail-0.6.10.zip` | 1.851.384 | `3014400242e76c08024117377d4766326fc5102a7b7f7f3c0d68dcd085d7553b` |
| `Webshade-Mail-0.6.10-LEES-MIJ.txt` | 17.776 | `398ad6214fac7db68f0f03fce4fd175249ba3c9c431f375ba25d8a4d363ab9a3` |
| `Webshade-Mail-ChromeOS-0.6.10-LEES-MIJ.txt` | 12.445 | `20a78da67a5cd940f3dfb42c9a58d1d86c22842d02e88032dcdf01fb3c07c353` |
| `SHA256SUMS.txt` | 600 | `e6b6d14257ce760495655e775011974d288d50ab4173a0bf6c3c6927953d715a` |

## Publicatiestatus

De Sites-demo is gedeployd als **versie 23**, met een geslaagde deploymentstatus. [GitHub-release v0.6.10](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.10), release-id **475217458**, is gepubliceerd op **9 december 2026 om 14:19:11 CET**. De gecontroleerde respons van `releases/latest` wijst naar deze reguliere release: `draft: false` en `prerelease: false`.

Alle **7 releasebestanden** hebben in de opgeslagen live GitHub-respons de status `uploaded`. De bestandsnamen, groottes en SHA-256-digests komen overeen met de hierboven vastgelegde definitieve bestanden. De originele respons is vastgelegd in `release-0610/v0610-latest-live.json`.

### Herhaling met de gepubliceerde updatemetadata

Een afzonderlijke controle met de opgeslagen echte GitHub-respons is geslaagd: **14 herhalingscontroles** met de daadwerkelijke updatercode uit 0.6.9 en 0.6.10 voor Windows en Android. Een gesimuleerde installatie van 0.6.9 krijgt 0.6.10 aangeboden; een installatie van 0.6.10 krijgt de status `up-to-date`. De uitgevoerde varianten omvatten handmatige controle, automatisch controleren met een nieuwe status en controleren bij starten. De gevonden metadata blijft na een gesimuleerde herstart bewaard.

Daarnaast bevestigen **4 cachecontroles** dat een gewone periodieke controle de recente 0.6.9-cache gebruikt, terwijl een controle bij starten na meer dan 60 seconden de actuele 0.6.10-metadata gebruikt. De minimale wachttijd van 60 seconden blijft gelden. Beide versies van de pakketverificatie herkennen de bestandskenmerken, grootte en SHA-256 van de juiste Windows-EXE en Android-APK.

Het bewijs staat in `release-0610/v0610-live-update-receipt.json`. Deze herhalingscontroles gebruiken opgeslagen API-bytes, een gesimuleerde klok en installatieversie en tijdelijke appstatus. Ze deden **geen echte netwerkpogingen, installerdownloads of installaties** en voerden geen native app uit. Alleen tijdelijke updatemetadata werd geschreven en daarna verwijderd. De aantallen 14 en 4 zijn afzonderlijk van de eerder genoemde 52 interfacetests.

## Grenzen

Er is geen fysieke installatie- of volledige updateronde van 0.6.10 op Windows, Android of Chromebook uitgevoerd. Er is geen echte mailboxaanmelding, mailverzending, Google-toestemming of live agendasynchronisatie getest.

Resultaten en pakketcontrolecodes uit 0.6.9 of oudere uitgaven gelden niet als nieuwe controles voor deze versie. Historische release- en testnotities blijven ongewijzigd.
