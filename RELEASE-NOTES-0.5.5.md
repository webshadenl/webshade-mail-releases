# Webshade Mail 0.5.5 — mobiel menu, berichtenlijst, nieuwsbrieven en accounts

**0.5.5 is een Android-prerelease met gedeelde aanpassingen voor het mobiele menu, de berichtenlijst, nieuwsbriefopmaak, accountdetectie en aangemeld blijven op je eigen apparaat.** De gewone Windows-installer en het afzonderlijke Chromebook/Linux-installatiepakket blijven **0.5.2**. Het bronpakket **webshade-mail-0.5.5.zip** bevat de gedeelde aanpassing voor alle handmatige installaties. De gedeelde demo bevat dezelfde bediening, met uitsluitend fictieve mail.

## Aanleiding

De gebruiker heeft bevestigd dat APK 0.5.4 opent. Daarna bleek het linkermenu op een smal mobiel scherm de inhoud te bedekken zonder duidelijke manier om terug te keren. Daarnaast viel de berichtenlijst na verversen terug naar 40 regels. Deze versie past de bediening van het menu en het bladeren door langere lijsten aan; de Android-opstartcorrectie uit [0.5.4](RELEASE-NOTES-0.5.4.md) blijft behouden.

## Mobiel menu sluiten en bedienen

- Bovenaan **Accounts & mappen** staat een zichtbare knop **Sluiten**, met een pictogram en tekst. De knop blijft buiten het scrollende deel met accounts en mappen bereikbaar.
- Tik op **Sluiten** of op het donkere vlak naast het menu om terug te gaan naar de berichten. Met een toetsenbord sluit **Escape** het menu.
- Na het kiezen van een account of map sluit het menu. Ook **Nieuw bericht** en de instellingenacties sluiten het menu, zodat het gekozen venster bereikbaar wordt.
- Bij openen gaat de toetsenbordfocus naar de sluitknop. Zolang het menu openstaat, blijft de achtergrond buiten de menubediening; bij expliciet sluiten keert de focus terug naar de menuknop wanneer die beschikbaar is. De menuknop geeft haar open/dicht-stand door aan ondersteunende software.
- Bij een overgang naar een breed venster wordt de tijdelijke mobiele menustand opgeruimd.

## Meer berichten laden en het bereik behouden

De lijst begint met maximaal **100 berichten**. Met **Meer laden (+100)** voeg je telkens maximaal 100 oudere berichten toe. Na verversen of synchroniseren behoudt de app het eerder geladen aantal en bereik, zolang die berichten nog bij de map en het filter horen; de lijst valt niet terug naar de eerste 40 regels.

Er staan maximaal **500 regels tegelijk** in de lijst. Daarna schuift **Verder naar oudere berichten** het zichtbare bereik op; nieuwere regels verdwijnen dan uit beeld. **Nieuwste berichten** brengt je bewust terug naar de nieuwste 100. Het geladen bereik wordt tijdens gebruik per account, map, filter, zoekopdracht en offline stand onthouden, ook als je tijdelijk elders kijkt.

Deze 500 regels zijn een grens voor wat tegelijk wordt weergegeven, geen opslaglimiet. De volledige synchronisatie loopt door alle beschikbare pagina's van maximaal 100 berichten, met berichtinhoud en bijlagen. Controleer bij **Offline & verhuizen** of die lokale kopie compleet is. **Alle geladen berichten** selecteert uitsluitend de regels in het huidige bereik.

## Nieuwsbrieven: oorspronkelijke of leesbare opmaak

De gedeelde HTML/CSS-filter bewaart ondersteunde opmaak van e-mailnieuwsbrieven: tabellen, breedtes, marges, binnenruimte, kleuren en stijlen die via classes op onderdelen worden toegepast. Ook ondersteunde CSS-regels voor minimale en maximale schermbreedte blijven behouden, zodat kolommen op een smal scherm onder elkaar kunnen komen.

Onder de afzender staat één compacte knop met de keuze **Originele opmaak** of **Leesbare opmaak**. De leesbare weergave is standaard en volgt je bestaande tekstgrootte en contrastinstellingen. Met **Originele opmaak** zie je de beschikbare oorspronkelijke kleuren en vormgeving. De keuze geldt voor het huidige geopende bericht; als je vervolgens externe afbeeldingen toestaat, blijft de gekozen weergave behouden.

