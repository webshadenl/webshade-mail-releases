## Webshade Mail 0.7.0

### Vandaag en taken

Open **Vandaag** in het mappenmenu voor de lokale afspraken van vandaag, taken, geplande berichten, ongelezen mail en de synchronisatiestatus per account. Google-afspraken blijven in Agenda. Stel bij een afspraak een vertrekherinnering met reistijd in. Via **Vandaag → Taken** maak je ook terugkerende taken.

Bij een geopend bericht kies je **⋯ → Taak, sluimeren en meer**. Maak een taak, stel een antwoordherinnering in of sluimer de mail. Gesluimerde berichten blijven op de server staan. Via **Afzender en gesprek** zie je lokale berichten met hetzelfde onderwerp en dezelfde deelnemer. De vertaalfunctie gebruikt waar beschikbaar een lokaal taalpakket. Anders kun je de tekst zelf kopiëren of op Android delen.

Voeg op Android de widget **Webshade Mail · Vandaag** toe. De drie tellers openen de postvakken, het dagoverzicht of de taken. De widget wordt bijgewerkt in de geopende app. Herinneringen voor deze taken verschijnen ook in de geopende app.

### Verzenden en werkbalk

Onder **Instellingen → E-mail → Verzenden en werkbalk** kun je de verzending 5 tot 30 seconden uitstellen. Standaard is dit uit. Tijdens het aftellen kun je annuleren. De bijlageherinnering staat standaard aan. Je kunt ook Archiveren en Verwijderen op de werkbalk verbergen.

Gebruik **⋯** bij het opstellen om een tekstsjabloon te bewaren of later te verzenden. Voor geplande mail moet de app op de voorgrond, aangemeld en online zijn. Hervat de planning na een herstart via **Vandaag → Taken**. Na 24 uur vertraging vervalt de planning. Controleer bij twijfel eerst de map Verzonden. Een onzekere verzending wordt niet automatisch herhaald.

### Phishing en facturen

De app waarschuwt voor misleidende merklinks en nagemaakte domeinen. Onder **Links en betalingen** kun je linkbestemmingen bekijken, QR-afbeeldingen lokaal scannen en na onafhankelijke controle een IBAN per afzender en account bevestigen. Bij een ander herkend IBAN in de berichttekst krijg je een waarschuwing. Bijlagen worden hiervoor niet uitgelezen. **Phishing melden** verplaatst de mail na bevestiging naar je spammap. Er gaat geen externe melding uit.

Een vertrouwde mailserver kan een bericht afleveren zonder controle-uitslag. Ook een bekend adres of een actueel DNS-record bewijst op zichzelf niet dat deze afzender het bericht heeft verzonden.

### Postvakken beheren

**Vandaag → Postvakken → Opslag en opruimen** toont lokale opslag, grote berichten, mogelijke duplicaten en nieuwsbrieven. Controleer de voorbeelden voordat je iets verplaatst. De afmeldknop verschijnt alleen bij een herkende HTTPS-afmeldlink op het bevestigde afzenderdomein zonder waarschuwingen.

Het actieve account krijgt voorrang bij synchronisatie. De app zoekt sneller in lokale berichtkoppen en ververst het actieve postvak na een netwerkwisseling. Onder Postvakken zie je waar beschikbaar de synchronisatieduur en het dataverkeer van de laatste gemeten IMAP-sessie voor berichtkoppen.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/Webshade-Mail-0.7.0-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/Webshade-Mail-Setup-0.7.0-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/Webshade-Mail-ChromeOS-0.7.0.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/webshade-mail-0.7.0.zip) |
| macOS 14+ Intel en Apple Silicon | [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/Webshade-Mail-0.7.0-macOS-universal-preview.1.dmg) · [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/Webshade-Mail-0.7.0-macOS-universal-preview.1.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.150. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/SHA256SUMS.txt) · [Vandaag, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53207286683) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53207286684) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53207286682)


**macOS** blijft een lokaal ondertekende preview zonder notarisatie door Apple. macOS kan de app blokkeren. [SHA-256 voor macOS](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.0/SHA256SUMS-macOS-0.7.0.txt) · [Mac-controles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53207286716)
