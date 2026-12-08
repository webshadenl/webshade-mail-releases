# Webshade Mail bijwerken via GitHub

De **Windows-installer sinds 0.5.0** en de **Android-app vanaf 0.5.1** hebben een updater bij **Instellingen → Updates**. Je profiel blijft bij een normale update bewaard; de programmaversie wordt vervangen. Een handmatig gestart Node-proces of de Linux-installatie heeft geen native installatie via deze knop.

De vaste openbare updatebron is [github.com/webshadenl/webshade-mail-releases](https://github.com/webshadenl/webshade-mail-releases). Je hebt geen GitHub-account of token nodig. De app kiest het installatiebestand voor het eigen platform uit een gepubliceerde stabiele release. De online demo controleert of installeert geen updates.

**Versie 0.6.2** maakt de mobiele agenda compacter in de gedeelde interface van Windows, Android, Chromebook/Linux en de handmatige broninstallatie. De kop en periodebediening nemen minder ruimte in, de tijdroosters tonen meer uren en dagen tegelijk en Maand gebruikt kleinere datumvakken met aantallen. De strook voor hele dagen verschijnt alleen wanneer nodig. Grotere tekst, hoog contrast en de vier kalenderweergaven blijven beschikbaar. De weergave wordt per account in het profiel bewaard. De bestaande agenda-, ICS- en mailfuncties blijven beschikbaar. Google Agenda vraagt eenmalige registratie van de app in Google Cloud. Het updatekanaal biedt hogere gepubliceerde reguliere releases aan. Installatiebestanden en beschikbaarheid staan op de releasepagina. De eerdere 0.5.5-prerelease blijft historisch; prereleases worden niet automatisch aangeboden. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.2.md) en [teststatus](TESTSTATUS-0.6.2.md).

## Eenmalig overstappen vanaf Windows 0.4.0

De Windows-installer van 0.4.0 bevat nog geen updater. Download bij [release 0.6.2](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.2) **Webshade-Mail-Setup-0.6.2-x64.exe** onder **Assets**. Bewaar je concepten, rond verzendingen en synchronisaties af en sluit het lokale programma volledig af. Voer de installer uit voor dezelfde Windows-gebruiker. Je profiel staat buiten de programmamap en wordt opnieuw gebruikt.

Open de app daarna via de meegeleverde snelkoppeling. Je hoeft je accounts niet opnieuw toe te voegen. Gebruik je al een eerdere Windows-installer vanaf 0.5.0, dan kun je via de bestaande Updates-tab naar 0.6.2 bijwerken.

Heb je de app handmatig uit het bron-ZIP-pakket gestart? Volg de [overstap met profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie); die route kan een andere profielmap gebruiken.

## Een nieuwe versie installeren

1. Open **Instellingen → Updates**. Je ziet de geïnstalleerde versie, de laatste controle en de updatebron.
2. Klik op **Controleren op updates**. Bij een nieuwe versie verschijnen publicatiedatum, downloadgrootte en wijzigingsnotities.
3. Klik op **Update downloaden** wanneer je wilt downloaden. Je kunt tijdens de download blijven lezen.
4. Wacht tot de update volledig is gedownload en gecontroleerd. De app controleert grootte en SHA-256 vóór installatie.
5. Open **Offline & verhuizen**, kies **Alle accounts pauzeren** en wacht op de bevestiging. Bewaar open afspraken en wijzigingen aan handtekeningen. Laat verzendingen, meervoudige berichtacties, Google-agendasynchronisatie en profieloverdrachten afronden.
6. Ga terug naar **Updates** en klik op **Bijwerken en opnieuw starten**. Voorkeuren en een open concept worden eerst bewaard. Als dat niet lukt, begint de installatie niet.
7. Volg de afronding voor jouw platform hieronder en controleer daarna de versienaam in de app.

### Windows

