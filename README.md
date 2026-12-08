# Webshade Mail

Een Nederlandstalige mailapp voor afzonderlijke Gmail- en IMAP-accounts. De lokale installatie bewaart berichten, bijlagen, concepten, handtekeningen en voorkeuren op je eigen apparaat. De online demo gebruikt uitsluitend fictieve gegevens.

Deze openbare repository bevat installatiebestanden, versie-informatie en handleidingen. Je hebt geen GitHub-account nodig om te downloaden of updates te controleren.

## Download versie 0.5.2

Open de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/latest) en kies bij **Assets** het juiste bestand:

| Je apparaat | Bestand |
| --- | --- |
| Windows 10/11 met 64-bits Intel/AMD-processor | **Webshade-Mail-Setup-0.5.2-x64.exe** |
| Android of geschikte Chromebook met Android-ondersteuning | **Webshade-Mail-0.5.2-Android.apk** |
| Chromebook met Linux-ontwikkelomgeving | **Webshade-Mail-ChromeOS-0.5.2.zip** |

De Windows-installer en Android-APK leveren het lokale mailprogramma mee. De Linux-route vraagt eenmalig een eigen Node.js-installatie. De automatisch door GitHub getoonde **Source code**-archieven van deze release-repository zijn geen vervanging voor de installatiebestanden.

### Android op een Chromebook

**Android 0.5.2 blijft een bèta-uitgave van de zelfstandige Android-app.** De geïnstalleerde app heeft tijdens gebruik geen aparte Linux-omgeving of Node-installatie nodig. **Installeren van een losse APK blijft afhankelijk van ChromeOS.** Play Store-/Android-ondersteuning betekent niet dat iedere gedownloade APK direct geopend kan worden. Deze app is niet in de Play Store gepubliceerd. ChromeOS kan extra toestemming, ADB of ontwikkelaarsmodus vereisen; de officiële ADB-route gebruikt Linuxinstellingen. Lees daarom eerst [Android en Chromebook installeren](ANDROID-APK.md). De [Linux-installatie](CHROMEBOOK-INSTALLATIE.md) blijft als alternatief beschikbaar.

## Android-opstartpatch 0.5.4 als testuitgave

Een nieuw 0.5.3-diagnoseverslag uit een **Android-omgeving met API 37 en ARM64** toont een geslaagde Node-versiecontrole, gevolgd door een snelle exitcode 0 zonder bootstrapfase. Lokaal is met hetzelfde 0.5.3-startscript een codefout gereproduceerd: een padalias naar hetzelfde bestand kon de controle voor rechtstreeks starten overslaan. De **0.5.4-prerelease** corrigeert die herkenning; lokale regressietests bevestigen de oplossing voor padaliases. De APK-bouw en signatuurcontrole zijn geslaagd. Dat deze fout het apparaatverslag verklaart en de APK daar laat openen, moet nog worden bevestigd.

De reguliere downloads hierboven blijven **0.5.2**. Gebruik voor deze afzonderlijke Android-test uitsluitend de ondertekende **Webshade-Mail-0.5.4-Android.apk** zodra die is gepubliceerd. Installeer over de bestaande app met behoud van profiel; verwijder de app niet en wis de appopslag niet. Een nieuwe Linux-Node-installatie is niet nodig. Zie de [testinstructies](ANDROID-TEST-0.5.4.md), [0.5.4-release notes](RELEASE-NOTES-0.5.4.md) en de [historische diagnose-uitgave 0.5.3](RELEASE-NOTES-0.5.3.md).

## Wat is nieuw?

**Patch 0.5.2** verlengt de maximale Android-opstartwachttijd van 45 naar 180 seconden. In een trage software-emulator bereikten de geïnstalleerde runtime en productieafhankelijkheden onder de identiteit van de app na ongeveer 73 seconden de gereedstatus. De eerdere grens onderbrak die start. De app gaat verder zodra het lokale programma gereed is. Alle onderstaande functies van 0.5.1 blijven beschikbaar.

