# Webshade Mail

Een Nederlandstalige mailapp met afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. Downloaden vereist geen GitHub-account. De online demo bevat fictieve berichten; je echte mail staat in de lokale installatie op je eigen apparaat.

## Alle installatieversies bijgewerkt naar 0.5.6

Windows, de zelfstandige Android-app, Chromebook/Linux en het handmatige bronpakket hebben nu **dezelfde vijf verbeteringen en een nieuw rustig opstartscherm**. De eerdere Windows- en Linux-pakketten van 0.5.2 zijn daarmee bijgewerkt. Android en het bronpakket bevatten deze bediening al in de 0.5.5-prerelease; versie 0.5.6 brengt die functies naar alle pakketten en vernieuwt ook het opstarten. De eerdere prerelease blijft als historische uitgave staan.

Download bij [release v0.5.6](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.6):

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.5.6-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.5.6/Webshade-Mail-Setup-0.5.6-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.5.6-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.5.6/Webshade-Mail-0.5.6-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.5.6.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.5.6/Webshade-Mail-ChromeOS-0.5.6.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.5.6.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.5.6/webshade-mail-0.5.6.zip) | [Lokale installatie](INSTALLATIE.md) |

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor deze installatiebestanden of het volledige bronpakket.

## Nieuw opstartscherm en minder opeenvolgend startwerk

Bij openen zie je het blauwe logo, **Webshade Mail**, **Je mail wordt geopend…** en een kleine laadring. De lokale bediening verschijnt zodra die klaar is; het vernieuwen van een mailbox kan daarna nog doorgaan. De browserweergave neemt beschikbare tekstgrootte- en contrastvoorkeuren vroeg over en respecteert minder beweging.

Android toont dit scherm direct en bereidt de ingebouwde webweergave tegelijk met het lokale mailprogramma voor. Voorleesonderdelen worden pas op aanvraag voorbereid. De diagnoseknoppen, technische faseteksten en versieregels zijn uit het startscherm verwijderd. Bij een fout krijg je een korte uitleg met **Opnieuw proberen** en **App sluiten**; de browserweergave biedt **Opnieuw proberen**. Android volgt de systeemtekstgrootte en laat de bewegende ring weg als systeemanimaties uitstaan.

Android hergebruikt bij een volgende start een geslaagde controle van het meegeleverde programma zolang de installatie en runtime ongewijzigd zijn. Na een update wordt opnieuw gecontroleerd. De app bewaart ook alvast voorbereide programmacode in een tijdelijke privécache. Deze caches staan los van je mailprofiel; ontbreken ze of kunnen ze niet worden gebruikt, dan blijft starten mogelijk.

Er is geen vaste minimumduur voor het laadscherm en er is geen opstarttijd op een fysiek apparaat gemeten. De eerste start, apparaatprestaties en de grootte van je lokale profiel blijven invloed hebben.

## De vijf eerdere verbeteringen

- **Het mobiele zijmenu kan weer dicht.** De zichtbare **Sluiten**-knop blijft boven het scrollende deel. Het menu sluit ook via het donkere vlak ernaast, Escape en na een menuactie. Toetsenbordfocus wordt bijgehouden.
- **Accountinstellingen zoeken.** **Serverinstellingen zoeken** stelt IMAP-/SMTP-servers, poorten en beveiliging voor. In een leeg of onaangepast formulier kunnen gevonden waarden direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Pas **Verbinden en opslaan** verbindt het account. Alleen het domein gaat naar configuratiebronnen; het zoeken verstuurt geen wachtwoord of mail en meldt je niet aan. Niet iedere provider wordt herkend; handmatig invullen blijft mogelijk.
- **Meer berichten, zonder terugval naar 40.** De lijst begint met 100, **Meer laden (+100)** voegt telkens maximaal 100 toe en verversen bewaart het geladen bereik. Bij 500 zichtbare regels kun je verder naar oudere berichten doorschuiven. Die grens beperkt de volledige lokale synchronisatie niet. **Alle geladen berichten** selecteert alleen het huidige bereik.
- **Betere HTML-nieuwsbrieven.** Meer tabellen, breedtes, tussenruimte, kleuren en opmaak voor smalle schermen blijven behouden. Met **Originele opmaak / Leesbare opmaak** kies je de berichtweergave. Afbeeldingen tonen blijft een aparte keuze. Open een oudere lokale kopie eenmaal online als de oude versie al opmaak heeft verwijderd.
- **Aangemeld blijven op je eigen apparaat.** Vink dit bij inrichting of inloggen zelf aan. De keuze staat standaard uit, blijft na sluiten en opnieuw starten behouden en vervalt na 30 dagen zonder gebruik. **Uitloggen** beëindigt haar. Na profielimport of gewiste browser-/appgegevens log je opnieuw in.

