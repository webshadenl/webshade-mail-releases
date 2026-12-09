# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. De online demo gebruikt fictieve gegevens.

## Versie 0.6.9: compactere app en eigen weergave

De mobiele kop, berichtenlijst en onderbalk zijn compacter. Via **Instellingen → Weergave** kies je **Compact**, **Normaal** of **Extra leesbaar**, of pas je witruimte, apptekstgrootte, thema, accentkleur, contrast en beweging zelf aan. Automatische witruimte is compact op een telefoon en normaal op een groter scherm.

Kies **Licht**, **Donker** of **Volg het apparaat**, met een blauwe, groene of paarse accentkleur. De tekstgrootte van menu’s, lijsten en instellingen staat los van de tekst in geopende mail. **Meer contrast** geldt voor de app en leesbare berichtopmaak. Voorkeuren worden automatisch in je profiel bewaard en gaan mee bij profielexport en -import.

### Nieuwe updatecontrole en zichtbaar update-icoon

Op Windows en Android controleert 0.6.9 bij openen en terugkeren opnieuw op updates als **Automatisch controleren** aanstaat. De gewone termijn van zes uur blokkeert die controle niet meer. Minimaal één minuut tussen pogingen, een serverwachttijd en offline/lokale modus blijven gelden. Het update-icoon in de hoofdbalk opent de update-informatie; bij een beschikbare versie verschijnt ook een markering bij **Instellingen**. Een gevonden update blijft beschikbaar als een volgende controle tijdelijk mislukt. Downloaden en installeren beginnen na je eigen keuze.

**Gebruik je nog 0.6.8? Klik één keer zelf op Instellingen → Updates → Controleren op updates om 0.6.9 op te halen.** De nieuwe automatische controle gaat pas na de installatie werken. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.9.md).

### Windows: herstel bij de oudere overdrachtsmelding

De reparatie van de Windows-updateoverdracht uit 0.6.7 is opgenomen. De launcher blijft draaien totdat de helper de herkomst heeft gecontroleerd en gereed heeft bevestigd. Daarna sluit de launcher af; de helper wacht op het afsluiten en controleert de installer vóór installatie. Ook de aangescherpte mapvergrendeling uit 0.6.7 is opgenomen.

**Krijg je op een oudere installatie “de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app”? Installeer 0.6.9 één keer handmatig.** Download `Webshade-Mail-Setup-0.6.9-x64.exe`, bewaar je werk, pauzeer alle accounts en wacht op de bevestiging. Sluit een nog draaiende app af via **Instellingen → Offline & verhuizen → Lokale app afsluiten** en installeer over de bestaande installatie voor dezelfde Windows-gebruiker. Je accounts en opgeslagen mail staan buiten de programmamap en worden opnieuw gebruikt.

De helper komt uit de **huidige geïnstalleerde launcher**. Alleen de nieuwe installer downloaden via de oude app vervangt die helper nog niet. Na de handmatige installatie gebruiken volgende updates de vernieuwde launcher en helper. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

## Installatiebestanden

Beschikbaarheid en installatiebestanden staan bij [release v0.6.9](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.9). Je hebt geen GitHub-account nodig.

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.9-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/Webshade-Mail-Setup-0.6.9-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.9-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/Webshade-Mail-0.6.9-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.9.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/Webshade-Mail-ChromeOS-0.6.9.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.9.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/webshade-mail-0.6.9.zip) | [Lokale installatie](INSTALLATIE.md) |

Bij de downloads horen [Webshade-Mail-0.6.9-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/Webshade-Mail-0.6.9-LEES-MIJ.txt) en [Webshade-Mail-ChromeOS-0.6.9-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/Webshade-Mail-ChromeOS-0.6.9-LEES-MIJ.txt).

[SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.9/SHA256SUMS.txt) bevat de controlecodes van de releasebestanden.

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de vier pakketten hierboven. De Windows-installer heeft geen uitgeverscertificaat.

## Bijwerken met behoud van je profiel

