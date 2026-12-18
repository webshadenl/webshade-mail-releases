# Webshade Mail bijwerken via GitHub

De **Windows-installer sinds 0.5.0** en de **Android-app vanaf 0.5.1** hebben een updater bij **Instellingen → Updates**. Bij een normale update blijft je profiel bewaard. Een handmatig gestart Node-proces of de Linux-installatie heeft geen native installatie via deze knop.

De vaste openbare updatebron is [github.com/webshadenl/webshade-mail-releases](https://github.com/webshadenl/webshade-mail-releases). Je hebt geen GitHub-account of token nodig. De app kiest het installatiebestand voor het eigen platform uit een gepubliceerde stabiele release. De online demo controleert of installeert geen updates.

Gebruik je de MSI of APK van 0.6.85? Open **Instellingen → Updates** om de stabiele versie 0.6.86 op te halen. Op een Mac download je de [afzonderlijke testversie voor Intel en Apple Silicon](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.86-macos-preview.1) handmatig. De Mac-testversie heeft alleen een lokale ad-hocondertekening en is niet door Apple genotariseerd.

Stel na de update bij **Instellingen → Opstellen** de [standaardopmaak per account](INSTALLATIE.md#standaardopmaak-per-account) in. Je kunt een algemene keuze bewaren en per account bepalen of nieuwe berichten, antwoorden of beide een eigen opmaak krijgen.

## Eerste overstap op Windows

> [!WARNING]
> **Windows 0.6.86 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

De oude updater zoekt een EXE. Bij deze release kan die daarom melden dat het installatiebestand ontbreekt. Gebruik voor de overstap de vrijgegeven MSI
en volg [Windows installeren](WINDOWS-INSTALLER.md). Laat geblokkeerde
bestanden in quarantaine. Een opgeslagen update uit de EXE-versie wordt
niet geïnstalleerd.

## Latere updates

Bij openen en terugkeren controleert de app op stabiele GitHub-versies als
automatisch controleren is ingeschakeld. Je kunt ook zelf controleren via
**Instellingen → Updates**. Alleen de controle gebeurt automatisch.
Kies Downloaden en vervolgens Installeren. De app bewaart een open concept,
stopt de synchronisatie en controleert het bestand opnieuw. Rond eerst
lopende verzendacties, agenda-acties en profieloverdrachten af.

De Windows-app controleert de vaste GitHub-bron, versie, exacte bestandsnaam,
grootte, bestandskop en SHA-256. Alleen het actieve programma kan na jouw
bevestiging de overdracht doorgeven. Windows Installer neemt de installatie
over. Open daarna **Webshade Mail (MSI)** via Start. De Android-app gebruikt
de APK en het eigen installatievenster van Android.

Een testversie of conceptrelease verschijnt niet in het stabiele kanaal.
