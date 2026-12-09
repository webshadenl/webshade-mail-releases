# Teststatus — Webshade Mail 0.6.8

## Controlebereik

Deze wijziging betreft de vaste hoofdnavigatie met icoontjes en de responsive breedte van het instellingenscherm. Onderstaande controles zijn op 9 december 2026 uitgevoerd op de gewijzigde bron en de lokale demo met fictieve gegevens.

## Uitgevoerde controles

- `package.json` en beide rootvermeldingen in `package-lock.json` hebben versie **0.6.8**. Ook het demosessienummer en de serviceworkercache zijn bijgewerkt.
- De afhankelijkheden en de volledige lockfilegrafiek zijn gelijk aan 0.6.7; uitsluitend de rootversie is aangepast.
- De bestaande JavaScript-controle is geslaagd: **87 bestanden**, HTML-verwijzingen en appmanifest.
- **101 bestaande tests geslaagd** voor agenda-interface, agenda-uitnodigingen, profielinterface, accountvolgorde, lijstnavigatie en opstartscherm.
- De gewijzigde CSS-bestanden zijn met de bestaande PostCSS-parser gecontroleerd.
- Browsercontrole van de demo: instellingenbreedte **288px bij 320px**, **351px bij 390px**, **circa 691px bij 768px**, **720px bij 1440px** en **960px bij 1920px**. Dit correspondeert met 90vw op kleine schermen en 50vw op grote schermen. Op smallere desktops geldt minimaal 700px.
- Alle zes instellingentabs zijn bereikbaar op 320px schermbreedte. Ook bij 24px basistekst blijven ze bereikbaar, met een scrollbare inhoud en zonder horizontale overflow in het inhoudsgebied.
- Op 320 × 640px staan de drie icoonknoppen onderaan. De mail- en agendapanelen eindigen boven de navigatiebalk. De actieve Agenda-knop wordt correct gemarkeerd; bij openen van Instellingen verschuift de markering daarheen en na sluiten keert deze terug.
- De mobiele accountlade vergrendelt de achterliggende hoofdnavigatie zolang de lade geopend is. De sluitknop blijft bereikbaar.

## Installatiebestanden en pakketcontrole

De vier pakketten horen bij broncommit `462823bce6dbadb8af944ce38a4950494e8866f4` en versie **0.6.8**. De pakketmetingen hieronder zijn rechtstreeks op de uitgegeven bestanden berekend.

**Windows:** de installer heeft PE-versie **0.6.8.0**. De uitgepakte payload van **3.137 bestanden** komt overeen met het bouwmanifest en de bron; de launcher bevat versie 0.6.8. De vastgezette Node-runtime is gecontroleerd en de servermodules kunnen vanuit het pakket worden geladen. De launcher is naar Windows/amd64 gecompileerd. De installer en launcher hebben geen uitgeverscertificaat. Er is in deze controle geen native Windows-installatie uitgevoerd.

**Android:** pakketnaam **nl.webshade.mail**, versienaam **0.6.8**, versiecode **6008**, met **ARM64**- en **x86_64**-ondersteuning. De release-APK is niet debuggable; APK Signature Scheme v2 en de 16KiB-uitlijning zijn gecontroleerd. Het releasecertificaat heeft SHA-256 `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De ingebouwde programmapayload van **3.083 bestanden** komt overeen met de bron en productieafhankelijkheden. De **20 native runtimebestanden** zijn bytegelijk aan de geverifieerde 0.6.7-basis. Privébestanden en tijdelijke QA-bestanden ontbreken in beide installatiepakketten. De APK is bij deze controle niet op een fysiek apparaat uitgevoerd.

| Pakket | Omvang in bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.8-x64.exe` | 29082788 | `486af99688a3fc8b6fc33276c3c041c71571a5fd47f883c3f67095f29f21bc9a` |
| `Webshade-Mail-0.6.8-Android.apk` | 77096878 | `750e1226cff1f382d3bd48081c4e44572e52312a2101fb62a75aa9cd013538db` |
| `Webshade-Mail-ChromeOS-0.6.8.zip` | 1816952 | `103994e8b6c3c5b4ed9bd93bc8012813a738b542f56ef25aaca7b4ebe44e2afe` |
| `webshade-mail-0.6.8.zip` | 1812069 | `8f845b3774c548f502f089968123412e36bb5ab4556cd1404dc6addbb3a55904` |

De controlecodes staan ook in [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/SHA256SUMS.txt) bij de releasebestanden.

## Gepubliceerde updatebron gecontroleerd

Na publicatie op 9 december 2026 retourneert GitHub `releases/latest` versie **v0.6.8** als gepubliceerde stabiele release (`draft: false`, `prerelease: false`). Alle zeven releasebestanden zijn volledig geüpload. De door GitHub berekende SHA-256-controlecodes komen overeen met de lokale bestanden.

De werkelijke JSON-response van de updatebron is vervolgens aan de ongewijzigde productie-updater aangeboden in een geïsoleerde controle. De updaterbestanden zijn bytegelijk aan 0.6.7. Voor Windows en Android zijn elk drie scenario’s geslaagd: handmatig controleren vanuit 0.6.7 geeft **0.6.8 beschikbaar**, automatisch controleren vanuit 0.6.7 geeft **0.6.8 beschikbaar**, en controleren vanuit 0.6.8 geeft **bijgewerkt**. De updater selecteert de juiste EXE respectievelijk APK en accepteert hun bestandstype, grootte en GitHub-controlecode. De opgeslagen updatestatus blijft behouden na opnieuw laden.

Deze controle gebruikt live releasegegevens, maar voert de updater daarna lokaal met die opgeslagen response uit. Er is daarbij niets gedownload, geïnstalleerd of op een fysiek apparaat gestart.

## Grenzen

Er is geen fysieke installatie- of volledige updateronde van 0.6.8 op Windows, Android of Chromebook uitgevoerd. Een controle van de demo bevestigt geen echte mailboxaanmelding, mailverzending, Google-toestemming of live agendasynchronisatie.

Historische release- en testnotities blijven ongewijzigd. Resultaten van eerdere uitgaven gelden niet als nieuwe controles voor deze versie.
