## Webshade Mail 0.7.1

Op Android kun je naast Vandaag nu ook losse widgets plaatsen voor E-mail, Agenda en Taken. De andere platformen krijgen hetzelfde versienummer. Heb je de ondertekende testversie van 0.7.1 al geïnstalleerd? De APK is identiek, dus je hoeft niets opnieuw te installeren.

## Widgets op je startscherm

Houd op het startscherm een lege plek ingedrukt en kies **Widgets → Webshade Mail**. Kies **Vandaag** voor het gecombineerde overzicht of gebruik **E-mail**, **Agenda** en **Taken** als losse widgets. Open de app en meld je aan voor de eerste verversing.

Tik op het tandwiel van een widget om een van de zes achtergrondkleuren te kiezen, de transparantie in te stellen of details te tonen. Standaard zie je alleen tellers. Iedereen met zicht op het startscherm kan de ingeschakelde details lezen. Bij uitloggen of een profielwissel worden de details uitgeschakeld. Vergroot een widget om meer regels te zien.

Als je details inschakelt, zie je het volgende.

- **Vandaag** toont de eerstvolgende afspraak, maximaal drie ongelezen berichten en de eerstvolgende deadlines.
- **E-mail** toont de drie nieuwste lokaal beschikbare ongelezen berichten uit alle inboxen. Tik op een regel om de mail te openen.
- **Agenda** toont het aantal afspraken van vandaag en de komende drie afspraken binnen 30 dagen uit zichtbare lokale en lokaal opgeslagen Google-agenda’s. Tik op een regel voor de betreffende dag.
- **Taken** toont de eerste drie deadlines, inclusief verlopen taken en herinneringen. Tik om ze te beheren. Taakmeldingen zelf verschijnen in de geopende app.

De widget ververst lokaal op de achtergrond. Android bepaalt het exacte tijdstip. Activeer **Instellingen → Mailaccounts → Inbox bijwerken als de app gesloten is** als je ook nieuwe berichten wilt laten ophalen. Het tijdstip onderaan geeft aan wanneer de widget de lokale gegevens voor het laatst heeft gelezen. Een streepje staat voor een nog onbekend aantal.

[Widgettest op Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212667785)

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-Setup-0.7.1-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-ChromeOS-0.7.1.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/webshade-mail-0.7.1.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.7.0. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/SHA256SUMS.txt) · [Vandaag, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53267273374) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212034272) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53267273234)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/SHA256SUMS-macOS-0.7.1.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53267273228)
