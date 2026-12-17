# Profiel, offline mail en verhuizen

Webshade Mail 0.6.85 bewaart je mail op het eigen apparaat en kan het volledige appprofiel meenemen naar een andere installatie. Deze handleiding geldt voor Windows, Android en de handmatige Node/Linux-installatie. De terminalopdrachten en losse mapkopieën horen bij Windows/Linux. De Android-app gebruikt private appopslag; daar gebruik je de ingebouwde export en import. Alleen de online demo in Chrome installeren maakt geen echte lokale mailbox.

Gebruik je de **Windows-installer vanaf versie 0.4.0**, dan staan je gegevens standaard onder `%LOCALAPPDATA%\Webshade Mail`, buiten de programmamap. De standaardprofielmap is daar `profile`; na import kan een andere map actief zijn. De profielkeuze staat in `selected-profile.json` in de gegevensmap. Starten en herstarten gaan via de meegeleverde snelkoppeling en de app. Zie [de Windows-installerhandleiding](WINDOWS-INSTALLER.md) voor deze route; export, import en offline gebruik werken zoals hieronder beschreven.

Vanaf **Windows-versie 0.5.0** en **Android-versie 0.5.1** kun je programmaversies bijwerken via **Instellingen → Updates**. Bijwerken vervangt de programmabestanden en laat je actieve profiel en profielkeuze staan. Bij de Windows-melding dat de updateoverdracht niet van de geïnstalleerde app komt, installeer je 0.6.7 één keer handmatig over de afgesloten bestaande installatie. Je hoeft daarvoor niets opnieuw te importeren of de app te verwijderen. Gedownloade installers/APK's en updatevoorkeuren staan buiten het mailprofiel en maken geen deel uit van een `.wmprofile`-export. Op Windows staan ze in de map `updates` onder de gegevensmap; op Android in de private appopslag. Een updatecontrole verstuurt geen mail of profielgegevens naar GitHub. Zie [Updates installeren](UPDATES.md).

Windows/Linux gebruiken de browser als bediening. Android heeft een eigen venster met een ingebouwd lokaal programma. Het lokale programma moet draaien om de profielgegevens te lezen, ook zonder internet. Een APK-update behoudt de appgegevens; verwijderen van de Android-app of haar appgegevens kan het profiel wissen. Maak daarom vóór zo'n handeling een export.

## 1. Wat zit er in een profiel?

Bij de handmatige Node-installatie staat het profiel standaard in `data/` binnen de programmamap. De Windows-installer en Android-app bewaren gegevens buiten hun programmabestanden. De gebruikte profielinformatie zie je bij **Instellingen → Offline & verhuizen**. Android stelt de private profielmap niet als gewone map in Bestanden beschikbaar.

| Onderdeel | Inhoud |
| --- | --- |
| `profile-settings.json` | De versleutelingssleutel, installatiecode en eventuele Google OAuth-clientinstellingen. |
| `mail-store.json` | Versleutelde appgegevens: gebruiker en appwachtwoordcontrole, accounts en aanmeldgegevens, accountvolgorde, handtekeningen, concepten, lokale agenda’s, agendaweergave en zichtbaarheid per account, Google-agendaconfiguratie en opgehaalde afspraken, bewaarde voorkeuren en persoonlijke woorden. |
| `offline/` | Versleutelde mappen, berichtregels, berichtinhoud, bijlagen en synchronisatiegegevens. |
| `.webshade-profile.json` in de programmamap | Een verwijzing naar het geselecteerde profiel. Dit is een keuze voor die installatie, buiten de profielmap. |

Het **appwachtwoord** opent Webshade Mail. Mailboxgegevens verbinden de app met de provider. De **backupwachtzin** opent een `.wmprofile`-bestand tijdens import.

De profielmap bevat de sleutel tot de versleutelde bestanden. Iemand met de volledige map heeft daardoor ook de informatie waarmee ze kunnen worden ontsleuteld. Bewaar een mapkopie als gevoelige informatie. De wachtzinbeveiliging van een `.wmprofile`-bestand beschermt het bestand dat je wilt overdragen of als reservekopie bewaren.

