# Webshade Mail als zelfstandige Android-app

De Androidvariant bevat het lokale mailprogramma, Node.js, de serveronderdelen en de Nederlandse woordenlijst in één APK. Je hoeft voor het **draaien van deze app** geen Linux-omgeving, Termux, Node of npm te installeren. De app start haar lokale mailprogramma zelf en toont de bediening in een eigen venster.

Het installatiebestand heet **Webshade-Mail-0.6.2-Android.apk**. Gebruik uitsluitend een ondertekend APK-bestand dat als Androidversie is gepubliceerd bij [Webshade Mail Releases](https://github.com/webshadenl/webshade-mail-releases/releases). Een bestand met `-debug` in de naam is voor ontwikkeling en tests. De teststatus staat bij de release; een geslaagde build is op zichzelf geen bevestiging dat ieder Chromebookmodel is getest.

**Versie 0.6.2 maakt de agenda compacter op een telefoon.** De kop, periodebediening, uurvakken en dagkolommen nemen minder ruimte in. Maand toont compacte datumvakken met een badge voor het aantal afspraken. De vier weergaven Dag, Week, Werkweek en Maand blijven beschikbaar, evenals grotere tekst en hoog contrast. Tijdroosters plaatsen afspraken op begintijd en duur; overlap staat naast elkaar en hele dagen staan apart bovenaan. Ook op mobiel blijft de gekozen kalenderindeling behouden. De weergave wordt per account in je profiel bewaard. ICS-import, overlapcontrole en accountvolgorde blijven beschikbaar. De gedeelde mailbediening, het rustige opstartscherm en de eerdere Android-opstartreparatie blijven aanwezig. Google Agenda gebruikt de officiële Android-toestemming via Google Play-services en vereist eerst registratie van de app in Google Cloud; zie [Google Agenda instellen](GOOGLE-AGENDA.md). De APK staat niet in de Play Store. Een fysieke Android- of Chromebook-installatie- en updateronde van 0.6.2 is niet uitgevoerd. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.2.md) en [teststatus](TESTSTATUS-0.6.2.md).

## Eerst het onderscheid: draaien en installeren

De APK bevat haar eigen runtime. **Dat maakt het installeren van een losse APK op iedere Chromebook nog niet mogelijk.** ChromeOS bepaalt of Android-apps worden ondersteund en welke installatiebronnen zijn toegestaan.

| Apparaat of route | Wat je moet weten |
| --- | --- |
| Android-telefoon of -tablet | Vereist Android 8.0 of nieuwer met een 64-bits ARM- of x86-omgeving. De gewone Android-installatie vraagt jouw toestemming. |
| Chromebook met Android-ondersteuning | De app kan als Android-app draaien, met een aanpasbaar venster, toetsenbord en muis. De installatie van een losse GitHub-APK hangt af van de toegestane installatieroute. |
| Chromebook zonder Android-ondersteuning | Dit APK-pakket kan daar niet draaien. |
| Beheerd school- of werkapparaat | De beheerder kan Android-apps of installatie buiten de beheerde winkel blokkeren. |
| Google Play | Een GitHub-download is geen publicatie in de Play Store. Er is pas een Play-installatie beschikbaar als de app daar afzonderlijk is gepubliceerd. |

