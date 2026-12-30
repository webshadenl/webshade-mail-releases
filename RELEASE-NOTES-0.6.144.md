## Webshade Mail 0.6.144

Met **E-mailcontrole** zie je welke uitslagen de mailserver bij ontvangst van een bericht heeft doorgegeven. Webshade Mail vraagt deze informatie nu ook op bij gewone IMAP-accounts.

- Het schildje toont per controle wat er voor SPF, DKIM en DMARC gemeld is. Ontbreekt een uitslag, dan legt de app uit wat er ontbreekt. Uitslagen waarvan de herkomst niet vaststaat krijgen het label **onbevestigd**.
- Open het schildje en kies **DNS controleren** om de berichtkoppen opnieuw op te halen en de actuele DNS-instellingen te bekijken. Dit kan ook bij oudere mail die nog op de server staat. De controle verandert de leesstatus niet.
- De app kijkt naar het SPF-record, maximaal twee DKIM-sleutels en het DMARC-beleid. Deze gegevens kunnen sinds de ontvangst veranderd zijn. Een gevonden record levert op zichzelf geen groen schildje op.
- Op mobiel staan de afzender en het antwoordadres ieder op een eigen regel. Waarschuwingen voor afwijkende adressen blijven zichtbaar bij onbevestigde uitslagen.

De extra DNS-controle start alleen als je die zelf kiest. De DNS-server ontvangt de opgevraagde domeinnamen en eventuele DKIM-selectors. Op Android is voor deze extra controle Android 10 of hoger nodig.

## Downloads

| Platform | Installatiebestand |
|---|---|
| Android en Chromebook met Android | [APK](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/Webshade-Mail-0.6.144-Android.apk) |
| Windows 10 en 11 x64 | [MSI](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/Webshade-Mail-Setup-0.6.144-x64.msi) |
| ChromeOS met Linux | [ChromeOS-pakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/Webshade-Mail-ChromeOS-0.6.144.zip) |
| Linux en eigen server | [Bronpakket](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/webshade-mail-0.6.144.zip) |

## Bijwerken

**Android** gebruikt hetzelfde ondertekeningscertificaat als 0.6.143. Installeer de APK over de bestaande app. Je hoeft geen accounts opnieuw in te stellen.

**Windows** vereist Microsoft Edge WebView2 Runtime. Sluit Webshade Mail volledig af, ook in het systeemvak, en installeer de MSI met hetzelfde Windows-account. De profielmap blijft behouden. De MSI is niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. Laat Defender ingeschakeld.

[SHA-256-controlesommen](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.144/SHA256SUMS.txt) · [E-mailcontrole, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52836930798) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52836921634) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52835991229)
