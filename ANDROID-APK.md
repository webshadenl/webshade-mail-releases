# Webshade Mail als zelfstandige Android-app

De Androidvariant bevat het lokale mailprogramma, Node.js, de serveronderdelen en de Nederlandse woordenlijst in één APK. Je hoeft voor het **draaien van deze app** geen Linux-omgeving, Termux, Node of npm te installeren. De app start haar lokale mailprogramma zelf en toont de bediening in een eigen venster.

Download de ondertekende APK [Webshade-Mail-0.7.1-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-Android.apk) van de [releasepagina voor 0.7.1](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.7.1). Vergelijk de SHA-256 met de regel voor de APK in [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/SHA256SUMS.txt). Stop bij een afwijking. Gebruik bij een [nieuwere reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/latest) de bestandsnaam en controlesom van die versie. Een bestand met `-debug` in de naam is voor ontwikkeling en tests.

- [Installeren op een Android-telefoon of -tablet](#installeren-op-een-android-apparaat-dat-apk-installatie-toestaat)
- [Installeren op een Chromebook via Linux en ADB](#installeren-op-een-chromebook-via-linux-en-adb)
- [Een bestaande app bijwerken](#app-updates) · [Android-build en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212034272)

**Bijwerken vanaf 0.7.0** — De APK van 0.7.1 gebruikt hetzelfde ondertekeningscertificaat. Installeer over de bestaande app. Verwijder de app niet en wis de opslag niet, want daarmee kun je het lokale profiel verliezen. Maak waar mogelijk eerst een versleutelde export buiten de app.

## Vereisten per apparaat

De APK is niet via de Play Store verkrijgbaar. **Je kunt een losse APK alleen installeren als je Chromebook dat toestaat.** ChromeOS bepaalt of Android-apps worden ondersteund en welke installatiebronnen zijn toegestaan.

| Apparaat of route | Wat je moet weten |
| --- | --- |
| Android-telefoon of -tablet | Vereist Android 8.0 of nieuwer met een 64-bits ARM- of x86-omgeving. De gewone Android-installatie vraagt jouw toestemming. |
| Chromebook met Android-ondersteuning | De app kan als Android-app draaien, met een aanpasbaar venster, toetsenbord en muis. De installatie van een losse GitHub-APK hangt af van de toegestane installatieroute. |
| Chromebook zonder Android-ondersteuning | Dit APK-pakket kan daar niet draaien. |
| Beheerd school- of werkapparaat | De beheerder kan Android-apps of installatie buiten de beheerde winkel blokkeren. |
| Google Play | Een GitHub-download is geen publicatie in de Play Store. Er is pas een Play-installatie beschikbaar als de app daar afzonderlijk is gepubliceerd. |

Google beschrijft Android-ondersteuning in [Android-apps installeren en gebruiken](https://support.google.com/chromebook/answer/7021273?hl=nl). De route hieronder volgt de officiële Google-handleidingen [Android-ontwikkelomgeving op Chromebook](https://developer.android.com/develop/devices/chromeos/learn/development-environment) en [ADB en Android-apps testen](https://developers.google.com/chromeos/app-development/develop/deploying-apps). Er is geen algemene instructie “download en dubbelklik” die op iedere Chromebook werkt.

## Installeren op een Chromebook via Linux en ADB

Gebruik deze route alleen als je Chromebook Android-apps ondersteunt en de opties **Linux** en **ADB-foutopsporing** beschikbaar zijn. Linux dient hier als installatiehulpmiddel; Webshade Mail gebruikt tijdens het draaien haar eigen meegeleverde runtime. Voor deze route hoef je ChromeOS niet in ontwikkelaarsmodus te zetten.

1. Download [Webshade-Mail-0.7.1-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-Android.apk) van de officiële releasepagina.
2. Open ChromeOS **Instellingen** en zoek op **Linux**. Kies **Instellen** bij **Linux-ontwikkelomgeving** als die nog niet aanstaat. Volg de installatie. Google beschrijft dit in [Linux instellen op je Chromebook](https://support.google.com/chromebook/answer/9145439?hl=nl).
3. Open daarna de instellingen van de Linux-ontwikkelomgeving. Kies **Android-apps ontwikkelen** (*Develop Android apps*) en schakel **ADB-foutopsporing** (*Enable ADB debugging*) in. Laat de Chromebook opnieuw opstarten en lees de melding over apps buiten de appwinkel.
4. Open de ChromeOS-app **Bestanden**. Kopieer de APK vanuit **Downloads** naar **Linux-bestanden**, rechtstreeks in die map. Laat de bestandsnaam ongewijzigd. Google beschrijft dit kopiëren bij [bestanden delen met Linux](https://developers.google.com/chromeos/app-development/develop/setup).
5. Open **Terminal** en kies de Linux-terminal. Werk de pakketlijst bij en installeer ADB:

   ```bash
   sudo apt update
   sudo apt install adb
   ```

6. Verbind ADB met de Android-omgeving van deze Chromebook:

   ```bash
   adb connect arc
   ```

   Sta de verbinding toe in het venster voor **USB-foutopsporing toestaan** als dat verschijnt. Deze toestemmingsvraag hoort ook bij deze lokale ADB-route.
7. Ga naar je Linux-thuismap en controleer de APK voordat je hem installeert.

   ```bash
   cd ~
   ls Webshade-Mail-0.7.1-Android.apk
   sha256sum Webshade-Mail-0.7.1-Android.apk
   ```

   De verwachte SHA-256 voor deze APK van 0.7.1 is `e3735ed183dbc0f57943796203539649c05dcd10b68510c814134c7796bb312c`. Voer de volgende opdracht alleen uit als de waarde overeenkomt.

   ```bash
   adb install -r Webshade-Mail-0.7.1-Android.apk
   ```

   Gebruik bij een andere release de werkelijke bestandsnaam. De optie `-r` vervangt een bestaande installatie met behoud van appgegevens; pakket en ondertekening moeten daarbij passen. Zie [Google: ADB-installatieopties](https://developer.android.com/tools/adb#pm). Verwijder een bestaande Webshade Mail-installatie niet vooraf.
8. Wacht op **Success**. Open daarna **Webshade Mail** vanuit de Chromebook-appstarter. Bij de eerste start kies je je eigen appwachtwoord; daarna voeg je je mailaccounts toe.

### Als een stap niet beschikbaar is of niet lukt

- **Linux ontbreekt, ADB-foutopsporing is grijs of een beheerder blokkeert de optie:** deze route is dan niet beschikbaar. Google vermeldt expliciet dat beheerde ChromeOS-apparaten ADB niet kunnen inschakelen. Vraag de school- of werkbeheerder naar een toegestane installatieroute. Wij adviseren hiervoor geen ontwikkelaarsmodus, verwijdering van apparaatbeheer of fabrieksreset.
- **De APK wordt niet gevonden:** controleer de exacte naam in **Linux-bestanden**. Het commando `ls` in stap 7 moet die naam tonen voordat je `adb install` uitvoert.
- **ADB maakt geen verbinding of vraagt toestemming:** controleer of ADB-foutopsporing aanstaat en het toestemmingsvenster is bevestigd; probeer daarna `adb connect arc` opnieuw. Blijft het misgaan, noteer de volledige foutmelding.
- **Android weigert de installatie of update:** noteer de foutmelding en controleer de herkomst van de APK. Verwijder de bestaande app niet om een fout over ondertekening te omzeilen; exporteer eerst je profiel en laat de melding beoordelen.

De precieze opties hangen af van je ChromeOS-apparaat en beheerbeleid. Deze stappen geven geen garantie dat ADB op elk model beschikbaar is. De actuele route en beheerde-apparaatbeperking staan bij [Google: ADB op ChromeOS](https://developers.google.com/chromeos/app-development/develop/deploying-apps).

## Installeren op een Android-apparaat dat APK-installatie toestaat

1. Download [Webshade-Mail-0.7.1-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-Android.apk) en controleer het bestand zoals bovenaan beschreven.
2. Open het bestand via de bestandsapp of de downloadmelding.
3. Als Android daarom vraagt, sta installatie vanuit die gekozen bron toe. Android toont vervolgens het installatievenster voor **Webshade Mail**.
4. Kies **Installeren** of bij een bestaande installatie **Bijwerken**. Trek een tijdelijk verleende installatietoestemming voor de bron daarna weer in. Open de app vanuit de appstarter.
5. Bij de eerste start pakt de app haar meegeleverde programmaonderdelen uit in de eigen privé-opslag. Dit is geen npm-installatie en vereist geen download van de runtime.

De architecturen **arm64-v8a** en **x86_64** zitten in dezelfde APK. Android kiest de passende runtime. Een 32-bits Android-omgeving wordt niet door dit pakket ondersteund.

## Het opstartscherm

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

De app werkt automatisch de berichtkoppen van al je accounts bij. Open vóór offline gebruik de berichten en bijlagen die je nodig hebt terwijl je verbinding hebt.

Ga naar **Instellingen → Accounts**. Bij ieder account zie je de status en het tijdstip. Klap **Synchronisatie** open voor de voortgang en eventuele fouten. Tik op **Status vernieuwen** om de stand op te vragen of op **Nu synchroniseren** om meteen nieuwe mail op te halen. Hier kun je ook één account pauzeren of hervatten.

Onder de accountlijst staan **Alle accounts pauzeren** en **Alle accounts hervatten**. Wacht vóór profieloverdracht op de bevestiging dat alle accounts zijn gepauzeerd.

Bij **Instellingen → Offline & verhuizen** kun je **Alleen lokaal werken** aanzetten. Opgeslagen mail en bijlagen blijven leesbaar en je kunt concepten bewaren. Verstuur een bewaard concept zelf wanneer je weer verbinding hebt.

### Wat gebeurt er als je de app sluit?

Onder **Instellingen → Accounts** staat onder de accountlijst **Inbox bijwerken als de app gesloten is**. Deze optie staat standaard uit. Als je haar inschakelt, kan Android de nieuwste berichtkoppen per account ophalen met minstens 15 minuten tussen de controles. Batterijbesparing kan de controle uitstellen.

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

## Een e-mail opmaken op je telefoon

Wil je elke e-mail met dezelfde opmaak beginnen? Tik op **Instellingen → Opstellen**. Kies **Alle accounts** of één e-mailaccount. Stel het lettertype, de grootte en de tekstkleur in, bekijk het voorbeeld en tik op **Opslaan**. Je kunt afzonderlijke keuzes maken voor [nieuwe berichten, antwoorden en doorgestuurde berichten](INSTALLATIE.md#standaardopmaak-per-account).

1. Open een nieuw bericht of een antwoord. Vul **Aan** en **Onderwerp** in. Tik op **Cc / Bcc** om beide extra adresvelden te tonen. Elk veld heeft een eigen rij. Veeg omhoog of omlaag door het formulier als het toetsenbord veel plaats inneemt.
2. Houd in de **berichttekst** een woord ingedrukt. Versleep de handgrepen om meer woorden te selecteren. Voor nieuwe tekst kun je ook eerst de cursor plaatsen en de opmaak kiezen.
3. Tik boven de tekst op de lettertypeknop links van de grootte, typ een deel van de naam en tik op het gewenste lettertype. Kies daarna de grootte. Tik op de **A** om de tekstkleur te kiezen of op de markeerstift om de achtergrond van de gekozen woorden te kleuren.
4. Tik op **Meer opmaak (⋯)** voor onder meer vet, cursief, uitlijnen, lijsten, een link of **Tekstopmaak wissen**. Tik opnieuw op de drie puntjes om de extra knoppen te verbergen.

De APK vult de standaardkeuzes aan met de familienamen die Android beschikbaar stelt. Dat geldt ook op een Chromebook. Lettertypen die je alleen in ChromeOS of Linux hebt, verschijnen daardoor niet automatisch in de Android-app. De ontvanger ziet mogelijk een vervangend lettertype als het gekozen lettertype daar ontbreekt.

Kies een van de zestien kleuren of gebruik **Andere kleur** voor een eigen tint. Gebruik je **Meer contrast** of de tekstgrootte **Groot** of **Extra groot**? Met **Werkelijke opmaak** bekijk je de gekozen kleuren en groottes. Met **Leesweergave** schrijf je verder met je eigen leesinstellingen. Deze knop verandert alleen de weergave. [Meer over de opmaakbalk](INSTALLATIE.md#een-bericht-opmaken).

## Meerdere berichten selecteren

1. Houd in de mobiele berichtenlijst een bericht ingedrukt tot het vinkje verschijnt. Het bericht is nu geselecteerd en het contextmenu blijft dicht.
2. Tik op andere berichten om ze toe te voegen. Tik nogmaals op een geselecteerd bericht om het uit de selectie te halen.
3. Kies een actie in de werkbalk of tik op **Klaar** om de selectie te wissen. Daarna open je met een korte tik weer een bericht.

Je kunt de selectie ook starten via **Meer opties (⋮) → Berichten selecteren**. Tik daarna op het eerste bericht dat je wilt selecteren.

## Zachte meldingsgeluiden

Open op je telefoon **Meer opties (⋮) → Instellingen → Meldingen**. Kies bij **Meldingen** een geluid voor nieuwe mail en een ander voor afspraakherinneringen. Druk op **Luister** om een melodie te horen, ook als je meldingen nog uitstaan. De app bewaart je keuze op dit apparaat. Met **Mail testen** of **Agenda testen** stuur je een lokale testmelding. Er wordt geen e-mail verzonden.

- **Dauw** speelt één heldere noot boven een zacht akkoord.
- **Zijde** laat twee noten rustig omhoog gaan.
- **Luwte** daalt in drie stappen.
- **Linnen** speelt vier noten en eindigt iets lager.

Met **Stil** houd je de melding in beeld zonder een geluid te vragen. **Systeemgeluid** blijft de standaard. Een geluid kiezen zet meldingen niet automatisch aan. Je kunt het agendageluid ook wijzigen via **Agenda → Meer opties → Herinneringen**.

Op Android klinkt het luistervoorbeeld via het mediavolume. Voor echte meldingen gebruikt de app de meldingskanalen van Android, ook bij achtergrondmail en ingeplande herinneringen. Controleer bij een stille testmelding het meldingsvolume, Niet storen en de kanaalinstellingen.

In de browser en in de desktopversie moet Webshade Mail geopend blijven. Sta meldingen en het afspelen van geluid toe. De browser speelt de vier melodieën af als media. Bij geblokkeerd automatisch afspelen kan een melding stil blijven.

## Terug op Android

Met de Android-terugknop of een veeg vanaf de schermrand ga je vanuit een bericht terug naar de berichtenlijst. Heb je het bericht vanuit een zoekopdracht geopend, dan kom je eerst terug bij de resultaten. Met nog een keer Terug sluit je de zoekopdracht.

- Een geopend menu of venster sluit eerst. Bij een bevestigingsvraag annuleert Terug de actie.
- Heb je berichten geselecteerd, dan wist **Terug** de selectie. Je blijft in de berichtenlijst.
- Tijdens het schrijven bewaart de app je mail als concept. Als opslaan mislukt, blijft je tekst in beeld.
- Vanuit Agenda of Notities keer je terug naar Mail. Heb je een notitie of afspraak aangepast, dan vraagt de app eerst of je de wijzigingen wilt verlaten.
- In de berichtenlijst zonder open menu, zoekopdracht of selectie gaat Webshade Mail naar de achtergrond.

Android kan eerst het schermtoetsenbord sluiten. De terugactie werkt automatisch in de APK.

## Agenda’s tonen en verbergen

Open **Agenda** vanuit een willekeurige mailbox. Je ziet de lokale agenda’s en de geselecteerde Google-agenda’s van alle accounts samen. Kies **Agenda’s** om ze afzonderlijk te tonen of te verbergen. Met **Alles tonen** maak je ze weer zichtbaar. Verbergen laat de Google-koppeling en synchronisatie intact. Kies bij meerdere accounts voor een nieuwe afspraak of ICS-import eerst het gewenste account. Zie [Agenda en ICS](CALENDAR.md).

## Google-reparatie uit 0.6.13

De app leest het teruggestuurde Google-resultaat uit voordat zij de uitkomst beoordeelt. Een fout bij aanmelden verschijnt met de passende Google-uitleg en, indien beschikbaar, een numerieke Google-status. De verkeerde melding **Opslaan geannuleerd** is verholpen. Bij een configuratiefout opent de hulp met pakketnaam en SHA-1.

De appbeheerder moet de Android-client eenmalig bij Google Cloud registreren. Zie [Google Agenda instellen](GOOGLE-AGENDA.md). De daadwerkelijke Google-toestemming op een Chromebook is voor deze reparatie nog niet getest.

## Datum- en mapverbeteringen sinds 0.6.12

De app sorteert berichten op de volledige datum en tijd, inclusief het jaar, van nieuw naar oud. Bij gelijke tijd zorgt de bericht-UID voor een vaste volgorde; berichten zonder bruikbare datum staan onderaan. Meer laden gebruikt dezelfde volgorde. De bestaande lokale mailcache blijft behouden.

De standaardmappen onder Mappen en de Overige mappen op de server zijn afzonderlijk in en uit te klappen. De stand van beide secties wordt per account in het profiel onthouden.

## Voor bouwers en beheerders

De bron voor de native app staat onder `packaging/android`. De app gebruikt:

- Android API 26 als minimum en API 36 als compile- en targetniveau;
- Android Gradle Plugin 8.11.1 met Gradle 8.13;
- Java 17-broncode;
- een gepinde Node-runtime met alle vereiste bibliotheken voor ARM64 en x86-64;
- het bestaande lokale mailprogramma en productieafhankelijkheden als ondertekend APK-assetpakket.

De compatibiliteit van AGP, Gradle en API 36 staat in [de officiële AGP-release-informatie](https://developer.android.com/build/releases/agp-8-11-0-release-notes). De herkomst, integriteitscontroles en licenties van de runtime staan in [Android-runtime en licenties](ANDROID-RUNTIME.md).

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

## Widgets op het startscherm

Houd op het startscherm een lege plek ingedrukt en kies **Widgets → Webshade Mail**. Kies **Vandaag** voor het gecombineerde overzicht of gebruik **E-mail**, **Agenda** en **Taken** als losse widgets. Open de app en meld je aan voor de eerste verversing.

Tik op het tandwiel van een widget om een van de zes achtergrondkleuren te kiezen, de transparantie in te stellen of details te tonen. Standaard zie je alleen tellers. Iedereen met zicht op het startscherm kan de ingeschakelde details lezen. Bij uitloggen of een profielwissel worden de details uitgeschakeld. Vergroot een widget om meer regels te zien.

Als je details inschakelt, zie je het volgende.

- **Vandaag** toont de eerstvolgende afspraak, maximaal drie ongelezen berichten en de eerstvolgende deadlines.
- **E-mail** toont de drie nieuwste lokaal beschikbare ongelezen berichten uit alle inboxen. Tik op een regel om de mail te openen.
- **Agenda** toont het aantal afspraken van vandaag en de komende drie afspraken binnen 30 dagen uit zichtbare lokale en lokaal opgeslagen Google-agenda’s. Tik op een regel voor de betreffende dag.
- **Taken** toont de eerste drie deadlines, inclusief verlopen taken en herinneringen. Tik om ze te beheren. Taakmeldingen zelf verschijnen in de geopende app.

De widget ververst lokaal op de achtergrond. Android bepaalt het exacte tijdstip. Activeer **Instellingen → Mailaccounts → Inbox bijwerken als de app gesloten is** als je ook nieuwe berichten wilt laten ophalen. Het tijdstip onderaan geeft aan wanneer de widget de lokale gegevens voor het laatst heeft gelezen. Een streepje staat voor een nog onbekend aantal.
