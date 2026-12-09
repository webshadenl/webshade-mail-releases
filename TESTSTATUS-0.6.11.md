# Teststatus — Webshade Mail 0.6.11

## Controlebereik

Account toevoegen en Volgorde wijzigen staan als icoonknoppen naast Jouw accounts. De losse knoppen onder de accountlijst zijn verwijderd. Instellingen gebruikt een symmetrisch tandwiel. App installeren verdwijnt in de geïnstalleerde app, terwijl de aparte update-indicator beschikbaar blijft. De agenda vult de beschikbare hoogte en de bovenbalk houdt de actieknoppen rechts wanneer het zoekveld voor Agenda wordt verborgen.

## Gerichte tests

**58 tests geslaagd, 0 mislukt en 0 overgeslagen**, in 1502,52 ms. Opdracht:

```sh
node --test test/list-navigation.test.mjs test/account-order.test.mjs test/button-labels.test.mjs
```

Het volledige log is vastgelegd als `build-tmp-0611/ui-tests-58.log`. Twee nieuwe gedragstests controleren het verbergen vanaf de eerste render voor native apps en zelfstandige browserweergaven, de terugkeer naar browserweergave en installatie tijdens een lopende prompt. De updatebediening wordt daarbij afzonderlijk intact gehouden. De kalenderwijziging betreft CSS; kalenderlogica is niet gewijzigd.

## Browsercontrole met fictieve demoaccounts

De controles gebruiken de productie-interface in instelbare browservensters; het zijn geen fysieke Chromebookmetingen.

| Onderdeel | Vastgesteld resultaat |
| --- | --- |
| Accountkop, 1440 px, standaardweergave | Kop 201 × 44 px. Jouw accounts staat op één regel. Beide icoonknoppen 44 × 44 px, iconen 20 px, juiste title en aria-label. |
| Accountkop, 320 × 640 px, Extra leesbaar | Kop 229 × 52 px. Knoppen 52 × 52 px en iconen 26,25 px passen binnen de kop. Appbreedte en scrollWidth beide 320 px. |
| Accountacties | Beide iconen openen de bedoelde dialogen. Geen losse Account toevoegen- of Volgorde wijzigen-knop onder de accountlijst. |
| Onderbalk, 1440 × 640 px | Navigatie en berichtenteller beginnen beide op y = 574 px; navigatie en paneel eindigen op y = 624 px. |
| Bovenbalk, 1440 × 850 px | In Mail en alle vier agendaweergaven: x = 1216 px, rechterrand = 1412 px, breedte = 196 px. |
| Bovenbalk, 390 × 640 px | In Mail en Agenda: x = 338 px, rechterrand = 382 px, breedte = 44 px. |

### Agenda over de beschikbare hoogte

Bij **1440 × 850 px** vullen Dag, Week, Werkweek en Maand het beschikbare agendapaneel: bovenkant y = 100 px, onderkant y = 834 px, hoogte 734 px. Het paneel heeft geen extra verticale buitenoverloop. De tijdroosters eindigen op y = 817 px en zijn 523,53 px hoog; de maandscroller eindigt eveneens op y = 817 px en is 561,20 px hoog. De resterende afstand tot de paneelrand is de normale binnenruimte. Lange inhoud scrolt binnen het rooster.

Bij **390 × 640 px** is het paneel 496 px hoog en eindigt het op y = 589 px, vlak boven de vaste navigatie vanaf y = 591 px. De dagscroller is 289,81 px hoog; de maandscroller 319 px. Beide eindigen op y = 578 px. De app heeft geen horizontale overloop: scrollWidth en schermbreedte zijn beide 390 px.

Bij **320 × 640 px met Extra leesbaar** blijft het dagrooster bereikbaar. Het paneel is 465 px hoog en eindigt op y = 581 px; de vaste navigatie begint op y = 583 px. Het tijdrooster heeft 154,81 px zichtbare hoogte en scrolt intern. De panelen blijven binnen de schermhoogte.

## Broncontrole

De gewijzigde CSS is geparseerd en `git diff --check` is schoon. Na het verwijderen van de tijdelijke browserhulpmiddelen is `node scripts/check.mjs` geslaagd: **91 JavaScriptbestanden**, HTML-verwijzingen en het appmanifest zijn gecontroleerd.

## Pakketcontrole

De definitieve pakketten zijn samengesteld uit broncommit `db7a712d9e1381447b3452fd65ca0bb829cc8423`. De bouw- en verpakkingscontroles zijn geslaagd; de vastgezette bron bleef ongewijzigd. De bewijzen staan in `build-tmp-0611/distribution-final-receipt.json`, `verification-0.6.11.json` en `v0611-windows-final-verified.json`.

### Android

