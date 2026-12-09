# Teststatus — Webshade Mail 0.6.14

## Controlebereik

Het menu **Agenda’s** bevat de lokale agenda en geselecteerde Google-agenda’s van het actieve mailaccount. Vinkjes en **Alles tonen** regelen alleen hun zichtbaarheid in Dag, Week, Werkweek en Maand. Kleuren en bronlabels staan in afspraken en hun detailvenster. Bij gelijke Google-agendanamen hoort de agenda-ID bij het label; beperkte schrijfrechten krijgen **Alleen lezen**.

De zichtbaarheid wordt per mailaccount in het profiel bewaard, inclusief export en import. De demo bewaart haar keuzes per voorbeeldaccount in de browser. Verbergen verandert de Google-selectie, synchronisatie, koppeling, afspraken of Google Cloud-configuratie niet. Offline worden alleen reeds opgeslagen Google-perioden getoond.

## Bevestigde geautomatiseerde tests

| Testset | Geslaagd |
| --- | ---: |
| Agenda-interface, `test/calendar-ui.test.mjs`, inclusief 8 nieuwe gedragstests | 36 |
| Agenda-indeling en weergave, `test/calendar-layout.test.mjs` en `test/appearance.test.mjs` | 18 |
| Profielvoorkeuren en lijstnavigatie | 59 |
| **Totaal TAP-tests** | **113** |

Alle 113 tests zijn geslaagd. De 8 nieuwe gedragstests zijn onderdeel van de 36 interfacetests en worden niet afzonderlijk bij het totaal opgeteld.

## Browsercontrole met voorbeeldgegevens

De geautomatiseerde browsercontrole gebruikte een lokale agenda en drie fictieve Google-agenda’s, bij schermbreedtes van **320, 360 en 1040 pixels**. Daarbij zijn bevestigd:

- Afzonderlijk verbergen en weer tonen, ook offline, met behoud van de keuze na opnieuw monteren van de agendaweergave en herladen.
- Alle agenda’s verbergen en via de lege weergave of **Alles tonen** weer zichtbaar maken.
- Behoud van de focus op het selectievakje en de scrollpositie terwijl het menu open blijft bij een wijziging.
- Sluiten met Escape en door buiten het menu te klikken.
- Agenda-ID’s bij gelijke Google-namen, bronlabels in de afspraakdetails en de aanduiding **Alleen lezen**.
- Donker thema en aantallen in de maandweergave die de zichtbare afspraken volgen.

Deze controles gebruiken voorbeeldgegevens en gesimuleerde schermbreedtes. Ze bevestigen geen fysieke ChromeOS- of Android-installatie en geen live Google-koppeling.

## Algemene broncontrole

`node scripts/check.mjs` heeft **96 JavaScript-bestanden**, de HTML-verwijzingen en het appmanifest gecontroleerd. **Twee CSS-bestanden** zijn succesvol met PostCSS geparseerd. `git diff --check` meldt geen witruimtefouten.

## Definitieve bron en distributiepakketten

De pakketten zijn gebouwd vanuit broncommit `c25016c658746bddc88c5e8fb7a1798cd008a7c4`. De bron bleef na bouwen ongewijzigd. De bestanden hieronder zijn lokaal gecontroleerd; publicatiecontrole staat afzonderlijk onderaan.

### Windows

De installer bevat **3.156 bestanden** die exact overeenkomen met het bouwmanifest en de vastgezette bron. De programmaversie en Windows-bestandsversie **0.6.14.0**, de launcher en de vastgelegde Node-runtime zijn gecontroleerd. De launcher is uit een schone broncommit gebouwd. Tijdelijke QA-bestanden en persoonlijke gegevens ontbreken.

De installer en launcher hebben geen Windows-uitgeverscertificaat. De meegeleverde Node-runtime heeft zijn eigen certificaat. De Windows-binaries zijn gecontroleerd door hun inhoud te onderzoeken; er is geen native Windows-installatie of uitvoering getest.

### Android en Chromebook met de APK

De APK heeft versie **0.6.14**, versiecode **6014** en pakketnaam `nl.webshade.mail`. De v2-handtekening is geldig en gebruikt hetzelfde releasecertificaat als 0.6.13:

`553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`

