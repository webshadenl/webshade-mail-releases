# Webshade Mail 0.6.147 voor Windows x64

Gebruik de MSI op **Windows 10 of 11 x64**. De app opent in een eigen venster en vereist [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/en-us/microsoft-edge/webview2/). Ontbreekt die runtime, installeer dan de Evergreen Runtime van Microsoft. Een losse Node.js-installatie is voor de MSI niet nodig.

> [!WARNING]
> **Windows 0.6.147 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat Microsoft Defender en alle beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

## Het installatiebestand controleren

Download [Webshade-Mail-Setup-0.6.147-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/Webshade-Mail-Setup-0.6.147-x64.msi) en [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.147/SHA256SUMS.txt) van de [officiële release 0.6.147](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.147). Open PowerShell in de downloadmap.

```powershell
Get-FileHash -Algorithm SHA256 .\Webshade-Mail-Setup-0.6.147-x64.msi
```

Vergelijk **Hash** met de regel voor de MSI in `SHA256SUMS.txt`. Voor 0.6.147 is de verwachte waarde `6a74b621132070c119bbde5bb89192bd6435307f2bc578587f58b279747980a1`. Hoofdletters en kleine letters maken geen verschil. **Stop bij een afwijking.** De controle vergelijkt de bestandsinhoud. Je kunt er de identiteit van de uitgever niet mee controleren.

## Eerste installatie

1. Open de gecontroleerde MSI onder het Windows-account waarmee je Webshade Mail wilt gebruiken. Volg de stappen van Windows Installer.
2. Open **Webshade Mail (MSI)** via Start of de snelkoppeling op het bureaublad.
3. Volg de eerste inrichting en kies een eigen appwachtwoord. Voeg daarna je [mailaccounts](INSTALLATIE.md#4-echte-accounts-verbinden) toe.

## Een bestaande MSI bijwerken

1. Bewaar je werk en maak waar mogelijk een versleutelde export via **Instellingen → Offline & verhuizen**.
2. Sluit Webshade Mail volledig af. Klik met rechts op het pictogram bij de klok en kies **Afsluiten**. Bij oudere installaties kun je ook **Instellingen → Offline & verhuizen → Lokale app afsluiten** gebruiken. Sluit ook het mailvenster.
3. Installeer de gecontroleerde MSI onder hetzelfde Windows-account. De bestaande profielmap blijft behouden.
4. Start **Webshade Mail (MSI)** via Start of het bureaublad. Controleer je accounts en instellingen. Opent een oude snelkoppeling nog een terminal, maak dan de nieuwe snelkoppeling uit Start vast.

Ga na de update naar **Instellingen → Opstellen** voor de [standaardopmaak per e-mailaccount](INSTALLATIE.md#standaardopmaak-per-account). Voor **Nieuwe berichten** en **Antwoorden en doorsturen** kun je elk een eigen lettertype, grootte en tekstkleur kiezen. Kies **Opslaan** en controleer de opmaak in een nieuw bericht.

Voor een uitzondering in één bericht klik je boven de berichttekst op de lettertypeknop links van de grootte en typ een deel van de naam. Webshade Mail zoekt ook naar lettertypen die je alleen voor je eigen Windows-account hebt geïnstalleerd. Selecteer een naam en kies eventueel **Vet** of **Cursief**. [Uitleg over het opmaken van e-mail](INSTALLATIE.md#een-bericht-opmaken).

## Openen, sluiten en opnieuw openen

Als je het mailvenster sluit, blijft het lokale mailprogramma draaien. Je ziet het pictogram van Webshade Mail bij de klok, soms achter het pijltje voor verborgen pictogrammen. Dubbelklik op het pictogram, kies met de rechtermuisknop **Webshade Mail openen** of start de snelkoppeling opnieuw. Om ook de synchronisatie te stoppen, klik je met de rechtermuisknop op het pictogram en kies je **Afsluiten**.

Een losse Chrome-snelkoppeling start het lokale programma niet. Open na een herstart van Windows **Webshade Mail (MSI)**.

## Van EXE naar MSI

1. Maak indien mogelijk eerst een versleutelde kopie via **Profiel exporteren**. Open een door Defender geblokkeerde versie niet om een export te maken.
2. Bewaar je werk en sluit alle installaties volledig af via **Instellingen → Offline & verhuizen → Lokale app afsluiten** of het systeemvak.
3. De oudere updater zoekt uitsluitend EXE-bestanden. Controleer en installeer de MSI eenmalig handmatig onder hetzelfde Windows-account.
4. Start **Webshade Mail (MSI)** via Start of het bureaublad. Controleer je profiel, accounts en instellingen. De oude programmakopie en snelkoppelingen blijven staan. Gebruik de twee versies niet tegelijk.

## Persoonlijke gegevens

De programmamap is %LOCALAPPDATA%\Programs\Webshade Mail MSI.
De bestaande profielkeuze en persoonlijke instellingen staan onder
%LOCALAPPDATA%\Webshade Mail. Windows Installer raakt deze map niet aan.
Een elders bewaard profiel moet beschikbaar zijn bij het starten.

## Herstel en verwijderen

Sluit de lokale app en open Programma's en onderdelen in Windows.
Gebruik Herstellen voor Webshade Mail (MSI). Bewaar de originele MSI,
want Windows kan tijdens herstel om dit bestand vragen. Verwijderen
verwijdert alleen de onderdelen die de MSI heeft geïnstalleerd.
