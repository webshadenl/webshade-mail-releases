# Webshade Mail 0.5.6 — alle versies bijgewerkt en een nieuw opstartscherm

Versie **0.5.6** brengt de Windows-installer, de zelfstandige Android-app, het Chromebook/Linux-pakket en het handmatige bronpakket op dezelfde versie. Alle vier bevatten de vijf verbeteringen die eerder in Android en het bronpakket van 0.5.5 beschikbaar waren. Windows en het afzonderlijke Chromebook/Linux-pakket liepen nog op 0.5.2.

De vijf functies uit 0.5.5 blijven in alle pakketten beschikbaar. Daarnaast vernieuwt 0.5.6 het opstartscherm en vermindert het werk dat bij openen achter elkaar moet gebeuren. De distributies, versienummers, downloadverwijzingen en actuele handleidingen zijn bijgewerkt. De eerdere **0.5.5-prerelease** en bijbehorende testnotities blijven ongewijzigd als historische uitgave. De online demo toont dezelfde bediening met fictieve berichten; zij verbindt geen echte mailbox.

## Bestanden en installatiekeuze

Download de bestanden bij [GitHub-release v0.5.6](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.6).

| Gebruik | Bestand | Installatie |
| --- | --- | --- |
| Windows 10/11 op 64-bits Intel/AMD | `Webshade-Mail-Setup-0.5.6-x64.exe` | [Windows-installer](WINDOWS-INSTALLER.md), met Node.js en serveronderdelen inbegrepen. |
| Android of geschikte Chromebook met Android | `Webshade-Mail-0.5.6-Android.apk` | [Zelfstandige APK](ANDROID-APK.md), met eigen runtime en private profielopslag. Androidversiecode: **5006**. |
| Chromebook via Linux | `Webshade-Mail-ChromeOS-0.5.6.zip` | [Linux-installatie](CHROMEBOOK-INSTALLATIE.md); Node.js 24+ en serveronderdelen worden eenmalig apart geïnstalleerd. |
| Handmatige Node-installatie | `webshade-mail-0.5.6.zip` | [Lokale installatie](INSTALLATIE.md), of [Windows met de terminal](WINDOWS-TESTEN.md). |

Een Chromebook met de APK heeft **tijdens gebruik geen Linux nodig**. De toegestane route om een APK te installeren blijft afhankelijk van Android-ondersteuning en het apparaatbeleid. De app staat niet in de Play Store. Het afzonderlijke Chromebook/Linux-ZIP gebruikt tijdens gebruik wel de Linux-omgeving. Dit zijn twee verschillende routes, geen twee namen voor dezelfde installatie.

## Nieuw: rustige opstartweergave en minder wachten

Bij openen tonen de browser en de appvensters hetzelfde blauwe logo, de titel **Webshade Mail**, de korte status **Je mail wordt geopend…** en een kleine laadring. Het startscherm blijft niet langer staan zodra de lokale bediening klaar is. De mailbox kan daarna nog apart bezig zijn met berichten vernieuwen. Er is geen kunstmatige minimumduur of geschat voltooiingspercentage.

In de gedeelde bediening worden lokale voorkeuren en accounts tegelijk geladen. De browserweergave past beschikbare tekstgrootte- en contrastvoorkeuren al tijdens starten toe, heeft een leesbare status voor een schermlezer en respecteert minder beweging. Bij een laadfout verschijnt **Opnieuw proberen**.

De Android-app toont het nieuwe scherm direct en bereidt de ingebouwde webweergave tegelijk met het lokale mailprogramma voor. Voorleesonderdelen worden pas voorbereid wanneer de voorleesfunctie erom vraagt. Op het startscherm staan geen diagnoseknoppen, versieregels of technische faseteksten meer. Bij een fout geeft de app een korte uitleg en de knoppen **Opnieuw proberen** en **App sluiten**. De tekst schaalt met de Android-tekstgrootte, de weergave kan zo nodig scrollen en bij uitgeschakelde systeemanimaties verdwijnt de bewegende ring.

Android hergebruikt bij een volgende start een geslaagde controle van het meegeleverde programma zolang de installatie en runtime ongewijzigd zijn. Na een update wordt opnieuw gecontroleerd. De app bewaart ook alvast voorbereide programmacode in een tijdelijke privécache. Deze caches staan los van je mailprofiel; ontbreken ze of kunnen ze niet worden gebruikt, dan blijft starten mogelijk.

De lokale server meldt zijn versie nu vanuit dezelfde pakketversie als de installer en APK. Daardoor controleren de appstart en de updater dezelfde programmaversie.

Deze wijzigingen verminderen opeenvolgend startwerk. Er is geen opstarttijd gemeten op een fysieke Chromebook of telefoon en er wordt geen vaste snelheidswinst in seconden beloofd. De eerste start en de omvang van het lokale profiel blijven invloed hebben.

