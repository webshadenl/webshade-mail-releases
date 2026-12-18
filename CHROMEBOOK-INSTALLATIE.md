# Webshade Mail op een Chromebook installeren

Deze handleiding hoort bij het **ChromeOS-pakket van Webshade Mail 0.6.86**. Het lokale mailprogramma draait in de **Linux-omgeving van je Chromebook**. Je bedient het in de gewone Chrome-browser. Accounts, handtekeningen, concepten en opgeslagen mail blijven op je Chromebook staan.

Controleer de beschikbaarheid van dit pakket op [GitHub Releases](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.86). Kies bij **Assets** het bestand **Webshade-Mail-ChromeOS-0.6.86.zip**. Het ZIP-bestand bevat de app, de Nederlandse woordenlijst, de startsnelkoppelingmaker en handleidingen. Node.js en de serverafhankelijkheden installeer je eenmalig zelf; daarvoor is internet nodig.

Zoek je de zelfstandige app die tijdens gebruik geen Linux nodig heeft? Kies dan **Webshade-Mail-0.6.86-Android.apk** en volg [de APK-handleiding](ANDROID-APK.md). Android-ondersteuning en de toegestane installatieroute blijven voorwaarden voor die keuze. Dit document gaat over het afzonderlijke Linux-pakket.

## Agenda’s tonen en verbergen sinds 0.6.14

Open **Agenda’s** boven het agendaoverzicht. Met de vinkjes toon of verberg je de lokale agenda en de geselecteerde Google-agenda’s afzonderlijk; **Alles tonen** maakt ze weer zichtbaar. Kleuren en bronlabels staan ook in afspraken en hun detailvenster. Gelijke Google-agendanamen krijgen een agenda-ID en beperkte schrijfrechten staan als **Alleen lezen** vermeld.

De zichtbaarheid blijft per mailaccount in je profiel bewaard, ook offline en bij profielexport en -import. Verbergen laat de Google-koppeling, selectie en synchronisatie intact. Zie [Agenda en ICS](CALENDAR.md).

## Datum- en mapverbeteringen sinds 0.6.12

De app sorteert berichten op de volledige datum en tijd, inclusief het jaar, van nieuw naar oud. Bij gelijke tijd zorgt de bericht-UID voor een vaste volgorde; berichten zonder bruikbare datum staan onderaan. Meer laden gebruikt dezelfde volgorde. De bestaande lokale mailcache blijft behouden.

De standaardmappen onder Mappen en de Overige mappen op de server zijn afzonderlijk in en uit te klappen. De stand van beide secties wordt per account in het profiel onthouden.

De Linux-route blijft handmatig bijwerken zoals beschreven in hoofdstuk 8. De bestaande interface-, agenda- en weergavefuncties blijven behouden. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.86.md). Zie de [teststatus](TESTSTATUS-0.6.86.md) en [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.86) voor gecontroleerde bouw- en beschikbaarheidsinformatie.

## 1. Controleer of je Chromebook Linux kan gebruiken

