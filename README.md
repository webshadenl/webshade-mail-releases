# Webshade Mail — Windows- en Chromebook-downloads

Webshade Mail is een Nederlandstalige mailapp die op je eigen computer draait. Gmail- en IMAP-accounts hebben ieder een eigen inbox en eigen handtekeningen. De app biedt Nederlandse spellinghulp, grote tekst, instelbaar contrast, voorlezen met een lokale Nederlandse stem en opgeslagen mail voor offline gebruik.

Deze openbare repository is de vaste downloadbron voor Windows en Chromebook en de updatebron voor de Windows-app. Je hebt geen GitHub-account nodig om de installer te downloaden of updates te ontvangen. Je mail, accountgegevens en lokale profiel worden niet in deze repository opgeslagen.

## Downloaden en installeren

**[Open de nieuwste Windows-release](https://github.com/webshadenl/webshade-mail-releases/releases/latest)** en kies onder **Assets** het bestand **Webshade-Mail-Setup-0.5.0-x64.exe** voor versie 0.5.0. Bij latere versies verandert het versienummer in de bestandsnaam.

Het installatiebestand is bedoeld voor Windows 10/11 op een 64-bits Intel- of AMD-pc. Node.js, de programmaonderdelen en de Nederlandse woordenlijst worden meegeleverd; je hoeft geen terminalopdrachten uit te voeren. Na downloaden kan de installer zonder internet worden uitgevoerd.

1. Download de `.exe` en open het bestand.
2. Volg de installatie voor je eigen Windows-gebruiker.
3. Open **Webshade Mail** via het startmenu of de meegeleverde bureaubladsnelkoppeling.
4. De lokale app opent in je browser op `http://localhost:3000`. Kies bij de eerste opening je naam en een appwachtwoord van minimaal 12 tekens.
5. Voeg daarna je eigen mailaccounts toe. Bewaar ieder account via **Instellingen → Offline & verhuizen** als je berichten en bijlagen zonder internet wilt kunnen lezen.

Gebruik de `.exe` bij **Assets**. GitHubs automatisch aangeboden **Source code (zip)** en **Source code (tar.gz)** bevatten de inhoud van deze release-repository en zijn geen Windows-installatiepakket.

De installer is op dit moment niet digitaal ondertekend. Windows kan daarom een onbekende uitgever melden. De volledige installatie- en updateroute moet nog op een echte Windows-pc worden gecontroleerd.

## Installeren op een Chromebook

Download bij [release 0.5.0](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.0) onder **Assets** het bestand **Webshade-Mail-ChromeOS-0.5.0.zip**. Lees **Webshade-Mail-ChromeOS-0.5.0-LEES-MIJ.txt**; deze handleiding staat los bij de release en zit in het pakket.

De app draait lokaal in de **Linux-ontwikkelomgeving van ChromeOS** en opent in Chrome op `http://localhost:3000`. De eerste installatie vereist internet, Node.js 24 of hoger en npm. Daarna blijven opgeslagen berichten en bijlagen zonder internet leesbaar. In versie 0.5.0 start je volledige synchronisatie per account via **Instellingen → Offline & verhuizen**. Chromebook-updates installeer je handmatig met een nieuw pakket. Installatie op een echte Chromebook is nog niet geverifieerd.

## Bijwerken vanuit de Windows-app

Vanaf versie **0.5.0** open je **Instellingen → Updates**. Met de standaardvoorkeur controleert de app bij het openen en daarna ongeveer iedere zes uur op nieuwe stabiele versies. Recente controles worden opnieuw gebruikt. Een nieuwe versie verschijnt met wijzigingsnotities en downloadgrootte.

Je kiest zelf **Update downloaden** en daarna **Bijwerken en opnieuw starten**. Er wordt nooit automatisch gedownload of geïnstalleerd. Vóór installatie worden een open concept en voorkeuren bewaard; daarna sluit de lokale app kort af en opent opnieuw. Opnieuw inloggen kan nodig zijn.

Zonder internet of met **Alleen lokale mail gebruiken** ingeschakeld begint geen updatecontrole of download. Een volledig gedownloade en gecontroleerde update kan wel offline worden geïnstalleerd. Je accounts, handtekeningen en opgeslagen mail blijven in je bestaande profiel staan.

**Heb je de Windows-installer van 0.4.0?** Installeer 0.5.0 één keer met de hand over die installatie, nadat je de lokale app hebt afgesloten. Doe dit als dezelfde Windows-gebruiker. Je profiel wordt opnieuw gebruikt; daarna kun je toekomstige versies vanuit de app installeren.

## Je profiel blijft op je computer

De programmabestanden staan onder `%LOCALAPPDATA%\Programs\Webshade Mail`. Je gegevens staan apart onder `%LOCALAPPDATA%\Webshade Mail`. De standaardprofielmap is `profile`; na import kan een andere profielmap actief zijn.

Bijwerken vervangt het programma en behoudt het profiel. Voor een reservekopie of een nieuwe computer gebruik je de beveiligde `.wmprofile`-export en -import bij **Offline & verhuizen**. Deel met een andere persoon alleen de installer; die persoon gebruikt een eigen profiel en eigen accounts.

De updater vraagt openbare versiegegevens en installatiebestanden op bij GitHub. Je mail, wachtwoorden en profielbestanden worden daarvoor niet verstuurd. De online demo, een handmatige Node-installatie en een Chromebook/Linux-installatie kunnen geen Windows-update vanuit deze app uitvoeren.

## Versies en hulp

- [Alle gepubliceerde versies en wijzigingsnotities](https://github.com/webshadenl/webshade-mail-releases/releases)
- De Windows-installer bevat **LEES-MIJ.txt** en de volledige installatie- en updatehandleiding. Je opent de handleiding ook via het Webshade Mail-item in het startmenu.

Deel bij een hulpvraag de foutmelding en het versienummer. Voeg geen wachtwoorden, profielbestanden of privéberichten toe.