## De vijf eerdere verbeteringen in alle pakketten

### 1. Het mobiele menu kan weer dicht

Op een smal scherm staat een duidelijke **Sluiten**-knop boven het scrollende deel van het zijmenu. Het paneel sluit ook bij tikken op het donkere vlak ernaast, bij Escape en na een account-, map-, nieuw-bericht- of instellingenkeuze. Toetsenbordfocus blijft tijdens openen in het menu en wordt na sluiten hersteld. De menuknop meldt of het paneel open of dicht is.

Deze wijziging betreft de gedeelde bediening. Er is geen nieuwe afhandeling van de Android-systeemknop Terug toegevoegd.

### 2. Serverinstellingen zoeken bij accounts

**Serverinstellingen zoeken** kan IMAP- en SMTP-servernamen, poorten, beveiliging en gebruikersnamen voorstellen. Gmail en Googlemail hebben ingebouwde instellingen; voor andere domeinen gebruikt de app beperkte HTTPS-configuratiebronnen en Thunderbird ISPDB. Alleen het domein wordt extern opgevraagd. Je wachtwoord wordt bij het zoeken niet verstuurd.

In een leeg of onaangepast formulier kunnen de gevonden waarden direct worden ingevuld. Afwijkende bestaande of eigen waarden blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Controleer de gegevens; pas met **Verbinden en opslaan** wordt het account verbonden. Zoeken meldt je niet aan, voegt geen account toe en verstuurt geen mail. Niet ieder domein wordt herkend; Exchange/EWS valt buiten deze functie. Handmatig invullen blijft beschikbaar. De demo gebruikt uitsluitend fictieve `.example`-instellingen.

### 3. Meer berichten, zonder terugval naar 40

De lijst begint met maximaal **100 berichten**. **Meer laden (+100)** voegt telkens maximaal 100 oudere berichten toe. Na verversen of synchroniseren behoudt de app het eerder geladen aantal en bereik, zolang de berichten nog bij de map en het filter horen.

Er staan maximaal **500 berichtregels tegelijk** in beeld. Daarna schuift **Verder naar oudere berichten** het zichtbare bereik op; **Nieuwste berichten** brengt je terug naar de nieuwste 100. Tijdens gebruik wordt het bereik per account, map, filter, zoekopdracht en offline stand onthouden.

Deze 500 regels zijn een weergavegrens. De volledige synchronisatie loopt door alle beschikbare pagina's en kan ook alle oudere berichtinhoud en bijlagen lokaal bewaren. Controleer daarvoor de status bij **Offline & verhuizen**. **Alle geladen berichten** selecteert alleen het huidige bereik; meer laden voegt geen nieuwe berichten stilzwijgend aan een selectie toe.

### 4. HTML-nieuwsbrieven met twee opmaakstanden

De berichtweergave bewaart meer ondersteunde tabellen, breedtes, tussenruimte, kleuren en opmaak voor smalle schermen. De compacte knop onder de afzender wisselt tussen **Originele opmaak** en **Leesbare opmaak**. Standaard gelden je eigen tekstgrootte en contrastinstellingen. De keuze geldt voor het geopende bericht en blijft behouden wanneer je daarna **Afbeeldingen tonen** kiest.

Toestemming voor externe afbeeldingen staat hier los van. Offline worden externe afbeeldingen niet geladen. Scripts, CSS-achtergrondafbeeldingen en externe lettertypen worden niet ondersteund. Een nieuwsbrief met een vaste brede indeling kan horizontaal scrollen.

Een oudere lokale kopie kan opmaak al verloren hebben. Open zo'n bericht eenmaal online om de inhoud opnieuw op te halen. Alleen opnieuw volledig synchroniseren herstelt dit niet altijd, omdat bestaande berichtinhoud daarbij kan worden hergebruikt. De specifieke probleemnieuwsbrief van de gebruiker is niet als testvoorbeeld aangeleverd.

### 5. Aangemeld blijven op je eigen apparaat

Bij de eerste inrichting en bij inloggen kun je **Aangemeld blijven op dit apparaat** aanvinken. De keuze staat standaard uit. Met deze keuze blijft de appaanmelding behouden bij sluiten en opnieuw starten. Ze wordt tijdens gebruik verlengd en vervalt na **30 dagen zonder gebruik**. **Uitloggen** trekt haar meteen in.

De app bewaart geen aanmeldgeheimen in browser-localStorage. De lokale registratie staat apart versleuteld en is aan het profiel gebonden. Een profiel-export of -import neemt een onthouden aanmelding niet mee: op het doelapparaat log je zelf in. Ook na het wissen van browser-/appgegevens is opnieuw aanmelden nodig. Je mailprofiel blijft bij uitloggen bewaard.