Open **Instellingen → Over ChromeOS → Ontwikkelaars → Linux-ontwikkelomgeving → Instellen**. Volg de aanwijzingen. Daarna heb je de app **Terminal** en de locatie **Linux-bestanden** in Bestanden. Google beschrijft deze stappen in [Linux instellen op je Chromebook](https://support.google.com/chromebook/answer/9145439?hl=nl).

Je hoeft hiervoor geen ontwikkelaarsmodus in te schakelen of je Chromebook terug te zetten naar de fabrieksinstellingen. Op een beheerd werk- of schoolapparaat kan de beheerder Linux blokkeren. Ontbreekt de Linux-ontwikkelomgeving op jouw apparaat, dan kun je dit pakket daar niet met deze route gebruiken.

Dit is een installatie voor de Linux-omgeving, geen Android-app, Chrome-extensie of installatiebestand voor ChromeOS zelf. Alleen een snelkoppeling naar de online website installeren voegt het lokale mailprogramma niet toe.

## 2. Pak het programma uit bij Linux-bestanden

1. Download **Webshade-Mail-ChromeOS-0.6.86.zip** van de releasepagina.
2. Open het ZIP-bestand in **Bestanden**. Lees eventueel eerst **LEES-MIJ.txt**.
3. Kopieer de volledige map **webshade-mail** uit het ZIP-bestand naar **Linux-bestanden**. Werk vanuit die gekopieerde map; laat het programma niet in het geopende ZIP-bestand staan.
4. Controleer dat de map onder andere **package.json**, **server**, **dist**, **scripts** en **docs** bevat.

De opdrachten hieronder gaan uit van `webshade-mail` direct onder **Linux-bestanden**. In Terminal heet die locatie `~/webshade-mail`. Laat de map na installatie op dezelfde plek staan.

Heb je Webshade Mail al op deze Chromebook staan? Volg dan eerst [Bijwerken met behoud van je profiel](#8-bijwerken-met-behoud-van-je-profiel), zodat je bestaande gegevens bewaard blijven.

## 3. Installeer Node.js met npm

Webshade Mail heeft **Node.js vanaf versie 24** nodig. Kies een ondersteunde **LTS-versie**, bijvoorbeeld Node.js 24 LTS. Gebruik de [officiële Node.js-downloadpagina](https://nodejs.org/en/download), selecteer **Linux** en volg daar de installatieaanwijzingen met **npm**. Een versiebeheerder zoals nvm is een van de daar aangeboden routes. Installeer Node in de Linux-omgeving van de Chromebook.

De processor bepaalt welke Linux-versie van Node nodig is. Met deze opdracht in Terminal zie je de architectuur:

```bash
uname -m
```

| Uitkomst | Node-download voor Linux |
| --- | --- |
| `x86_64` | x64, voor Intel- of AMD-processors |
| `aarch64` | ARM64 |

Bij een andere uitkomst is de geschiktheid voor dit pakket niet vastgesteld. Installeer dan niet zomaar een x64- of ARM64-bestand. Ook op een ondersteunde architectuur moeten de Linux-omgeving en Node-versie bij elkaar passen. Het pakket is niet op ieder Chromebookmodel afzonderlijk getest.

Controleer na de Node-installatie in Terminal:

```bash
node --version
npm --version
```

De eerste opdracht moet bijvoorbeeld `v24.x.x` of een nieuwere ondersteunde LTS-versie tonen. Een Node-versie onder 24 is onvoldoende. Als een opdracht niet wordt herkend, rond dan de Node-installatie af en open Terminal opnieuw voordat je verdergaat. Alleen het installeren van een oudere `nodejs` uit de standaard pakketbron garandeert geen geschikte versie.

## 4. Richt Webshade Mail eenmalig in

Voer de opdrachten één voor één uit. Ga alleen verder wanneer de vorige opdracht zonder fout is afgerond:

```bash
cd ~/webshade-mail
npm ci --omit=dev
npm run setup
```

`npm ci` haalt de benodigde serveronderdelen van internet. De spellingworker en Nederlandse woordenlijst zitten al in het pakket; je hoeft de app niet te bouwen. Bewaar de volledige map `dist`.

`npm run setup` maakt de lokale configuratie `.env` met willekeurige sleutels en toont een **eenmalige installatiecode**. Kopieer die code voor de eerste opening van je eigen app. Gebruik geen nieuw gegenereerde sleutel voor een bestaand profiel. Als er al een `.env` is, stopt setup zonder die te overschrijven.

Maak daarna het appitem voor de Chromebook-launcher:

```bash
npm run desktop
```

Hiermee wordt **Webshade Mail** als Linux-app toegevoegd. Deze snelkoppeling start het lokale programma én opent de browser. De snelkoppeling onthoudt het pad naar Node en de programmamap. Voer `npm run desktop` opnieuw uit als je de programmamap verplaatst of een andere Node-installatie gaat gebruiken.

Start voor de eerste opening vanuit dezelfde Terminal:

```bash
npm start -- --open
```

Als de browser niet vanzelf opent, open je in Chrome **http://localhost:3000**. De ChromeOS-browser kan een lokale server in de Linux-omgeving bereiken; dit staat beschreven in de [ChromeOS-documentatie over lokale webservers](https://developers.google.com/chromeos/app-development/develop/web-environment).

Vul de installatiecode en je naam in. Kies daarnaast een eigen **appwachtwoord van minimaal 12 tekens**. Dit appwachtwoord opent Webshade Mail; de aanmeldgegevens van je mailbox voeg je daarna afzonderlijk toe.

Met **Aangemeld blijven op dit apparaat** bij inrichting of inloggen blijft je aanmelding ook na het sluiten en opnieuw starten behouden. Deze keuze staat standaard uit en vervalt na 30 dagen zonder gebruik. **Uitloggen** beëindigt haar meteen. Na een profielimport of het wissen van browsergegevens log je opnieuw in.

Laat Terminal open zolang je vanuit Terminal werkt. Na deze eerste inrichting kun je de app afsluiten via **Instellingen → Offline & verhuizen → Lokale app afsluiten** en voortaan starten met **Webshade Mail** in de Chromebook-launcher. De Linux-omgeving moet actief zijn zolang je de app gebruikt. Alleen de browsertab sluiten stopt het lokale programma niet.

## 5. Gmail en andere accounts toevoegen

Open de app en kies **Account toevoegen**. Ieder account krijgt een eigen inbox en mappen. Wissel links van account of open **Alle inboxen** om de berichten uit meerdere inboxen samen te bekijken.

Voor Gmail zijn er twee routes:

- **Aanmelden met Google** vraagt een ingestelde Google OAuth-client. Die gegevens zijn persoonlijk aan jouw installatie; het downloadpakket bevat ze niet. Volg [Google OAuth instellen](GOOGLE-OAUTH.md).
- **Een Google-appwachtwoord** kan worden gebruikt wanneer jouw Google-account dat ondersteunt. Daarvoor is tweestapsverificatie nodig; de optie kan bij bepaalde accounts ontbreken. Gebruik geen gewoon Google-wachtwoord in het appwachtwoordveld. Zie [Google: inloggen met appwachtwoorden](https://support.google.com/accounts/answer/185833?hl=nl).

Met **Serverinstellingen zoeken** kan de app instellingen voor je e-maildomein voorstellen. In een leeg of onaangepast formulier kunnen ze direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Controleer de gegevens; pas met **Verbinden en opslaan** wordt het account verbonden. Alleen het domein gaat naar de configuratiebronnen; het zoeken meldt je niet aan en verstuurt geen wachtwoord of mail. Niet ieder domein wordt herkend. Je kunt de IMAP- en SMTP-instellingen ook zelf van je provider overnemen. Bij toevoegen controleert de app de verbinding; hij verstuurt daarbij geen testmail. Stel daarna per account je handtekeningen in. Meer uitleg staat in [de algemene installatiehandleiding](INSTALLATIE.md#4-echte-accounts-verbinden).

### E-mail opmaken

Ga naar **Instellingen → Opstellen** voor de [standaardopmaak per account](INSTALLATIE.md#standaardopmaak-per-account). Kies **Alle accounts** voor de algemene opmaak. Je kunt voor één account bijvoorbeeld alleen **Antwoorden en doorsturen** aanpassen. Controleer het voorbeeld en kies **Opslaan**.

Selecteer woorden met de muis of houd op een aanraakscherm een woord in de berichttekst ingedrukt. Kies een lettertype, grootte, tekstkleur of markeerkleur. Bij een smal venster staan de extra knoppen onder **Meer opmaak (⋯)**. Je kunt in het formulier scrollen als de adresvelden en het onderwerp veel ruimte innemen. [Alle opmaakmogelijkheden](INSTALLATIE.md#een-bericht-opmaken).

Open de lettertypeknop links van de grootte en typ een deel van de naam om de lijst te doorzoeken. Webshade Mail gebruikt in Linux `/usr/bin/fc-list` van Fontconfig. Voer `fc-list --format='%{family[0]}\n' | sort -u` uit in Terminal om te zien welke families Linux kent. Chrome op je Chromebook kan andere lettertypen beschikbaar hebben.

Zie je **Browserlettertypen laden**? Klik erop als je ook de lijst van Chrome wilt gebruiken. Pas na je klik vraagt Webshade Mail Chrome om de namen. Geef toestemming als Chrome daarom vraagt. De standaardkeuzes blijven beschikbaar als je weigert of de knop ontbreekt. Gebruik je de APK? Die kan alleen de familienamen toevoegen die Android beschikbaar stelt.

### Berichten selecteren

Gebruik je de mobiele weergave op een aanraakscherm? Houd een bericht ingedrukt tot het vinkje verschijnt. Tik op andere berichten om ze ook te selecteren of tik nogmaals op een bericht om het vinkje weg te halen. Met **Klaar** beëindig je de selectie.

In de desktopweergave selecteer je berichten met de selectievakjes. Klik met de rechtermuisknop op een bericht om het contextmenu te openen.

## 6. Mail beschikbaar maken zonder internet

Toegevoegde Gmail- en IMAP-accounts worden automatisch op de achtergrond gesynchroniseerd. Dat begint bij het starten van de lokale app en na toevoegen of wijzigen van een account. Terwijl de app online draait, wordt de kopie regelmatig bijgewerkt. Ook accounts waarvan je de inbox niet hebt geopend, worden meegenomen.

Vanaf 0.6.16 haalt de app eerst de headers op, te beginnen met INBOX. Berichten worden daardoor zichtbaar zonder dat hun inhoud of bijlagen eerst moeten worden gedownload. Open een bericht online om de inhoud veilig lokaal op te slaan. Bijlagen worden alleen op aanvraag gedownload. Alleen reeds opgehaalde inhoud is offline leesbaar. Controleer vóór offline gebruik of de kopie klaar is:

1. Open **Instellingen → Accounts**. Bij ieder account zie je de status en het tijdstip van de synchronisatie.
2. Klap **Synchronisatie** open voor de voortgang en eventuele fouten. Met **Status vernieuwen** lees je de status uit. Met **Nu synchroniseren** haal je meteen mail op.
3. Bij **Berichtenlijst bijgewerkt** zijn de berichtkoppen beschikbaar. Open de berichten en bijlagen die je offline wilt lezen terwijl je nog verbinding hebt.
4. Test de lokale kopie via **Instellingen → Offline & verhuizen → Alleen lokaal werken**.

Zolang het lokale programma draait, kun je opgeslagen berichten en bijlagen lezen en concepten bewaren zonder internet. Voor nieuwe mail en verzenden heb je internet nodig. Verstuur een bewaard concept zelf wanneer je weer verbinding hebt.

De Nederlandse spellinghulp werkt met de meegeleverde woordenlijst. Voorlezen werkt met een lokale Nederlandse stem die Chrome op jouw apparaat beschikbaar stelt. Zie [Typehulp](TYPHULP.md), [Voorlezen](VOORLEZEN.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md).

**De eerste installatie is geen offline installatie.** Je hebt internet nodig voor het aanzetten en inrichten van Linux, het installeren van Node en `npm ci`. Als de app is geïnstalleerd en je mail is gesynchroniseerd, hoeven die stappen niet bij elke start opnieuw te worden uitgevoerd.

## 7. Profiel bewaren of verhuizen

Bij deze installatie staat het eerste profiel standaard in `~/webshade-mail/data`. Na import kan een andere profielmap actief zijn. De exacte locatie staat in **Offline & verhuizen**. De actieve profielkeuze staat buiten het profiel in `.webshade-profile.json` in de programmamap.

Maak via **Profiel exporteren** een beveiligd **.wmprofile**-bestand en bewaar de gekozen backupwachtzin. De export bevat je accounts, handtekeningen, concepten, bewaarde voorkeuren, persoonlijke woorden en daadwerkelijk opgeslagen mail en bijlagen. Op een nieuwe Chromebook installeer je de app, richt je die eerst in en importeer je dit bestand. Na de vereiste herstart gebruik je het appwachtwoord van het geïmporteerde profiel.

Bewaar een belangrijke reservekopie ook buiten de Linux-omgeving, bijvoorbeeld op een eigen externe schijf. Het verwijderen van de Linux-omgeving verwijdert ook de daarin opgeslagen app en profielen. Een export met onvolledig gesynchroniseerde mail bevat alleen wat al lokaal stond. Zie [de volledige verhuisinstructies](PROFIEL-EN-OFFLINE.md).

## 8. Bijwerken met behoud van je profiel

Het ChromeOS-pakket wordt **handmatig bijgewerkt**. De ingebouwde Windows-updater installeert geen updates in de Linux-omgeving en werkt ChromeOS zelf niet bij.

1. Maak eerst een `.wmprofile`-export en controleer waar je actieve profiel staat. Bewaar je concepten en rond synchronisatie af.
2. Kies **Lokale app afsluiten** en wacht op de bevestiging. Startte je via Terminal, dan kun je ook **Ctrl+C** gebruiken.
3. Download het nieuwe **Webshade-Mail-ChromeOS-[versie].zip** van [GitHub Releases](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.86). Pak dit eerst uit in een **andere map**.
4. Kopieer de nieuwe programmabestanden naar je bestaande `~/webshade-mail` en vervang de oude programmabestanden. Voeg de nieuwe mappen samen met de bestaande. **Verwijder de bestaande programmamap niet.** Het releasepakket bevat geen persoonlijke `.env`, `.webshade-profile.json`, `data` of `profiles`: behoud deze bestanden en mappen, en behoud ieder ander actief profielpad.
5. Voer daarna in Terminal uit:

```bash
cd ~/webshade-mail
npm ci --omit=dev
npm run desktop
npm start -- --open
```

Voer **niet opnieuw `npm run setup`** uit. Je bestaande configuratie en profiel blijven in gebruik. Voor het downloaden van de update en de serveronderdelen is internet nodig. Controleer na de update of je accounts, handtekeningen en enkele opgeslagen berichten zichtbaar zijn.

Gebruik je bewust een andere programmamap, selecteer dan het bestaande profiel volgens [de profielhandleiding](PROFIEL-EN-OFFLINE.md#6-de-volledige-profielmap-kopiëren). Verwijder de oude installatie en je reservekopie pas nadat de nieuwe goed werkt. Start nooit twee appprocessen die tegelijk hetzelfde profiel gebruiken.

## 9. Als iets niet opent

| Probleem | Volgende stap |
| --- | --- |
| Linux-ontwikkelomgeving ontbreekt | Controleer ondersteuning voor het apparaat en eventuele beperkingen van de beheerder. |
| `node` of `npm` niet gevonden | Rond de Linux-installatie van Node met npm af, open Terminal opnieuw en controleer de versies. |
| Een melding over de Node-versie | Gebruik Node.js 24 of een nieuwere ondersteunde LTS-versie; voer daarna `npm ci --omit=dev` opnieuw uit. |
| `package.json` niet gevonden | Gebruik `cd ~/webshade-mail` en controleer dat je de volledige map uit het ZIP-bestand hebt gekopieerd. |
| De snelkoppeling opent niets | Start vanuit Terminal met `npm start -- --open` om de melding te lezen. Maak de snelkoppeling opnieuw na verplaatsen van de app of wijzigen van Node. |
| `localhost:3000` is niet bereikbaar | Start Webshade Mail via de launcher of Terminal en controleer of de Linux-omgeving draait. |
| Poort 3000 is al in gebruik | Sluit de andere lokale app of Webshade Mail-installatie voordat je deze start. |
| Een bericht of bijlage ontbreekt offline | Open de mail of bijlage online. Controleer bij problemen **Instellingen → Accounts → Synchronisatie**. |

De app is bedoeld voor lokale bediening op dezelfde Chromebook. Het adres `localhost` op een andere computer opent niet jouw Chromebook-installatie. Geef een ander persoon het oorspronkelijke downloadpakket; deel daarvoor niet je eigen profiel, `.env`, installatiecode of exportbestand.
