## Direct nieuwe mail ophalen met IMAP IDLE

Open **Instellingen → Accounts**, bewerk een account en kies bij **Nieuwe mail ophalen** voor **Direct via IMAP IDLE + periodiek**. Sla de wijziging op. Standaard blijft elk account op **Periodiek** staan.

- Per ingeschakelde inbox houdt Webshade Mail één extra verbinding met de mailserver open. Je kunt dit ook voor één account inschakelen en de rest op periodiek laten staan.
- De app luistert via een alleen-lezen verbinding, bundelt snelle wijzigingen en haalt de nieuwste berichtkoppen op. Bij verbindingsverlies probeert de app het met oplopende wachttijden opnieuw.
- De periodieke synchronisatie blijft ingeschakeld, ook als de server geen IDLE ondersteunt. De verbindingsstatus staat bij de synchronisatiegegevens van het account.
- IDLE werkt zolang de app en de verbinding actief zijn. Android kan het netwerk of de app in slaapstand onderbreken. De bestaande achtergrondcontrole blijft beschikbaar en kan door Android worden uitgesteld.

## Downloads

| Platform | Installatiebestand |
| --- | --- |
| Windows x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/Webshade-Mail-Setup-0.6.127-x64.msi) |
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/Webshade-Mail-0.6.127-Android.apk) |
| Chromebook met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/Webshade-Mail-ChromeOS-0.6.127.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/webshade-mail-0.6.127.zip) |
| macOS Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/Webshade-Mail-0.6.127-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/Webshade-Mail-0.6.127-macOS-universal-preview.1.zip) |

## Installatie

Sluit Webshade Mail bij een handmatige Windows-upgrade eerst via het systeemvak. De MSI is niet digitaal ondertekend. Windows kan een onbekende uitgever melden. Laat Defender ingeschakeld.

De Android-APK is ondertekend met hetzelfde certificaat als 0.6.126. Op een Chromebook met de Android-app kies je de APK. Het aparte ChromeOS-pakket is voor de Linux-omgeving.

De universele macOS-app is een testuitgave. De app is lokaal ondertekend en niet door Apple genotariseerd.

## Bouw- en installatiecontroles

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/SHA256SUMS-0.6.127.txt) · [Windows, ChromeOS en Linux](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451275) · [Afspraak- en mailmeldingen op Android 35](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451244) · [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451206) · [Android-upgrade](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51307277368) · [Opstarttest met acht accounts](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451252) · [Schermtests op mobiel en desktop](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451246) · [Agendanavigatie](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451274) · [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306451458) · [SHA-256 macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.127/SHA256SUMS-macOS-0.6.127.txt) · [IMAP-testserver en accountinstellingen](https://github.com/webshadenl/webshade-mail-releases/actions/runs/51306682417)
