## Synchronisatie op Android

- Webshade Mail haalt weer voor twee accounts tegelijk e-mail op, zoals in 0.6.118. De automatische synchronisatie start vijf seconden nadat de lokale server klaar is.
- Bij een fout in één mailbox gaat de achtergrondcontrole verder met de volgende accounts. Twee onderbroken starts blokkeren op zichzelf de achtergrondcontrole niet meer.
- De synchronisatieperiode, de accountwizard, de schaalbare adresvelden en de beveiliging bij herhaald vastlopen blijven behouden.

Zie je **Veilig gestart** en wil je weer e-mail ophalen? Ga naar **Instellingen → Offline & verhuizen** en schakel **Alleen lokaal werken** uit.

## Downloads

| Platform | Installatiebestand |
| --- | --- |
| Windows x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/Webshade-Mail-Setup-0.6.123-x64.msi) |
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/Webshade-Mail-0.6.123-Android.apk) |
| Chromebook met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/Webshade-Mail-ChromeOS-0.6.123.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/webshade-mail-0.6.123.zip) |
| macOS 14 of hoger, Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/Webshade-Mail-0.6.123-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/Webshade-Mail-0.6.123-macOS-universal-preview.1.zip) |

## Installatie

Sluit Webshade Mail bij een handmatige Windows-upgrade eerst via het systeemvak. De MSI is niet digitaal ondertekend. Windows kan een onbekende uitgever melden. Laat Defender ingeschakeld.

De Android-APK is ondertekend met hetzelfde certificaat als 0.6.121. Op een Chromebook met de Android-app kies je de APK. Het aparte ChromeOS-pakket is voor de Linux-omgeving.

De macOS-app is een lokaal ondertekende preview zonder Apple-notarisatie.

## Bouw- en installatiecontroles

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.123/SHA256SUMS-0.6.123.txt) · [Windows, ChromeOS en Linux](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51124151608) · [MSI-inhoud](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51125901758) · [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51124151581) · [Android-upgrade](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51125026619) · [Opstarttest met acht accounts](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51124151633) · [Schermtests op mobiel en desktop](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51124151611)