De volledige uitleg en grenzen staan in [de wijzigingsnotities van 0.5.6](RELEASE-NOTES-0.5.6.md).

## Bijwerken

**Windows:** vanaf installer 0.5.0 kun je **Instellingen → Updates → Controleren op updates** gebruiken. Kies daarna zelf downloaden en installeren. Vanaf installer 0.4.0 voer je de nieuwe installer eenmalig uit over de volledig afgesloten installatie. Je profiel staat buiten de programmamap en blijft behouden. Een handmatige broninstallatie die overstapt naar de installer gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie).

**Android/Chromebook met APK:** gebruik dezelfde Updates-tab of installeer de nieuwe APK over de bestaande app. Android vraagt installatiebevestiging. Verwijder de bestaande app niet en wis haar gegevens niet voor een normale update. De nieuwe APK gebruikt dezelfde appidentiteit en updatesleutel.

**Chromebook/Linux of handmatige Node-installatie:** maak een profiel-export, pauzeer de synchronisatie en sluit de lokale app af. Voeg de nieuwe programmabestanden samen met de bestaande map; behoud `.env`, `.webshade-profile.json` en alle profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

De ingebouwde updater gebruikt de reguliere GitHub-release van 0.5.6. Hij bood de historische 0.5.5-prerelease niet automatisch aan. Automatisch controleren is geen automatisch downloaden of installeren. De Linux-route blijft handmatig bijwerken; de Windows-/Android-installatieknop installeert daar geen ZIP-pakket. Zie [Updates via GitHub](UPDATES.md).

## Chromebook: twee verschillende routes

De **APK** bevat haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. Het installeren van een losse APK blijft afhankelijk van Android-ondersteuning en het beleid op de Chromebook. De app staat niet in de Play Store; de officiële ADB-route gebruikt Linuxinstellingen. Zie [Android en Chromebook](ANDROID-APK.md).

Het **Chromebook/Linux-ZIP** draait als lokale app in de Linux-omgeving en wordt in Chrome bediend. Voor deze route installeer je Node.js 24+ en de serveronderdelen eenmalig zelf. Een gewone snelkoppeling naar de online demo is geen lokale mailinstallatie.

## Lokaal werken en je profiel meenemen

Alle toegevoegde accounts worden op de achtergrond gesynchroniseerd, inclusief beschikbare mappen, berichten en bijlagen. Controleer bij **Offline & verhuizen** of de lokale kopie compleet is voordat je zonder verbinding op alle mail rekent. Synchronisatie werkt zolang het lokale programma draait. Nieuwe mail, verzenden en acties op de mailserver vereisen verbinding; er is geen automatische verzendwachtrij.

Je profiel verhuist via een beveiligd **.wmprofile**-bestand. Pauzeer alle accounts en wacht op de bevestiging vóór export, import of bijwerken. Een onthouden appaanmelding verhuist niet mee. Voorlezen vereist een geïnstalleerde lokale Nederlandse stem. Externe afbeeldingen staan standaard uit en blijven in de lokale mailstand geblokkeerd.

## Controles en grenzen

[Pakketcontroles en teststatus 0.5.6](TESTSTATUS-0.5.6.md) beschrijft de uitgevoerde bron-, updater- en bouwcontroles en bevat de bestandsgroottes en SHA-256-controlecodes. De Windows-installer heeft geen uitgeverscertificaat. Er is geen fysieke installatie- of volledige updateronde voor 0.5.6 uitgevoerd op Windows, Android of Chromebook. Er is geen echte mailboxaanmelding of mailverzending uitgevoerd. Het openen van APK 0.5.4 is eerder door de gebruiker bevestigd; dat is geen volledige apparaattest van deze uitgave.

## Handleidingen

- [Wijzigingen in 0.5.6](RELEASE-NOTES-0.5.6.md)
- [Windows installeren](WINDOWS-INSTALLER.md)
- [Android en Chromebook installeren](ANDROID-APK.md)
- [Chromebook met Linux installeren](CHROMEBOOK-INSTALLATIE.md)
- [Handmatige installatie](INSTALLATIE.md)
- [Windows met de terminal](WINDOWS-TESTEN.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Updates via GitHub](UPDATES.md)
- [Voorlezen](VOORLEZEN.md)
- [Nederlandse typehulp](TYPHULP.md)