## Bijwerken met behoud van je profiel

**Windows:** open in een installatie vanaf 0.5.0 **Instellingen → Updates → Controleren op updates**. Kies zelf downloaden en vervolgens installeren. Rond verzendingen en berichtacties af, pauzeer alle accounts en wacht op de bevestiging. De installer vervangt de programmabestanden; het profiel staat apart en blijft behouden. Vanaf Windows-installer 0.4.0 voer je de nieuwe installer eenmalig zelf uit over de afgesloten installatie. Een handmatige broninstallatie die overstapt naar de installer gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie).

**Android/Chromebook met APK:** gebruik dezelfde Updates-tab of installeer de nieuwe APK als update van de bestaande app. Android vraagt installatiebevestiging. De pakketidentiteit en ondertekeningssleutel moeten overeenkomen; verwijder de app of haar gegevens niet voor een normale update. De Android-opstartreparatie van 0.5.4 blijft aanwezig.

**Chromebook/Linux of handmatige Node-installatie:** maak een profielexport en sluit de lokale app af. Pak het nieuwe pakket eerst apart uit en voeg de programmabestanden samen met de bestaande map. Behoud `.env`, `.webshade-profile.json`, `data`, `profiles` en ieder ander gekozen profielpad. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

Versie 0.5.6 wordt als reguliere release aangeboden. Het vaste GitHub-updatekanaal gebruikt gepubliceerde reguliere releases; de 0.5.5-prerelease werd daardoor niet automatisch aangeboden. Een GitHub-account is niet nodig. De app controleert grootte en SHA-256 voordat een Windows- of Android-update wordt geïnstalleerd. Automatisch controleren betekent geen automatisch downloaden of installeren. Zie [Updates](UPDATES.md).

## Teststatus en gebruiksgrenzen

De vijf eerdere functies blijven onderdeel van de gezamenlijke uitgave. De nieuwe opstartweergave en gewijzigde startvolgorde zijn aanvullingen in 0.5.6. De eerdere functie- en browsercontroles blijven gedocumenteerd in [de 0.5.5-release notes](RELEASE-NOTES-0.5.5.md). Die historische resultaten zijn geen nieuwe apparaattest van 0.5.6. De definitieve pakketgegevens, controlecodes en uitgevoerde bouwcontroles staan bij de publieke GitHub-release van 0.5.6; ze worden niet als zelfverwijzende hash in de te bouwen installatiepakketten opgenomen.

Er is geen fysieke installatie- of volledige updateronde voor 0.5.6 op Windows, Android of Chromebook uitgevoerd. Er is geen echte mailboxaanmelding of mailverzending uitgevoerd. De vorige browsercontrole bevestigde de bediening en afbeeldingstoestemming, maar de externe testafbeelding werd in die testomgeving niet werkelijk geladen. De Android-app 0.5.4 is eerder door de gebruiker geopend; dat is geen volledige apparaattest van deze nieuwe uitgave.

De Windows-installer is voor x64 en heeft geen Windows-uitgeverscertificaat. Android bevat ARM64- en x86_64-runtimes en vereist een geschikte 64-bits Android-omgeving. De APK omzeilt geen installatiebeleid. De Linux-route blijft afhankelijk van Linux en Node.js; de ingebouwde native updater installeert daar geen ZIP-pakket.

## Na bijwerken controleren

Controleer de versienaam **0.5.6** in de app en of je bestaande accounts, handtekeningen, concepten en bewaarde mail aanwezig zijn. Open de app opnieuw en controleer het rustige opstartscherm; Android toont daar geen diagnoseknoppen meer. Open op een smal scherm het menu en sluit het met **Sluiten**. Laad extra berichten, ververs en controleer dat het bereik blijft staan. Probeer bij een nieuwsbrief beide opmaakstanden; open een oude kopie zo nodig eenmaal online. Vink bij aanmelden de onthoudkeuze aan, sluit de app helemaal en open haar opnieuw om dit op je eigen apparaat te bevestigen.

Houd je bestaande profiel en een eigen export beschikbaar totdat je de update hebt gecontroleerd. Voor offline gebruik moet de lokale synchronisatie eerst zijn afgerond. Nieuwe mail ophalen en verzenden blijven een internetverbinding vereisen; er is geen automatische offline verzendwachtrij.

## Definitieve pakketcontroles

Zie [Pakketcontroles en teststatus 0.5.6](TESTSTATUS-0.5.6.md) voor de uitgevoerde bron-, updater- en pakketcontroles, versies, bestandsgroottes en SHA-256-controlecodes. Dit openbare document is geen onderdeel van de installer waarvan het de hash vermeldt.
