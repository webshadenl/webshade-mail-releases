# Webshade Mail lokaal installeren

Kies hieronder je pakket voor [Webshade Mail 0.6.146](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.146). Voor lokaal gebruik heb je geen eigen domeinnaam of hostingpakket nodig. Het mailprogramma en je profiel staan op je eigen apparaat. De online demo is een aparte voorbeeldomgeving.

Vergelijk vóór installatie de SHA-256 van het bestand met de regel voor die bestandsnaam in [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/SHA256SUMS.txt). Stop bij een afwijking. Gebruik bij een [nieuwere reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/latest) het pakket en de controlesommen van die versie.

Gebruik één draaiende appinstantie per profiel. Start geen twee processen die dezelfde profielmap beschrijven.

## 1. Kies je apparaat

### Windows

> [!WARNING]
> **Windows 0.6.146 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat Microsoft Defender en alle beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

Voor Windows 10 en 11 x64 gebruik je [Webshade-Mail-Setup-0.6.146-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-Setup-0.6.146-x64.msi). Microsoft Edge WebView2 Runtime is vereist. Volg [Windows installeren](WINDOWS-INSTALLER.md). Klik vóór een update met rechts op het pictogram in het systeemvak en kies **Afsluiten**. Installeer de MSI onder hetzelfde Windows-account. Laat eerder door Defender geblokkeerde bestanden in quarantaine.

### Android-app op Android of Chromebook

Download [Webshade-Mail-0.6.146-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-0.6.146-Android.apk) en volg de [APK-handleiding](ANDROID-APK.md). De APK bevat het lokale mailprogramma, de interface en de woordenlijst. De app gebruikt privéopslag en heeft tijdens gebruik geen Linux-omgeving of losse Node.js-installatie nodig. Voorlezen vereist een lokale Nederlandse Android-stem. Installeer bij een update over de bestaande app. Verwijder de app niet en wis de opslag niet.

