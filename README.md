# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. De online demo gebruikt fictieve gegevens.

## Versie 0.6.7: Windows-updateoverdracht

Deze uitgave corrigeert de overdracht tussen de Windows-launcher en de updatehelper. De launcher blijft draaien totdat de helper de herkomst heeft gecontroleerd en gereed heeft bevestigd. Daarna sluit de launcher af; de helper wacht op het afsluiten en controleert de installer vóór installatie. Het gevonden timingprobleem kan de gemelde herkomstfout verklaren; de exacte oorzaak op de getroffen pc is nog niet fysiek bevestigd.

Daarnaast is de Windows-mapvergrendeling aangescherpt: gecontroleerde mappen en hun bovenliggende mappen kunnen tijdens de vergrendeling niet worden hernoemd of verwijderd. De benodigde bestandsbewerkingen binnen die mappen blijven mogelijk.

**Krijg je “de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app”? Installeer 0.6.7 één keer handmatig.** Download `Webshade-Mail-Setup-0.6.7-x64.exe`, bewaar je werk en sluit een nog draaiende app af via **Instellingen → Offline & verhuizen → Lokale app afsluiten**. Installeer over de bestaande installatie voor dezelfde Windows-gebruiker. Verwijder de app of het profiel hiervoor niet; je accounts en opgeslagen mail worden opnieuw gebruikt.

De helper komt uit de **huidige geïnstalleerde launcher**. Alleen de nieuwe installer downloaden via de oude app vervangt die helper nog niet. Na de handmatige installatie gebruiken volgende updates de vernieuwde launcher en helper. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

Windows, Android, Chromebook/Linux en de handmatige broninstallatie krijgen hetzelfde versienummer. De reparatie zelf betreft de Windows-launcher. Het kleine statusicoon, de standaardmailopmaak, het opmaakicoon naast voorlezen, lokale mailweergave en incrementele synchronisatie blijven behouden. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.7.md).

## Installatiebestanden

Beschikbaarheid en installatiebestanden staan bij [release v0.6.7](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.7). Je hebt geen GitHub-account nodig.

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.7-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.7/Webshade-Mail-Setup-0.6.7-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.7-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.7/Webshade-Mail-0.6.7-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.7.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.7/Webshade-Mail-ChromeOS-0.6.7.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.7.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.7/webshade-mail-0.6.7.zip) | [Lokale installatie](INSTALLATIE.md) |

Bij de downloads horen [Webshade-Mail-0.6.7-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.7/Webshade-Mail-0.6.7-LEES-MIJ.txt) en [Webshade-Mail-ChromeOS-0.6.7-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.7/Webshade-Mail-ChromeOS-0.6.7-LEES-MIJ.txt).

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de vier pakketten hierboven. De Windows-installer heeft geen uitgeverscertificaat.

## Bijwerken met behoud van je profiel

**Windows:** bij de overdrachtsmelding installeer je 0.6.7 één keer handmatig over de via **Lokale app afsluiten** gestopte bestaande installatie. Gebruik dezelfde Windows-gebruiker; de gegevensmap staat buiten de programmamap. De updater is aanwezig vanaf installer 0.5.0; Windows 0.4.0 heeft altijd een handmatige overstap nodig. Een eerdere handmatige broninstallatie gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie) bij de overstap naar de installer.

**Android/Chromebook met APK:** gebruik **Instellingen → Updates** of installeer de nieuwe APK over de bestaande app. Android vraagt installatiebevestiging. Verwijder de bestaande app of haar gegevens niet voor een normale update. Pakketidentiteit en ondertekeningssleutel moeten overeenkomen.

**Chromebook/Linux en handmatige Node-installaties:** maak een profiel-export, pauzeer de synchronisatie en sluit de lokale app af. Voeg de nieuwe programmabestanden samen met de bestaande map; behoud `.env`, `.webshade-profile.json` en alle profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

Bewaar open afspraken en concepten en laat lopende mail- en agenda-acties afronden. De ingebouwde updater haalt hogere gepubliceerde reguliere releases op. Automatisch controleren betekent geen automatisch downloaden of installeren. De Linux-route werkt handmatig bij. Zie [Updates via GitHub](UPDATES.md).

## Chromebook: twee installatieroutes

De **APK** bevat haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. Het installeren van een losse APK hangt af van Android-ondersteuning en het beleid op het apparaat. De app staat niet in de Play Store; de officiële ADB-route gebruikt Linuxinstellingen. Zie [Android en Chromebook](ANDROID-APK.md).

Het **Chromebook/Linux-ZIP** draait in de Linux-omgeving en wordt in Chrome bediend. Je installeert Node.js 24+ en de serveronderdelen eenmalig zelf. Een snelkoppeling naar de online demo is geen lokale mailinstallatie.

## Profiel, agenda en Google-inrichting

Voor offline gebruik en het verhuizen van een bestaand profiel volg je [Profiel en offline mail](PROFIEL-EN-OFFLINE.md). De kalenderbediening staat in [Agenda en ICS](CALENDAR.md).

Deze uitgave wijzigt de Google-inrichting niet. Google Agenda vereist registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Een Gmail-appwachtwoord regelt deze koppeling niet. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

## Teststatus

De [teststatus van 0.6.7](TESTSTATUS-0.6.7.md) beschrijft het controlebereik en de gebruiksgrenzen. Testaantallen, snelheidsmetingen en pakketcontroles van eerdere versies zijn geen nieuwe resultaten voor deze uitgave.

Er is geen fysieke installatie- of volledige updateronde van 0.6.7 op Windows, Android of Chromebook uitgevoerd. Echte Google-toestemming en live agendasynchronisatie zijn niet getest.

## Handleidingen

- [Wijzigingen in 0.6.7](RELEASE-NOTES-0.6.7.md)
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
