## Webshade Mail 0.6.150

### Alternatieve DNS-service

Onder **Instellingen → E-mail → E-mailcontrole → Alternatieve DNS-service** kun je Cloudflare of Google kiezen. Standaard staat deze optie **uit**. Je hoeft de privé-DNS op je telefoon niet te wijzigen.

Tik bij een bericht op het schildje en kies **DNS controleren**. De app gebruikt eerst de DNS-service van je systeem. Alleen bij een technische storing probeert de app de mislukte opvraag via de gekozen dienst met DNS-over-HTTPS. Bij een ontbrekend record of een expliciete DNS-weigering blijft het oorspronkelijke antwoord staan. Bij elk resultaat zie je welke dienst is gebruikt.

De gekozen dienst kan je IP-adres en de opgevraagde domeinnaam zien, inclusief een eventuele DKIM-selector. De app stuurt geen e-mailadressen, berichtinhoud of bijlagen mee. De DNS-controle verandert de kleur van het schildje niet.

Android toont nu specifiekere foutmeldingen. Bij twee identieke retouradressen gebruikt de app het retourdomein voor de SPF-opvraag.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/Webshade-Mail-0.6.150-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/Webshade-Mail-Setup-0.6.150-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/Webshade-Mail-ChromeOS-0.6.150.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/webshade-mail-0.6.150.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/Webshade-Mail-0.6.150-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/Webshade-Mail-0.6.150-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.149. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/SHA256SUMS.txt) · [DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53202409052) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53202408965) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53202409379)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.150/SHA256SUMS-macOS-0.6.150.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53202408948)