Google beschrijft welke Chromebooks Android-apps kunnen gebruiken in [Android-apps installeren en gebruiken](https://support.google.com/chromebook/answer/7021273?hl=nl). De officiële ontwikkelroute om een losse APK op ChromeOS te testen gebruikt ADB en vraagt in de beschreven standaardroute het aanzetten van Linux. De USB-route heeft andere beperkingen, waaronder ontwikkelaarsmodus. Zie [Google: Android-ontwikkelomgeving op Chromebook](https://developer.android.com/develop/devices/chromeos/learn/development-environment) en [ADB en Android-apps testen](https://developers.google.com/chromeos/app-development/develop/deploying-apps).

**Als je geen Linux of ontwikkelaarsinstellingen wilt gebruiken, is een toegestane Play Store- of beheerde distributieroute nodig.** Er is daarom geen algemene instructie “download de APK en dubbelklik” voor alle Chromebooks. Schakel niet alleen voor deze app op eigen initiatief ontwikkelaarsmodus in en zet het apparaat niet terug naar de fabrieksinstellingen; laat eerst de geschiktheid en installatieroute van jouw model beoordelen.

## Installeren op een Android-apparaat dat APK-installatie toestaat

1. Download het gepubliceerde **Webshade-Mail-0.6.2-Android.apk** van de releasepagina.
2. Open het bestand via de bestandsapp of de downloadmelding.
3. Als Android daarom vraagt, sta installatie vanuit die gekozen bron toe. Android toont vervolgens het installatievenster voor **Webshade Mail**.
4. Kies **Installeren**. Open de app daarna vanuit de appstarter.
5. Bij de eerste start pakt de app haar meegeleverde programmaonderdelen uit in de eigen privé-opslag. Dit is geen npm-installatie en vereist geen download van de runtime.

De architecturen **arm64-v8a** en **x86_64** zitten in dezelfde APK. Android kiest de passende runtime. Een 32-bits Android-omgeving wordt niet door dit pakket ondersteund.

## Het nieuwe opstartscherm

Na aantikken van het appicoon verschijnt het blauwe logo met **Webshade Mail**, **Je mail wordt geopend…** en een kleine laadring. Technische faseteksten, versieregels en diagnoseknoppen zijn van dit scherm verwijderd. De app bereidt de ingebouwde webweergave tegelijk met het lokale mailprogramma voor. Voorleesonderdelen worden pas voorbereid wanneer de voorleesfunctie erom vraagt.

De tekst volgt de Android-tekstgrootte. De weergave is ook bij grotere tekst te doorlopen en kan zo nodig scrollen. Als systeemanimaties zijn uitgeschakeld, wordt geen bewegende ring getoond. Bij een fout verschijnen een korte uitleg, **Opnieuw proberen** en **App sluiten**. Opnieuw proberen verwijdert je profiel niet.

Android hergebruikt bij een volgende start een geslaagde controle van het meegeleverde programma zolang de installatie en runtime ongewijzigd zijn. Na een update wordt opnieuw gecontroleerd. De app bewaart ook alvast voorbereide programmacode in een tijdelijke privécache. Deze caches staan los van je mailprofiel; ontbreken ze of kunnen ze niet worden gebruikt, dan blijft starten mogelijk.

De bediening verschijnt zodra de lokale app klaar is; het ophalen van nieuwe berichten kan daarna in de inbox nog doorgaan. Er is geen vaste minimumduur voor het laadscherm. De eerste start, het apparaat en de grootte van je lokale profiel kunnen extra tijd vragen. Er is geen opstarttijd op een fysieke telefoon of Chromebook gemeten.

## Eerste inrichting en accounts

Bij de eerste opening wordt de installatiecode door de app zelf doorgegeven aan de lokale pagina. Kies je naam en een **eigen appwachtwoord van minimaal 12 tekens**. Dit appwachtwoord opent Webshade Mail; de gegevens van je mailbox voeg je daarna per account toe.

Vink bij inrichting of inloggen **Aangemeld blijven op dit apparaat** aan als je dat op je eigen apparaat wilt. Standaard staat dit uit. De aanmelding blijft na sluiten en opnieuw openen behouden en vervalt na 30 dagen zonder gebruik. **Uitloggen** beëindigt haar. Een profielimport of gewiste appgegevens vraagt opnieuw inloggen; een profielexport neemt deze aanmelding niet mee.

Gmail en andere IMAP-accounts gebruiken dezelfde lokale mailkern als de Windowsvariant. Accounts houden hun eigen inbox, mappen, concepten en handtekeningen.

Voor een nieuwe Gmail-verbinding in deze APK is de **Google-appwachtwoordroute** bedoeld, wanneer je Google-account die toestaat. Google vraagt daarvoor tweestapsverificatie; bij sommige accounts is de optie niet beschikbaar. Gebruik geen gewoon Google-wachtwoord in het appwachtwoordveld. Zie [Google: appwachtwoorden gebruiken](https://support.google.com/accounts/answer/185833?hl=nl).

Een nieuwe Google OAuth-aanmelding in de ingebouwde Androidweergave is geen ondersteunde installatieroute. Google-aanmelden in een externe browser vraagt daarnaast een geschikte client- en terugkeerconfiguratie; de desktopinstructies met een `.env` zijn niet de Android-instructies. Een geïmporteerd profiel kan bestaande Google-toestemming bevatten, maar Google kan later opnieuw verbinden vereisen.

**Serverinstellingen zoeken** zoekt instellingen voor het e-maildomein. In een leeg of onaangepast formulier kunnen de gevonden waarden direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Controleer de gegevens; pas met **Verbinden en opslaan** wordt het account verbonden. Alleen het domein gaat naar configuratiebronnen; het zoeken verstuurt geen wachtwoord en meldt je niet aan. Niet iedere provider wordt herkend. Zelf servernamen, poorten, TLS-instellingen en aanmeldgegevens overnemen van de provider blijft mogelijk. Het toevoegen van een account controleert de verbinding en verstuurt geen testmail.

## Alle accounts lokaal bewaren

De app synchroniseert toegevoegde accounts automatisch op de achtergrond: beschikbare mappen, berichtregels, berichtinhoud en bijlagen. Ook accounts waarvan je de inbox niet opent, worden bijgewerkt. Geldige bestaande berichtinhoud en bijlagen worden hergebruikt.

Open **Instellingen → Offline & verhuizen** om de voortgang van ieder account te bekijken. Wacht bij de eerste grote synchronisatie op **Volledige lokale kopie bewaard** voordat je op de volledige offline kopie rekent. Er kan extra tijd en opslagruimte nodig zijn. Een gedeeltelijke kopie wordt als zodanig gemeld.

Je kunt een account pauzeren of hervatten. Met **Alle accounts pauzeren** laat je lopende netwerkstappen afronden en voorkom je dat er een nieuwe synchronisatie begint. Dat is nuttig voordat je een profiel exporteert, importeert of de app bijwerkt. Hervatten vraagt verbinding en wordt uitgeschakeld in de lokale mailmodus.

Na synchronisatie kun je **Alleen lokale mail gebruiken** inschakelen. Opgeslagen mail en bijlagen blijven dan leesbaar zonder internet, en je kunt concepten bewaren. Nieuwe mail ophalen en verzenden hebben internet nodig. Er is geen automatische verzendwachtrij; de app verstuurt niet later op eigen initiatief een opgeslagen concept.

### Wat gebeurt er als je de app sluit?

Het lokale programma hoort bij de Android-app. Er is geen permanente foregroundservice, opstarttaak of afzonderlijke Termux-app. Android mag werk op de achtergrond onderbreken. Houd de app geopend als je wilt controleren dat een grote eerste synchronisatie volledig afrondt.

Bij geforceerd stoppen eindigt ook het lokale programma. Bij opnieuw openen start de app de lokale onderdelen opnieuw en blijft het bewaarde profiel beschikbaar. Handmatig gepauzeerde synchronisatie wordt bij een nieuwe appstart opnieuw ingepland. Alleen opgeslagen mail is gegarandeerd beschikbaar wanneer je daarna offline bent.

## Bestanden openen, bijlagen bewaren en profielen verhuizen

De app gebruikt de **Android-bestandskiezer** voor het toevoegen van bijlagen, het kiezen van een `.wmprofile`-bestand en het opslaan van exports of downloads. Je kiest zelf de locatie. De app krijgt geen algemene toegang tot al je bestanden.

Een profielexport wordt tijdens het downloaden rechtstreeks naar het gekozen bestand geschreven. Het volledige profiel hoeft daarvoor niet eerst in het geheugen te passen. Wacht op de bevestiging dat het bestand is opgeslagen. Bij annuleren of een schrijffout probeert de app het onvoltooide uitvoerbestand te verwijderen.

Gebruik **Profiel exporteren** voor een beveiligd `.wmprofile`-bestand en bewaar de backupwachtzin apart. De export bevat accounts, handtekeningen, concepten, bewaarde voorkeuren, persoonlijke woorden en daadwerkelijk lokaal opgeslagen berichten en bijlagen. Een nog niet gesynchroniseerde mailbox wordt door exporteren niet alsnog volledig opgehaald.

Je kunt zo'n profiel op een andere Webshade Mail-installatie importeren, ook bij een overstap tussen Android en Windows. Na import herstart de lokale app met het gekozen profiel. Log daarna in met het appwachtwoord uit het geïmporteerde profiel.

Het profiel staat in de privé-opslag van de Android-app, apart van de uitgepakte programmabestanden. Een normale update behoudt het profiel. **De app verwijderen of Androids optie “Opslag wissen” gebruiken verwijdert ook die privé-opslag.** Maak daarom vooraf een export die buiten de app is opgeslagen. De app schakelt automatische Android-back-ups van deze mailgegevens uit; beheer je reservekopieën via de exportfunctie.

## Voorlezen en leesbaarheid

Tekstgrootte, contrast en Nederlandse typehulp blijven beschikbaar. Voorlezen gebruikt de Android-spraakvoorziening met een **lokale Nederlandse stem**. Netwerkstemmen worden niet aangeboden, zodat mailtekst niet voor het voorlezen naar een externe spraakdienst hoeft te worden gestuurd.

Als er geen geschikte lokale Nederlandse stem aanwezig is, installeer je die via de spraakinstellingen van het apparaat. Welke stemmen beschikbaar zijn, hangt af van de aanwezige spraakengine. De app doet niet alsof een ontbrekende stem al beschikbaar is.

Het venster kan op een Chromebook van formaat veranderen. De interface ondersteunt toetsenbord en muis; de bestandskiezer en eventuele installatievragen blijven de Android-systeemvensters.

## App-updates

**Instellingen → Updates** controleert de openbare Webshade Mail-releasebestemming. De app kiest het Android-APK-bestand en controleert downloadgrootte en SHA256. Daarna controleert Androidcode ook de pakketnaam, het hogere versienummer en de ondertekening tegenover de al geïnstalleerde app.

Je kiest zelf of je wilt downloaden en bijwerken. Voor een update pauzeert en sluit de lokale mailkern eerst netjes af. Vervolgens verschijnt **Androids installatievenster**. De installatie vraagt jouw toestemming; er is geen stille installatie en geen omzeiling van apparaatbeleid. Als je installatie annuleert of Android die weigert, kun je de bestaande app opnieuw gebruiken.

Een APK met een andere ondertekeningssleutel kan de bestaande installatie niet als gewone update vervangen. Verwijder de app niet om zo'n melding weg te krijgen: exporteer eerst je profiel en controleer de herkomst van het bestand.

## Voor bouwers en beheerders

De bron voor de native app staat onder `packaging/android`. De app gebruikt:

- Android API 26 als minimum en API 36 als compile- en targetniveau;
- Android Gradle Plugin 8.11.1 met Gradle 8.13;
- Java 17-broncode;
- een gepinde Node-runtime met alle vereiste bibliotheken voor ARM64 en x86-64;
- het bestaande lokale mailprogramma en productieafhankelijkheden als ondertekend APK-assetpakket.

De compatibiliteit van AGP, Gradle en API 36 staat in [de officiële AGP-release-informatie](https://developer.android.com/build/releases/agp-8-11-0-release-notes). De herkomst, integriteitscontroles en licenties van de runtime staan in [RUNTIME.md](ANDROID-RUNTIME.md).

Voor een testbuild, met een geïnstalleerde Android SDK en Gradle:

```bash
python3 scripts/prepare-android-runtime.py
python3 scripts/build-android.py --debug --sdk /pad/naar/android-sdk --gradle /pad/naar/gradle
```

Voor een releasebuild laat je `--debug` weg en stel je deze omgevingsvariabelen in:

```text
WEBSHADE_ANDROID_KEYSTORE
WEBSHADE_ANDROID_KEY_ALIAS
WEBSHADE_ANDROID_STORE_PASSWORD
WEBSHADE_ANDROID_KEY_PASSWORD
```

Bewaar de blijvende ondertekeningssleutel buiten de bronrepository en maak een beveiligde reservekopie. Dezelfde sleutel is nodig om toekomstige APK-updates te laten aansluiten op bestaande installaties. De build neemt deze sleutel niet op in het APK of het programma-assetpakket.

De gewone build installeert productieafhankelijkheden met `npm ci --omit=dev --ignore-scripts`. Met `--node-modules` kan een al gecontroleerde productie-installatie worden gebruikt. `--prepare-only` maakt uitsluitend het programma-assetpakket. Uitvoer staat onder `release/android` met een afzonderlijk SHA256-bestand.

De uitvoerbare Node-code staat uitsluitend in Androids eigen `nativeLibraryDir`; programma- en mailbestanden staan in gescheiden privémappen. De WebView heeft geen algemene JavaScriptinterface die aan e-mailframes beschikbaar wordt gesteld. Native bestandsacties en voorlezen gebruiken een berichtpoort die uitsluitend aan de hoofdpagina van de exacte lokale origin wordt overgedragen. Externe links worden na een keuze in een externe app geopend. Berichten blijven in de bestaande beperkte iframeweergave; externe afbeeldingen worden alleen na de expliciete keuze in de mailinterface toegestaan.
