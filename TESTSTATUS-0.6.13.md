# Teststatus — Webshade Mail 0.6.13

## Controlebereik

De Android-callback laat een aanwezig Google-resultaat eerst door de Google-SDK verwerken, ook wanneer de Android-resultaatcode op annulering lijkt. De numerieke Google-status blijft beschikbaar; tokens, ruwe exceptiontekst en Intent-details worden niet aan foutmeldingen toegevoegd. De bridge houdt Google-annulering gescheiden van de melding **Opslaan geannuleerd**. Een configuratiefout opent de Android-registratiehulp voor Google Agenda.

## Bevestigde gerichte tests

| Testset | Geslaagd |
| --- | ---: |
| Android-bridge en agenda-interface | 40 |
| Google Agenda-backend en agenda-API | 25 |
| Native host-JVM-wrapper | 11 |
| **Totaal TAP-tests** | **76** |

De JavaScript-sets zijn uitgevoerd met:

```sh
node --test test/android-bridge.test.mjs test/calendar-ui.test.mjs
node --test test/google-calendar.test.mjs test/calendar-api.test.mjs
```

De 65 JavaScript-tests gebruiken gesimuleerde Google-antwoorden. De native host-JVM-controle omvat **10 scenario’s en 274 assertions**; Node rapporteert hiervoor **11 geslaagde tests**. De scenario’s en assertions zijn onderdeel van die 11 tests en worden niet als extra tests bij het totaal opgeteld.

## Algemene broncontrole

`node scripts/check.mjs` heeft 96 JavaScript-bestanden gecontroleerd. De HTML-verwijzingen en het appmanifest zijn in orde. `git diff --check` meldt geen witruimtefouten.

## Bevestigde pakketbouw

Alle pakketten zijn gebouwd uit de schone, bevroren broncommit `83cb9580fcaef42b307a189ace9b15740d1a5e25`.

- Android: pakket `nl.webshade.mail`, versie 0.6.13, versiecode 6013; V2-ondertekening en 16 KiB-uitlijning gecontroleerd. Alle 3.090 programmabestanden exact vergeleken met bron en dependencies. De 20 native `.so`-bestanden zijn bytegelijk aan 0.6.12. De Java-fix is vers gecompileerd en de nieuwe generatiebewaking en Google-statusdiagnostiek zijn aangetroffen in het definitieve APK-DEX.
- APK-certificaat SHA-1: `16:D0:4B:66:35:3E:2D:33:AF:57:8A:3E:EE:65:F0:FF:20:AF:B5:2D`. Certificaat SHA-256: `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`, gelijk aan 0.6.12.
- Windows: alle 3.154 payloadbestanden vergeleken met bron, staging en manifest. De launcher vermeldt de bevroren commit en `vcs.modified=false`; installerresource 0.6.13.0. De installer heeft geen uitgeverscertificaat.
- Beide ZIPs: alle 252 bronbestanden bytegelijk aan de bevroren bron. De self-hosted ZIP is tevens bytegelijk aan het getrackte archief. ChromeOS bevat daarnaast de gerenderde installatiehandleiding.
- Losse gebruiksaanwijzingen en SHA-256-controlecodes gecontroleerd. Persoonlijke gegevens, QA-bestanden en ondertekeningssleutels zijn uitgesloten.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| Webshade-Mail-Setup-0.6.13-x64.exe | 29114819 | `775a71b0d60d7812b710b57133581e77b832fa1bf85feb61565f7f25f11c6add` |
| Webshade-Mail-0.6.13-Android.apk | 77120682 | `799e440997b9a3f02f2dfa1328fba90c80af99409ed30a7bfb4262f1f0c761f1` |
| Webshade-Mail-ChromeOS-0.6.13.zip | 1892521 | `11f14ad6549fab3a77a3c45dddefe7965ee39a214fb272888c56e3ee3db099c3` |
| webshade-mail-0.6.13.zip | 1886524 | `971490794b31c36d82d0b7bfe09b3b13e7cd38483694140e55d3cc86fd542029` |
| Webshade-Mail-0.6.13-LEES-MIJ.txt | 19222 | `48dfec1b9890a9e5695927a1db6303497fd3b642905e65f8dee9925e8cc8deaf` |
| Webshade-Mail-ChromeOS-0.6.13-LEES-MIJ.txt | 13891 | `281d01d98665d3d8574683df60f3c6d8710a6542b9395fde78ce878321faa885` |
| SHA256SUMS.txt | 600 | `44e419bba4cb9681364e7059a1e5f19169cfd98bbb71542138c3355a95619ef5` |

## Publicatie

De Sites-demo is succesvol bijgewerkt naar versie 26. [GitHub-release v0.6.13](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.13) is op **9 december 2026 om 18:05 CET** gepubliceerd als reguliere release (release-ID 475459732). De openbare `releases/latest`-metadata wijst naar deze release; `draft` en `prerelease` zijn beide `false`.

Alle zeven assets hebben de verwachte bestandsnaam, grootte en SHA-256-controlecode en de status `uploaded`. De tag verwijst naar documentatiecommit `0eea17ebb57791465c41f4989f66d9e2ae96efd1`. De distributiebestanden zijn gebouwd uit de afzonderlijke bevroren broncommit hierboven.

## Herkenning door de updater

De daadwerkelijk opgehaalde openbare `releases/latest`-respons is aangeboden aan de echte updatercode uit zowel 0.6.12 als 0.6.13. **14 releaseherhalingen en 4 cache-/startcontroles zijn geslaagd.**

- Een gesimuleerde installatie van 0.6.12 herkent 0.6.13 als beschikbaar, zowel handmatig als bij starten. Met 0.6.13 als geïnstalleerde versie is de status bijgewerkt.
- Windows selecteert de EXE en Android de APK. Bestandstype, grootte en SHA-256 komen overeen met de gecontroleerde lokale installatiebestanden.
- Een startcontrole vervangt oude release-informatie na de minimale wachttijd van één minuut; de gewone periodieke cache en de minuutlimiet blijven behouden.
- De controletest heeft de echte GitHub-respons lokaal herhaald. Zij heeft geen installer gedownload of gestart en geen native app uitgevoerd. Dit is geen fysieke installatie- of volledige updateronde.

## Grenzen

De tests bevestigen de beschreven bron- en foutafhandeling. De werkelijke Google Cloud-registratie, een echte Google-aanmelding en toestemming op Chromebook en live Google-agendasynchronisatie zijn niet geverifieerd. De host-JVM-tests zijn geen uitvoering op een Android-apparaat of emulator.

Er is geen fysieke installatie of volledige updateronde van 0.6.13 op Windows, Android of Chromebook vastgelegd. Resultaten van [0.6.12](TESTSTATUS-0.6.12.md) en eerdere uitgaven blijven bij die versies horen.
