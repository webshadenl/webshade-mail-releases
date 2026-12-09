# Teststatus — Webshade Mail 0.6.12

**Status: gepubliceerd en gecontroleerd.** De hieronder beschreven browsercontroles, **161 relevante tests**, definitieve pakketverificaties en publieke releasecontrole zijn geslaagd. De afzonderlijke updatercontroles met opgeslagen echte GitHub-metadata zijn hieronder beschreven, met hun grenzen.

## Controlebereik

De berichtenlijst gebruikt de volledige datum en tijd, inclusief het jaar, in aflopende volgorde. De bericht-UID vormt een vaste tweede sorteersleutel bij gelijke tijd. Ontbrekende of onbruikbare datums komen onderaan. Paginering met datum- en UID-cursors houdt dezelfde globale volgorde aan, met behoud van de bestaande lokale mailcache.

De secties **Mappen** en **Overige mappen op de server** kunnen afzonderlijk worden ingeklapt. Hun stand wordt per account in het profiel onthouden. De bediening en toegankelijke namen moeten op desktop en mobiel bruikbaar blijven.

## Geautomatiseerde tests

De definitieve hoofdset is geslaagd: **138 tests, 138 geslaagd, 0 mislukt en 0 overgeslagen**. Het log staat in `final-0612-tests.log`.

```sh
TZ=Europe/Amsterdam node --test test/message-order.test.mjs test/mail.test.mjs test/offline.test.mjs test/api.test.mjs test/local-mail-flow.test.mjs test/list-navigation.test.mjs test/profile-api.test.mjs
```

De aanvullende definitieve run van `test/list-cache.test.mjs` bevat **23 geslaagde tests**, met 0 mislukt of overgeslagen, inclusief de laatste cursorvalidatie en regressiecontroles. De twee runs omvatten samen **161 relevante tests**; de 23 aanvullende tests zijn niet bij de hoofdset van 138 inbegrepen.

De suites controleren de datumvolgorde, datum- en UID-cursors, lokale mailopslag en de gewijzigde lijstbediening. De profiel-API-tests bevestigen ook dat de inklapstand per account wordt bewaard en na een versleutelde profiel-export/import en herstart behouden blijft.

## Bevestigde browsercontroles

De controles gebruiken de echte 0.6.12-interface met uitsluitend fictieve accounts en berichten, in instelbare browservensters. Dit zijn geen metingen van een fysieke ChromeOS- of Android-installatie.

### Datumvolgorde en jaartallen

Bij een schermbreedte van **1440 px** staat de fixture in de juiste volgorde: **2026 → 2025 → december 2024 → januari 2024 → januari 2018 → onbekende datum**. Berichten van maandag 1 januari 2024 en maandag 1 januari 2018 krijgen afzonderlijke dagkoppen. De berichtregels tonen het jaar, zodat de twee datums te onderscheiden zijn.

### Inklapbare mapsecties

Beide secties zijn met de muis en met **Enter** in en uit te klappen. Het actieve Postvak IN en het geopende bericht blijven daarbij ongewijzigd. Bij het wisselen naar een ander account staan diens eigen secties standaard open. Terugschakelen naar het eerste account herstelt de twee eerder ingeklapte secties. Dit bevestigt de afzonderlijke stand per account tijdens het wisselen. Het bewaren en herstellen van deze voorkeuren is daarnaast in de profiel-API-tests gecontroleerd.

### Mobiele bediening

Bij schermbreedtes van **390 en 320 px** zijn de secties via de gewone bediening **Accounts & mappen** bereikbaar. Bij **320 px** zijn `html.clientWidth` en `html.scrollWidth` beide **320 px**: er is geen horizontale overloop. De sectieknoppen meten **229 × 62,375 px**; beide afmetingen zijn groter dan 44 px.

## Broncontrole

`node scripts/check.mjs` is geslaagd: **95 JavaScriptbestanden**, de HTML-verwijzingen en het appmanifest zijn gecontroleerd. `git diff --check` is schoon.

## Pakketcontrole

De definitieve pakketten zijn samengesteld uit broncommit `d04b5fa1faa1476ce844d21a12911ad586bbf1ab`. De bouw- en verpakkingscontroles zijn geslaagd en de vastgezette bron bleef ongewijzigd. De bewijzen staan in `build-tmp-0612/distribution-final-receipt.json`, `verification-0.6.12.json` en `v0612-windows-final-verified.json`.

### Android