Alle **3.090 programmabestanden** komen exact overeen met de vastgezette bron en productieafhankelijkheden. De **20 native bibliotheken** voor `arm64-v8a` en `x86_64` zijn ongewijzigd ten opzichte van 0.6.13; de uitlijning op **16 KiB** is gecontroleerd. De APK is niet als debugversie gebouwd en bevat geen private gegevens of tijdelijke QA-bestanden.

De Google-aanmeldreparatie uit 0.6.13 is behouden. De Java-bron is opnieuw gecompileerd en de betreffende onderdelen zijn in de APK-code aangetroffen. Dit bevestigt geen echte Google Cloud-registratie, toestemming of agendasynchronisatie. De APK is niet op een fysiek apparaat of emulator uitgevoerd.

### Bronpakket en Chromebook/Linux

Beide ZIP-pakketten bevatten dezelfde **254 bronbestanden**, byte voor byte gelijk aan de vastgezette bron. Het Chromebook/Linux-pakket heeft **255 ZIP-items**, inclusief de uitgewerkte installatiehandleiding. De losse LEES-MIJ-bestanden komen overeen met de pakketinhoud. Het bronarchief voor de online download is gelijk aan het distributiearchief. Persoonlijke gegevens, geheimen en tijdelijke QA-bestanden zijn uitgesloten.

### Bestanden, groottes en SHA-256

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.14-x64.exe` | 29.127.326 | `8fc44093a9ce17de59f2bfaa25c30aa773c3c7b72a678aea44a2e03efd5f4787` |
| `Webshade-Mail-0.6.14-Android.apk` | 77.125.694 | `4d2dc36d05adfc6c18facd649ea979cf241d4e706a8a8cba063acd9f394a0589` |
| `Webshade-Mail-ChromeOS-0.6.14.zip` | 1.910.985 | `c370a24c7b15ebef3a8938876cd85941bacd8e52ed7a3374835b1738a92c574b` |
| `webshade-mail-0.6.14.zip` | 1.904.702 | `1c08337014f07aeb864d2508e28555c44d216d1f246e387e4b22eca7639c51a4` |
| `Webshade-Mail-0.6.14-LEES-MIJ.txt` | 19.963 | `eb7ad2425ad58052201bc80004b23e03e28e6af1a08653909e27bdc6c78ac7be` |
| `Webshade-Mail-ChromeOS-0.6.14-LEES-MIJ.txt` | 14.630 | `d9b9f7f6ff3aed974419417732842d95b302d4fa2df6497f5faf24b07d28ab86` |
| `SHA256SUMS.txt` | 600 | `089f6bba5f001fec168ee69adea626b170ce4dd0a3b021c7524ab6ea5a514365` |

`SHA256SUMS.txt` bevat de controlecodes van de zes distributiebestanden; zijn eigen controlecode staat hierboven.

## Sites-demo en publieke releasecontrole

De Sites-demo is succesvol bijgewerkt naar **versie 27** op het bestaande [demo-adres](https://webshade-mail-raymond-8dec.twiggyrhino8.chatgpt.site).

**De GitHub-publicatie van v0.6.14 is bij deze voorbereidende controle nog niet uitgevoerd.** De bij de voorbereiding gelezen publieke hoofdbranch was `862f823b81c007348fade64d5b7b017534afe627`; de nieuwste reguliere release was 0.6.13. De nieuwe release-ID, publicatietijd, publieke bestandsgroottes/digests en het updatepad met de gepubliceerde metadata moeten na publicatie worden vastgelegd. Er wordt hier nog geen geslaagde publieke download of updaterherhaling voor 0.6.14 geclaimd.

Zie de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.14) voor de beschikbaarheid. Deze publieke notitie kan met de latere verificatie worden aangevuld zonder de vastgezette bronpakketten te wijzigen.

## Grenzen

Een echte Google Cloud-registratie, Google-aanmelding of live agendasynchronisatie is met deze interfacewijziging niet geverifieerd. De controles met voorbeeldgegevens en gesimuleerde antwoorden vervangen die controles niet.

Er is hier geen fysieke installatie of volledige updateronde van 0.6.14 op Windows, Android of Chromebook vastgelegd. Resultaten uit [0.6.13](TESTSTATUS-0.6.13.md) en eerdere uitgaven blijven bij die versies horen.
