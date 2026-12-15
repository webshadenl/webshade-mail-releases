# Webshade Mail 0.6.70 voor Windows x64

> [!WARNING]
> **Windows 0.6.70 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

## Het installatiebestand controleren

Download [Webshade-Mail-Setup-0.6.70-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.70/Webshade-Mail-Setup-0.6.70-x64.msi) van de officiële releasepagina. Open PowerShell in de downloadmap. Controleer de SHA-256 van het bestand.

```powershell
Get-FileHash -Algorithm SHA256 .\Webshade-Mail-Setup-0.6.70-x64.msi
```

De verwachte waarde is `0510a6b18405f5df8bbed068a16ffee67922398fe7e04c456939906f15bb4777`. Bij een afwijkende waarde stop je de installatie. De controle vergelijkt de bestandsinhoud. Je kunt er de identiteit van de uitgever niet mee controleren.

## Van EXE naar MSI

1. Bewaar je werk en sluit de lokale app volledig af via Instellingen,
   Offline & verhuizen, Lokale app afsluiten. Sluit ook andere installaties.
   Maak indien mogelijk eerst een versleutelde kopie via Profiel exporteren.
2. De oudere updater zoekt uitsluitend EXE-bestanden. Open eenmalig de
   vrijgegeven MSI onder hetzelfde Windows-account. Windows beheert de installatie.
3. Start Webshade Mail (MSI) via Start. Bij het starten kan een geminimaliseerd
   Node-venster zichtbaar zijn. Houd dit open zolang je mail gebruikt.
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
