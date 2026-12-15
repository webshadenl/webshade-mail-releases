# Webshade Mail

[Download Webshade Mail 0.6.69](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.69) · [Wijzigingen](RELEASE-NOTES-0.6.69.md) · [Testresultaten](TESTSTATUS-0.6.69.md)

Webshade Mail brengt aparte Gmail- en IMAP-accounts, een gecombineerde inbox, agenda’s en notities samen. De app bewaart het profiel en de lokale mail op je eigen apparaat.

## Nieuw in 0.6.69

**Veeg een factuur naar je boekhouding.** Ga naar **Instellingen → Weergave → Veegacties**. Kies links of rechts, selecteer **Eigen actie · doorsturen** en vul een naam en e-mailadres in. Kies een van de acht iconen en druk op **Actie opslaan**. De actie begint als je verder dan de helft van de regel veegt en loslaat.

Standaard bekijk je de mail eerst. Automatisch verzenden heeft acht seconden bedenktijd. De oorspronkelijke bijlagen gaan mee, tot 20 bestanden en samen 20 MB.

**Kies zelf je rechtermuisknopmenu.** Onder **Instellingen → Weergave → Rechtermuisknopmenu** kun je per berichtactie een vinkje zetten. Dezelfde voorkeuren gelden bij lang indrukken en Shift + F10. Je kunt ook het submenu **Meerdere bewerken** instellen.

## Installatiebestanden

Kies het juiste bestand onder **Assets** op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.69). De twee automatische Source code-archieven van GitHub bevatten alleen de documentatie van deze repository.

| Apparaat | Bestand | Uitleg |
| --- | --- | --- |
| Windows 10/11 x64 | [Webshade-Mail-Setup-0.6.69-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.69/Webshade-Mail-Setup-0.6.69-x64.msi) | [Eerste overstap naar MSI](WINDOWS-INSTALLER.md) |
| Android of Chromebook met Android | [Webshade-Mail-0.6.69-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.69/Webshade-Mail-0.6.69-Android.apk) | [APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.69.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.69/Webshade-Mail-ChromeOS-0.6.69.zip) | [Linux op ChromeOS](CHROMEBOOK-INSTALLATIE.md) |
| Linux of Windows met Node.js 24 of hoger | [webshade-mail-0.6.69.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.69/webshade-mail-0.6.69.zip) | [Handmatige installatie](INSTALLATIE.md) en [Windows](WINDOWS-TESTEN.md) |

> [!WARNING]
> **Windows 0.6.69 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

De nieuwe MSI bevat het installatiehulpprogramma uit 0.6.67 niet. De eerste overstap van EXE naar MSI gaat handmatig. Zie [Windows installeren](WINDOWS-INSTALLER.md).

## Bijwerken en je profiel bewaren

Maak waar mogelijk eerst een versleutelde export via **Instellingen → Offline & verhuizen**. Houd de export en wachtzin privé. Bij de APK kies je voor bijwerken. Verwijder de bestaande app niet. Op Chromebook met Linux en bij een handmatige installatie vervang je de programmabestanden volgens de handleiding. De oudere Windows-updater herkent alleen EXE-bestanden.

- [Updates via GitHub](UPDATES.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Nederlandse typehulp](TYPHULP.md) en [Voorlezen](VOORLEZEN.md)
- [Agenda, ICS en afspraken uit mail](CALENDAR.md)
- [Google Agenda inrichten](GOOGLE-AGENDA.md) en [Google-aanmelding voor Gmail](GOOGLE-OAUTH.md)

Voor Google Agenda is een eigen appregistratie nodig. Een Gmail-appwachtwoord regelt die koppeling niet.

