# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. De online demo gebruikt fictieve gegevens.

## Versie 0.6.8: vast menu met icoontjes

Linksonder staat nu één vast horizontaal menu met **Mail**, **Agenda** en **Instellingen**. De knoppen hebben een envelop, kalender en tandwiel als SVG-icoon, met tekst erbij. De balk blijft staan terwijl de accounts en mappen scrollen. Op een telefoon staat hetzelfde menu onderaan het scherm. Handtekeningen, leesbaarheid, offline opslag en updates open je via **Instellingen**.

Het instellingenvenster gebruikt op grotere schermen **50vw**, met minimaal 700 pixels waar ruimte is en maximaal 90vw. Tot en met 1024 pixels schermbreedte gebruikt het **90vw**. Velden en knoppen passen zich aan de beschikbare ruimte aan. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.8.md).

### Windows: herstel bij de oudere overdrachtsmelding

De reparatie van de Windows-updateoverdracht uit 0.6.7 is opgenomen. De launcher blijft draaien totdat de helper de herkomst heeft gecontroleerd en gereed heeft bevestigd. Daarna sluit de launcher af; de helper wacht op het afsluiten en controleert de installer vóór installatie. Ook de aangescherpte mapvergrendeling uit 0.6.7 is opgenomen.

**Krijg je op een oudere installatie “de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app”? Installeer 0.6.8 één keer handmatig.** Download `Webshade-Mail-Setup-0.6.8-x64.exe`, bewaar je werk, pauzeer alle accounts en wacht op de bevestiging. Sluit een nog draaiende app af via **Instellingen → Offline & verhuizen → Lokale app afsluiten** en installeer over de bestaande installatie voor dezelfde Windows-gebruiker. Je accounts en opgeslagen mail staan buiten de programmamap en worden opnieuw gebruikt.

De helper komt uit de **huidige geïnstalleerde launcher**. Alleen de nieuwe installer downloaden via de oude app vervangt die helper nog niet. Na de handmatige installatie gebruiken volgende updates de vernieuwde launcher en helper. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

## Installatiebestanden

Beschikbaarheid en installatiebestanden staan bij [release v0.6.8](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.8). Je hebt geen GitHub-account nodig.

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.8-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/Webshade-Mail-Setup-0.6.8-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.8-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/Webshade-Mail-0.6.8-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.8.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/Webshade-Mail-ChromeOS-0.6.8.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.8.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/webshade-mail-0.6.8.zip) | [Lokale installatie](INSTALLATIE.md) |

Bij de downloads horen [Webshade-Mail-0.6.8-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/Webshade-Mail-0.6.8-LEES-MIJ.txt) en [Webshade-Mail-ChromeOS-0.6.8-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/Webshade-Mail-ChromeOS-0.6.8-LEES-MIJ.txt).

[SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.8/SHA256SUMS.txt) bevat de controlecodes van de releasebestanden.

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de vier pakketten hierboven. De Windows-installer heeft geen uitgeverscertificaat.

## Bijwerken met behoud van je profiel

**Windows:** open **Instellingen → Updates → Controleren op updates**, kies **Update downloaden** en daarna **Bijwerken en opnieuw starten**. Bij de overdrachtsmelding installeer je 0.6.8 één keer handmatig over de via **Lokale app afsluiten** gestopte bestaande installatie. Gebruik dezelfde Windows-gebruiker; de gegevensmap staat buiten de programmamap. De updater is aanwezig vanaf installer 0.5.0; Windows 0.4.0 heeft altijd een handmatige overstap nodig. Een eerdere handmatige broninstallatie gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie) bij de overstap naar de installer.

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

Voor deze versie zijn **101 bestaande tests**, de JavaScript-controle van **87 bestanden** en browsercontroles bij 320–1920 pixels schermbreedte geslaagd. De Windows- en Android-installatiebestanden zijn op versie, pakketinhoud en integriteit gecontroleerd; de Android-ondertekening is geverifieerd. De [teststatus van 0.6.8](TESTSTATUS-0.6.8.md) beschrijft het controlebereik, de pakketmetingen en de gebruiksgrenzen. Resultaten van eerdere versies gelden niet als nieuwe controles voor deze uitgave.

Er is geen fysieke installatie- of volledige updateronde van 0.6.8 op Windows, Android of Chromebook uitgevoerd. Echte Google-toestemming en live agendasynchronisatie zijn niet getest.

## Handleidingen

- [Wijzigingen in 0.6.8](RELEASE-NOTES-0.6.8.md)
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
