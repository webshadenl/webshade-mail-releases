## Wat is er veranderd?

- Android toont bij het openen eerst de lokaal bewaarde inbox. Na twee seconden ververst de app de actieve inbox. Na zes seconden start de gewone synchronisatie, één account tegelijk.
- Na twee kort na elkaar afgebroken starts opent de app de volgende keer in **Alleen lokaal werken**. Je kunt dan bewaarde berichten lezen en instellingen aanpassen. Accounts en concepten blijven behouden.
- Ga naar **Instellingen → Offline & verhuizen** om de bewaartermijn te controleren en **Alleen lokaal werken** uit te zetten. Daarna kan de app weer mail ophalen.
- Deze aanpassingen beperken de belasting bij het opstarten op Android en Chromebooks met de APK. Het opstartgedrag op de andere platformen blijft gelijk.

## Downloads

| Platform | Installatiebestand |
| --- | --- |
| Windows x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/Webshade-Mail-Setup-0.6.122-x64.msi) |
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/Webshade-Mail-0.6.122-Android.apk) |
| Chromebook met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/Webshade-Mail-ChromeOS-0.6.122.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/webshade-mail-0.6.122.zip) |
| macOS 14 of hoger, Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/Webshade-Mail-0.6.122-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/Webshade-Mail-0.6.122-macOS-universal-preview.1.zip) |

## Installatie

Sluit Webshade Mail bij een handmatige Windows-upgrade eerst via het systeemvak. De MSI is niet digitaal ondertekend. Windows kan een onbekende uitgever melden. Laat Defender ingeschakeld.

De Android-APK is ondertekend met hetzelfde certificaat als 0.6.121. Op een Chromebook met de Android-app kies je de APK. Het aparte ChromeOS-pakket is voor de Linux-omgeving.

De macOS-app is een lokaal ondertekende preview zonder Apple-notarisatie.

## Controles

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.122/SHA256SUMS-0.6.122.txt) · [Windows, ChromeOS en Linux](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51116752815) · [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/MAC_RUN_ID) · [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51116752838) · [Android-upgrade](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51119025966) · [Schermtests op mobiel en desktop](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51116752625) · [Opstarttest met acht accounts](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51117142963)
