## Webshade Mail 0.6.147

### Interne mail herkennen

Webshade Mail herkent bij IMAP ook lokale bezorging tussen verschillende klantdomeinen op dezelfde mailserver. Tik op het schildje en kijk bij **Controle bij ontvangst**. Voor een ouder bericht kun je via **DNS controleren** de berichtkoppen opnieuw ophalen.

- **Grijs** betekent bij een interne route dat de server het afzenderadres onvoldoende heeft bevestigd. Een SMTP-login of een bekend adres alleen is onvoldoende.
- **Groen** met **Interne afzender bevestigd** betekent dat de vertrouwde server het volledige adres van de SMTP-login bevestigt en dat dit overeenkomt met de afzender. De gewone controle via DMARC blijft daarnaast werken.
- **Oranje** waarschuwt voor een afwijkend inlog- of retouradres. Dit kan bijvoorbeeld een alias zijn. Waarschuwingen voor phishing, verdachte links en bijlagen blijven voorrang houden.

Kies onder **Instellingen → E-mail → E-mailcontrole** het ontvangende IMAP-account. Vul alleen de door de beheerder bevestigde servernaam in. De server moet zelf de uitslag toevoegen en vervalste uitslagen verwijderen. Kies **Alle berichten** om ook groene en grijze schildjes in de lijst te zien.

#### Voor de mailbeheerder

De app herkent een lokale LMTP-aflevering direct na een beveiligde SMTP-aanmelding (ESMTPSA) op dezelfde server. Voor interne bevestiging moet deze server ook de ingestelde authserv-id zijn. Een voorbeeld van de vereiste berichtkop voor afzender `naam@klant.example` is `Authentication-Results: mx.example.org; auth=pass smtp.auth=naam@klant.example`. Gebruik uitsluitend de door de server geverifieerde inlogidentiteit. Verwijder binnenkomende claims met de eigen servernaam ook bij lokale inzendingen. Controleer met een testbericht dat de server de juiste waarde doorgeeft. De app bewaart de controle-uitkomst zonder de bezorgroute of een apart inlogadres op te slaan. De controle zegt niets over de bedoeling van de afzender.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/Webshade-Mail-0.6.147-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/Webshade-Mail-Setup-0.6.147-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/Webshade-Mail-ChromeOS-0.6.147.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/webshade-mail-0.6.147.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/Webshade-Mail-0.6.147-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/Webshade-Mail-0.6.147-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.146. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/SHA256SUMS.txt) · [Interne mail, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52951131392) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52951131320) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52951131335)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/SHA256SUMS-macOS-0.6.147.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52951131577)
