## Webshade Mail 0.6.148

### Van e-mail naar afspraak

Open een bericht en kies **⋯ → Maak afspraak**. Het onderwerp wordt de titel. In Notities staan het afzenderadres en de datum van de mail. De agenda stelt het volgende hele uur voor, met een duur van één uur. Controleer datum en tijd zelf. De app kiest waar mogelijk de zichtbare lokale agenda van het ontvangende account. Je kunt zelf een andere agenda kiezen.

Met **Berichttekst toevoegen** neem je maximaal 2.000 tekens platte tekst over. Deze optie verschijnt alleen bij beschikbare tekst en zonder verhoogd risico. Controleer de notities voordat je opslaat in een gedeelde of Google-agenda. Bijlagen gaan niet mee en de afzender wordt niet automatisch uitgenodigd. Pas met **Opslaan** maak je de afspraak.

### Blauw schildje en serverdiagnose

**Blauw** betekent dat het adres in Contacten staat of dat je er eerder naartoe hebt gemaild. De identiteit is onbevestigd. Waarschuwingen blijven voorrang houden. Kies **Instellingen → E-mail → E-mailcontrole → Alle berichten** om blauwe, grijze en groene schildjes in de berichtenlijst te zien.

- Kies een account en tik op **Serverdiagnose** voor de opgeslagen controles van maximaal 50 recente inboxberichten. Je ziet onder andere voor hoeveel berichten de vertrouwde server uitslagen heeft meegegeven.
- Tik bij één bericht op het schildje en kies **Serverdiagnose**. De app haalt de berichtkoppen opnieuw op via IMAP, zonder extra DNS-opvraag. Je ziet of de servernaam overeenkomt en of er een SMTP-adres is vermeld. De app neemt geen servernamen uit mail over als vertrouwde instelling.

### DNS opnieuw controleren

Bij een tijdelijke fout probeert de app het per opvraag nog één keer. Op Android 10 en hoger gebruikt die tweede poging een andere aanvraagvorm via dezelfde systeemdienst. **Opnieuw controleren** slaat de appcache over. Een time-out, een weigering en een ontbrekend record krijgen aparte meldingen. De actuele DNS-records bepalen de kleur van het schildje niet.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/Webshade-Mail-0.6.148-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/Webshade-Mail-Setup-0.6.148-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/Webshade-Mail-ChromeOS-0.6.148.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/webshade-mail-0.6.148.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/Webshade-Mail-0.6.148-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/Webshade-Mail-0.6.148-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.147. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/SHA256SUMS.txt) · [Schildjes, DNS, afspraken en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53194289889) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53194289906) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53194289919)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.148/SHA256SUMS-macOS-0.6.148.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53194289952)