De opmaakknop geeft geen toestemming om externe afbeeldingen te laden. Daarvoor blijft **Afbeeldingen tonen** of je aparte afbeeldingsvoorkeur nodig. Zonder verbinding blijven externe afbeeldingen geblokkeerd. CSS-achtergrondafbeeldingen, externe lettertypen en scripts worden niet ondersteund; de weergave bewaart alleen de toegestane HTML en CSS.

Een oudere offline kopie kan opmaak al kwijt zijn door het eerdere filter. Die ontbrekende gegevens kunnen offline niet worden gereconstrueerd. Open het bericht eenmaal online, zolang het nog op de mailserver beschikbaar is, om de inhoud opnieuw op te halen. Alleen opnieuw volledig synchroniseren herschrijft oude berichtinhoud niet noodzakelijk: de synchronisatie kan de eerder bewaarde inhoud hergebruiken.

## Aangemeld blijven op je eigen apparaat

Bij de eerste inrichting en bij inloggen staat de optionele keuze **Aangemeld blijven op dit apparaat**. Ze staat **standaard uit**. Schakel haar in als je bij opnieuw openen op je eigen apparaat je profiel wilt openen zonder opnieuw het appwachtwoord in te vullen.

De bewaarde aanmelding verloopt na **30 dagen zonder gebruik**; tijdens gebruik wordt die termijn verlengd. **Uitloggen** trekt de aanmelding direct in, ook voor een volgende herstart. Je profiel en opgeslagen mail blijven daarbij bestaan. Als je deze keuze later wilt inschakelen, log je uit en vink je haar bij de volgende aanmelding aan.

De aanmelding gebruikt een apart versleuteld lokaal register met hashes van sessietokens. Aanmeldgeheimen worden niet in browser-localStorage bewaard. Dit register gaat niet mee in een `.wmprofile`-export en wordt niet als aanmelding overgenomen bij import. Na het verhuizen van je profiel meld je je op het doelapparaat zelf aan. De optie gaat over het openen van Webshade Mail; de toegevoegde mailaccounts en hun afzonderlijke inboxen blijven onderdeel van je profiel.


## IMAP- en SMTP-instellingen zoeken

Bij het toevoegen van een account kun je na het invullen van je e-mailadres kiezen voor **Serverinstellingen zoeken**. De knop toont tijdens het zoeken **Instellingen zoeken…**. De app zoekt voorstellen voor de inkomende en uitgaande server, poort, beveiliging en gebruikersnaam. De gevonden bron wordt bij het voorstel getoond.

Voor adressen op **gmail.com** en **googlemail.com** zijn standaardinstellingen ingebouwd. Voor andere domeinen probeert de app drie HTTPS-bronnen, met voorkeur voor de provider:

- `https://autoconfig.<domein>/mail/config-v1.1.xml`
- `https://<domein>/.well-known/autoconfig/mail/config-v1.1.xml`
- `https://autoconfig.thunderbird.net/v1.1/<domein>` — de openbare Thunderbird-configuratiedatabase (ISPDB).

Aan externe configuratiebronnen wordt alleen het e-maildomein doorgegeven; gebruikersnamen worden lokaal ingevuld. De app neemt alleen complete IMAP/SMTP-voorstellen met TLS of verplichte STARTTLS en ondersteunde wachtwoordaanmelding over. OAuth-only, POP-only, onvolledige of onbeveiligde configuraties leveren geen automatisch voorstel. HTTP, redirects, DNS-SRV en Exchange/EWS worden niet gebruikt. Zonder verbinding vindt geen netwerkzoekactie plaats; de ingebouwde Gmail-standaardinstellingen blijven beschikbaar. Niet ieder domein of iedere accountsoort wordt herkend.

Lege velden kunnen na de expliciete zoekactie worden ingevuld. Bestaande, handmatig ingevulde instellingen blijven staan totdat je **Gevonden instellingen gebruiken** kiest. Je wachtwoord vul je zelf in; het wordt bij het zoeken niet gebruikt. De zoekactie meldt je niet aan, maakt geen account aan en verstuurt geen mail. Controleer het voorstel voordat je het account daadwerkelijk verbindt.

Als je het e-mailadres tijdens een zoekactie wijzigt, wordt het oude zoekresultaat niet toegepast. Als geen bruikbare instellingen zijn gevonden, blijft handmatige invoer beschikbaar. De online demo laat alleen fictieve voorbeelden voor adressen op `.example` zien en koppelt geen echte mailbox.