De APK heeft app-identiteit `nl.webshade.mail`, versie **0.6.12** en versiecode **6012**. De v2-ondertekening is geldig met hetzelfde certificaat als de vorige uitgave: SHA-256 `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De APK is niet als debugversie gemarkeerd.

Alle **3.090 programmabestanden** komen exact overeen met de vastgezette bron en productieafhankelijkheden. De **20 native bestanden** voor `arm64-v8a` en `x86_64` zijn bytegelijk aan 0.6.11. De APK-uitlijning op **16 KiB** is gecontroleerd. De native Android-app is tijdens deze verificatie niet uitgevoerd op een fysiek apparaat of emulator.

### Windows

Alle **3.152 uitgepakte bestanden** komen overeen met het pakketmanifest en de bron. De installer heeft PE-versie **0.6.12.0**. De launcherversie en de vastgelegde Node-runtime zijn gecontroleerd. De nieuwe sorteeronderdelen voor server en browser zijn in het pakket opgenomen. De installer en launcher hebben geen digitaal uitgeverscertificaat. De Windows-app en installer zijn tijdens deze verificatie niet op Windows uitgevoerd.

### Bronpakket en Chromebook/Linux

Het bron-ZIP bevat **248 bestanden**, allemaal bytegelijk aan de vastgezette bron. Het meegeleverde downloadarchief komt byte voor byte overeen met dit bron-ZIP. Het Chromebook/Linux-ZIP bevat dezelfde 248 bronbestanden en de aanvullende gebruiksaanwijzing: **249 archiefonderdelen**. Persoonlijke bestanden en tijdelijke QA-bestanden zijn uitgesloten. De losse gebruiksaanwijzingen komen overeen met de definitieve pakketversies.

### Bestandsgroottes en SHA-256

De onderstaande groottes en controlecodes zijn vastgelegd voor de definitieve bestanden. `SHA256SUMS.txt` bevat de controlecodes van de zes releasebestanden; de controlecode van het checksum-bestand zelf is hieronder ook opgenomen.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.12-x64.exe` | 29.111.158 | `15a0a4c2df2bae7cfce735e73264775828e5e7f75fd6bc836f5d9002b7ce7634` |
| `Webshade-Mail-0.6.12-Android.apk` | 77.120.150 | `f76aa8a81cb5251e1704258e63f28c3f269996b90f3b54a40c5b7c3a77006f70` |
| `Webshade-Mail-ChromeOS-0.6.12.zip` | 1.880.451 | `7deaa3cedb1419d93618b6b5523914c6a5283025bd5c6cb8dff3c91d0f3f067b` |
| `webshade-mail-0.6.12.zip` | 1.874.454 | `30f8caf020a7bf8517c57f01ac6d7779fb37ddae20ce723ff22185b757300140` |
| `Webshade-Mail-0.6.12-LEES-MIJ.txt` | 19.225 | `00def128b3576e1ef2a5b1fd87da4b2d1344326964f796b131de4bec273fba1a` |
| `Webshade-Mail-ChromeOS-0.6.12-LEES-MIJ.txt` | 13.894 | `1dd15be9dc86960de074e58be11229c173e71206e9b9b972e0b7877c67f09a3b` |
| `SHA256SUMS.txt` | 600 | `0ff2fc0e7505746516c63d47957c13f013a4daba5fcdaee85858b5334adf9d99` |

## Publicatiestatus

De Sites-demo is als **versie 25** succesvol gedeployd op **9 december 2026 om 16:16 CET**.

[GitHub-release v0.6.12](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.12), release-id **475391619**, is gepubliceerd op **9 december 2026 om 16:28:09 CET**. De gecontroleerde respons van `releases/latest` wijst naar deze reguliere release: `draft: false` en `prerelease: false`.

Alle **7 releasebestanden** hebben in de opgeslagen live GitHub-respons de status `uploaded`. De bestandsnamen, groottes en SHA-256-digests komen exact overeen met de hierboven vastgelegde definitieve bestanden. De originele respons staat in `release-0612/v0612-latest-live.json`.

### Updatercontrole met de gepubliceerde metadata

De controle met opgeslagen echte GitHub-metadata is geslaagd: **14 releaseherhalingen en 4 cache-/startcontroles** met de daadwerkelijke updatercode uit 0.6.11 en 0.6.12 voor Windows en Android. Een gesimuleerde installatie van 0.6.11 krijgt 0.6.12 aangeboden via handmatige controle, automatisch controleren met een nieuwe status en controleren bij starten. Een installatie van 0.6.12 krijgt `up-to-date`. Een startcontrole na **60 seconden en 1 milliseconde** ververst de metadata; gewone periodieke controles gebruiken de recente cache en de minimale wachttijd van 60 seconden blijft gelden. Beide codeversies verifiëren de bestandskenmerken, grootte en SHA-256 van de juiste EXE en APK.

Het bewijs staat in `release-0612/v0612-live-update-receipt.json`. Deze herhalingen gebruiken een gesimuleerde klok en installatieversie en tijdelijke appstatus; er waren **geen echte netwerkpogingen, installerdownloads, installaties of native uitvoering** en er werd geen mailprofiel gebruikt. De tijdelijke status is verwijderd. De aantallen 14 en 4 staan afzonderlijk van de eerder genoemde 161 tests.

De bijgewerkte installatiehandleidingen beschrijven de bedoelde routes voor 0.6.12. De Linux/ADB-instructies voor Chromebook zijn overgenomen uit de actuele 0.6.11-handleiding; dit is geen nieuwe fysieke installatietest.

## Grenzen

Deze notitie bevestigt geen fysieke installatie of volledige updateronde van 0.6.12 op Windows, Android of Chromebook. Er is geen echte mailboxaanmelding, mailverzending of Google-agendasynchronisatie voor deze versie vastgelegd.

De [resultaten van 0.6.11](TESTSTATUS-0.6.11.md) en eerdere versies horen bij die uitgaven. Eerdere testaantallen, browsermetingen, pakketgegevens of publicatieresultaten worden niet als nieuwe resultaten voor 0.6.12 overgenomen.