De lokale app sluit kort af; de installer vervangt de programmabestanden en start Webshade Mail opnieuw. Laat het browservenster open. De pagina wordt opnieuw geladen wanneer de verwachte nieuwe versie bereikbaar is. Opnieuw inloggen kan nodig zijn. Start zo nodig zelf via de meegeleverde snelkoppeling.

### Android en Chromebook met de Android-app

De Android-APK van 0.6.2 deelt de compactere mobiele kalender, de vier weergaven en de bewaarde weergavekeuze met de andere pakketten. De eerdere Android-opstartreparatie en het rustige startscherm zonder diagnoseknoppen blijven aanwezig. Bij een opstartfout verschijnen **Opnieuw proberen** en **App sluiten**. Er is geen fysieke installatie- en updateronde van 0.6.2 op een Chromebook of Android-apparaat uitgevoerd; zie de [teststatus](TESTSTATUS-0.6.2.md).

Android opent zijn eigen installatievenster. Bevestig de update daar. Het apparaat kan toestemming vragen voor het installeren van apps uit deze bron; organisatiebeleid of ChromeOS kan dit beperken. Open Webshade Mail na de installatie als dit niet vanzelf gebeurt. Het pakket moet dezelfde appidentiteit en ondertekeningssleutel gebruiken als je bestaande installatie.

De Android-updater maakt ChromeOS-installatiebeperkingen niet ongedaan. De app is niet in de Play Store gepubliceerd. Lees de [APK-handleiding](ANDROID-APK.md) voor de installatievoorwaarden en de mogelijkheid dat een Chromebook ADB of een andere door het apparaat toegestane route vereist.

Je kiest zelf wanneer downloaden en installeren beginnen. De app verstuurt daarbij geen open concepten.

### Chromebook/Linux en andere handmatige broninstallaties

Download `Webshade-Mail-ChromeOS-0.6.2.zip` of `webshade-mail-0.6.2.zip` van dezelfde release. Voor deze route vervang je de programmabestanden handmatig. Maak een profielexport, pauzeer de synchronisatie en sluit de lokale app volledig af. Pak het nieuwe pakket eerst apart uit en voeg vervolgens de programmabestanden samen met de bestaande programmamap. Bewaar `.env`, `.webshade-profile.json`, `data`, `profiles` en ieder ander gekozen profielpad. Verwijder de oude programmamap niet als geheel.

