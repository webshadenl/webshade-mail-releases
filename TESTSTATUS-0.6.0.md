# Webshade Mail 0.6.0 — pakketcontroles en teststatus

Datum: **8 december 2026**. Dit document beschrijft uitgevoerde bron-, browser- en compilatiecontroles. De pakketcontroles, bestandsaantallen en SHA-256-waarden van de definitieve installatiebestanden horen bij de betreffende GitHub-release. Broncontroles, pakketcontroles en een installatie op een fysiek apparaat zijn afzonderlijke bewijzen.

## Uitgevoerde gerichte controles

| Controle | Resultaat en betekenis |
| --- | --- |
| Agendakern, lokale API en mailuitnodigingen | **37 tests geslaagd.** Onder meer accountgebonden opslag, gevalideerde tijden, ICS-import en de verwerking van uitnodigingen en conflicten zijn gecontroleerd. |
| Agenda-interface | **17 tests geslaagd.** Gecontroleerde interfacegevallen voor weergave, bediening, import en Google-koppeling. |
| Accountvolgorde | **12 tests geslaagd: 8 bedieningstests en 4 API-tests.** Gerichte controles van volgorde en opslag/bediening; accounts blijven afzonderlijk. |
| Google Agenda-service | **19 tests geslaagd.** Onder meer OAuth-state en PKCE, accountscheiding, heraanmelden, paginering, oude cache behouden na fouten, dekking per periode, vrije/geannuleerde afspraken, leesrechten, idempotent aanmaken, wijzigingsconflicten, profielblokkades en opslaggrenzen. De Google-antwoorden zijn nagebootst. |
| Android-bridge | **11 tests geslaagd.** Onder meer vertrouwde hoofdvensterbinding, spraak, bestandsstreams en de native Google-autorisatieroute. Dit zijn bridgecontroles, geen live Google-consenttest. |
| Gezamenlijke gerichte testreeks | **130 geslaagd, 0 mislukt, 0 overgeslagen.** Deze ronde omvat agenda-, mailuitnodiging-, Google-, volgorde-, API-, bridge-, sessie- en updatercontroles. Zij overlapt met de bovenstaande groepen; tel die aantallen niet nogmaals op. |
| JavaScript-broncontrole | **`npm run check` geslaagd voor 84 JavaScript-bestanden.** |
| Browsercontrole | **Desktop en mobiele breedte van 390 pixels gecontroleerd.** ICS-conflicten, dubbele import herkennen, accountvolgorde en toetsenbordfocus zijn in de browser gecontroleerd. Dit was geen live Google-aanmelding. |
| Android Java-compilatie | **Geslaagd:** `:app:compileDebugJavaWithJavac`, inclusief de nieuwe Google Calendar-brug en Google Play-services-autorisatie. Dit controleert compilatie; geen installatie, runtimeconsent of gebruik op een fysiek apparaat. |

Deze resultaten gelden voor de uitgevoerde gerichte controles. Het document claimt niet dat iedere bestaande regressietest opnieuw is uitgevoerd. Testinstrumentatie wordt niet als bewijs voor de werking van een echte provider of de toestemming op een concreet Chromebookmodel gebruikt.

## Pakketcontroles bij de release

De installatiebestanden voor deze versie staan bij [v0.6.0](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.0). Raadpleeg daar de actuele beschikbaarheid, de publieke teststatus en `SHA256SUMS.txt` voor de controlecodes van de losse assets. De bronhandleiding bevat geen installerhash die door opname in diezelfde installer weer zou veranderen.

De releasecontrole hoort de versie en inhoud van Windows, Android, Chromebook/Linux en het bronpakket te vergelijken. Voor Android hoort daarbij de controle van pakketidentiteit, versiecode, architecturen en behoud van het releasecertificaat. Voor de updater moeten assetnamen, groottes en GitHubs SHA-256-`digest` overeenkomen. Een geslaagde pakketcontrole blijft iets anders dan een installatie- en updateronde op een fysiek doelapparaat.

## Wat niet live of fysiek is getest

- Geen fysieke installatie- of volledige updateronde van 0.6.0 op een Windows-pc, Android-telefoon of Chromebook.
- Geen live Google Cloud-consent, accountkeuze of Google Calendar API-synchronisatie. De vereiste appregistratie/clientconfiguratie is nog niet beschikbaar bevestigd.
- Geen echte mailboxaanmelding, verzending, uitnodiging of RSVP tijdens deze ontwikkeling.
- Geen meting van de volledige opstarttijd op een fysiek apparaat.

De eerdere bevestiging dat APK 0.5.4 opent en de historische 0.5.6-bouwcontroles blijven resultaten van die uitgaven. Zij worden niet als nieuwe 0.6.0-apparaattests opgevoerd. De Windows-installer blijft zonder uitgeverscertificaat; een SHA-256-controle vervangt dat certificaat niet.

## Controle na installatie op het eigen apparaat

