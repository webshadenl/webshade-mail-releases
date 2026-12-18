## Regel testen

Open **Instellingen → E-mail → Regels en afwezigheid**, kies een account en vul een regel in of kies **Bewerken**. Klap **Regel testen** open en vul de proefvelden in. Druk op Enter in een proefveld of kies **Proef uitvoeren**.

Via **Meer berichtacties → Regel testen op dit bericht** krijg je de afzender en het onderwerp alvast ingevuld. Ook in Alle inboxen gebruikt de app het account van de geopende mail.

De app haalt de regels van de server op. De proef zelf gebruikt alleen de afzender en het onderwerp en slaat niets op, verplaatst niets en verstuurt niets. Het resultaat is een schatting voor één regel. De volgorde op de mailserver, externe scripts en geavanceerde Gmail-zoekopdrachten vallen buiten de proef.

## Bediening

- **Instellingen** heeft zes groepen en een zoekveld. Op mobiel tik je bovenaan op de huidige rubriek om te zoeken. Bestaande voorkeuren blijven behouden.
- **Beantwoorden, Allen beantwoorden en Doorsturen** blijven onderaan het leesvenster zichtbaar tijdens het scrollen.
- **To Do** toont dezelfde aanklikbare pijlen voor antwoorden en doorgestuurde berichten als de berichtenlijst. Teruglezen kan wanneer de verzonden reactie terug te vinden is.

## Downloads

| Platform | Installatiebestand |
| --- | --- |
| Windows x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/Webshade-Mail-Setup-0.6.96-x64.msi) |
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/Webshade-Mail-0.6.96-Android.apk) |
| Chromebook met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/Webshade-Mail-ChromeOS-0.6.96.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/webshade-mail-0.6.96.zip) |
| macOS 14 of hoger, Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/Webshade-Mail-0.6.96-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/Webshade-Mail-0.6.96-macOS-universal-preview.1.zip) |

Bij de eerste Windows-test meldde het testscript een Defender-detectie zonder bestandsnaam of dreigingsnaam. De bestandscontroles vonden geen bedreigingen. Op een tweede Windows-machine slaagde de volledige controle van dezelfde MSI, inclusief het Defender-logboek en de upgrade vanaf 0.6.95.

De Windows-MSI is niet digitaal ondertekend. Windows kan een onbekende uitgever melden. Laat Defender ingeschakeld. Bij een handmatige upgrade sluit je Webshade Mail eerst via het systeemvak. De Mac-app is een lokaal ondertekende testversie zonder Apple-notarisatie. De Android-app heeft dezelfde ondertekening als 0.6.95 en kan over de bestaande installatie worden geïnstalleerd.

[Alle controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.96/SHA256SUMS-0.6.96.txt) · [Windows, ChromeOS en Linux](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50377124652) · [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50377124486) · [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50377124426) · [Browsertests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50377514197)

[Windows-hercontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50378259662) · [Android-emulator](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50380049478)
