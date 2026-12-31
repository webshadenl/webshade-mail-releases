## Webshade Mail 0.6.145

### E-mailcontrole per account

- Ga naar **Instellingen → E-mail → E-mailcontrole**. Kies **Alle berichten** om groene en grijze schildjes in de lijst te zien. Je bestaande weergavekeuze blijft behouden.
- Selecteer je IMAP-account. Vraag de beheerder om de exacte **authserv-id** van de ontvangende server. Sla die alleen op als de beheerder bevestigt dat de server vervalste uitslagen met zijn naam verwijdert en zelf de controles uitvoert. Neem de naam nooit zomaar over uit een bericht. Gmail en centraal beheerde servers blijven automatisch ingesteld.
- Bij **Vertrouwen intrekken** vervallen de eerdere bevestigingen van die server. Gebruik bij oudere mail het schildje en **DNS controleren** om de berichtkoppen opnieuw op te halen. De actuele DNS-records bepalen op zichzelf de kleur niet.
- Het schildje legt uit waarom een bevestiging ontbreekt. Groen bevestigt alleen het domein. Bij een waarschuwing krijg je ook na geslaagde controles geen groen schildje.
- Een onbekend cijferadres met een naam die naar een Nederlandse organisatie of instantie verwijst, een afwijkend domein en een onderwerp over een regeling of betaling kan nu de waarschuwing **Mogelijke phishing** geven. De controle werkt lokaal. Controleer het verzoek via een zelfstandig opgezocht contactadres.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/Webshade-Mail-0.6.145-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/Webshade-Mail-Setup-0.6.145-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/Webshade-Mail-ChromeOS-0.6.145.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/webshade-mail-0.6.145.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/Webshade-Mail-0.6.145-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/Webshade-Mail-0.6.145-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.144. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/SHA256SUMS.txt) · [E-mailcontrole, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52939564841) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52939564870) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52939564805)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.145/SHA256SUMS-macOS-0.6.145.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52939564803)