Op een Chromebook moet Android-ondersteuning beschikbaar zijn. Deze APK staat niet in de Play Store. De [ADB-route via Linux](ANDROID-APK.md#installeren-op-een-chromebook-via-linux-en-adb) werkt alleen als het apparaat en de beheerder die toestaan. Omzeil het beheerbeleid niet.

### Chromebook met Linux-ondersteuning

Download [Webshade-Mail-ChromeOS-0.6.146.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/Webshade-Mail-ChromeOS-0.6.146.zip) en volg de [Chromebook-handleiding](CHROMEBOOK-INSTALLATIE.md) voor de Linux-omgeving, Node.js en npm. Voor een bestaande installatie volg je direct de [stappen voor bijwerken](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

### Linux, eigen server of handmatige Windows-installatie

Download het bronpakket [webshade-mail-0.6.146.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.146/webshade-mail-0.6.146.zip) onder **Assets**. De automatisch gegenereerde GitHub-archieven **Source code** horen bij de releaserepository. Gebruik voor Windows de [PowerShell-instructies](WINDOWS-TESTEN.md). Lees voor een eigen server ook de [HTTPS-instructies](#aanvullende-route-een-externe-https-server).

**De terminalstappen hieronder gelden voor handmatige installaties met Node.js.** Gebruik je de MSI of APK, volg dan de handleiding voor je platform. Heb je al een installatie, ga dan naar [Bijwerken](#6-stoppen-bijwerken-en-een-reservekopie).

Controleer in Linux de download vanuit de map met het ZIP-bestand. Vergelijk de uitvoer met de SHA-256 voor precies dat bestand.

```bash
sha256sum webshade-mail-0.6.146.zip
```

Pak het volledige pakket uit in je thuismap. De voorbeelden gaan uit van `~/webshade-mail` met daarin `package.json`, `server/`, `dist/`, `scripts/` en `docs/`. Bewaar ook je actieve profiel in de Linux-omgeving.

Installeer een ondersteunde **Node.js LTS-versie vanaf 24**, inclusief npm, in Linux. Gebruik de [officiële Node.js-downloadpagina](https://nodejs.org/en/download) en kies Linux met de juiste processorarchitectuur. `uname -m` in Terminal laat zien of je apparaat bijvoorbeeld `x86_64` of `aarch64` gebruikt. Volg de Linux-installatieaanwijzingen op de Node-pagina; daar kun je ook kiezen voor een versiebeheerder. Een oudere Node-versie uit een Linux-pakketbron is onvoldoende voor deze app.

Open vervolgens Terminal en ga naar de uitgepakte map. Bij de hierboven gekozen mapnaam:

```bash
cd ~/webshade-mail
node --version
npm --version
```

De Node-versie moet minimaal `v24` zijn.

## 2. Installeer de onderdelen

Voer de opdrachten één voor één uit:

```bash
npm ci --omit=dev
npm run setup
```

Voor de eerste installatie is internet nodig om de serveronderdelen te downloaden. De spellingworker en Nederlandse woordenlijst zijn meegeleverd. Laat de volledige map `dist/` staan; een bouwstap is niet nodig.

`setup` maakt `.env` met willekeurige geheimen en toont een installatiecode. Bewaar die code tijdelijk voor de eerste opening. Een bestaand `.env` wordt niet overschreven.

De standaardwaarden zijn geschikt voor lokaal gebruik:

```dotenv
NODE_ENV=production
HOST=127.0.0.1
PORT=3000
PUBLIC_ORIGIN=http://localhost:3000
```

Laat de automatisch gemaakte `ENCRYPTION_KEY` en `SETUP_TOKEN` staan. Na het starten worden de overdraagbare profielinstellingen ook in de profielmap bewaard. Maak geen nieuwe sleutel om een leesfout bij een bestaand profiel op te lossen.

## 3. Starten en je appgebruiker instellen

```bash
npm start
```

Open op hetzelfde apparaat **http://localhost:3000** in Chrome. Op een Chromebook kan de hoofdversie van Chrome de lokale server in de Linux-omgeving bereiken. Dit gebruik van `localhost` staat in de [ChromeOS-documentatie over lokale webservers](https://developers.google.com/chromeos/app-development/develop/web-environment).

Laat Terminal open zolang je het programma op deze manier gebruikt. Bij de eerste opening vul je de installatiecode en je naam in en kies je een apart appwachtwoord van minimaal 12 tekens. Mailboxgegevens voeg je daarna per account toe.

Bij inrichting en inloggen staat **Aangemeld blijven op dit apparaat** standaard uit. Vink dit op je eigen apparaat aan om na sluiten en opnieuw starten aangemeld te blijven. De aanmelding vervalt na 30 dagen zonder gebruik of meteen na **Uitloggen**; na profielimport log je opnieuw in.

`localhost` verwijst naar het apparaat waarop je werkt. Het adres op een Chromebook opent dus niet automatisch de installatie op een andere Windows-pc.

### Een startsnelkoppeling op Chromebook/Linux

Voer na de eerste installatie uit:

```bash
npm run desktop
```

Hiermee wordt het launcheritem **Webshade Mail** aangemaakt. Het start de lokale app en opent het adres in je browser. Laat de uitgepakte programmamap op dezelfde plek staan; maak na verplaatsen van die map de snelkoppeling opnieuw.

Een gewone Chrome-webappsnelkoppeling start op zichzelf geen Node-proces. Gebruik de meegeleverde launcher om ook het lokale mailprogramma te starten.

## 4. Echte accounts verbinden

### Gmail

Voor **Aanmelden met Google** is een eigen OAuth-configuratie nodig. Volg [Google OAuth instellen](GOOGLE-OAUTH.md). De lokale redirect-URI is:

```text
http://localhost:3000/api/oauth/gmail/callback
```

Google beschrijft localhost-redirects voor een lokale proef in de [OAuth-documentatie voor webapps](https://developers.google.com/identity/protocols/oauth2/web-server#creatingcred). Als het profiel al bestaat, sluit je de app, zet je de nieuwe Google-clientgegevens in `.env` en voer je de expliciete configuratieactie uit:

```bash
npm run configure-google
```

Start daarna opnieuw. De clientgegevens horen bij het geselecteerde profiel en gaan mee bij export. Google kan toestemming intrekken of opnieuw aanmelden vereisen.

Een Google-appwachtwoord is een alternatief wanneer jouw account dit toestaat. Hiervoor is tweestapsverificatie nodig; de optie kan ontbreken bij bepaalde organisatie- of beveiligingsinstellingen. Gebruik geen gewoon Google-wachtwoord in het appwachtwoordveld. Zie [Google: appwachtwoorden](https://support.google.com/accounts/answer/185833?hl=nl).

De app gebruikt voor Gmail `imap.gmail.com:993` met TLS en `smtp.gmail.com:465` met TLS. Poort 587 met STARTTLS is eveneens een door Gmail ondersteunde SMTP-instelling. Bron: [Gmail IMAP/SMTP](https://developers.google.com/workspace/gmail/imap/imap-smtp).

### Andere IMAP-accounts

Kies **IMAP-account** en gebruik desgewenst **Serverinstellingen zoeken**. Alleen het domein wordt naar configuratiebronnen gestuurd; het zoeken meldt je niet aan en verstuurt geen wachtwoord of mail. In een leeg of onaangepast formulier kunnen de gevonden waarden direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Controleer de gegevens; pas met **Verbinden en opslaan** wordt het account verbonden. Zonder resultaat kun je servernamen, poorten, TLS-keuze en aanmeldgegevens overnemen van je provider. Vaak gebruikt inkomende IMAP poort 993 met TLS en uitgaande SMTP poort 465 met TLS of 587 met STARTTLS. Afwijkende SMTP-aanmeldgegevens kunnen apart worden ingevuld.

Bij toevoegen controleert de app de verbindingen. Deze controle verzendt geen testmail. Stuur daarna zelf een herkenbare testmail naar een adres dat je beheert en beantwoord die om beide richtingen te controleren.

Een intern mailserveradres kan zo nodig expliciet worden toegestaan met `MAIL_ALLOWED_PRIVATE_HOSTS` in `.env`. Extra toegestane poorten stel je in met `MAIL_ALLOWED_PORTS`. De TLS-certificaatcontrole blijft gelden. Deze uitzonderingen zijn alleen nodig voor een eigen afwijkende serverconfiguratie.

## 5. Dagelijks werken en offline voorbereiden

### Agenda’s tonen en verbergen

Open **Agenda** vanuit een willekeurige mailbox. Je ziet de lokale agenda’s en de geselecteerde Google-agenda’s van alle accounts samen. Kies **Agenda’s** om ze afzonderlijk te tonen of te verbergen. Met **Alles tonen** maak je ze weer zichtbaar. Verbergen laat de Google-koppeling en synchronisatie intact. Kies bij meerdere accounts voor een nieuwe afspraak of ICS-import eerst het gewenste account. Zie [Agenda en ICS](CALENDAR.md).

Voor Google Agenda moet eerst de appregistratie worden ingericht. Volg [Google Agenda instellen](GOOGLE-AGENDA.md). Een Gmail-appwachtwoord regelt die koppeling niet.

### Mail en synchronisatie

Open links het gewenste account. Mappen, berichten, filters en concepten horen bij dat account. Stel per account je handtekeningen en standaarden voor nieuwe berichten en antwoorden in.

Wil je op je telefoon **meerdere berichten selecteren**? Houd een bericht ingedrukt tot het vinkje verschijnt. Tik op andere berichten om ze toe te voegen of uit de selectie te halen. Tik op **Klaar** of gebruik in de Android-app de terugknop om de selectie te beëindigen. Op de desktop open je het contextmenu met de rechtermuisknop.

Standaard controleert de app periodiek op nieuwe mail. Kies bij **Instellingen → Accounts → Nieuwe mail ophalen** desgewenst **Direct via IMAP IDLE + periodiek**. De periodieke controle blijft ook dan actief. Kies **Nu synchroniseren** of **Vernieuwen** om direct te controleren. Bij het openen van een map vraagt de app de nieuwste berichtkoppen op. De planning van de agenda blijft gelijk.

Ga naar **Instellingen → Accounts** om de status en het tijdstip bij ieder account te zien. Klap **Synchronisatie** open voor de voortgang, de volgende controle en eventuele fouten. Kies **Status vernieuwen** om de stand op te vragen of **Nu synchroniseren** om meteen nieuwe mail op te halen.

Bij **Berichtenlijst bijgewerkt** zijn de berichtkoppen van deze ronde opgeslagen. Open de berichten en bijlagen die je offline nodig hebt terwijl je nog verbinding hebt. Test de lokale kopie via **Instellingen → Offline & verhuizen → Alleen lokaal werken**.

Daarna kun je zonder internet opgeslagen mail en bijlagen lezen en concepten schrijven, zolang de lokale app draait. Nieuwe mail en veranderingen sinds de laatste synchronisatie verschijnen pas wanneer je verbinding maakt. Verzenden wordt niet in een wachtrij uitgesteld: verstuur een bewaard concept zelf zodra je online bent. Zie [offline gebruik en profielverhuizing](PROFIEL-EN-OFFLINE.md).

Nederlandse spellinghulp, eigen woorden, tekstgrootte, contrast en voorlezen staan beschreven in [Typehulp](TYPHULP.md) en [Voorlezen](VOORLEZEN.md). Start voorlezen met de luidsprekerknop bij een bericht of concept. Windows/Linux gebruiken uitsluitend stemmen die de browser als lokaal en Nederlands aanbiedt; Android gebruikt lokale Nederlandse stemmen van de native spraakmotor. Stem en snelheid kies je in Instellingen.

### Regels, afwezigheidsmelding en Google Contacten

Ga naar **Instellingen → Accounts**. Kies bij je e-mailadres **Regels en afwezigheid** of **Google Contacten**. Bekijk [de uitleg per maildienst](MAILDIENSTEN.md) om de benodigde toegang in te stellen.

### Standaardopmaak per account

1. Open **Instellingen → Opstellen**. Kies **Alle accounts** om de algemene opmaak in te stellen.
2. Kies bij **Nieuwe berichten** het lettertype, de lettergrootte in pixels en de tekstkleur. Met **Standaard** laat je de editor de grootte bepalen.
3. Kies bij **Antwoorden en doorsturen** de opmaak voor je eigen tekst boven een eerder bericht. Deze keuze staat los van die voor nieuwe berichten.
4. Bekijk de voorbeeldtekst. Die verandert meteen met je keuzes. Kies **Opslaan**.
5. Wil je voor één afzender afwijken? Kies dat e-mailaccount en vink bij de gewenste berichtsoort **Eigen opmaak voor dit account** aan. Pas de opmaak aan en kies **Opslaan**. Via **Instellingen → Accounts → Opstellen** kun je ook meteen naar de opmaak van een specifiek account gaan.

**Een voorbeeld.** Je kiest voor alle accounts Arial van 16 px. Voor nieuwe berichten van je privéaccount stel je Georgia van 18 px in. Als de antwoorden van dat account de algemene opmaak volgen, schrijf je die nog steeds in Arial van 16 px. Wijzig je later de algemene opmaak, dan veranderen de antwoorden mee en blijven nieuwe privéberichten in Georgia.

Om de algemene opmaak weer te gebruiken haal je bij de gewenste berichtsoort het vinkje **Eigen opmaak voor dit account** weg. Kies **Opslaan**. Het voorbeeld laat meteen de algemene opmaak zien.

Wil je alleen het lettertype terugzetten? Open de lijst en kies **Standaardlettertype**. Met **Herstel** bij de tekstkleur kies je weer de automatische kleur. De instellingen veranderen de tekst van bestaande concepten niet.

De standaardopmaak geldt voor de tekst die je zelf schrijft. De handtekening en het geciteerde bericht houden hun eigen opmaak. Wil je alleen in één e-mail een woord of alinea aanpassen? Gebruik dan de opmaakbalk boven het bericht.

### Een bericht opmaken

In een nieuw bericht, een antwoord of een doorgestuurd bericht staat de opmaakbalk boven de tekst. Controleer het afzenderadres bij **Van**. Klik of tik op **Cc / Bcc** naast **Aan** als je iemand een kopie wilt sturen. Elk adresveld en het onderwerp hebben een eigen rij. Bij weinig hoogte kun je binnen het venster scrollen.

Selecteer de woorden die je wilt veranderen. Op een aanraakscherm houd je een woord in de tekst ingedrukt en versleep je de handgrepen. Je kunt ook eerst de cursor op de gewenste plaats zetten, de opmaak kiezen en dan beginnen met typen.

| Wat wil je doen? | Kies in de opmaakbalk |
| --- | --- |
| Een ander lettertype gebruiken | Open **Lettertype**, typ een deel van de naam en kies het lettertype in de lijst. |
| Tekst groter of kleiner maken | **Grootte** met 10, 12, 14, 16, 18, 20, 22, 24, 28, 32, 36, 40 of 48 pixels |
| Tekst kleuren of markeren | De **A** voor de letters of de markeerstift voor de kleur achter de woorden |
| Woorden benadrukken | **Vet**, **Cursief**, **Onderstrepen** of **Doorhalen** |
| Een alinea indelen | Links uitlijnen, centreren, rechts uitlijnen, een opsomming of een genummerde lijst |
| Een link toevoegen | Selecteer de linktekst en kies **Link invoegen**. Vul een volledig adres in, bijvoorbeeld `https://voorbeeld.nl` of `mailto:naam@voorbeeld.nl`. |
| Tekstopmaak verwijderen | Selecteer de woorden en kies **Tekstopmaak wissen**. |

Kies een van de zestien kleuren of gebruik **Andere kleur** voor een eigen tint. Op een smal scherm open je de extra knoppen met **Meer opmaak (⋯)**. De balk bewerkt de berichttekst. Het onderwerp, de handtekening en het oorspronkelijke geciteerde bericht blijven apart.

**Controleer de weergave.** Bij **Meer contrast** of de tekstgrootte **Groot** of **Extra groot** kun je wisselen tussen twee weergaven. Kies **Werkelijke opmaak** voor de ingestelde kleuren en groottes van de mail. Kies **Leesweergave** om met je eigen leesinstellingen verder te schrijven. Wisselen verandert de opmaak van de e-mail zelf niet.

#### Lettertypen per apparaat

Klik boven de berichttekst op de knop links van **Grootte**. Daar kan al een naam zoals **Inter** staan. Het zoekveld herkent ook namen met accenten. Met de pijltjestoetsen blader je door de resultaten, met Enter kies je een naam en met Escape sluit je de lijst.

De lijst combineert de standaardkeuzes met de lettertypefamilies die je apparaat beschikbaar stelt. Zoek bijvoorbeeld op `apt` om Aptos te vinden als het op je apparaat staat. Kies **Vet** of **Cursief** voor de stijl. Maak het zoekveld leeg om de hele lijst weer te zien.

| Waar schrijf je? | Welke lettertypen komen erbij? |
| --- | --- |
| Windows met de MSI of lokale Node.js-installatie | Webshade Mail vraagt Windows om de geïnstalleerde families en kijkt ook in de lettertypemap van je eigen Windows-account. |
| macOS | De Mac-app vraagt de beschikbare families rechtstreeks op bij macOS. |
| Linux, ook op een Chromebook | Het lokale programma vraagt de familienamen op met `/usr/bin/fc-list` van Fontconfig. De Linux-omgeving en Chrome kunnen toegang hebben tot verschillende lettertypen. |
| Android, ook de APK op een Chromebook | De app voegt alleen de familienamen toe die Android beschikbaar stelt. De APK heeft geen toegang tot de volledige lettertypenlijst van ChromeOS. |

**Extra lettertypen via Chrome.** Zie je **Browserlettertypen laden** in de lijst? Klik er alleen op als je de lijst van Chrome wilt toevoegen. Pas na die klik vraagt Webshade Mail de namen op bij de browser. Geef toestemming als Chrome daarom vraagt. Ook als je weigert of de knop ontbreekt, kun je de standaardkeuzes gebruiken.

**Wat ziet de ontvanger?** De opgemaakte mail bevat de naam van het gekozen lettertype. Het lettertypebestand blijft op je apparaat. Ontbreekt het lettertype bij de ontvanger, dan kan het mailprogramma een ander lettertype tonen. Bij weergave als platte tekst vervalt de opmaak.

## 6. Stoppen, bijwerken en een reservekopie

Maak vóór het afsluiten via **Instellingen → Offline & verhuizen** een versleutelde `.wmprofile`-export. Een handmatige kopie moet de hele actieve profielmap bevatten, inclusief `profile-settings.json`. De precieze locatie staat bij **Offline & verhuizen**. Bewaar de export en de wachtzin apart. Kopieer een profielmap alleen als de app volledig is gestopt.

**Windows MSI of Android-APK** — Open **Instellingen → Updates**. Automatisch controleren downloadt of installeert niets zonder je keuze. Rond lopende acties af, pauzeer de accounts en wacht op de bevestiging. Android vraagt ook zelf toestemming voor installatie. Apparaatbeleid blijft gelden. Volg [Updates via GitHub](UPDATES.md). Gebruik je een oude Windows-EXE of weigert de updater de overdracht, volg dan de [Windows-handleiding](WINDOWS-INSTALLER.md) voor handmatige installatie.

**Handmatige installatie met Node.js** — Ga naar **Instellingen → Accounts**. Kies onder de accountlijst **Alle accounts pauzeren** en wacht op de bevestiging. Ga vervolgens naar **Offline & verhuizen → Lokale app afsluiten**. Wacht tot het programma is gestopt. Startte je vanuit Terminal, dan kun je ook **Ctrl+C** gebruiken. Bij het sluiten van alleen de browsertab blijft het lokale programma draaien.

Bewaar je profiel en `.env`. Pak het gecontroleerde pakket uit in een aparte map. Vervang alleen de programmabestanden, behoud `.webshade-profile.json`, `data` en `profiles` en voer `npm ci --omit=dev` opnieuw uit. Voer `npm run setup` niet opnieuw uit. Start daarna met `npm start`. Als je een andere programmamap gebruikt, selecteer je het bestaande profiel met `npm start -- --profile "/pad/naar/profiel"` en maak je de startsnelkoppeling opnieuw. De native updater installeert geen updates voor deze handmatige route.

## Aanvullende route: een externe HTTPS-server

Deze route is voor wie de app bewust vanaf meerdere apparaten via een eigen server wil benaderen. De profielmap staat dan op die server. De offline mogelijkheden op een losse Chromebook zijn daarmee niet dezelfde als bij een Node-installatie op die Chromebook.

De server heeft Node.js 24+, een blijvend proces, blijvende opslag en uitgaande IMAP/SMTP-verbindingen nodig. Stel `PUBLIC_ORIGIN=https://mail.jouwdomein.nl` in en plaats een HTTPS-reverse proxy voor de lokaal luisterende app. Houd `HOST=127.0.0.1` wanneer de proxy op dezelfde server draait. Het meegeleverde `nginx.conf.example` en `docs/webshade-mail.service` zijn uitgangspunten; pas domein, certificaten, gebruikersnaam en Node-pad aan. Alleen een standaard PHP-hostingupload start deze Node-app niet.

Stel `TRUST_PROXY` alleen in voor je daadwerkelijke reverse proxy. De app is bedoeld voor één eigenaar per instantie. Laat meerdere processen niet dezelfde profielmap gebruiken. Een container- of VPS-installatie moet het profiel blijvend opslaan; verwijderen van het gegevensvolume verwijdert ook de lokale mailkopie.

### Verschil met Roundcube

[Roundcube](https://roundcube.net/about/) is webmail voor een webserver met PHP en een database. Webshade Mail gebruikt in de hier beschreven lokale opzet Node.js en een eigen profielmap op je computer. Beide kunnen IMAP-mail tonen, maar het downloaden van Roundcube of het installeren van een webadres levert niet dit lokale Webshade-profiel met de beschreven offline kopie op.