De mailbox blijft bij Gmail of je IMAP-provider bestaan. De lokale bestanden bevatten de mail die de app heeft opgehaald. Een nieuwe volledige synchronisatie kan de kopie bijwerken op basis van wijzigingen of verwijderingen bij de provider. Gebruik een exportbestand als je een blijvend herstelpunt wilt bewaren.

Tijdens het schrijven bepaal je de opmaak van de e-mail met de [opmaakbalk](INSTALLATIE.md#een-bericht-opmaken). Bij **Meer contrast** of de tekstgrootte **Groot** of **Extra groot** wissel je met **Werkelijke opmaak** en **Leesweergave** alleen van weergave. Een concept kan de naam van een gekozen lettertype bevatten. De lettertypebestanden en de lijst van je apparaat gaan niet mee in de profielexport. Op het nieuwe apparaat vult Webshade Mail de lijst opnieuw. Als een lettertype ontbreekt, kan de tekst er anders uitzien. [Bekijk de verschillen per apparaat](INSTALLATIE.md#lettertypen-per-apparaat).

De [standaardopmaak voor je eigen e-mails](INSTALLATIE.md#standaardopmaak-per-account) staat bij **Instellingen → Opstellen**. De algemene keuzes en de afwijkende opmaak per account gaan mee met je profiel. Controleer na het verhuizen het voorbeeld op het andere apparaat.

De keuze voor **Leesbare opmaak** of **Originele opmaak** als standaard voor mail staat bij **Instellingen → Leesbaarheid & typen**. Deze voorkeur hoort bij het lokale profiel en gaat mee met een volledige profielexport en -import. Zonder eigen keuze gebruikt de app Leesbare opmaak; bij een geopend bericht wissel je afzonderlijk met het opmaakicoon naast de luidsprekerknop.

De zichtbaarheid via **Agenda → Agenda’s** wordt vanaf 0.6.14 per mailaccount in het profiel bewaard en gaat mee bij profielexport en -import. De vinkjes en **Alles tonen** wijzigen alleen welke lokale en geselecteerde Google-agenda’s je ziet. Google-selectie, koppeling en synchronisatie blijven ongewijzigd. De online demo bewaart deze keuze alleen per voorbeeldaccount in de gebruikte browser.

## 2. Mail voorbereiden voor offline gebruik

Webshade controleert eerst de berichtkoppen, zoals afzender, onderwerp en datum. Zo kan een bericht al in je lijst staan terwijl de volledige tekst en bijlagen nog niet op je apparaat staan. Open belangrijke berichten en bijlagen met internetverbinding en controleer daarna in de lokale modus of ze beschikbaar zijn.

De achtergrondcontrole werkt per account en per map. Webshade gebruikt opgeslagen berichtkoppen opnieuw als de map ongewijzigd is. De app kan dus veel berichtkoppen verwerken zonder ze allemaal opnieuw te downloaden.

1. Zorg dat het apparaat internet heeft en Webshade Mail draait. Laat **Alleen lokaal werken** uitstaan.
2. Open **Instellingen → Accounts**. Je ziet bij ieder account de status en het tijdstip van de synchronisatie.
3. Klap **Synchronisatie** open. Je ziet de volgende controle, de aantallen mappen, berichten en bijlagen en eventuele fouten. **Status vernieuwen** leest de actuele stand. **Nu synchroniseren** haalt direct mail op voor dit account.
4. Laat de eerste ronde afronden en controleer de status en eventuele fouten voordat je zonder verbinding op de kopie rekent.
5. Zet eventueel **Offline & verhuizen → Alleen lokaal werken** aan om de offline kopie te controleren.

De app controleert elk Gmail- en IMAP-account automatisch 15 minuten na de vorige ronde, ook bij een fout of een onvolledige ronde. Na opnieuw opstarten telt de verstreken tijd mee. Kies **Nu synchroniseren** of **Vernieuwen** om direct te controleren. Bij het openen van een map vraagt de app de nieuwste berichtkoppen op. De planning van de agenda blijft gelijk.

Je kunt één account pauzeren en hervatten. Onder de lijst staan **Alle accounts pauzeren** en **Alle accounts hervatten**. Wacht bij het pauzeren tot de app bevestigt dat de lopende stappen zijn afgerond. De pauze geldt tot je hervat of het lokale programma opnieuw start.

Op Android staat onder de lijst ook **Inbox bijwerken als de app gesloten is**. Android bepaalt wanneer de achtergrondcontrole kan draaien.

### Wat betekent de rode melding?

Naast de accountnaam zie je een draaiend pijltje tijdens het ophalen en een pauzesymbool als de synchronisatie is gepauzeerd. Een informatie- of foutmelding verschijnt daar niet als pictogram. Open **Instellingen → Accounts** en klap **Synchronisatie** bij het betreffende account open voor de meldingen.

**Headers gedeeltelijk bijgewerkt** betekent dat de controle nog niet volledig is gelukt. Kijk eerst bij **Mappen**. Eén fout kan de hele ronde onderbreken. De teller **Headers verwerkt** loopt alleen over de berichtkoppen die de app tot dat moment heeft geteld. Ook als die teller helemaal vol is, kunnen er dus nog mappen wachten. Een melding over één fout zegt op zichzelf niets over het aantal ontbrekende berichten.

Vanaf 0.6.75 toont Webshade waar mogelijk de naam van de map, de oorzaak en de foutcode. Een eerdere melding kan nog zonder mapnaam zijn opgeslagen. Na de eerstvolgende controle zie je de nieuwe status.

- Bij `MAIL_TIMEOUT` reageerde de mailserver niet op tijd. Controleer je verbinding en probeer het opnieuw.
- Bij `MAIL_CONNECTION` ging er iets mis tijdens het contact met de mailserver. Herhaalt dit zich steeds bij dezelfde map, noteer dan de foutcode en het tijdstip.
- Bij `OFFLINE_STORAGE_FULL` is er onvoldoende ruimte voor de lokale kopie. Maak schijfruimte vrij voordat je opnieuw synchroniseert.
- Als je hulp vraagt, kun je privénamen en adressen weglaten. Vermeld hoeveel mappen zijn gecontroleerd en of de fout telkens bij dezelfde map optreedt.

| Status | Betekenis |
| --- | --- |
| Berichtenlijst bijgewerkt | De controle van de berichtkoppen is afgerond. De inhoud van ongeopende berichten kan nog ontbreken. |
| Headers gedeeltelijk bijgewerkt | De controle is niet volledig gelukt. Bekijk de foutdetails en probeer het opnieuw. |
| Synchronisatie gestopt of onderbroken | Wat al is opgeslagen, blijft beschikbaar. Nieuwe wijzigingen kunnen nog ontbreken. |
| Nog geen lokale headers | De eerste controle moet de berichtenlijst nog opbouwen. |

De Windows-versie met MSI blijft synchroniseren als je alleen het mailvenster sluit. Na **Afsluiten** via het pictogram bij de klok stopt ook de lokale app.

## 3. Werken zonder internet

Zonder internet kun je de lokaal bewaarde mail blijven lezen. Met **Instellingen → Offline & verhuizen → Alleen lokaal werken** pauzeer je bovendien het online mailwerk. Bij **Instellingen → Accounts** zie je of de synchronisatie bezig is, gepauzeerd is of een fout heeft. Een synchronisatiefout blokkeert het lezen van reeds opgeslagen mail niet.

| Handeling | Zonder internet |
| --- | --- |
| Opgeslagen mappen en lokaal bewaarde berichten bekijken | Ja, zolang de lokale app draait. |
| Een bijlage openen | Ja, als deze daadwerkelijk is opgeslagen. |
| Zoeken en ongelezen- of sterfilters gebruiken | Ja, binnen de opgeslagen gegevens van het gekozen account. |
| Een concept schrijven, bewerken en bewaren | Ja, in het lokale profiel. |
| Nederlandse typehulp gebruiken | Ja, met de meegeleverde woordenlijst. |
| Voorlezen | Met een geïnstalleerde lokale Nederlandse stem; op Windows/Linux via de browser, op Android via de native spraakmotor. |
| Lokale agenda bekijken, afspraken maken en een opgeslagen ICS-bestand importeren | Ja, in de lokale agenda van het gekozen account. |
| Google-agenda bekijken | Alleen de perioden die eerder zijn opgehaald; verouderde of ontbrekende gegevens worden gemeld. |
| Agenda’s afzonderlijk tonen of verbergen | Ja, via **Agenda’s**; de keuze blijft per mailaccount bewaard. |
| Google-agenda koppelen, synchroniseren of wijzigen | Hiervoor is verbinding nodig; er is geen offline wijzigingswachtrij. |
| Nieuwe mail ophalen of verzenden | Hiervoor is verbinding met de mailprovider nodig. |
| Archiveren, verwijderen of andere acties op de mailserver | Hiervoor is verbinding nodig; er is geen offline actiewachtrij. |

Lokaal zoeken doorzoekt bewaarde berichtregels en beschikbare berichtinhoud. Een lege zoekuitkomst betekent niet automatisch dat een mail ook bij de provider ontbreekt.

Er is geen automatische verzendwachtrij. Bewaar je tekst als concept, schakel de lokale stand later uit en klik zelf op **Verzenden** wanneer je weer internet hebt. Concepten van Webshade Mail zijn appconcepten; ze worden niet automatisch naar de conceptmap van Gmail of een andere mailclient geschreven. De aparte map **Concepten op server** maakt providerconcepten wel bereikbaar.

Externe afbeeldingen van internet blijven in de offline stand geblokkeerd, ook als je automatisch tonen hebt aangezet. Ingesloten afbeeldingen en daadwerkelijk opgeslagen bijlagen kunnen wel bij de lokale kopie horen. De tijdelijke snelle berichtenlijst in het werkgeheugen vervangt de blijvende offline opslag niet.

## 4. Een beveiligd profielbestand exporteren

1. Rond je werk af en bewaar open concepten.
2. Kies onder **Instellingen → Accounts** de knop **Alle accounts pauzeren**, wacht op de bevestiging en controleer wat al bewaard is. Bewaar open afspraken en laat verzendingen, meervoudige berichtacties, Google-agendasynchronisatie en andere profieloverdrachten afronden.
3. Open **Offline & verhuizen → Profiel exporteren**.
4. Kies een wachtzin van minimaal **12 tekens** en vul hem opnieuw in.
5. Kies waar je het **.wmprofile**-bestand bewaart en wacht op de bevestiging.
6. Bewaar de wachtzin apart en controleer het bestand op de gekozen locatie.

De export bevat profielinstellingen en sleutel, accounts en hun volgorde, handtekeningen, concepten, opgeslagen mail en bijlagen, lokale agenda’s, de agendaweergave per account, Google-agendaconfiguratie en opgehaalde Google-afspraken, en de in het profiel bewaarde lees- en typevoorkeuren met persoonlijke woorden en de keuze voor externe afbeeldingen. Voor het exporteren bewaart de app de huidige voorkeuren in het profiel. Actieve aanmeldsessies gaan niet mee.

Dat geldt ook voor **Aangemeld blijven op dit apparaat**: deze optionele aanmelding voor maximaal 30 dagen zonder gebruik hoort bij het eigen apparaat en wordt niet naar een ander profiel of apparaat meegenomen. Na import log je zelf in met het appwachtwoord uit het geïmporteerde profiel en kies je opnieuw of je daar aangemeld wilt blijven.

Een losse **Lokale agenda exporteren**-actie maakt een niet-versleuteld ICS-bestand van lokale afspraken. Daarin staan geen Google-agenda’s of toegangstokens; het is geen volledige profielbackup. Zie [Agenda en ICS](CALENDAR.md).

De export bevat de lokale stand van dat moment. Een gedeeltelijk gesynchroniseerde mailbox wordt door exporteren niet alsnog volledig opgehaald. Als profielbestanden tijdens de export veranderen, kan de export stoppen; probeer opnieuw wanneer de app klaar is met schrijven.

Zonder de backupwachtzin kun je het exportbestand niet importeren. De app bewaart die wachtzin niet voor je. Bewaar je oorspronkelijke profiel totdat je de overgezette kopie hebt gecontroleerd.

### Grote profielen

In Chrome kan de export rechtstreeks naar een gekozen bestand worden geschreven. De Android-app gebruikt hiervoor de native bestandskiezer en schrijft de export in kleine delen naar het gekozen document. Beide streamingroutes vermijden het volledig in browsergeheugen verzamelen van de export. Android bevestigt pas succes nadat het bestand is gesloten; bij een fout wordt een onvoltooid gekozen document opgeruimd.

Als een gewone browser alleen een download via geheugen kan aanbieden, geldt voor die terugvalroute een grens van 256 MiB. Die terugvalgrens geldt niet voor de Android-streamingroute. De beschikbare opslagruimte en het gekozen opslagdoel blijven wel bepalend.

De import gebruikt tijdelijk ruimte voor de versleutelde upload én de nieuwe profielmap. Je oude profiel blijft daarnaast bestaan. Houd voldoende vrije schijfruimte beschikbaar.

Deze formaatversie accepteert maximaal 250.000 gewone bestanden en 256 GiB aan profielinhoud, met maximaal 32 GiB per bestand. `mail-store.json` mag bij import maximaal 256 MiB zijn. Profielen met symbolische koppelingen worden geweigerd. Tijdelijke schrijfbestanden en actieve sessiebestanden worden overgeslagen. De normale app gebruikt gewone bestanden binnen de profielmap.

## 5. Op een ander apparaat importeren

Installeer eerst het volledige programma op het nieuwe apparaat. Voer de eerste inrichting uit zodat je de lokale app kunt openen. Gebruik daarvoor versie 0.6.85 op het nieuwe apparaat en het bij dat platform passende installatiebestand.

1. Neem het `.wmprofile`-bestand mee.
2. Zijn er al accounts ingesteld? Open dan **Instellingen → Accounts**, kies **Alle accounts pauzeren** en wacht op de bevestiging.
3. Open **Offline & verhuizen → Profiel importeren**. Kies het bestand en voer de backupwachtzin in.
4. Start de import en wacht op de controle.
5. De app meldt de nieuwe profielmap. Je bestaande profiel wordt niet overschreven.
6. Kies **App herstarten en profiel openen** wanneer deze knop beschikbaar is. Anders sluit je het lokale programma helemaal af en start je opnieuw via het appicoon, de meegeleverde startsnelkoppeling of, alleen bij de handmatige installatie, `npm start`.
7. Log in met het **appwachtwoord van het geïmporteerde profiel**.

Alleen de browserpagina vernieuwen is niet voldoende. Bij herstart worden sleutel, accounts en cache van de nieuwe map samen geopend. Een verkeerde wachtzin of een beschadigd bestand wordt afgewezen voordat een nieuw profiel wordt geactiveerd.

Controleer daarna je accountvolgorde, een handtekening, een concept, enkele offline berichten, een bijlage en je lokale afspraken. Controleer bij Google Agenda of de koppeling opnieuw moet worden bevestigd en de gewenste perioden zijn gesynchroniseerd. Een opgeslagen stemkeuze maakt een ontbrekende systeemstem op het nieuwe apparaat niet beschikbaar. Een provider of Google kan opnieuw verbinden vereisen.

De profielkeuze wordt buiten het profiel onthouden: bij de handmatige installatie in `.webshade-profile.json`, bij de native installaties in hun lokale configuratie. De oude map blijft een herstelpunt. Er wordt geen inhoud tussen twee profielen samengevoegd.

## 6. De volledige profielmap kopiëren

Op Windows/Linux kun je ook een mapkopie maken, bijvoorbeeld bij verhuizen naar een andere schijf. Gebruik op Android de beveiligde `.wmprofile`-export; de private profielmap is niet bedoeld als vrij te verplaatsen map in Bestanden.

1. Pauzeer alle accounts via **Instellingen → Accounts**, wacht op de bevestiging en bewaar je concepten.
2. Gebruik **Offline & verhuizen → Lokale app afsluiten**.
3. Wacht tot bevestigd is dat het lokale programma is gestopt. Bij starten vanuit een terminal kun je ook **Ctrl+C** gebruiken.
4. Kopieer de volledige profielmap, inclusief `profile-settings.json`, `mail-store.json` en `offline/`.
5. Selecteer de kopie vanuit de programmamap op het nieuwe apparaat.

Windows PowerShell:

```powershell
npm.cmd start -- --profile "C:\Users\JouwNaam\Documenten\Webshade-profiel"
```

Chromebook/Linux:

```bash
npm start -- --profile "/home/jouw-gebruikersnaam/webshade-profiel"
```

Vervang het voorbeeldpad door het echte pad. De app controleert het profiel en bewaart de keuze. Selecteer geen andere map terwijl de app nog draait. Een met `PROFILE_DIR` vastgezette installatie gebruikt een vaste profielkeuze; verwijder die vaste instelling eerst als je de normale selectie of importactivatie wilt gebruiken.

Kopieer niet tijdens een draaiende synchronisatie en gebruik één profiel niet tegelijk vanuit twee appprocessen. Een live gesynchroniseerde cloudmap vervangt geen afgesloten mapkopie of voltooid exportbestand.

## 7. Het programma aan iemand anders geven

Deel het oorspronkelijke installatiebestand voor Windows of Android, of het Linux/bronpakket. De andere persoon maakt een eigen profiel met eigen accounts en appwachtwoord. Alleen de handmatige Node/Linux-route vraagt een eigen Node-installatie; de Windows-installer en Android-APK leveren de lokale runtime mee.

Deel hiervoor niet je persoonlijke `data/`, andere profielmappen, `.env`, `.webshade-profile.json` of eigen `.wmprofile`-bestanden. Het installatiepakket bevat de app en woordenlijst; jouw accounts en mail horen bij jouw profiel.

Webshade Mail heeft een eigen profielformaat. Het principe van een verplaatsbare map lijkt op een desktopmailclient, maar dit is geen import van een bestaande Thunderbird-profielmap of een Roundcube-installatie.

## 8. Problemen bij verhuizen

| Melding of probleem | Wat je kunt doen |
| --- | --- |
| Wachtzin onjuist of bestand beschadigd | Controleer de wachtzin en gebruik een volledig afgeronde export. Je oude profiel blijft intact. |
| Import klaar, maar je ziet nog de oude accounts | Herstart het lokale programma, niet alleen de browserpagina. |
| Het oude appwachtwoord wordt gevraagd | Dat hoort bij het geïmporteerde profiel. De backupwachtzin vervangt het niet. |
| Een mapkopie kan niet worden geopend | Controleer of alle bestanden, inclusief `profile-settings.json`, uit hetzelfde profiel zijn meegenomen. Maak geen nieuwe sleutel. |
| Mail of bijlagen ontbreken offline | De export bevatte waarschijnlijk een gedeeltelijke kopie. Synchroniseer het account online opnieuw. |
| Te weinig opslagruimte | Maak ruimte voor tijdelijke upload, nieuwe map en bestaand profiel. Verwijder je enige werkende kopie niet vooraf. |
| Verhuizen via de app is uitgeschakeld | Controleer of de installatie bewust een vast `PROFILE_DIR` gebruikt. |
| Verzenden lukt na verhuizen niet | Controleer internet, providerinstellingen en eventuele opnieuw vereiste Google-toestemming. Lokaal opgeslagen mail kan daarvan onafhankelijk leesbaar blijven. |


## Maildiensten en Google Contacten

Je lokale, versleutelde profiel bevat de gekoppelde adresboeken en de verwijzingen naar regels die Webshade beheert. Neem het profiel mee bij een verhuizing. Een losse nieuwe installatie kan een bestaand Sieve-script niet zomaar vervangen. Google of Microsoft kan opnieuw om toestemming vragen.

Ook zonder netwerk kun je de opgehaalde contacten doorzoeken en adressuggesties gebruiken. Contacten wijzigen en regels of afwezigheidsmeldingen opslaan vereist internet. Zie [Maildiensten](MAILDIENSTEN.md).
