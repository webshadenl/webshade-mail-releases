# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. De online demo gebruikt fictieve gegevens.

## Geteste Android-kandidaat 0.6.16: Gmail sneller en stabiel opstarten

De **herstelde Android-build 0.6.16** is door de gebruiker geïnstalleerd en op **9 december 2026** op een Android-apparaat getest: de app start, Gmail-berichten verschijnen direct en hun inhoud opent correct. De verbetering haalt eerst de nieuwste INBOX-headers op en downloadt berichtinhoud pas op aanvraag. Er zit **geen Notities** in 0.6.16.

De native Android-opstartversie en de lokale Node-app zijn op elkaar afgestemd; de herstelde APK heeft buildcode **6019** en behoudt de oorspronkelijke releaseondertekening. Lees de [wijzigingsnotities](RELEASE-NOTES-0.6.16.md) en [teststatus](TESTSTATUS-0.6.16.md).

**GitHub-downloadstatus:** deze herstelde APK is nog niet als openbare releasebijlage toegevoegd. Totdat de werkende APK op GitHub staat, blijft **0.6.15 de laatste officiële versie voor de automatische updater**. Installeer geen oude 0.6.16-bouw: die kon vastlopen tijdens het opstarten.

## Ontwikkelversie 0.6.17: Notities en Gmail-headers eerst

**0.6.17 is gebouwd als kandidaat, maar is nog geen openbare GitHub-release.** De laatste officiële versie voor de automatische updater blijft **0.6.15**, totdat het Android-pakket als geverifieerde releasebijlage is geüpload. De ondertekende APK is lokaal beschikbaar, maar een GitHub-release zonder APK zou een onvolledige update aanbieden.

De nieuwe versie bevat een vierde onderdeel **Notities**: tekst, checklists, labels, kleuren, pinnen, archief, prullenbak, mediabijlagen en import vanuit Google Keep via een Takeout-ZIP. Notities worden lokaal in het versleutelde profiel opgeslagen; synchronisatie tussen apparaten is nog niet aanwezig.

De Gmail-verwerking is voorbereid op **headers eerst**: de nieuwste INBOX-headers worden eerder opgeslagen en getoond, terwijl de inhoud en bijlagen op aanvraag worden opgehaald. Hiermee wordt de zware eerste synchronisatie ontlast; echte Gmail-synchronisatie op een Android-toestel moet nog worden getest.

Lees de [wijzigingsnotities 0.6.17](RELEASE-NOTES-0.6.17.md) en de [teststatus 0.6.17](TESTSTATUS-0.6.17.md).

## Versie 0.6.15: minder lege ruimte onder het mobiele menu

Op Android 10 en nieuwer corrigeert deze uitgave dubbele systeemruimte onder de iconen voor **Mail**, **Agenda** en **Instellingen**. Daardoor krijgen mail en agenda meer hoogte. De bestaande tikvlakken, actieve markering en weergavevoorkeuren blijven behouden. De normale HTML-menubalk is zonder afzonderlijke systeemruimte 49 CSS-pixels hoog met 44-pixelknoppen; bij **Ruim** is dat 57 met 52-pixelknoppen.

De native afhandeling verschilt per Android-versie. Op Android 11 en nieuwer worden reeds afgehandelde systeembalk- en uitsparingsinsets als nul doorgegeven, terwijl de toetsenbordinsets intact blijven. Android 10 behoudt zijn native opvulling en geeft de resterende ruimte door voor het kleinere binnenvlak. Android 8 en 9 houden hun bestaande gedrag. De Windows- en Linux-bediening in de browser blijft gelijk. Zie de [wijzigingsnotities](RELEASE-NOTES-0.6.15.md) en [teststatus](TESTSTATUS-0.6.15.md).

## Sinds 0.6.14: agenda’s herkennen, tonen en verbergen

Open **Agenda’s** boven het agendaoverzicht. Het menu toont de lokale agenda en de geselecteerde Google-agenda’s van het actieve mailaccount. Met de vinkjes toon of verberg je hun afspraken afzonderlijk; **Alles tonen** maakt ze weer allemaal zichtbaar.

Kleuren en bronlabels komen terug in afspraken en hun detailvenster. Bij Google-agenda’s met dezelfde naam staat ook de agenda-ID. **Alleen lezen** maakt beperkte schrijfrechten zichtbaar. De keuze blijft per mailaccount in je profiel bewaard, ook offline en bij profielexport en -import. De demo bewaart haar keuzes per voorbeeldaccount in die browser.

Verbergen wijzigt alleen het overzicht. Google-agendaselectie, koppeling en synchronisatie blijven intact. Gebruik **Google-agenda’s kiezen** om de synchronisatiekeuze te beheren. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.14.md) en [Agenda en ICS](CALENDAR.md).