## Pakketten en bijwerken

| Installatie | Versie en bestand |
| --- | --- |
| Android-prerelease | `Webshade-Mail-0.5.5-Android.apk` |
| Handmatige Node-installatie, alle ondersteunde besturingssystemen | `webshade-mail-0.5.5.zip` |
| Bestaande gewone Windows-installer | Blijft `Webshade-Mail-Setup-0.5.2-x64.exe` |
| Afzonderlijk Chromebook/Linux-installatiepakket | Blijft `Webshade-Mail-ChromeOS-0.5.2.zip` |

De Android-APK en het bronpakket horen bij de afzonderlijke [0.5.5-prerelease](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.5). Deze prerelease wordt niet automatisch door de stabiele updater aangeboden.

Installeer de Android-update over de bestaande app, met dezelfde appidentiteit en ondertekeningssleutel. **Verwijder de app niet en wis de appopslag niet.** Maak vooraf een profiel-export als de app bereikbaar is. De [testinstructies](ANDROID-TEST-0.5.5.md) bevatten de installatiecommando's en de mobiele controle.

Bij een handmatige installatie maak je een profiel-export, sluit je het lokale programma af, behoud je profiel en configuratie en vervang je de programmabestanden door het volledige nieuwe bronpakket. Voer daarna `npm ci --omit=dev` uit en start opnieuw. Alleen de bronbestanden in een Windows-installerinstallatie vervangen is niet de installerroute. Zie [Lokaal installeren](INSTALLATIE.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md).

## Browsercontrole en grenzen

De gedeelde UI is in Chrome in de previewomgeving gecontroleerd met demogegevens en appbreedtes van **320, 390 en 900 pixels**. De demo draaide daarbij in een testframe binnen dezelfde website. De volgende controles zijn geslaagd:

- De sluitknop is zichtbaar, minimaal **48 CSS-pixels hoog** en blijft bereikbaar na scrollen tot onderaan het menu. Ook op **320 pixels met Extra groot en hoog contrast** blijft hij zichtbaar.
- Sluiten herstelt de focus; tikken naast het menu opent geen achterliggend bericht. Escape sluit en Tab/Shift+Tab blijven binnen het geopende menu. Het gesloten menu is niet interactief en geeft de juiste verborgen/open-dicht-status door.
- Bij verbreden naar 900 pixels verdwijnen de tijdelijke mobiele dialoogstatus en de blokkering van de achtergrond. **Account toevoegen** sluit het menu voordat het bruikbare accountvenster opent.
- De fictieve opzoekfunctie vult lege velden in, bewaart een handmatig gewijzigde server tot **Gevonden instellingen gebruiken** en laat het formulier bewerkbaar bij geen resultaat. Een gewijzigd e-mailadres tijdens een lopende zoekactie voorkomt dat oude instellingen worden ingevuld.

Een aanvullende browsercontrole gebruikte **650 fictieve berichten** op appbreedtes van **320 en 390 pixels**. Daarbij zijn ook deze controles geslaagd:

- De lijst begint met 100 berichten en groeit na twee keer **Meer laden (+100)** tot 300; verversen behoudt die 300.
- Na doorgroeien tot 500 schuift **Verder naar oudere berichten** het bereik op terwijl maximaal 500 regels zichtbaar blijven. Verversen behoudt het oudere bereik.
- Een ander account begint met zijn eigen 100 berichten. Terugkeren herstelt het eerder bekeken oudere bereik van 500 regels; **Nieuwste berichten** keert terug naar de nieuwste 100.
- Op 320 pixels blijven de knoppen voor oudere en nieuwste berichten zichtbaar, minimaal 44 CSS-pixels hoog en zonder horizontale overloop.

Nieuwsbriefcontrole is uitgevoerd met een fictieve nieuwsbrief die door de echte mailfilters van de gateway en API is gegaan, in Chrome op **320, 390 en 900 pixels**. Daarbij zijn kleur, koptekst, tussenruimte, kolomindeling, de opmaakknop en het behoud van de keuze bij **Afbeeldingen tonen** gecontroleerd. De leesbare stand behoudt **tekst van 26 CSS-pixels en hoog contrast**. Beide opmaakstanden passen in het geteste 320-pixelvenster zonder horizontale overloop; de opmaakknop blijft 44 CSS-pixels hoog en de antwoordknoppen worden op een smal scherm over meerdere regels verdeeld.