De APK heeft app-identiteit `nl.webshade.mail`, versie **0.6.11** en versiecode **6011**. De v2-ondertekening is geldig met hetzelfde certificaat als de vorige uitgave: SHA-256 `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De APK is niet als debugversie gemarkeerd.

Alle **3.088 programmabestanden** komen exact overeen met de vastgezette bron en productieafhankelijkheden. De **20 native bestanden** voor `arm64-v8a` en `x86_64` zijn bytegelijk aan 0.6.10. De APK-uitlijning op **16 KiB** is gecontroleerd. De native Android-app is tijdens deze verificatie niet uitgevoerd.

### Windows

Alle **3.148 uitgepakte bestanden** komen overeen met het pakketmanifest en de bron. De installer heeft PE-versie **0.6.11.0**. De versie in de launcher en de vastgelegde Node-runtime zijn gecontroleerd. De installer en launcher hebben geen digitaal uitgeverscertificaat. De Windows-app en installer zijn tijdens deze verificatie niet op Windows uitgevoerd.

### Bronpakket en Chromebook/Linux

Het bron-ZIP bevat **242 bestanden**, allemaal bytegelijk aan de vastgezette bron. Het Chromebook/Linux-ZIP bevat dezelfde 242 bronbestanden en de aanvullende gebruiksaanwijzing: **243 archiefonderdelen**. Persoonlijke bestanden en tijdelijke QA-bestanden zijn uitgesloten. De losse gebruiksaanwijzingen komen overeen met de definitieve pakketversies.

### Bestandsgroottes en SHA-256

De onderstaande groottes en controlecodes zijn bevestigd tegen de definitieve bestanden. `SHA256SUMS.txt` bevat de controlecodes van de zes releasebestanden; de controlecode van het checksum-bestand zelf is hieronder ook opgenomen.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.11-x64.exe` | 29.110.529 | `c11f66712a41e6be02f01f0bdf98fd097459a4c47abcfe830a629ef2ed01b867` |
| `Webshade-Mail-0.6.11-Android.apk` | 77.115.614 | `2e0fc7075e2b580dcf5c1920cca58d2c3be8f4ae33e82f9c5b1ff8d6ffcbf8e7` |
| `Webshade-Mail-ChromeOS-0.6.11.zip` | 1.862.240 | `63b654b607b80fe809af0647a31920e8150e1d057845a0da822a0d6d1df64e6f` |
| `webshade-mail-0.6.11.zip` | 1.856.549 | `19ce46a723b8767e6c9d899aba6fea87fcfdd3e9665d92e94bc9ebb74fcfdfec` |
| `Webshade-Mail-0.6.11-LEES-MIJ.txt` | 18.417 | `d1e0fcc7653d57f1d802e11e58352391a422662298b01db6dba88fd43b544990` |
| `Webshade-Mail-ChromeOS-0.6.11-LEES-MIJ.txt` | 13.086 | `6c2694fff1c914df58b62b5c6d74967964d70dddfd6fd89446fd6828804a03f4` |
| `SHA256SUMS.txt` | 600 | `fb0e9b51be42ca8b4ec5af57ab670e74e9c5cce96f9cda1e670ff42dd070b3a8` |

## Publicatiestatus

De Sites-demo is als **versie 24** gedeployd op **9 december 2026 om 14:37:28 CET**, met status `succeeded`. Het deployment-id is `appgdep_6b19598c80ac8191926d4e6853155925`.

[GitHub-release v0.6.11](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.11), release-id **475257678**, is gepubliceerd op **9 december 2026 om 14:48:32 CET**. De gecontroleerde respons van `releases/latest` wijst naar deze reguliere release: `draft: false` en `prerelease: false`.

Alle **7 releasebestanden** hebben in de opgeslagen live GitHub-respons de status `uploaded`. De bestandsnamen, groottes en SHA-256-digests komen overeen met de hierboven vastgelegde definitieve bestanden. De originele respons staat in `release-0611/v0611-latest-live.json`.

### Updatercontrole met de gepubliceerde metadata

Een afzonderlijke controle met de opgeslagen echte GitHub-respons is geslaagd: **14 herhalingscontroles** met de daadwerkelijke updatercode uit 0.6.10 en de bevroren 0.6.11-bron voor Windows en Android. Een gesimuleerde installatie van 0.6.10 krijgt 0.6.11 aangeboden; een installatie van 0.6.11 krijgt de status `up-to-date`. De uitgevoerde varianten omvatten handmatige controle, automatisch controleren met een nieuwe status en controleren bij starten. De gevonden metadata blijft na een gesimuleerde herstart bewaard.

Daarnaast bevestigen **4 cachecontroles** dat een gewone periodieke controle de recente 0.6.10-cache gebruikt, terwijl een controle bij starten na **60 seconden en 1 milliseconde** de actuele 0.6.11-metadata gebruikt. De minimale wachttijd van 60 seconden blijft gelden. Beide versies van de pakketverificatie herkennen de bestandskenmerken, grootte en SHA-256 van de juiste Windows-EXE en Android-APK.

Het bewijs staat in `release-0611/v0611-live-update-receipt.json`. Deze herhalingscontroles gebruiken opgeslagen API-bytes, een gesimuleerde klok en installatieversie en tijdelijke appstatus. Ze deden **geen echte netwerkpogingen, installerdownloads of installaties** en voerden geen native app uit. Alleen tijdelijke updatemetadata werd geschreven en daarna verwijderd. De aantallen 14 en 4 zijn afzonderlijk van de eerder genoemde 58 interfacetests.

## Grenzen

Er is geen fysieke installatie of volledige updateronde van 0.6.11 op Windows, Android of Chromebook uitgevoerd. Er is geen echte mailboxaanmelding, mailverzending of Google-agendasynchronisatie uitgevoerd. Browsermetingen en geautomatiseerde tests bevestigen alleen de beschreven controles. De [resultaten van 0.6.10](TESTSTATUS-0.6.10.md) en eerdere versies blijven bij die versie horen.