### Google-reparatie uit 0.6.13 blijft behouden

De Android-app verwerkt het teruggestuurde Google-resultaat voordat zij bepaalt of de aanmelding is afgebroken. Specifieke Google-fouten blijven daardoor zichtbaar. De onjuiste melding **Opslaan geannuleerd** bij Google-accountselectie is verholpen. Bij een configuratiefout opent de uitleg met de Android-registratiegegevens; de veilige numerieke Google-status helpt bij verdere diagnose.

Een oud Google-venster kan na het sluiten van een appscherm geen nieuwe aanmeldpoging afronden. De datumvolgorde en inklapbare mapsecties uit 0.6.12 blijven behouden.

De appbeheerder moet de Android-client eenmalig in Google Cloud registreren. Deze reparatie bevestigt geen live Google-aanmelding op een Chromebook. Volg [Google Agenda instellen](GOOGLE-AGENDA.md).

### Eerdere interfaceverbeteringen

**Account toevoegen** en **Volgorde wijzigen** staan als twee icoonknoppen rechts naast **Jouw accounts**. Houd de muis boven een icoon om de knopnaam te zien. De losse knoppen onder de accountlijst vervallen.

**Instellingen** krijgt een klassiek, symmetrisch tandwiel. De boven- en onderbalk gebruiken hetzelfde herkenbare icoon.

In een al geïnstalleerde PWA, standalone-weergave of native app wordt **App installeren** verborgen. De afzonderlijke update-indicator blijft beschikbaar wanneer een nieuwe versie is gevonden.

De actieknoppen rechtsboven behouden hun vaste positie wanneer je wisselt tussen Mail en Agenda.

### Agenda over de beschikbare schermhoogte

De agenda gebruikt de volledige beschikbare hoogte tussen de bovenbalk en de vaste navigatie, op desktop, ChromeOS en mobiel. Langere inhoud scrolt binnen de agenda.

### Onderbalk en actieknoppen

Het vaste menu onderaan toont kleinere iconen voor **Mail**, **Agenda** en **Instellingen**, zonder zichtbare benamingen. De envelop opent Mail, de kalender Agenda en het tandwiel Instellingen. Het actieve onderdeel heeft een subtiele markering. De knoppen houden bruikbare tikvlakken, toegankelijke namen en passend contrast.

Houd de muis boven een knop om de naam als gewone browsertooltip te zien. Dit geldt ook voor knoppen die later in de interface verschijnen of veranderen. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.14.md).

Op desktop en ChromeOS heeft de knoppenbalk bij een geopend bericht consistente icoon- en knopafmetingen en voldoende ruimte binnen de balk. De actieknoppen passen binnen de onderrand. De navigatie onderaan de zijbalk is uitgelijnd met de berichtenteller onder de berichtenlijst.

### Weergave naar eigen voorkeur

Via **Instellingen → Weergave** kies je **Compact**, **Normaal** of **Extra leesbaar**, of pas je witruimte, apptekstgrootte, thema, accentkleur, contrast en beweging zelf aan. Automatische witruimte is compact op een telefoon en normaal op een groter scherm. De apptekstgrootte staat los van de tekst in geopende mail. Je keuzes worden in het profiel bewaard en gaan mee bij profieloverdracht.

### Updatecontrole vanaf 0.6.9

Vanaf 0.6.9 controleert de app op Windows en Android bij openen en terugkeren opnieuw op updates als **Automatisch controleren** aanstaat. De gewone termijn van zes uur blokkeert die controle niet meer. Minimaal één minuut tussen pogingen, een serverwachttijd en offline/lokale modus blijven gelden. Het update-icoon in de hoofdbalk opent de update-informatie; bij een beschikbare versie verschijnt ook een markering bij **Instellingen**. Een gevonden update blijft beschikbaar als een volgende controle tijdelijk mislukt. Downloaden en installeren beginnen na je eigen keuze.

**Gebruik je nog 0.6.8? Klik één keer zelf op Instellingen → Updates → Controleren op updates om de nieuwste gepubliceerde versie op te halen.** Vanuit 0.6.9 werkt de automatische controle bij openen en terugkeren al. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.14.md).

### Windows: herstel bij de oudere overdrachtsmelding

De reparatie van de Windows-updateoverdracht uit 0.6.7 is opgenomen. De launcher blijft draaien totdat de helper de herkomst heeft gecontroleerd en gereed heeft bevestigd. Daarna sluit de launcher af; de helper wacht op het afsluiten en controleert de installer vóór installatie. Ook de aangescherpte mapvergrendeling uit 0.6.7 is opgenomen.

