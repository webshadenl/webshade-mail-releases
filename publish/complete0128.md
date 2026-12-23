## Ontvangers plakken vanuit Excel

Selecteer in Excel één kolom met bijvoorbeeld 100 e-mailadressen, elk in een eigen cel. Kopieer de selectie en plak die in **Aan**, **Cc** of **Bcc**. Webshade Mail zet de adressen in dezelfde volgorde achter elkaar met een komma en een spatie ertussen.

- Ook meerdere kolommen, puntkomma’s en lege cellen worden verwerkt.
- Bestaande adressen blijven staan. Geselecteerde tekst wordt vervangen.
- Kies **Bcc** als ontvangers elkaars adres niet mogen zien.

## Downloads

| Platform | Installatiebestand |
| --- | --- |
| Windows x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/Webshade-Mail-Setup-0.6.128-x64.msi) |
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/Webshade-Mail-0.6.128-Android.apk) |
| Chromebook met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/Webshade-Mail-ChromeOS-0.6.128.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/webshade-mail-0.6.128.zip) |
| macOS Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/Webshade-Mail-0.6.128-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/Webshade-Mail-0.6.128-macOS-universal-preview.1.zip) |

## Installatie

Sluit Webshade Mail bij een handmatige Windows-upgrade eerst via het systeemvak. De MSI is niet digitaal ondertekend. Windows kan een onbekende uitgever melden. Laat Defender ingeschakeld.

De Android-APK is ondertekend met hetzelfde certificaat als 0.6.127. Op een Chromebook met de Android-app kies je de APK. Het aparte ChromeOS-pakket is voor de Linux-omgeving.

De universele macOS-app is een testuitgave. De app is lokaal ondertekend en niet door Apple genotariseerd.

## Bouw- en installatiecontroles

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/SHA256SUMS-0.6.128.txt) · [Windows, ChromeOS en Linux](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016646) · [Afspraak- en mailmeldingen op Android 35](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016269) · [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016302) · [Android-upgrade](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344710010) · [Opstarttest met acht accounts](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016278) · [Schermtests op mobiel en desktop](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016284) · [Agendanavigatie](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016214) · [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451458) · [SHA-256 macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.128/SHA256SUMS-macOS-0.6.128.txt) · [IMAP-testserver en accountinstellingen](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51344016260)
