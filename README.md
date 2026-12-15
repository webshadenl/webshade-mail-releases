# Webshade Mail

[Download Webshade Mail 0.6.72](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.72) · [Wijzigingen](RELEASE-NOTES-0.6.72.md) · [Testresultaten](TESTSTATUS-0.6.72.md)

Webshade Mail brengt aparte Gmail- en IMAP-accounts, een gecombineerde inbox, agenda’s en notities samen. De app bewaart het profiel en de lokale mail op je eigen apparaat.

## Nieuw in 0.6.72 — Nieuwsbrieven op mobiele schermen

Brede HTML-berichten en nieuwsbrieven passen zich automatisch aan de breedte van het leesvenster aan. Tekst loopt door op de volgende regel en grote afbeeldingen schalen mee. Als een brede tabel daarna nog niet past, zet de app de zichtbare cellen onder elkaar.

Dit werkt in de originele en de leesbare weergave. Bij het draaien van je telefoon of het wijzigen van de paneelbreedte berekent de app de beschikbare ruimte opnieuw. De ingestelde lettergrootte en de keuze voor externe afbeeldingen blijven behouden. De app wijzigt alleen de weergave van de mail.

## Weeknummers

Open **Agenda → Meer opties (⋯)** en vink **Weeknummers tonen** aan. In de maandweergave komt links van maandag een kolom **Wk**. Bij Dag, Week en Werkweek staat het weeknummer bij de datum. In de Lijst staat het bij elke dag met afspraken.

De keuze staat standaard uit en geldt voor alle agenda’s in je lokale profiel. Je kunt de weeknummers in hetzelfde menu weer uitzetten. Je afspraken, herinneringen en Google-agenda’s blijven ongewijzigd.

## Achtergrond en herinneringen

**Kies een achtergrond.** Ga naar **Instellingen → Weergave → Thema**. Probeer Zijde, Hoogtelijnen, Cirkelspel of Vouwlijnen en stel de intensiteit in. Standaard zie je Zijde op 85%. Pastel en Effen zijn ook beschikbaar. De tekeningen werken offline, in de lichte en de donkere weergave.

**Kies wanneer je een herinnering krijgt.** Ga naar **Agenda → Meer opties (⋯) → Herinneringen**. Zet **Afspraakherinneringen** aan en kies de standaardtijd voor dit apparaat. Open een afspraak om onder **Herinnering** een eigen tijd te kiezen of de herinnering uit te zetten.

## Installatiebestanden

Kies het juiste bestand onder **Assets** op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.72). De twee automatische Source code-archieven van GitHub bevatten alleen de documentatie van deze repository.

| Apparaat | Bestand | Uitleg |
| --- | --- | --- |
| Windows 10/11 x64 | [Webshade-Mail-Setup-0.6.72-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.72/Webshade-Mail-Setup-0.6.72-x64.msi) | [Eerste overstap naar MSI](WINDOWS-INSTALLER.md) |
| Android of Chromebook met Android | [Webshade-Mail-0.6.72-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.72/Webshade-Mail-0.6.72-Android.apk) | [APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.72.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.72/Webshade-Mail-ChromeOS-0.6.72.zip) | [Linux op ChromeOS](CHROMEBOOK-INSTALLATIE.md) |
| Linux of Windows met Node.js 24 of hoger | [webshade-mail-0.6.72.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.72/webshade-mail-0.6.72.zip) | [Handmatige installatie](INSTALLATIE.md) en [Windows](WINDOWS-TESTEN.md) |

> [!WARNING]
> **Windows 0.6.72 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

De nieuwe MSI bevat het installatiehulpprogramma uit 0.6.67 niet. De eerste overstap van EXE naar MSI gaat handmatig. Zie [Windows installeren](WINDOWS-INSTALLER.md).

## Bijwerken en je profiel bewaren

Maak waar mogelijk eerst een versleutelde export via **Instellingen → Offline & verhuizen**. Houd de export en wachtzin privé. Bij de APK kies je voor bijwerken. Verwijder de bestaande app niet. Op Chromebook met Linux en bij een handmatige installatie vervang je de programmabestanden volgens de handleiding. De oudere Windows-updater herkent alleen EXE-bestanden.

- [Updates via GitHub](UPDATES.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Nederlandse typehulp](TYPHULP.md) en [Voorlezen](VOORLEZEN.md)
- [Agenda, ICS en afspraken uit mail](CALENDAR.md)
- [Google Agenda inrichten](GOOGLE-AGENDA.md) en [Google-aanmelding voor Gmail](GOOGLE-OAUTH.md)

Voor Google Agenda is een eigen appregistratie nodig. Een Gmail-appwachtwoord regelt die koppeling niet.