**Krijg je op een oudere installatie “de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app”? Installeer 0.6.15 één keer handmatig.** Download `Webshade-Mail-Setup-0.6.15-x64.exe`, bewaar je werk, pauzeer alle accounts en wacht op de bevestiging. Sluit een nog draaiende app af via **Instellingen → Offline & verhuizen → Lokale app afsluiten** en installeer over de bestaande installatie voor dezelfde Windows-gebruiker. Je accounts en opgeslagen mail staan buiten de programmamap en worden opnieuw gebruikt.

De helper komt uit de **huidige geïnstalleerde launcher**. Alleen de nieuwe installer downloaden via de oude app vervangt die helper nog niet. Na de handmatige installatie gebruiken volgende updates de vernieuwde launcher en helper. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

## Installatiebestanden

Versie **0.6.15 is op 9 december 2026 om 20:50 uur Nederlandse tijd (CET) gepubliceerd** als [reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.15). GitHub biedt deze versie als nieuwste release aan. Alle zeven publieke bestanden komen qua naam, grootte en SHA-256 overeen met de gecontroleerde pakketten uit broncommit `2930d5cd32233bdb8997af404ed3262f85f0e16d`. De APK heeft dezelfde ondertekening als 0.6.14. Zie de [teststatus](TESTSTATUS-0.6.15.md).

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.15-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/Webshade-Mail-Setup-0.6.15-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.15-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/Webshade-Mail-0.6.15-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.15.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/Webshade-Mail-ChromeOS-0.6.15.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.15.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/webshade-mail-0.6.15.zip) | [Lokale installatie](INSTALLATIE.md) |

Bij de downloads horen [Webshade-Mail-0.6.15-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/Webshade-Mail-0.6.15-LEES-MIJ.txt) en [Webshade-Mail-ChromeOS-0.6.15-LEES-MIJ.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/Webshade-Mail-ChromeOS-0.6.15-LEES-MIJ.txt).

[SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.15/SHA256SUMS.txt) bevat de controlecodes van de releasebestanden.

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de vier pakketten hierboven. De Windows-installer heeft geen uitgeverscertificaat. De bevestigde informatie over ondertekening en pakketcontrole staat in de [teststatus](TESTSTATUS-0.6.15.md).

## Bijwerken met behoud van je profiel

**Windows:** open **Instellingen → Updates → Controleren op updates**, kies **Update downloaden** en daarna **Bijwerken en opnieuw starten**. Bij de overdrachtsmelding installeer je 0.6.15 één keer handmatig over de via **Lokale app afsluiten** gestopte bestaande installatie. Gebruik dezelfde Windows-gebruiker; de gegevensmap staat buiten de programmamap. De updater is aanwezig vanaf installer 0.5.0; Windows 0.4.0 heeft altijd een handmatige overstap nodig. Een eerdere handmatige broninstallatie gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie) bij de overstap naar de installer.

**Android/Chromebook met APK:** open **Instellingen → Updates → Controleren op updates** en download de update, of installeer de nieuwe APK over de bestaande app. Android vraagt installatiebevestiging. Verwijder de bestaande app of haar gegevens niet voor een normale update. Pakketidentiteit en ondertekeningssleutel moeten overeenkomen.

**Chromebook/Linux en handmatige Node-installaties:** maak een profiel-export, pauzeer de synchronisatie en sluit de lokale app af. Voeg de nieuwe programmabestanden samen met de bestaande map; behoud `.env`, `.webshade-profile.json` en alle profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

Bewaar open afspraken en concepten en laat lopende mail- en agenda-acties afronden. Gebruik een internetverbinding en zet **Synchronisatie pauzeren (lokale modus)** uit om op updates te controleren. De ingebouwde updater haalt hogere gepubliceerde reguliere releases op. Automatisch controleren betekent geen automatisch downloaden of installeren. De Linux-route werkt handmatig bij. Zie [Updates via GitHub](UPDATES.md).

## Chromebook: twee installatieroutes

De **APK** bevat haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. Het installeren van een losse APK hangt af van Android-ondersteuning en het beleid op het apparaat. De app staat niet in de Play Store; de officiële ADB-route gebruikt Linuxinstellingen. Zie [Android en Chromebook](ANDROID-APK.md).

Het **Chromebook/Linux-ZIP** draait in de Linux-omgeving en wordt in Chrome bediend. Je installeert Node.js 24+ en de serveronderdelen eenmalig zelf. Een snelkoppeling naar de online demo is geen lokale mailinstallatie.

## Profiel, agenda en Google-inrichting

Voor offline gebruik en het verhuizen van een bestaand profiel volg je [Profiel en offline mail](PROFIEL-EN-OFFLINE.md). De kalenderbediening staat in [Agenda en ICS](CALENDAR.md).

Google Agenda vereist een centrale registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Een Gmail-appwachtwoord regelt deze koppeling niet. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

## Teststatus van 0.6.15