1. Controleer dat de app **0.6.0** toont en het bestaande profiel opent.
2. Controleer je accounts, handtekeningen, concepten, bewaarde mail en bijlagen. Wijzig de accountvolgorde en open de app opnieuw.
3. Maak een lokale afspraak, bekijk dag/week/maand en controleer de tijdzone en een afspraak van een hele dag.
4. Importeer een klein ICS-bestand met controle vooraf. Importeer hetzelfde bestand opnieuw en controleer dat afspraken niet onbedoeld dubbel worden aangemaakt.
5. Open een ondersteunde ICS-mailbijlage, bekijk de overlapmelding en voeg de afspraak bewust aan de lokale agenda toe. Er hoort geen automatische RSVP te worden verzonden.
6. Verbreek de verbinding en controleer lokale mail, lokale afspraken en eerder opgehaalde Google-perioden. Een ontbrekende of oude Google-kopie moet als beperkt worden aangegeven.
7. Voltooi na Google Cloud-inrichting een echte koppeling. Controleer een geselecteerde agenda, leesrechten, synchroniseren, één bewust gemaakte testafspraak en opnieuw aanmelden na verlopen toestemming.
8. Maak een profiel-export en controleer op een aparte installatie de accountvolgorde en lokale afspraken voordat je een oude installatie opruimt. Google kan opnieuw aanmelden vragen.

Zie [Agenda en ICS](CALENDAR.md), [Google Agenda instellen](GOOGLE-AGENDA.md), [Updates](UPDATES.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md) voor de bedieningsstappen en grenzen.

## Definitieve pakketcontrole

De vier pakketten zijn gebouwd uit broncommit `1a990398242775ab9a50bb15999215fa9a66563f`. Alle **63 gedeelde programmabestanden** zijn bytegelijk in Windows, Android, Chromebook/Linux en het universele bronpakket en komen overeen met die bevroren broncode.

| Pakketcontrole | Resultaat |
| --- | --- |
| Windows-installer | 3.119 uitgepakte payloadbestanden komen overeen met bron en manifest. Versie 0.6.0.0, launcher gebouwd uit de schone broncommit, ical.js 2.2.1 aanwezig, Node 24.23.0 gecontroleerd tegen de vastgezette hash. |
| Windows-launchercontroles | 15 Go-hoofdcases en 21 subtests geslaagd; Windows-tests gecompileerd. Geen uitvoering op Windows. |
| Android-APK | 3.081 programmapayloadbestanden komen overeen met bron en productieafhankelijkheden. ZIP-integriteit en programmapakketmanifest correct; pakket nl.webshade.mail, versiecode 6000, arm64-v8a en x86_64. |
| APK-ondertekening | V2-handtekening gecontroleerd; hetzelfde releasecertificaat als eerdere APK's. Certificaat-SHA-256: `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. |
| Universeel bronpakket | 205 bestanden; inhoud komt overeen met broncode, zonder privéprofielen of tijdelijke testpagina. |
| Chromebook/Linux | 206 bestanden; alle 205 bronbestanden zijn gelijk aan het universele pakket, plus de Chromebook-handleiding. |

### Bestanden en SHA-256

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| Webshade-Mail-0.6.0-Android.apk | 77076362 | `798a13753eba99abf714977ab386b4b68998f3fbb30b486c90e72136b77aad25` |
| Webshade-Mail-0.6.0-LEES-MIJ.txt | 8788 | `de663b4eb1931a738d9e8ad3c21a7effbf2c6a3f2a91c0e392b2d5e1710bfabb` |
| Webshade-Mail-ChromeOS-0.6.0-LEES-MIJ.txt | 9425 | `ed694d8ecf97938540f41f6cd543f09f51a5edcd26280f46a636f3dd6c54e4b6` |
| Webshade-Mail-ChromeOS-0.6.0.zip | 1741906 | `69005690bdeac5002df4f2151cad5a7637a9f3ab5bb5115457ca3b17b2982600` |
| Webshade-Mail-Setup-0.6.0-x64.exe | 29059205 | `b206de0bb473166ea75e428c937fbf7cf7ab6a3d27c8cbeb07d9c1a11c9f6eee` |
| webshade-mail-0.6.0.zip | 1737680 | `102f9d0ad56a264fda8023f7f21c76271fff6f6c615284761116fb2fe09bcc9c` |
| SHA256SUMS.txt | 594 | `df61701329d83817001410afc05447dc754f2b9c0fb5b5ae6e560de8219c2281` |

De controles bevestigen de inhoud van de distributiebestanden. Ze vervangen geen fysieke installatie of live Google-aanmelding. Na publicatie zijn alle zeven GitHub-assets gecontroleerd: namen, groottes en SHA-256-digests komen overeen met deze tabel. Release v0.6.0 is de reguliere Latest-release (geen concept of prerelease).

## Gepubliceerd updatekanaal gecontroleerd

De ongewijzigde updater uit **0.5.2** heeft de opgeslagen, actuele GitHub-releasegegevens verwerkt. Windows en Android herkennen **0.6.0** als beschikbaar en kiezen het juiste installatiebestand met de juiste grootte en SHA-256. De gebruikte testprofielen zijn ongewijzigd gebleven. Deze controle heeft geen installer gedownload of uitgevoerd en is geen volledige updateronde op een apparaat.

De online demo is ook gepubliceerd met dezelfde broncommit als Site-versie 13. De demo gebruikt fictieve gegevens; echte Google-aanmelding is daar niet uitgevoerd.
