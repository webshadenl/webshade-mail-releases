## Webshade Mail 0.6.146

### Merkherkenning bij mogelijke phishing

Webshade Mail vergelijkt de afzendernaam met het maildomein van PostNL, DHL, UPS, de Belastingdienst, DigiD en 25 banknamen. Deze controle werkt lokaal, ook bij eerder opgeslagen berichten. Je hoeft hiervoor geen vertrouwde mailserver in te stellen.

- **Oranje · Let op** verschijnt als een afzender zich voordoet als een van deze organisaties en een onbekend domein gebruikt.
- **Rood · Hoog risico** verschijnt als het onderwerp daarnaast over bijvoorbeeld inklaringskosten, betalen, een bankpas of inloggegevens gaat. Andere waarschuwingen kunnen het risico ook verhogen.
- Een geslaagde SPF-, DKIM- of DMARC-controle voor een ander domein heft deze waarschuwing niet op. Een herkend domein levert op zichzelf geen groen schildje op.

Tik op het schildje voor uitleg. Een winkel die een pakketdienst alleen in het onderwerp noemt, krijgt hierdoor geen waarschuwing. De lijst met namen en domeinen is niet volledig. Ook een legitieme externe verzender kan een waarschuwing krijgen. Controleer twijfelgevallen rechtstreeks in de officiële app of via een zelf opgezocht contactadres.

De banknamen omvatten ABN AMRO, ING, Rabobank, ASN Bank, SNS, RegioBank, de Volksbank, Triodos, bunq, Knab, Van Lanschot Kempen, NIBC, Nationale-Nederlanden, Brand New Day, Ayvens Bank (ook LeasePlan Bank), Argenta, DHB Bank, GarantiBank, BNG Bank, NWB Bank, De Nederlandsche Bank, Handelsbanken, Santander, Openbank en Revolut.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-0.6.146-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-Setup-0.6.146-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-ChromeOS-0.6.146.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/webshade-mail-0.6.146.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-0.6.146-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-0.6.146-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.145. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/SHA256SUMS.txt) · [Merkherkenning, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52946942822) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52946942758) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52946942756)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/SHA256SUMS-macOS-0.6.146.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52946942781)
