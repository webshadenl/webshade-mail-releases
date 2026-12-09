# Teststatus — Webshade Mail 0.6.9

## Controle na publicatie

Op 9 december 2026 is 0.6.9 gepubliceerd als reguliere nieuwste GitHub-release. De live `/releases/latest`-respons bevestigt tag `v0.6.9`, release-id `475167063`, `draft: false`, `prerelease: false` en zeven geüploade bestanden. De gepubliceerde groottes en SHA-256-waarden komen overeen met de gecontroleerde distributiebestanden hieronder.

De opgeslagen live releasegegevens zijn vervolgens door zowel de echte updatercode van 0.6.8 als de bevroren updatercode van 0.6.9 verwerkt. Twaalf scenario’s voor Windows en Android zijn geslaagd: oudere gesimuleerde installaties krijgen 0.6.9 aangeboden; een gesimuleerde installatie van 0.6.9 blijft bijgewerkt. Beide codeversies accepteren de juiste EXE/APK, bestandsgrootte en controlecode.

Daarnaast zijn twee gerichte cachecontroles geslaagd. Na een bewaarde 0.6.8-status ‘bijgewerkt’ gebruikt de normale periodieke controle nog de cache, terwijl de nieuwe controle bij openen na ruim één minuut de huidige 0.6.9-informatie opvraagt. De begrenzing tot één poging per minuut blijft gelden.

De releasegegevens kwamen uit de echte GitHub-API. Voor het herhalen van deze updatergevallen is het netwerkvervoer gesimuleerd: er zijn hierbij geen installers gedownload of uitgevoerd en geen native apps gestart. Deze controle bevestigt versieherkenning en cachegedrag; zij vervangt geen volledige installatieproef op een apparaat.

## Controlebereik

Deze wijziging betreft de compactere mobiele indeling, persoonlijke weergavevoorkeuren, het delen van contrast tussen de app en leesbare berichten, opslag van voorkeuren in het profiel en de updatecontrole bij openen of terugkeren naar de app.

## Gezamenlijke gerichte testrun

**126 van 126 tests geslaagd; 0 mislukt en 0 overgeslagen.** Dit is één gezamenlijke run en vervangt de eerdere afzonderlijke, deels overlappende testaantallen.

```bash
node --test --test-concurrency=1 test/appearance.test.mjs test/newsletter-html.test.mjs test/startup.test.mjs test/profile-api.test.mjs test/updates.test.mjs test/update-ui.test.mjs test/api.test.mjs test/writing-ui.test.mjs test/read-aloud.test.mjs test/calendar-ui.test.mjs test/mail-selection.test.mjs
```

Deze selectie controleert onder meer weergavevoorkeuren, berichtopmaak, opstartgedrag, profielopslag, updaterstatus, update-interface, API-gedrag, typehulp, voorlezen, agenda-interface en mailselectie. De run bevestigt geen volledige installatie- of updateronde op een doelapparaat.

De definitieve syntaxcontrole is geslaagd voor **89 JavaScript-bestanden**, samen met de HTML-verwijzingen en het appmanifest. De diffcontrole is schoon. De vijf tijdelijke QA-bestanden zijn vóór de definitieve bronvastlegging verwijderd.

## Browsercontrole en schermmetingen

De controles gebruiken de lokale appweergave met voorbeeldgegevens. De maten hieronder zijn daadwerkelijk in de browser gemeten; zij zijn geen afleiding uit de CSS-instellingen.

| Situatie | Bevestigd resultaat |
| --- | --- |
| 390 × 850px, Compact, standaard apptekst, donker thema en paars accent | Geen horizontale viewportoverflow. Kop 59px, berichtregel zonder bijlage circa 86,2px, navigatiebalk circa 62,6px. Vier volledige berichten en een deel van het volgende bericht zichtbaar. De schermafbeelding is beoordeeld. |
| 320 × 850px, Extra leesbaar, donker thema, paars accent en meer contrast | Instellingenvenster 288px breed (90vw). Het inhoudsgebied is 271px breed en heeft eveneens 271px scrollbreedte. Geen horizontale viewportoverflow. De sluitknop is 52px breed en blijft in beeld. De navigatiebalk is circa 92,1px hoog; knoppen en invoervelden steken niet rechts uit. |
| Herladen na de vorige instelling | Donker thema, paars accent, extra grote apptekst en meer contrast blijven ingesteld. |
| 320px breed, Compact, licht thema en Agenda | Geen horizontale viewportoverflow; agendapaneel 312px breed. |
| 320px breed, Compact, licht thema en bericht opstellen | Opstelvenster 298px breed. Het formulier is 281px breed en heeft eveneens 281px scrollbreedte. |

De laatste visuele hercontrole is afgerond op 320px breedte met donker thema, meer contrast en extra grote apptekst. De selectiepijl verschijnt één keer (`no-repeat`), is 12 × 8px en staat rechts met circa 12,8px tussenruimte. Er is geen horizontale overflow. De inline **Weergave**-link bij Leesbaarheid heeft geen extra minimale knophoogte of padding en gebruikt een transparante achtergrond.

## Updatecontrole met gesimuleerde antwoorden