- Alle Gmail- en IMAP-accounts worden op de achtergrond gesynchroniseerd, met alle beschikbare selecteerbare mappen, berichtinhoud en bijlagen. Na een geslaagde ronde volgt normaal ongeveer iedere vijf minuten een controle terwijl de app draait. Al bewaarde inhoud wordt hergebruikt.
- Eerder geladen inboxen en mappen verschijnen meteen bij terugschakelen en verversen daarna op de achtergrond.
- Je kunt meerdere geladen berichten selecteren en samen archiveren, naar de prullenbak verplaatsen, gelezen/ongelezen maken of sterren wijzigen. Meer laden selecteert nieuwe regels niet automatisch.
- Externe afbeeldingen kun je per bericht toestaan met **Afbeeldingen tonen** of automatisch tonen via **Instellingen → Leesbaarheid & typen**. De voorkeur gaat mee in je profiel. Ze blijven geblokkeerd in de lokale mailstand.
- Voorlezen gebruikt een kleine luidsprekerknop. Nederlandse lokale stemmen en een geïnstalleerd Nederlands stempakket zijn nodig; Android gebruikt zijn native spraakmotor.
- Profielen blijven verplaatsbaar via één beveiligd **.wmprofile**-bestand. Android schrijft exports rechtstreeks via de bestandskiezer, zonder de 256 MiB-grens van de gewone browserdownloadfallback.

Bekijk de [volledige wijzigingen in 0.5.2](RELEASE-NOTES-0.5.2.md).

## Offline gebruiken en bijwerken

Open **Instellingen → Offline & verhuizen** om de voortgang per account te controleren. Wacht vóór offline gebruik op een volledige lokale kopie. Een gedeeltelijke kopie bevat nog niet alle onderdelen; onder meer te grote berichten, providerfouten of onvoldoende opslagruimte kunnen dat veroorzaken. De app synchroniseert alleen zolang het lokale programma draait. Verzenden en wijzigingen op de mailserver vereisen verbinding.

Gebruik vóór exporteren, importeren of bijwerken **Alle accounts pauzeren** en wacht op de bevestiging. Rond verzendingen en meervoudige berichtacties af.

De Windows-app heeft sinds 0.5.0 een updater; Android ondersteunt die vanaf 0.5.1. Open **Instellingen → Updates**. Automatisch controleren gebeurt ongeveer iedere zes uur bij verbinding. Je kiest zelf wanneer je downloadt en installeert. Android vraagt daarnaast bevestiging via het systeemvenster. Een normale update behoudt je profiel. Windows 0.4.0 vraagt eenmalig de nieuwe installer; de handmatige Linux-route vervangt programmabestanden handmatig.

## Handleidingen

- [Windows installeren](WINDOWS-INSTALLER.md)
- [Android en Chromebook installeren](ANDROID-APK.md)
- [Chromebook met Linux installeren](CHROMEBOOK-INSTALLATIE.md)
- [Algemene en handmatige installatie](INSTALLATIE.md)
- [Windows met de terminal](WINDOWS-TESTEN.md)
- [Profiel, offline mail en verhuizen](PROFIEL-EN-OFFLINE.md)
- [Updates via GitHub](UPDATES.md)
- [Voorlezen](VOORLEZEN.md)
- [Nederlandse typehulp](TYPHULP.md)
- [Google-aanmelding instellen](GOOGLE-OAUTH.md)

## Teststatus en grenzen

**Android-teststatus voor 0.5.2:** naast de hierboven beschreven runtime-start zijn TLS 1.2/1.3, vertrouwde certificaatautoriteiten (CA) en hostnaamcontrole in de emulator gecontroleerd. Een volledige test van de APK-interface en een test op een echte Chromebook zijn nog niet bevestigd. De Android-APK blijft daarom een bèta-uitgave.

Broncontroles en geautomatiseerde tests controleren de programmatuur. Een volledige native installatie- en updateronde, echte mailaccounts, lokale stemmen en bestandskeuze moeten afzonderlijk op het doelapparaat worden bevestigd. De Windows-installer heeft momenteel geen uitgeverscertificaat; Android/ChromeOS kan installatie door apparaatbeleid beperken.

De complete inkomende berichtbron mag maximaal 35 MiB zijn. Bij schrijven/verzenden mogen bijlagen samen maximaal 20 MiB per bericht zijn; appconcepten hebben gezamenlijk een grens van 100 MiB. Een lokale Nederlandse stem moet op het apparaat aanwezig zijn. Er is geen automatische verzend- of offline actiewachtrij.

Geef een andere persoon alleen het oorspronkelijke installatiebestand. Die maakt een eigen profiel. Deel voor een nieuwe gebruiker geen eigen profielmap, wachtwoorden of persoonlijke profiel-export.
