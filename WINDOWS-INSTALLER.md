# Webshade Mail 0.6.15 installeren op Windows

Met **Webshade-Mail-Setup-0.6.15-x64.exe** installeer je Webshade Mail op een Windows 10- of Windows 11-pc met een 64-bits Intel- of AMD-processor. Het pakket bevat de benodigde programmaonderdelen, Node.js en de Nederlandse woordenlijst. Je hoeft zelf geen Node.js te installeren of opdrachten in PowerShell uit te voeren. Het installatiebestand kan zonder internet worden uitgevoerd zodra je het hebt gedownload.

Je bedient de app in je browser. Het mailprogramma en je profiel draaien op je eigen pc. De online demo blijft een aparte voorbeeldomgeving.

Download de installer bij de [nieuwste openbare GitHub-release](https://github.com/webshadenl/webshade-mail-releases/releases/latest). Open onder **Assets** het bestand met de naam `Webshade-Mail-Setup-0.6.15-x64.exe`. Een GitHub-account is niet nodig. GitHubs automatisch aangeboden **Source code**-archieven zijn geen Windows-installatiebestand.

## Agenda’s tonen en verbergen sinds 0.6.14

Open **Agenda’s** boven het agendaoverzicht. Met de vinkjes toon of verberg je de lokale agenda en de geselecteerde Google-agenda’s afzonderlijk; **Alles tonen** maakt ze weer zichtbaar. Kleuren en bronlabels staan ook in afspraken en hun detailvenster. Gelijke Google-agendanamen krijgen een agenda-ID en beperkte schrijfrechten staan als **Alleen lezen** vermeld.

De zichtbaarheid blijft per mailaccount in je profiel bewaard, ook offline en bij profielexport en -import. Verbergen laat de Google-koppeling, selectie en synchronisatie intact. Zie [Agenda en ICS](CALENDAR.md).

## Datum- en mapverbeteringen sinds 0.6.12

De app sorteert berichten op de volledige datum en tijd, inclusief het jaar, van nieuw naar oud. Bij gelijke tijd zorgt de bericht-UID voor een vaste volgorde; berichten zonder bruikbare datum staan onderaan. Meer laden gebruikt dezelfde volgorde. De bestaande lokale mailcache blijft behouden.

De standaardmappen onder Mappen en de Overige mappen op de server zijn afzonderlijk in en uit te klappen. De stand van beide secties wordt per account in het profiel onthouden.

De Windows-updateoverdracht die vanaf 0.6.7 is hersteld blijft opgenomen. Krijg je op een oudere installatie de melding **“de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app”**, installeer dan de nieuwe installer één keer handmatig over de afgesloten bestaande installatie, voor dezelfde Windows-gebruiker. Je profiel blijft behouden. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

Zie de [teststatus](TESTSTATUS-0.6.15.md) en [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.15) voor gecontroleerde bouw- en beschikbaarheidsinformatie. Zie ook [de wijzigingsnotities](RELEASE-NOTES-0.6.15.md).

## 1. Installeren en voor het eerst openen

1. Download **Webshade-Mail-Setup-0.6.15-x64.exe** en dubbelklik op het bestand.
2. Volg de installatie. De app wordt voor jouw Windows-gebruiker geïnstalleerd. Je kunt kiezen of je ook een snelkoppeling op het bureaublad wilt.
3. Open daarna **Webshade Mail** via het startmenu of de bureaubladsnelkoppeling.
4. Je standaardbrowser opent de lokale app op **http://localhost:3000**. Wil je de eerste inrichting in Chrome uitvoeren, stel Chrome dan vooraf in als standaardbrowser.
5. Vul bij de eerste opening je naam in en kies een eigen **appwachtwoord van minimaal 12 tekens**. De installatiecode wordt automatisch ingevuld en uit de adresbalk verwijderd. Je hoeft deze code niet over te typen.

Het appwachtwoord beschermt de toegang tot jouw Webshade Mail-profiel. De wachtwoorden of appwachtwoorden voor je mailboxen voeg je daarna per account toe.

Vink bij inloggen of de eerste inrichting desgewenst **Aangemeld blijven op dit apparaat** aan. Deze keuze staat standaard uit. Op je eigen apparaat kun je hiermee na sluiten en opnieuw starten aangemeld blijven, tot 30 dagen zonder gebruik. **Uitloggen** beëindigt de onthouden aanmelding. Na profielimport of het wissen van browsergegevens log je opnieuw in.

Na de eerste inrichting kun je het lokale adres ook zelf in Chrome openen, zolang Webshade Mail op je pc draait.

Dit installatiebestand is op dit moment niet digitaal ondertekend. Windows kan daarom een waarschuwing over een onbekende uitgever tonen. De installer en launcher zijn nog niet op een echte Windows-pc geverifieerd; een geslaagde bouw is geen vervanging voor die controle.

## 2. Iedere dag starten en afsluiten

Open **Webshade Mail** via de meegeleverde snelkoppeling. De app start zonder opdrachtvenster en opent je browser. Nogmaals openen gebruikt de al draaiende app. Webshade Mail start niet automatisch wanneer je je bij Windows aanmeldt.

Stop via **Instellingen → Offline & verhuizen → Lokale app afsluiten** en wacht op de bevestiging. Kies eerst **Alle accounts pauzeren** en wacht op de bevestiging. Alleen de browsertab sluiten laat het lokale programma draaien.

## 3. Je accounts en offline mail

Kies **Account toevoegen** en voeg Gmail of een IMAP-account toe. Ieder account heeft een eigen overzicht en eigen handtekeningen.

Voor Gmail kun je een **Google-appwachtwoord** gebruiken als jouw Google-account dat toestaat. Hiervoor is tweestapsverificatie nodig; gebruik niet je gewone Google-wachtwoord. Zie de [officiële Google-uitleg](https://support.google.com/accounts/answer/185833?hl=nl). **Aanmelden met Google** vraagt afzonderlijk ingestelde OAuth-gegevens; de installer maakt geen Google-project. Bestaande OAuth-instellingen gaan mee wanneer je een eigen profiel importeert.

Bij **Serverinstellingen zoeken** kan de app IMAP- en SMTP-instellingen voor je e-maildomein voorstellen. In een leeg of onaangepast formulier kunnen de gevonden waarden direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Controleer de gegevens; pas met **Verbinden en opslaan** wordt het account verbonden. Het zoeken verstuurt geen wachtwoord en meldt je niet aan; alleen het domein gaat naar configuratiebronnen. Niet iedere provider wordt herkend. Handmatig de instellingen van je provider invullen blijft mogelijk.

Vanaf 0.5.1 houdt de app alle accounts automatisch bij, inclusief alle beschikbare selecteerbare mappen, berichtinhoud en bijlagen. Het maakt niet uit welke inbox je opent. Na een geslaagde ronde volgt normaal ongeveer iedere vijf minuten een nieuwe controle terwijl het lokale programma draait. Al bewaarde inhoud en bijlagen worden hergebruikt.

1. Open **Instellingen → Offline & verhuizen** terwijl je internet hebt.
2. Bekijk de voortgang van ieder account. Kies zo nodig **Nu synchroniseren** voor een extra controle.
3. Wacht vóór offline gebruik op **Volledige lokale kopie bewaard**. Bij een gedeeltelijke kopie kunnen berichten of bijlagen ontbreken; controleer de fouten.
4. Zet **Synchronisatie pauzeren (lokale modus)** aan om de opgeslagen kopie te bekijken.

Gebruik **Alle accounts pauzeren** en wacht op de bevestiging voordat je een profiel exporteert/importeert of de app bijwerkt. Met **Alle accounts hervatten** zet je het achtergrondwerk weer aan.

Zonder internet kun je opgeslagen mail lezen en doorzoeken, opgeslagen bijlagen openen en concepten bewaren. De Nederlandse spellinghulp werkt lokaal. Voorlezen vereist een lokale Nederlandse stem die je browser beschikbaar stelt. Het lokale programma moet blijven draaien.

Nieuwe mail ophalen en verzenden vereisen internet. Een bewaard concept wordt niet automatisch later verzonden. Werk je lokale kopie online bij voordat je langere tijd zonder verbinding verdergaat.

## 4. Overstappen van de eerdere handmatige installatie

De installer zoekt niet naar oude profielmappen en neemt die niet automatisch over. Gebruik de ingebouwde export en import:

1. Open je oude Webshade Mail-installatie en bewaar open concepten.
2. Pauzeer alle accounts en wacht op de bevestiging. Kies bij **Offline & verhuizen → Profiel exporteren** een eigen wachtzin van minimaal 12 tekens en bewaar het **.wmprofile**-bestand.
3. Sluit het oude lokale programma helemaal af via **Lokale app afsluiten**. Beide installaties gebruiken standaard hetzelfde lokale adres.
4. Installeer en open de nieuwe Windows-versie. Maak bij de eerste opening een appgebruiker aan.
5. Open **Instellingen → Offline & verhuizen**, kies je exportbestand en voer de backupwachtzin in.
6. Wacht tot de import klaar is en kies **App herstarten en profiel openen**.
7. Log daarna in met het **appwachtwoord van je oude profiel**. Dit is niet de backupwachtzin.

Controleer je accounts, handtekeningen, concepten en enkele opgeslagen berichten en bijlagen. Bewaar de oude installatie en je exportbestand totdat je dit hebt gecontroleerd. De import voegt geen twee profielen samen.

Voor verhuizen naar een andere computer gebruik je dezelfde export- en importstappen. Zie [Profiel en offline mail](PROFIEL-EN-OFFLINE.md) voor de inhoud van een profiel en de werking van de beveiligde export.

## 5. Waar staan programma en gegevens?

De installer houdt programma en persoonlijke gegevens gescheiden:

| Locatie | Inhoud |
| --- | --- |
| `%LOCALAPPDATA%\Programs\Webshade Mail` | De geïnstalleerde app en de meegeleverde programmaonderdelen. |
| `%LOCALAPPDATA%\Webshade Mail` | Je lokale configuratie, profielen en opstartlog. |
| `%LOCALAPPDATA%\Webshade Mail\profile` | De standaardprofielmap bij een nieuwe installatie. Na import kan een andere profielmap actief zijn. |
| `%LOCALAPPDATA%\Webshade Mail\logs\startup.log` | Meldingen van het starten van de app. |
| `%LOCALAPPDATA%\Webshade Mail\updates` | Gedownloade updates en de lokale updatestatus, buiten je mailprofiel. |

Je kunt een pad met `%LOCALAPPDATA%` in de adresbalk van Verkenner plakken. De daadwerkelijk gebruikte profielmap staat ook bij **Offline & verhuizen**.

De gegevensmap bevat onder meer `desktop-config.json` en, na het kiezen of importeren van een profiel, `selected-profile.json`. Verwijder deze bestanden niet om een aanmeldprobleem te verhelpen. De profielmap bevat gevoelige accountgegevens en de sleutel voor de opgeslagen mail; deel voor een nieuwe gebruiker alleen het installatiebestand.

## 6. Bijwerken via GitHub

**Bij de overdrachtsmelding op een oudere Windows-installatie is eerst één handmatige 0.6.15-installatie nodig.** Gebruik daarvoor de stappen bovenaan deze handleiding. De bestaande Updates-tab kan de nog geïnstalleerde oude helper niet vooraf vervangen.

De Windows-installer heeft sinds **0.5.0** de tab **Instellingen → Updates**. De updater haalt hogere gepubliceerde reguliere releases op. Bij de overdrachtsmelding is eerst de handmatige herstelroute nodig. De vaste updatebron is [webshadenl/webshade-mail-releases](https://github.com/webshadenl/webshade-mail-releases); je hebt geen GitHub-account nodig. Het updatekanaal gebruikt alleen gepubliceerde reguliere releases; de eerdere 0.5.5-prerelease wordt niet aangeboden.

1. Open **Instellingen → Updates**. Je ziet je geïnstalleerde versie en wanneer voor het laatst is gecontroleerd.
2. Kies **Controleren op updates** om zelf te controleren. Automatisch controleren staat standaard aan. Vanaf 0.6.9 controleert de app bij openen en terugkeren, met minimaal één minuut tussen pogingen en behoud van offline- en serverwachttijden. Tijdens doorlopend gebruik volgt daarnaast ongeveer iedere zes uur een controle.
3. Bekijk de nieuwe versie en wijzigingsnotities. Kies **Update downloaden** wanneer je wilt downloaden.
4. Wacht tot de app meldt dat de update klaarstaat. De app controleert de bestandsgrootte en SHA-256-controlecode.
5. Kies in **Offline & verhuizen** eerst **Alle accounts pauzeren** en wacht op de bevestiging. Bewaar wijzigingen aan handtekeningen en laat verzendingen, meervoudige berichtacties en profieloverdrachten afronden. Kies **Bijwerken en opnieuw starten**. Je open concept en voorkeuren worden eerst bewaard; daarna sluit de lokale app kort af en opent opnieuw. Opnieuw inloggen kan nodig zijn.

De app downloadt of installeert nooit uit zichzelf. Automatische controles stoppen zonder internet of met **Synchronisatie pauzeren (lokale modus)** ingeschakeld. Een al gedownloade en gecontroleerde update kan wel offline worden geïnstalleerd. Tijdens controleren en downloaden kun je je mail blijven lezen.

**Overstappen vanaf de Windows-installer van 0.4.0:** die versie bevat nog geen updater. Download eenmalig `Webshade-Mail-Setup-0.6.15-x64.exe`, sluit de lokale app af en voer de installer uit voor dezelfde Windows-gebruiker. Je profiel staat buiten de programmamap en wordt opnieuw gebruikt. Je hoeft voor deze programma-update geen profiel opnieuw te importeren. Maak desgewenst vooraf een reservekopie via **Offline & verhuizen**.

Voor de volledige uitleg en het oplossen van updatemeldingen: [Updates installeren](UPDATES.md).

## 7. Handmatig bijwerken of verwijderen

Sluit de lokale app af voordat je een nieuw installatiebestand uitvoert of het programma verwijdert. Bijwerken vervangt de programmabestanden. Je gegevens staan buiten die programmamap.

Verwijderen kan via **Windows-instellingen → Apps → Webshade Mail**. De verwijderaar laat **je profiel, opgeslagen mail en configuratie staan**. Een nieuwe installatie kan deze gegevens opnieuw gebruiken. Verwijderen van het programma is dus geen verwijdering van je persoonlijke gegevens.

## 8. Als iets niet lukt

| Probleem | Wat je kunt doen |
| --- | --- |
| De lokale pagina opent niet | Start eerst Webshade Mail via de meegeleverde snelkoppeling. Alleen een browserfavoriet opent het lokale programma niet. |
| Een melding zegt dat de lokale poort bezet is | Sluit een nog draaiende handmatige Webshade Mail-installatie af en probeer opnieuw. |
| Er wordt toch een installatiecode gevraagd | Open Webshade Mail opnieuw via de meegeleverde snelkoppeling, zodat de eerste inrichting met de code wordt geopend. |
| Je ziet voorbeeldmails | Open de lokale app op `http://localhost:3000`; de online demo gebruikt voorbeeldgegevens. |
| Opstarten mislukt | Bewaar de getoonde foutmelding. Het opstartlog staat op de hierboven genoemde locatie. |
| Mail of bijlagen ontbreken zonder internet | Controleer de synchronisatiestatus en werk dat account online opnieuw bij. |
| Na import werkt je nieuwe appwachtwoord niet | Gebruik het appwachtwoord van het geïmporteerde profiel. |
| Voorlezen heeft geen stem | Zie [Voorlezen](VOORLEZEN.md). De browser moet een lokale Nederlandse stem beschikbaar stellen. |
| De updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app | Installeer 0.6.15 één keer handmatig over de afgesloten bestaande installatie. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding); verwijder het profiel niet. |
| De Updates-tab ontbreekt | Installeer eenmalig de Windows-installer van 0.6.15 over je oudere installatie. |
| Er wordt geen update gevonden of downloaden lukt niet | Controleer de internetverbinding en zet **Synchronisatie pauzeren (lokale modus)** uit. Zie [de updatehandleiding](UPDATES.md) voor de overige meldingen. |
| Na bijwerken wordt de pagina niet opnieuw geladen | Kijk of Windows een melding toont en open daarna **Webshade Mail** via de meegeleverde snelkoppeling. |

Deel bij een hulpvraag de foutmelding en wat je probeerde, zonder wachtwoorden, profielbestanden of privéberichten.
