## Webshade Mail 0.6.149

### Bekende afzenders herkennen

Bij de synchronisatie van **Verzonden** gebruikt Webshade Mail nu ook gewone uitgaande berichten om bekende adressen te herkennen. De app kijkt per account naar maximaal 5.000 recente berichten en de eerste 25 adressen in **Aan** per bericht. Bij bestaande profielen gebruikt de app hiervoor de lokaal opgeslagen berichtkoppen. Je hoeft je account niet opnieuw in te stellen.

Het schildje in een geopend bericht verandert mee zodra het adres wordt herkend, ook in **Alle inboxen**. Blauw betekent dat je het adres kent. Groen vereist een afzonderlijke bevestiging door de vertrouwde mailserver. Waarschuwingen blijven voorrang houden.

Kies **Instellingen → E-mail → E-mailcontrole → Alle berichten** om ook blauwe, groene en grijze schildjes in de lijst te tonen.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/Webshade-Mail-0.6.149-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/Webshade-Mail-Setup-0.6.149-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/Webshade-Mail-ChromeOS-0.6.149.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/webshade-mail-0.6.149.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/Webshade-Mail-0.6.149-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/Webshade-Mail-0.6.149-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.148. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/SHA256SUMS.txt) · [Afzenderherkenning en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53197706455) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53197706440) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53197706445)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.149/SHA256SUMS-macOS-0.6.149.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53197706418)