Voer daarna `npm ci --omit=dev` uit en maak op Chromebook/Linux de snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Start de app met het bestaande profiel en controleer versie en inhoud. De [Chromebook-handleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel) en [algemene installatiehandleiding](INSTALLATIE.md#6-stoppen-bijwerken-en-een-reservekopie) beschrijven deze route. De Windows- en Android-installatieknoppen werken niet voor een handmatige Node/Linux-installatie.

## Automatisch controleren

**Automatisch controleren op updates** staat standaard aan. Controle vindt plaats bij het openen en daarna ongeveer iedere **zes uur**, zolang de lokale app en de bediening actief zijn. Een recente controle wordt opnieuw gebruikt. Je kunt deze voorkeur uitzetten en alleen handmatig controleren.

Een beschikbare versie verschijnt in een rustige melding met **Updates bekijken**. Die opent geen dialoogvenster en verplaatst de toetsenbordfocus niet. Dit is een melding over beschikbaarheid; downloaden en installeren beginnen nooit automatisch.

Zonder internet of met **Alleen lokale mail gebruiken** worden geen nieuwe controles of downloads gestart. GitHub-fouten blokkeren het lezen van lokale mail niet. Herhaalde handmatige controles worden begrensd; wacht bij een melding even voordat je opnieuw probeert.

Een volledig gedownloade en gecontroleerde update blijft na herstart klaarstaan en kan ook offline worden geïnstalleerd, voor zover het apparaat de installatie toestaat.

## Wat blijft bewaard?

Op Windows staan de programmabestanden in `%LOCALAPPDATA%\Programs\Webshade Mail` en de gegevens apart in `%LOCALAPPDATA%\Webshade Mail`. Op Android staan profiel en updatebestanden in de private appopslag. Normaal bijwerken behoudt je accounts en hun volgorde, profielkeuze, handtekeningen, mail, bijlagen, concepten, lokale agenda’s, opgeslagen Google-afspraken en voorkeuren.

Vanaf 0.5.6 is **Aangemeld blijven op dit apparaat** in alle pakketten beschikbaar. Als je nog moet inloggen, vink je deze keuze zelf aan; standaard staat ze uit. Daarna blijft de aanmelding bij sluiten en opnieuw starten behouden tot 30 dagen zonder gebruik. **Uitloggen**, profielimport of gewiste browser-/appgegevens vraagt later opnieuw inloggen. Een onthouden aanmelding wordt niet naar een ander apparaat geëxporteerd.

Gedownloade installers/APK's en de voorkeur voor updatecontrole staan buiten het mailprofiel en gaan niet mee in een `.wmprofile`-export. De updater haalt openbare versiegegevens en installatiebestanden op; hij verstuurt daarvoor geen mail, wachtwoorden of profielbestanden.

Voor een reservekopie gebruik je [profiel-export](PROFIEL-EN-OFFLINE.md). Verwijder op Android de app of haar appgegevens niet als onderdeel van een normale update: daarmee kan de private profielopslag verdwijnen.

## Beperkingen en controle op het doelapparaat

De Windows-installer is voor Windows 10/11 op 64-bits Intel/AMD. Hij is momenteel niet voorzien van een uitgeverscertificaat. Windows kan daarom een onbekende uitgever melden. Een SHA-256-controle vervangt geen uitgeverscertificaat. Android controleert bij bijwerken zijn eigen pakketondertekening.

De geautomatiseerde tests controleren versiecontrole, downloadvalidatie, opslag vóór installatie en het uitblijven van een onterechte succesmelding. Een echte installatie- en updateronde op Windows of Chromebook/Android blijft een afzonderlijke apparaattest. Beschouw een succesvolle bouw of deze tests niet als bewijs dat ieder apparaat de installatie toestaat.

## Als bijwerken niet lukt

| Melding of situatie | Wat je kunt doen |
| --- | --- |
| De Updates-tab ontbreekt op Windows 0.4.0 | Installeer eenmalig de 0.6.2-installer zoals hierboven beschreven. |
| Installeren is niet beschikbaar | Open de geïnstalleerde Windows- of Android-app. Volg voor een handmatige installatie [Lokaal installeren](INSTALLATIE.md#6-stoppen-bijwerken-en-een-reservekopie). |
| Internet nodig of lokale mailmodus actief | Maak verbinding en zet **Alleen lokale mail gebruiken** uit voor controleren/downloaden. |
| De release is niet beschikbaar of GitHub beperkt verzoeken | Wacht en probeer later opnieuw, of bekijk de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/latest). |
| Download, grootte of controlecode klopt niet | Er wordt niets geïnstalleerd. Controleer en download opnieuw. |
| Concept of voorkeuren konden niet worden bewaard | Rond de opslag af en probeer opnieuw; installatie is niet gestart. |
| Mail- of agendasynchronisatie, verzending, berichtactie of profieloverdracht loopt | Pauzeer alle accounts, wacht op de bevestiging en laat de andere acties afronden. |
| Android vraagt installatiebevestiging | Rond het systeemvenster af. De app omzeilt apparaat- of beheerdersbeleid niet. |
| Android weigert het pakket | Controleer de installatievoorwaarden en of dit een update van dezelfde app/ondertekening is. Verwijder je profiel niet om dit te proberen. |
| De nieuwe versie is nog niet bereikbaar | Controleer een systeemmelding en open de app via de Windows-snelkoppeling of het Android-appicoon. Er wordt geen geslaagde update gemeld zolang de nieuwe versie niet is vastgesteld. |

Deel bij hulpvragen de foutmelding en de versies vóór en na de poging, zonder wachtwoorden, profielbestanden of privéberichten.
