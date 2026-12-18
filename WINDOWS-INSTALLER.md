# Webshade Mail 0.6.86 voor Windows x64

> [!WARNING]
> **Windows 0.6.86 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

## Het installatiebestand controleren

Download [Webshade-Mail-Setup-0.6.86-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.86/Webshade-Mail-Setup-0.6.86-x64.msi) van de officiële releasepagina. Open PowerShell in de downloadmap. Controleer de SHA-256 van het bestand.

```powershell
Get-FileHash -Algorithm SHA256 .\Webshade-Mail-Setup-0.6.86-x64.msi
```

De verwachte waarde is `8db12d34cc30492dc4c6e97af429f13c63fc34b57e033ec04ace8faa735e79d2`. Bij een afwijkende waarde stop je de installatie. De controle vergelijkt de bestandsinhoud. Je kunt er de identiteit van de uitgever niet mee controleren.

## Een bestaande MSI bijwerken

Bewaar je werk en sluit de oude app volledig af via **Instellingen → Offline & verhuizen → Lokale app afsluiten**. Sluit ook het mailvenster. Installeer de nieuwe MSI onder hetzelfde Windows-account. Start **Webshade Mail (MSI)** na de installatie zelf via Start of het bureaublad. Gebruik je een oudere vastgemaakte snelkoppeling die nog een terminal opent, maak dan de nieuwe snelkoppeling uit Start vast.

Ga na de update naar **Instellingen → Opstellen** voor de [standaardopmaak per e-mailaccount](INSTALLATIE.md#standaardopmaak-per-account). Voor **Nieuwe berichten** en **Antwoorden en doorsturen** kun je elk een eigen lettertype, grootte en tekstkleur kiezen. Kies **Opslaan** en controleer de opmaak in een nieuw bericht.

Voor een uitzondering in één bericht klik je boven de berichttekst op de lettertypeknop links van de grootte en typ een deel van de naam. Webshade Mail zoekt ook naar lettertypen die je alleen voor je eigen Windows-account hebt geïnstalleerd. Selecteer een naam en kies eventueel **Vet** of **Cursief**. [Uitleg over het opmaken van e-mail](INSTALLATIE.md#een-bericht-opmaken).

## Openen, sluiten en opnieuw openen

Als je het mailvenster sluit, blijft het lokale mailprogramma draaien. Je ziet het pictogram van Webshade Mail bij de klok, soms achter het pijltje voor verborgen pictogrammen. Dubbelklik op het pictogram, kies met de rechtermuisknop **Webshade Mail openen** of start de snelkoppeling opnieuw. Om ook de synchronisatie te stoppen, klik je met de rechtermuisknop op het pictogram en kies je **Afsluiten**.

De losse Chrome-webapp blijft bruikbaar. Die start de lokale server zelf niet. Open daarom na een herstart van Windows eerst **Webshade Mail (MSI)**. Bij één herkende Chrome-webapp voor `http://localhost:3000/` opent de snelkoppeling die app. Voor de eerste configuratie, bij meerdere herkende profielen of als de app niet wordt herkend, gebruikt Webshade de standaardbrowser. De app verandert je browserinstellingen niet.

## Van EXE naar MSI

1. Bewaar je werk en sluit de lokale app volledig af via Instellingen,
   Offline & verhuizen, Lokale app afsluiten. Sluit ook andere installaties.
   Maak indien mogelijk eerst een versleutelde kopie via Profiel exporteren.
2. De oudere updater zoekt uitsluitend EXE-bestanden. Open eenmalig de
   vrijgegeven MSI onder hetzelfde Windows-account. Windows beheert de installatie.
3. Start **Webshade Mail (MSI)** via Start of de snelkoppeling op het bureaublad.
4. Controleer je profiel, accounts en instellingen. De oude programmakopie
   en snelkoppelingen blijven staan. Gebruik de twee versies niet tegelijk.
   Open een oude versie die door Defender is geblokkeerd niet.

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
