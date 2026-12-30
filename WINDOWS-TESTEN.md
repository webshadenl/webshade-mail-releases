# Webshade Mail installeren en gebruiken op Windows

Wil je Webshade Mail op Windows 10 of 11 x64 als zelfstandige app gebruiken? Volg dan de [Windows-handleiding voor de MSI](WINDOWS-INSTALLER.md). De MSI is niet digitaal ondertekend. Laat Defender ingeschakeld, laat geblokkeerde bestanden in quarantaine en gebruik de Windows-installer van 0.6.67 niet.

Deze handleiding beschrijft de handmatige Windows-installatie vanuit het universele ZIP-pakket van 0.6.143. Hiervoor heb je Node.js nodig. De handmatige versie heeft een eigen profiel en geen ingebouwde installatie van updates. Bewaar eerst een versleutelde export van je bestaande profiel als dit veilig kan. Sluit de oude installatie volledig af. Start een eerder door Defender geblokkeerde versie niet opnieuw.

Met de handmatige stappen draait Webshade Mail op je eigen Windows-pc. Chrome opent de bediening op **http://localhost:3000**. Accounts, handtekeningen, concepten en gesynchroniseerde mail staan in een lokale profielmap. Voor deze handmatige installatie, nieuwe mail ophalen en verzenden is internet nodig; eerder volledig opgeslagen mail kun je daarna offline gebruiken.

Je hebt geen hostingpakket of domeinnaam nodig. De online demo op `chatgpt.site` blijft een voorbeeldomgeving.

## 1. Installeer Node.js

Open de [officiële Node.js-downloadpagina](https://nodejs.org/en/download), kies Windows en installeer een ondersteunde **LTS-versie vanaf Node.js 24** met het `.msi`-installatiebestand. Laat npm mee installeren. Open na installatie een nieuw terminalvenster, zodat Windows de nieuwe opdrachten herkent.

## 2. Pak het programma helemaal uit

Download [webshade-mail-0.6.143.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/webshade-mail-0.6.143.zip) en [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.143/SHA256SUMS.txt) van de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.143). Gebruik het bronpakket onder **Assets**. Open PowerShell in de downloadmap.

```powershell
Get-FileHash -Algorithm SHA256 .\webshade-mail-0.6.143.zip
```

Vergelijk **Hash** met de regel voor `webshade-mail-0.6.143.zip` in `SHA256SUMS.txt`. **Stop bij een afwijking.** Kies in Verkenner met de rechtermuisknop **Alles uitpakken** en bewaar de programmamap op een vaste plek binnen je eigen gebruikersmap.

Open de map waarin `package.json` staat. Daar staan ook `server`, `dist`, `scripts`, `docs` en `Start-Webshade.cmd`. Werk niet in het zipbestand of alleen in `dist`.

Typ in de adresbalk van Verkenner `powershell` en druk op Enter, of kies **Openen in Terminal** wanneer Windows dat aanbiedt. Controleer:

```powershell
node --version
npm.cmd --version
```

De eerste opdracht moet minimaal `v24` laten zien. `npm.cmd` werkt ook wanneer PowerShell `npm.ps1` niet wil uitvoeren; je hoeft het beveiligingsbeleid daarvoor niet te veranderen.

## 3. Eerste inrichting

Voer achtereenvolgens uit en wacht telkens tot de opdracht klaar is:

```powershell
npm.cmd ci --omit=dev
npm.cmd run setup
```

De eerste opdracht installeert de serveronderdelen. Spellinghulp en Nederlandse woordenlijst zijn meegeleverd.

De tweede opdracht maakt `.env` en toont een **installatiecode**. Houd die bij de hand. De standaardinstellingen zijn al goed:

```dotenv
HOST=127.0.0.1
PORT=3000
PUBLIC_ORIGIN=http://localhost:3000
```

Laat de gegenereerde `ENCRYPTION_KEY` en `SETUP_TOKEN` staan. Een bestaand `.env` wordt niet overschreven. Als de eerste inrichting nog niet klaar was, staat de installatiecode daar bij `SETUP_TOKEN`.

Start:

```powershell
npm.cmd start
```

Open **http://localhost:3000** in Chrome en laat het terminalvenster open. Vul bij de eerste opening je installatiecode en naam in en kies een apart appwachtwoord van minimaal 12 tekens. Dat is het wachtwoord voor jouw Webshade Mail-profiel.

Met **Aangemeld blijven op dit apparaat** kun je op je eigen pc je aanmelding na sluiten en opnieuw starten behouden. Deze keuze staat standaard uit, vervalt na 30 dagen zonder gebruik en eindigt meteen bij **Uitloggen**. Een profielimport vraagt opnieuw inloggen.

## 4. Mailaccounts toevoegen

Kies **Account toevoegen** en daarna Gmail of IMAP. Geef elk account een herkenbare naam, bijvoorbeeld Privé of Werk.

Voor **Aanmelden met Google** volg je [Google OAuth instellen](GOOGLE-OAUTH.md). De lokale redirect-URI is `http://localhost:3000/api/oauth/gmail/callback`. Als het profiel al bestaat en je nieuwe Google-clientgegevens in `.env` hebt gezet, sluit je de app en voer je uit:

```powershell
npm.cmd run configure-google
```

Start daarna opnieuw. De OAuth-handleiding beschrijft de benodigde Google-projectinstellingen.

Je kunt ook een Google-appwachtwoord gebruiken als jouw account dat toestaat. Hiervoor is tweestapsverificatie nodig. Gebruik het Google-appwachtwoord, niet je gewone Google-wachtwoord; zie de [officiële Google-uitleg](https://support.google.com/accounts/answer/185833?hl=nl).

Bij **Serverinstellingen zoeken** kan de app de instellingen voor je e-maildomein voorstellen. In een leeg of onaangepast formulier kunnen de gevonden waarden direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Controleer de gegevens; pas met **Verbinden en opslaan** wordt het account verbonden. Het zoeken verstuurt geen wachtwoord en meldt je niet aan; alleen het domein gaat naar configuratiebronnen. Handmatig de instellingen van je provider overnemen blijft mogelijk. Vaak gebruikt IMAP poort 993 met TLS en SMTP poort 465 met TLS of 587 met STARTTLS. Afwijkende SMTP-aanmeldgegevens kunnen apart worden ingevuld. Het toevoegen controleert de verbindingen en verstuurt nog geen testbericht.

## Agenda’s tonen en verbergen

Open **Agenda** vanuit een willekeurige mailbox. Je ziet de lokale agenda’s en de geselecteerde Google-agenda’s van alle accounts samen. Kies **Agenda’s** om ze afzonderlijk te tonen of te verbergen. Met **Alles tonen** maak je ze weer zichtbaar. Verbergen laat de Google-koppeling en synchronisatie intact. Kies bij meerdere accounts voor een nieuwe afspraak of ICS-import eerst het gewenste account. Zie [Agenda en ICS](CALENDAR.md).

## 5. Een eerste proef

Gebruik voor deze proef een tweede adres dat je zelf beheert.

1. Open je toegevoegde account en controleer de inbox.
2. Maak bij **Handtekeningen** een handtekening en kies de standaard voor nieuwe berichten en antwoorden.
3. Maak een testbericht en controleer bij **Van** het juiste account. Vul **Aan** en **Onderwerp** in. Klik op **Cc / Bcc** om de extra adresvelden te tonen.
4. Typ `berciht` en een spatie. Met automatische typehulp aan hoort dat `bericht` te worden. Probeer **Ongedaan maken** en **Controleer spelling**.
5. Beoordeel **A+**, **A−**, **Meer contrast** en de luidsprekerknop voor voorlezen. Stem en tempo staan in Instellingen. Het ontbreken van een lokale Nederlandse stem blokkeert mailgebruik niet; zie [Voorlezen](VOORLEZEN.md).
6. Typ een datum en selecteer die. Open **Lettertype**, typ een deel van de naam van een geïnstalleerd Windows-lettertype en kies het uit de lijst. Probeer bijvoorbeeld Aptos als dit op je computer staat. Webshade Mail zoekt ook naar lettertypen van je eigen Windows-account. Kies **18 px** en een tekstkleur via de **A**. Bij **Meer contrast** kun je met **Werkelijke opmaak** de kleur controleren en met **Leesweergave** terug naar je eigen instellingen. [Meer over de opmaakbalk](INSTALLATIE.md#een-bericht-opmaken).
7. Verstuur het testbericht zelf naar je tweede adres. Controleer ontvangst, opmaak, afzender, handtekening en Verzonden.
8. Beantwoord de mail vanuit dat tweede account en controleer of het antwoord aankomt.
9. Voeg eventueel een tweede account toe en wissel links tussen de afzonderlijke inboxen en handtekeningen.

**De standaardopmaak controleren.** Kies bij **Instellingen → Opstellen** voor **Alle accounts** een lettergrootte van 16 px voor beide soorten berichten en klik op **Opslaan**. Kies daarna één account en stel alleen voor **Nieuwe berichten** een eigen grootte van 18 px in. Sla op en maak met dat account een nieuw bericht. Controleer de 18 px in de opmaakbalk. Open een antwoord vanaf hetzelfde account en controleer de 16 px. [Uitleg over de standaardopmaak per account](INSTALLATIE.md#standaardopmaak-per-account).

## 6. Mail voorbereiden voor offline gebruik

Standaard controleert de app periodiek op nieuwe mail. Kies bij **Instellingen → Accounts → Nieuwe mail ophalen** desgewenst **Direct via IMAP IDLE + periodiek**. De periodieke controle blijft ook dan actief. Kies **Nu synchroniseren** of **Vernieuwen** om direct te controleren. Bij het openen van een map vraagt de app de nieuwste berichtkoppen op. De planning van de agenda blijft gelijk.

Ga naar **Instellingen → Accounts** om de status en het tijdstip bij ieder account te zien. Klap **Synchronisatie** open voor de voortgang, de volgende controle en eventuele fouten. Kies **Status vernieuwen** om de stand op te vragen of **Nu synchroniseren** om meteen nieuwe mail op te halen.

Bij **Berichtenlijst bijgewerkt** zijn de berichtkoppen opgeslagen. Open online enkele berichten en bijlagen die je straks wilt lezen.

Zet **Instellingen → Offline & verhuizen → Alleen lokaal werken** aan. Controleer of je de eerder geopende berichten en bijlagen kunt lezen. Je kunt lokaal zoeken en concepten bewaren. Voor nieuwe mail en verzenden heb je internet nodig. Een bewaard concept verstuur je later zelf.

De volledige uitleg staat in [Profiel en offline mail](PROFIEL-EN-OFFLINE.md).

## 7. Later starten en stoppen

Na de eerste installatie kun je in Verkenner dubbelklikken op **Start-Webshade.cmd**. Dit start het lokale programma en opent je browser. Laat het bijbehorende opdrachtvenster open. Maak desgewenst een Windows-snelkoppeling naar dit bestand; laat de programmamap op dezelfde plek staan.

Vanuit PowerShell werkt ook:

```powershell
npm.cmd start
```

`npm.cmd ci` en `npm.cmd run setup` zijn niet nodig bij iedere start.

Stop via **Instellingen → Offline & verhuizen → Lokale app afsluiten** en wacht op de bevestiging. Je kunt ook **Ctrl+C** in het opdrachtvenster gebruiken. Bevestig het beëindigen van de batchtaak als Windows daarom vraagt. Alleen de browsertab sluiten stopt het mailprogramma niet.

## 8. Profiel meenemen of een reservekopie maken

Open **Instellingen → Accounts** en kies **Alle accounts pauzeren**. Wacht op de bevestiging en ga naar **Offline & verhuizen → Profiel exporteren**. Gebruik een eigen wachtzin van minimaal 12 tekens en bewaar het `.wmprofile`-bestand en de wachtzin zorgvuldig.

Installeer op een andere pc hetzelfde programma, richt die lokale app eerst in en importeer het bestand vanuit **Offline & verhuizen**. De import maakt een nieuwe profielmap. Klik daarna op **App herstarten en profiel openen**, of sluit het programma helemaal af en start opnieuw. Alleen de pagina verversen is niet genoeg. Je logt in met het appwachtwoord van het oude profiel.

Een volledige profielmap kopiëren kan ook, nadat het programma is gestopt. Selecteer de kopie vanuit de programmamap met bijvoorbeeld:

```powershell
npm.cmd start -- --profile "C:\Users\JouwNaam\Documenten\Webshade-profiel"
```

Pas het voorbeeldpad aan. De app onthoudt deze keuze. Neem alle profielbestanden mee, waaronder `profile-settings.json`; de map bevat de sleutel en accountgegevens. Zie [Profiel en offline mail](PROFIEL-EN-OFFLINE.md) voor de verschillen tussen een mapkopie, beveiligde export en het delen van alleen het programma.

## 9. Als iets niet lukt

| Wat je ziet | Wat je kunt controleren |
| --- | --- |
| `node` of `npm.cmd` wordt niet herkend | Installeer Node.js inclusief npm en open daarna een nieuwe terminal. |
| `package.json` ontbreekt | Open de terminal in de volledig uitgepakte programmamap. |
| PowerShell weigert `npm.ps1` | Gebruik `npm.cmd`. |
| `localhost:3000` is niet bereikbaar | Controleer of het lokale programma draait en of het opdrachtvenster een fout toont. |
| De poort is bezet | Er kan al een instantie draaien. Open die bestaande app of stop haar voordat je een ander profiel kiest. |
| Er wordt een andere oorsprong gemeld | Gebruik exact `http://localhost:3000` en dezelfde waarde voor `PUBLIC_ORIGIN`. |
| Je ziet voorbeeldmails | Je hebt de demo of een los bestand uit `dist` geopend. Gebruik de lokale Node-app. |
| Een offline bericht of bijlage ontbreekt | Open de mail of bijlage online. Controleer bij problemen **Instellingen → Accounts → Synchronisatie**. |
| Een geïmporteerd profiel vraagt een ander appwachtwoord | Gebruik het oorspronkelijke appwachtwoord; de backupwachtzin opent alleen het exportbestand. |
| Voorlezen heeft geen stem | Bekijk [de steminstellingen](VOORLEZEN.md). Een systeemstem verschijnt niet altijd in de browser. |

Deel bij hulpvragen de foutmelding en je handeling, zonder wachtwoorden, installatiecode of inhoud van je profielinstellingen.

## Daarna op je Chromebook

Kies de [zelfstandige Android-app](ANDROID-APK.md) op een Chromebook met geschikte Android-ondersteuning, of de [Linux-installatie](CHROMEBOOK-INSTALLATIE.md). De APK kan vanwege ChromeOS-beleid niet op ieder apparaat direct worden geïnstalleerd; lees de installatievoorwaarden. Neem je `.wmprofile`-bestand mee en importeer het in de gekozen lokale app. Het Windows-programma hoeft daarna niet te draaien om de opgeslagen kopie op de Chromebook te gebruiken.
