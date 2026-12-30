# Webshade Mail bijwerken via GitHub

Controleer de [nieuwste reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/latest). De links hieronder horen bij [0.6.143 van 29 december 2026](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.143). Vergelijk bij een handmatige download de SHA-256 met de juiste bestandsnaam in [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/SHA256SUMS.txt). Gebruik bij een nieuwere versie altijd de controlesommen van diezelfde release. Stop als de waarden verschillen.

Rond lopende verzendacties, agenda-acties en profieloverdrachten af. Bewaar open concepten en maak waar mogelijk een [versleutelde profielexport](PROFIEL-EN-OFFLINE.md#4-een-beveiligd-profielbestand-exporteren). Bewaar de export en de wachtzin apart. Bij een normale update blijft je profiel bewaard.

## Windows en Android

> [!WARNING]
> **Windows 0.6.143 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat Microsoft Defender en alle beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

- **Windows 10/11 x64** — [Webshade-Mail-Setup-0.6.143-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/Webshade-Mail-Setup-0.6.143-x64.msi). Microsoft Edge WebView2 Runtime is vereist. Sluit de app voor handmatige installatie ook in het systeemvak af. Gebruik hetzelfde Windows-account. Volg [Een bestaande MSI bijwerken](WINDOWS-INSTALLER.md#een-bestaande-msi-bijwerken).
- **Android en Chromebook met Android** — [Webshade-Mail-0.6.143-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/Webshade-Mail-0.6.143-Android.apk). De APK gebruikt hetzelfde ondertekeningscertificaat als 0.6.142. Kies **Bijwerken**. Verwijder bij een ondertekeningsfout de app niet en wis de opslag niet. Controleer de herkomst en volg de [APK-handleiding](ANDROID-APK.md).

## Eerste overstap op Windows

De oude updater zoekt een EXE. Bij deze release kan die daarom melden dat het installatiebestand ontbreekt. Gebruik voor de overstap de vrijgegeven MSI en volg [Windows installeren](WINDOWS-INSTALLER.md#van-exe-naar-msi). Laat geblokkeerde bestanden in quarantaine. Een opgeslagen update uit de EXE-versie wordt niet geïnstalleerd.

## Latere updates

Open in de MSI of APK **Instellingen → Updates**. De app gebruikt de openbare GitHub-repository [webshadenl/webshade-mail-releases](https://github.com/webshadenl/webshade-mail-releases). Je hebt geen GitHub-account of token nodig. De online demo controleert of installeert geen updates.

Bij openen en terugkeren controleert de app op stabiele GitHub-versies als automatisch controleren is ingeschakeld. Je kunt ook zelf controleren via **Instellingen → Updates**. Alleen de controle gebeurt automatisch. Kies Downloaden en vervolgens Installeren. De app bewaart een open concept, stopt de synchronisatie en controleert het bestand opnieuw. Rond eerst lopende verzendacties, agenda-acties en profieloverdrachten af.

De Windows-app controleert de vaste GitHub-bron, versie, exacte bestandsnaam, grootte, bestandskop en SHA-256. Alleen het actieve programma kan na jouw bevestiging de overdracht doorgeven. Windows Installer neemt de installatie over. Open daarna **Webshade Mail (MSI)** via Start. De Android-app gebruikt de APK en het eigen installatievenster van Android.

De app biedt alleen reguliere updates voor het eigen platform aan. Een conceptrelease of prerelease hoort daar niet bij.

## Handmatig bijwerken

- **Chromebook met Linux** — [Webshade-Mail-ChromeOS-0.6.143.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/Webshade-Mail-ChromeOS-0.6.143.zip). Volg [Bijwerken met behoud van je profiel](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).
- **Linux, eigen server of Windows met Node.js** — [webshade-mail-0.6.143.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/webshade-mail-0.6.143.zip). Bewaar je profiel en `.env` en volg de [handmatige stappen](INSTALLATIE.md#6-stoppen-bijwerken-en-een-reservekopie). De ingebouwde updater installeert deze ZIP-pakketten niet.
- **macOS** — Bij 0.6.143 is geen Mac-pakket gepubliceerd. De [eerdere testversie voor Intel en Apple Silicon](README.md#mac-met-intel-of-apple-silicon) heeft alleen een lokale ad-hocondertekening en is niet door Apple genotariseerd. Gebruik een IMAP-proefaccount, laat Gatekeeper ingeschakeld en wacht bij een blokkade op een ondertekende en genotariseerde versie.

Stel na de update bij **Instellingen → Opstellen** de [standaardopmaak per account](INSTALLATIE.md#standaardopmaak-per-account) in. Je kunt een algemene keuze bewaren en per account bepalen of nieuwe berichten, antwoorden of beide een eigen opmaak krijgen.