De algemene broncontrole omvatte 96 JavaScript-bestanden, HTML-verwijzingen en het appmanifest. De Android-opstart- en bridgetestsets tellen **23 geslaagde tests, 2 overgeslagen tests en 0 mislukkingen**; de twee Unix-socketintegraties worden niet door deze uitvoeromgeving ondersteund. Browsercontrole op 320, 360 en 412 pixels breed bevestigt de menubalkafmetingen, aansluiting op de vensterrand en het wisselen tussen Mail en Agenda. De native insetcode is afzonderlijk gereviewd tegen de officiële Android-documentatie.

De Android-APK bevat 3.090 gecontroleerde programma- en afhankelijkheidsbestanden, versiecode 6015 en dezelfde geldige ondertekening als de vorige uitgave. De Windows-payload telt 3.158 gecontroleerde bestanden. De twee ZIP-pakketten bevatten 256 bytegelijke bronbestanden; het Chromebook-pakket voegt zijn uitgewerkte installatiehandleiding toe. De Sites-demo is bijgewerkt naar versie 28.

Na publicatie zijn **14 Windows-/Android-updatercontroles en 4 cache-/opstartcontroles geslaagd** met de echte opgeslagen GitHub-metadata. De updater uit 0.6.14 kiest de juiste 0.6.15-APK of -EXE; een gesimuleerde installatie op 0.6.15 is up-to-date. Dit was een lokale herhaling: daarbij zijn geen pakketten gedownload of geïnstalleerd en is geen native app gestart. De updatercode zelf is ongewijzigd.

Dit is geen fysieke installatie- of volledige updateronde. De native toetsenbord-, gebaren- en rotatiebediening is niet op een fysiek apparaat of emulator uitgevoerd. De browsermetingen en pakketcontroles vervangen die validatie niet. Lees de [volledige teststatus](TESTSTATUS-0.6.15.md).

## Historische controle van 0.6.14

Voor 0.6.14 zijn **113 geautomatiseerde tests geslaagd**: 36 voor de agenda-interface, 18 voor agenda-indeling en weergave, en 59 voor profielvoorkeuren en lijstnavigatie. Ook zijn 96 JavaScript-bestanden, de HTML-verwijzingen, het appmanifest en twee CSS-bestanden gecontroleerd. De browsercontrole met voorbeeldgegevens omvat 320, 360 en 1040 pixels breed, offline tonen/verbergen, bewaarde keuzes, bediening met toetsenbord en muis, en herkenbare bronnen. De Sites-demo is bijgewerkt naar versie 27.

De Windows-installer en Android-APK zijn op versie, inhoud en integriteit gecontroleerd. De bron- en Chromebook/Linux-ZIP bevatten dezelfde 254 bronbestanden; het Chromebook-pakket bevat daarnaast de uitgewerkte installatiehandleiding. De [teststatus](TESTSTATUS-0.6.14.md) beschrijft de precieze pakketcontroles en de afzonderlijke publieke release-/updatecontrole.

Na publicatie zijn **14 updatercontroles en 4 cache-/opstartcontroles geslaagd** met de echte opgeslagen GitHub-metadata. De updatercode uit 0.6.13 en 0.6.14 herkent de nieuwe release en kiest het juiste Windows- of Android-bestand. Dit was een lokale herhaling met gesimuleerde klok en installatieversies: er is tijdens die controle niets van GitHub gedownload, niets geïnstalleerd en geen native app gestart. De bestaande updatercode is ongewijzigd; dit bevestigt de behouden compatibiliteit.

Er is geen fysieke installatie- of volledige updateronde van 0.6.14 op Windows, Android of Chromebook bevestigd. De echte Google Cloud-registratie, Google-toestemming en live synchronisatie zijn niet getest. Historische [resultaten van 0.6.13](TESTSTATUS-0.6.13.md) en [0.6.12](TESTSTATUS-0.6.12.md) blijven bij die eerdere versies horen.

### Historische publicatiecontrole van 0.6.14

Versie **0.6.14 is op 9 december 2026 om 19:35 uur Nederlandse tijd (CET) gepubliceerd** als [reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.14). Bij de publicatiecontrole bood GitHub deze versie als nieuwste release aan. De pakketten zijn gebouwd vanuit dezelfde vastgezette bron. Alle zeven namen, bestandsgroottes en SHA-256-controlecodes in de publieke GitHub-metadata komen overeen met de gecontroleerde bestanden. Zie de [teststatus](TESTSTATUS-0.6.14.md). Je hebt geen GitHub-account nodig om te downloaden.

## Handleidingen

- [Wijzigingen in 0.6.15](RELEASE-NOTES-0.6.15.md)
- [Eerdere wijzigingen in 0.6.14](RELEASE-NOTES-0.6.14.md)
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