**Windows:** open **Instellingen → Updates → Controleren op updates**, kies **Update downloaden** en daarna **Bijwerken en opnieuw starten**. Bij de overdrachtsmelding installeer je 0.6.9 één keer handmatig over de via **Lokale app afsluiten** gestopte bestaande installatie. Gebruik dezelfde Windows-gebruiker; de gegevensmap staat buiten de programmamap. De updater is aanwezig vanaf installer 0.5.0; Windows 0.4.0 heeft altijd een handmatige overstap nodig. Een eerdere handmatige broninstallatie gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie) bij de overstap naar de installer.

**Android/Chromebook met APK:** open **Instellingen → Updates → Controleren op updates** en download de update, of installeer de nieuwe APK over de bestaande app. Android vraagt installatiebevestiging. Verwijder de bestaande app of haar gegevens niet voor een normale update. Pakketidentiteit en ondertekeningssleutel moeten overeenkomen.

**Chromebook/Linux en handmatige Node-installaties:** maak een profiel-export, pauzeer de synchronisatie en sluit de lokale app af. Voeg de nieuwe programmabestanden samen met de bestaande map; behoud `.env`, `.webshade-profile.json` en alle profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

Bewaar open afspraken en concepten en laat lopende mail- en agenda-acties afronden. Gebruik een internetverbinding en zet **Synchronisatie pauzeren (lokale modus)** uit om op updates te controleren. De ingebouwde updater haalt hogere gepubliceerde reguliere releases op. Automatisch controleren betekent geen automatisch downloaden of installeren. De Linux-route werkt handmatig bij. Zie [Updates via GitHub](UPDATES.md).

## Chromebook: twee installatieroutes

De **APK** bevat haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. Het installeren van een losse APK hangt af van Android-ondersteuning en het beleid op het apparaat. De app staat niet in de Play Store; de officiële ADB-route gebruikt Linuxinstellingen. Zie [Android en Chromebook](ANDROID-APK.md).

Het **Chromebook/Linux-ZIP** draait in de Linux-omgeving en wordt in Chrome bediend. Je installeert Node.js 24+ en de serveronderdelen eenmalig zelf. Een snelkoppeling naar de online demo is geen lokale mailinstallatie.

## Profiel, agenda en Google-inrichting

Voor offline gebruik en het verhuizen van een bestaand profiel volg je [Profiel en offline mail](PROFIEL-EN-OFFLINE.md). De kalenderbediening staat in [Agenda en ICS](CALENDAR.md).

Deze uitgave wijzigt de Google-inrichting niet. Google Agenda vereist registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Een Gmail-appwachtwoord regelt deze koppeling niet. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

## Teststatus

Een gezamenlijke gerichte testrun is geslaagd: **126 van 126 tests**, met **0 fouten en 0 overgeslagen tests**. Ook de definitieve controle van **89 JavaScript-bestanden**, HTML-verwijzingen en het appmanifest is geslaagd. De [teststatus van 0.6.9](TESTSTATUS-0.6.9.md) bevat de testselectie, gemeten mobiele schermmaten en de controle van de update-interface met gesimuleerde antwoorden. Resultaten van eerdere versies gelden niet als nieuwe controles voor deze uitgave.

Er is geen fysieke installatie- of volledige updateronde van 0.6.9 op Windows, Android of Chromebook uitgevoerd. Er is geen live mailboxaanmelding, mailverzending, Google-toestemming of agendasynchronisatie getest.

## Handleidingen

- [Wijzigingen in 0.6.9](RELEASE-NOTES-0.6.9.md)
- [Windows installeren](WINDOWS-INSTALLER.md)
- [Android en Chromebook installeren](ANDROID-APK.md)
- [Chromebook met Linux installeren](CHROMEBOOK-INSTALLATIE.md)
- [Handmatige installatie](INSTALLATIE.md)
- [Windows met de terminal](WINDOWS-TESTEN.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Updates via GitHub](UPDATES.md)
- [Nederlandse typehulp](TYPHULP.md)
- [Voorlezen](VOORLEZEN.md)
- [Agenda, ICS en afspraken uit mail](CALENDAR.md)
- [Google Agenda inrichten](GOOGLE-AGENDA.md)
- [Google-aanmelding voor Gmail](GOOGLE-OAUTH.md)

Deel met een andere persoon het oorspronkelijke installatiebestand. Die maakt een eigen profiel. Deel geen persoonlijke profielmap, configuratie of mailbackup.