De productie-interface en productiecontroller zijn in de browser gecontroleerd met gesimuleerde updategegevens, zonder externe verzoeken, downloads of installatie:

- Bij openen wordt een beschikbare update automatisch zichtbaar zonder eerst Instellingen te openen. Er wordt één controle met opstartreden aangevraagd.
- Het update-icoon in de hoofdbalk en de markering bij Instellingen zijn zichtbaar. Een klik op het bovenste icoon opent de tab Updates.
- Een bekende beschikbare update blijft zichtbaar wanneer een volgende controle een fout oplevert. De gereedstatus krijgt het juiste label; bij een actuele versie wordt het update-icoon verborgen.
- Gesimuleerd terugkeren naar de app vraagt een tweede controle met opstartreden aan en toont de controlestatus in het icoon.

Dit controleert het gedrag van de app bij die antwoorden. Het is geen nieuwe controle van een echte GitHub-download of een native installatieronde.

## Installatiebestanden en pakketcontrole

De definitieve installatiepakketten zijn gebouwd vanuit de bevroren broncommit `6b84fb209a80d0a5637402ef945e77fb4d6972aa`. De bron is tijdens de bouw en het samenstellen van de distributie ongewijzigd gebleven.

**Windows:** de installer heeft PE-versie **0.6.9.0**. Alle **3.143 uitgepakte payloadbestanden** komen overeen met het bouwmanifest en de bron. De launcher is naar Windows/amd64 gecompileerd, bevat buildversie 0.6.9 en is uit de schone bron gebouwd. De vastgezette Node-runtime is gecontroleerd; de verpakte servermodules kunnen worden geladen. De installer en launcher hebben geen uitgeverscertificaat. Bij deze controle is geen native Windows-installatie uitgevoerd.

**Android:** pakketnaam **nl.webshade.mail**, versienaam **0.6.9**, versiecode **6009**, met **ARM64**- en **x86_64**-ondersteuning. De release-APK is niet debuggable. APK Signature Scheme v2, de **16KiB-uitlijning** en het behoud van hetzelfde releasecertificaat als 0.6.8 zijn gecontroleerd. De SHA-256 van het certificaat is `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. Alle **3.087 bestanden** in de ingebouwde programmapayload komen overeen met de bron en productieafhankelijkheden. De **20 native runtimebestanden** zijn ongewijzigd ten opzichte van de geverifieerde 0.6.8-basis. De APK is bij deze controle niet op een fysiek apparaat uitgevoerd.

**Bron- en Chromebook/Linux-pakketten:** alle **236 bronbestanden** zijn bytegelijk aan de bevroren bron. Het Chromebook-pakket bevat daarnaast de uitgewerkte installatiehandleiding en telt daardoor 237 bestanden. De losse handleidingen komen overeen met de distributie. Tijdelijke QA-bestanden, profielgegevens en privébestanden zijn uitgesloten van de geverifieerde distributiepakketten.

### Bestandsmetingen

De groottes en SHA-256-controlecodes hieronder horen bij de definitief samengestelde bestanden. Deze tabel bevestigt de lokale pakketcontrole; een controle van de gepubliceerde GitHub-release is hiermee nog niet bevestigd.

| Bestand | Omvang in bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.9-x64.exe` | 29108139 | `c2479efbf3edb4f86fe1dc76f10257034e2a207808918fb60a5a921eb7698f6e` |
| `Webshade-Mail-0.6.9-Android.apk` | 77112218 | `8a810e5804eed55d7a2a3e422e6028a3b3d435c487dcd39e08a997b5487777ad` |
| `Webshade-Mail-ChromeOS-0.6.9.zip` | 1844570 | `01954b261d443250d9a0dc43ed87fc492044b516231ba076aaa65488cdb794ec` |
| `webshade-mail-0.6.9.zip` | 1839420 | `74b6893e9267c77c5819f002a08917a7393c7e772596eeb8bfc7a1b50c4ed164` |
| `Webshade-Mail-0.6.9-LEES-MIJ.txt` | 17044 | `dc99c9877b03a9ac28d6fb3e03bcb659dff45a6312273bb2b453e99bd2bc3a5d` |
| `Webshade-Mail-ChromeOS-0.6.9-LEES-MIJ.txt` | 11710 | `5ef7cc1ec08742ce0e1298fdac2336c3488922b4f65dd1631b517cc171d14bb0` |

Dezelfde zes controlecodes staan in [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/SHA256SUMS.txt). De SHA-256 van dat controlebestand zelf is `41ef763f4d5cb8f25f89f53d64ded96986916eb1580c25c70471bacdad44b08a`.

## Grenzen

Er is geen fysieke installatie- of volledige updateronde van 0.6.9 op Windows, Android of Chromebook uitgevoerd. Er is geen echte mailboxaanmelding of mailverzending uitgevoerd. Echte Google-toestemming en live agendasynchronisatie zijn niet getest.

Testresultaten, pakketcontrolecodes en apparaattests uit 0.6.8 of oudere versies gelden niet als nieuwe controles voor deze uitgave. De historische release- en testnotities blijven ongewijzigd.
