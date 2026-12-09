# Webshade Mail installeren en gebruiken op Windows

Deze handleiding beschrijft de **handmatige installatie vanuit het ZIP-pakket**. Voor Windows 10/11 op een 64-bits Intel- of AMD-pc is er vanaf versie 0.4.0 ook een installatiebestand dat de benodigde onderdelen meelevert: volg daarvoor [Windows installeren met de installer](WINDOWS-INSTALLER.md). Bij die route zijn de Node.js- en PowerShell-stappen hieronder niet nodig.

De **Windows-installer sinds 0.5.0** ondersteunt daarnaast bijwerken via **Instellingen → Updates**. Die functie gebruikt de openbare [GitHub-releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/latest), zonder GitHub-account. Bij de handmatige ZIP-installatie hieronder vervang je programmabestanden zelf; de Windows-updater kan deze installatie niet bijwerken. Overstappen vanuit deze route gaat via profiel-export en -import, zoals beschreven in de [installerhandleiding](WINDOWS-INSTALLER.md). Krijg je in een bestaande installer-versie de overdrachtsmelding bij bijwerken, volg dan [de eenmalige handmatige herstelroute](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

Met de handmatige stappen draait Webshade Mail op je eigen Windows-pc. Chrome opent de bediening op **http://localhost:3000**. Accounts, handtekeningen, concepten en gesynchroniseerde mail staan in een lokale profielmap. Voor deze handmatige installatie, nieuwe mail ophalen en verzenden is internet nodig; eerder volledig opgeslagen mail kun je daarna offline gebruiken.

Je hebt geen hostingpakket of domeinnaam nodig. De online demo op `chatgpt.site` blijft een voorbeeldomgeving.

## Agenda’s tonen en verbergen sinds 0.6.14

Open **Agenda’s** boven het agendaoverzicht. Met de vinkjes toon of verberg je de lokale agenda en de geselecteerde Google-agenda’s afzonderlijk; **Alles tonen** maakt ze weer zichtbaar. Kleuren en bronlabels staan ook in afspraken en hun detailvenster. Gelijke Google-agendanamen krijgen een agenda-ID en beperkte schrijfrechten staan als **Alleen lezen** vermeld.

De zichtbaarheid blijft per mailaccount in je profiel bewaard, ook offline en bij profielexport en -import. Verbergen laat de Google-koppeling, selectie en synchronisatie intact. Zie [Agenda en ICS](CALENDAR.md).

Zie de [teststatus](TESTSTATUS-0.6.15.md) en [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.15) voor gecontroleerde bouw- en beschikbaarheidsinformatie.

## 1. Installeer Node.js

Open de [officiële Node.js-downloadpagina](https://nodejs.org/en/download), kies Windows en installeer een ondersteunde **LTS-versie vanaf Node.js 24** met het `.msi`-installatiebestand. Laat npm mee installeren. Open na installatie een nieuw terminalvenster, zodat Windows de nieuwe opdrachten herkent.

## 2. Pak het programma helemaal uit

Download [Webshade Mail 0.6.15](https://webshade-mail-raymond-8dec.twiggyrhino8.chatgpt.site/downloads/webshade-mail-0.6.15.zip). Kies in Verkenner met de rechtermuisknop **Alles uitpakken** en bewaar de programmamap op een vaste plek binnen je eigen gebruikersmap.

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

## 5. Een eerste proef

Gebruik een tweede adres dat je beheert:

1. Open je toegevoegde account en controleer de inbox.
2. Maak bij **Handtekeningen** een handtekening en kies de standaard voor nieuwe berichten en antwoorden.
3. Maak een testbericht en controleer bij **Van** het juiste account.
4. Typ `berciht` en een spatie. Met automatische typehulp aan hoort dat `bericht` te worden. Probeer **Ongedaan maken** en **Controleer spelling**.
5. Beoordeel **A+**, **A−**, **Meer contrast** en de luidsprekerknop voor voorlezen. Stem en tempo staan in Instellingen. Het ontbreken van een lokale Nederlandse stem blokkeert mailgebruik niet; zie [Voorlezen](VOORLEZEN.md).
6. Verstuur het testbericht zelf naar je tweede adres. Controleer ontvangst, afzender, handtekening en Verzonden.
7. Beantwoord de mail vanuit dat tweede account en controleer of het antwoord aankomt.
8. Voeg eventueel een tweede account toe en wissel links tussen de afzonderlijke inboxen en handtekeningen.

## 6. Een volledige lokale kopie maken

Vanaf 0.5.1 synchroniseert de app alle toegevoegde Gmail- en IMAP-accounts automatisch, inclusief beschikbare selecteerbare mappen, berichtinhoud en bijlagen. Na een geslaagde ronde wordt normaal ongeveer iedere vijf minuten gecontroleerd zolang het lokale programma draait. Al bewaarde inhoud en bijlagen worden hergebruikt.

Open **Instellingen → Offline & verhuizen** en bekijk de status per account. Kies eventueel **Nu synchroniseren** voor een extra ronde. Laat de pc, verbinding en app aan totdat de eerste synchronisatie klaar is; een grote mailbox vraagt tijd en opslagruimte.

Controleer de status **Volledige lokale kopie bewaard**. Bij **Gedeeltelijke lokale kopie bewaard** ontbreken onderdelen; bekijk de melding en werk de kopie later opnieuw bij. De status noemt de mail die tijdens die synchronisatie gevonden is, niet toekomstige berichten.

Zet **Synchronisatie pauzeren (lokale modus)** aan en probeer enkele berichten en bijlagen. Je kunt lokaal zoeken en concepten schrijven en bewaren. Verbreek desgewenst voor deze proef internet, terwijl Webshade Mail op de pc blijft draaien. Nieuwe mail en verzenden vereisen internet. Een concept wordt niet automatisch later verzonden.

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

Open **Offline & verhuizen**, kies **Alle accounts pauzeren**, wacht op de bevestiging en kies **Profiel exporteren**. Gebruik een eigen wachtzin van minimaal 12 tekens en bewaar het `.wmprofile`-bestand en de wachtzin zorgvuldig.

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
| Een offline bericht of bijlage ontbreekt | Controleer de synchronisatiestatus en werk het account online opnieuw bij. |
| Een geïmporteerd profiel vraagt een ander appwachtwoord | Gebruik het oorspronkelijke appwachtwoord; de backupwachtzin opent alleen het exportbestand. |
| Voorlezen heeft geen stem | Bekijk [de steminstellingen](VOORLEZEN.md). Een systeemstem verschijnt niet altijd in de browser. |

Deel bij hulpvragen de foutmelding en je handeling, zonder wachtwoorden, installatiecode of inhoud van je profielinstellingen.

## Daarna op je Chromebook

Kies de [zelfstandige Android-app](ANDROID-APK.md) op een Chromebook met geschikte Android-ondersteuning, of de [Linux-installatie](CHROMEBOOK-INSTALLATIE.md). De APK kan vanwege ChromeOS-beleid niet op ieder apparaat direct worden geïnstalleerd; lees de installatievoorwaarden. Neem je `.wmprofile`-bestand mee en importeer het in de gekozen lokale app. Het Windows-programma hoeft daarna niet te draaien om de opgeslagen kopie op de Chromebook te gebruiken.