Vóór toestemming ontbreekt de externe afbeelding en wordt de alternatieve tekst getoond. Na toestemming is de afbeeldingsverwijzing teruggezet en staat het berichtenvenster HTTP/HTTPS-afbeeldingen toe. De afbeelding zelf is in deze browsercontrole niet gedownload: de absolute lokale testafbeelding was in de previewomgeving niet bereikbaar. Het toestemmingspad en het behoud van opmaak zijn daarmee gecontroleerd, een daadwerkelijke externe afbeeldingsdownload in deze browserronde niet. De specifieke nieuwsbrief die bij de gebruiker verkeerd werd weergegeven, is niet als testvoorbeeld aangeleverd.

Het aanmeldformulier is daarnaast in Chrome op **320 en 390 pixels** gecontroleerd met een tijdelijke testomgeving voor het echte formulier. De optie staat standaard uit, heeft een toegankelijke naam en hulptekst en werkt met klikken en de spatiebalk. Op 320 pixels is het selectievakje 24 × 24 CSS-pixels, de labelregel ongeveer 56 pixels hoog en is er geen horizontale overloop. Daarbij zijn geen echte inloggegevens ingevoerd.

Het behouden en intrekken van sessies is afzonderlijk via HTTP-tests gecontroleerd: een serverherstart met een andere poort, uitloggen gevolgd door herstart, tijdelijke aanmelding gevolgd door herstart en het weigeren van oude bron- en doelcookies na profielimport. Dit zijn backendcontroles, geen fysieke Android-herstarttest.

Daarnaast is configuratiedata uit een actuele officiële Ziggo-bron als parserfixture gecontroleerd: IMAP 993 met TLS en SMTP 587 met STARTTLS worden herkend. Dit betreft configuratieverwerking.

**Er is geen fysieke Android-/Chromebook-UI-test van 0.5.5 uitgevoerd en geen echte mailboxaanmelding of mailverzending getest.** Het eerder openen van APK 0.5.4 is wel door de gebruiker bevestigd.

## Regressietests en APK-bouw

De volledige regressiesuite is na alle vijf wijzigingen uitgevoerd: **231 tests, 229 geslaagd, 0 mislukt en 2 overgeslagen**. De twee overgeslagen Android-runtime-integratietests vereisen Unixsockets die de testhost blokkeert (AF_UNIX/EPERM). `npm run check` is geslaagd voor **65 JavaScriptbestanden, HTML-verwijzingen en het appmanifest**.

Daarnaast zijn gerichte sets gecontroleerd: 24 tests voor de lijstwijzigingen, 49 voor nieuwsbriefverwerking/mail/API/navigatie en 52 voor sessies/API/profieloverdracht/navigatie. De 7 sessietests zijn na de laatste formuliercorrectie opnieuw geslaagd. Deze sets overlappen en worden niet bij elkaar of bij de volledige suite opgeteld. Onafhankelijke reviews van de lijst-, nieuwsbrief- en sessiewijzigingen vonden geen blokkerend probleem.

De definitieve APK bevat de vijf wijzigingen en is gebouwd en gecontroleerd. De **v2-handtekening is geldig**, met hetzelfde RSA-3072-certificaat als de eerdere Android-uitgaven. Alle **2.998 programmabestanden** komen byte voor byte overeen met de bouwbron en productiemodules. Het APK-manifest en de archiefintegriteit (CRC) zijn gecontroleerd; tijdelijke browsertestbestanden zijn uitgesloten.

| Gegeven | Waarde |
| --- | --- |
| Bestand | `Webshade-Mail-0.5.5-Android.apk` |
| Appidentiteit | `nl.webshade.mail` |
| Versie / Android-versiecode | `0.5.5` / `5005` |
| Architecturen | `arm64-v8a` en `x86_64` |
| Minimale Android-API / doel-API | 26 / 36 |
| Bestandsgrootte | 74.473.834 bytes |
| SHA-256 van APK | `1fdb656d93a4fa7ca7ed5de76d35932e1130d5b1ce84f5ba5b4df9ab4ae53327` |
| SHA-256 van ondertekeningscertificaat | `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4` |

Deze bron-, browser- en bouwcontroles bevestigen de genoemde onderdelen. Het gebruiken van 0.5.5 op het fysieke doelapparaat, de specifieke probleemnieuwsbrief en het verbinden en gebruiken van een echte mailbox blijven afzonderlijk te controleren.
