# Android 0.5.5: menu, berichtenlijst, nieuwsbrieven en accounts controleren

0.5.5 is een afzonderlijke Android-testuitgave. Het bijgewerkte bronpakket bevat dezelfde UI-aanpassing voor handmatige installaties. De gewone Windows-installer en het aparte Chromebook/Linux-installatiepakket blijven 0.5.2.

## Bijwerken met behoud van je profiel

Gebruik **Webshade-Mail-0.5.5-Android.apk** van de [0.5.5-prereleasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.5). De definitieve APK is gebouwd met appidentiteit `nl.webshade.mail`, versiecode 5005 en dezelfde ondertekeningssleutel als de eerdere Android-uitgaven; de v2-handtekening is gecontroleerd. Maak een profiel-export als de huidige app opent. **Verwijder de bestaande app niet en kies niet “Opslag wissen”.**

Op een Android-apparaat dat APK-installatie toestaat, open je het gepubliceerde bestand en bevestig je de update.

### Chromebook met een al ingerichte ADB-route

Voer vanuit de map met de APK na elkaar uit, wanneer deze route al is ingericht en toegestaan:

```bash
adb connect arc
adb -s arc:5555 install -r Webshade-Mail-0.5.5-Android.apk
```

Bevestig eventuele Android-toestemming na de eerste opdracht. `-s arc:5555` kiest de Android-omgeving; `-r` vervangt de bestaande app met behoud van appgegevens. Bij een ondertekeningsfout stop je en bewaar je de melding; verwijder de app niet om dit te omzeilen.

### Ander Android-apparaat via ADB

Met één aangesloten Android-apparaat op een computer waarop ADB al is ingericht:

```bash
adb install -r Webshade-Mail-0.5.5-Android.apk
```

De APK bevat haar eigen Android-runtime. Hiervoor hoef je geen nieuwe Node-versie in Linux te installeren. `node --version` in de Linux-terminal test deze APK niet; open de Android-app vanuit de appstarter.

## Het mobiele menu controleren

1. Open Webshade Mail in een smal venster en open **Accounts en mappen** met de menuknop bij de berichtenlijst.
2. Controleer of bovenaan **Sluiten** zichtbaar is. Scroll door de accounts en mappen en controleer of de sluitknop bereikbaar blijft.
3. Kies **Sluiten** en open het menu opnieuw. Tik daarna op het donkere vlak naast het menu; de berichten moeten weer bereikbaar worden.
4. Open het menu en kies een account of map. Controleer of het menu sluit en de juiste berichten verschijnen.
5. Probeer **Nieuw bericht** en een instellingenactie vanuit het menu. Het menu moet sluiten en het gekozen venster moet bereikbaar zijn. Sluit een proefconcept zonder het te verzenden.
6. Met een toetsenbord: open het menu, controleer de zichtbare focus en druk **Escape**. Controleer of de focus terugkeert naar de menuknop.
7. Maak het venster breder en vervolgens weer smaller. Het menu mag de inhoud niet onbedoeld blijven bedekken.

## Meer berichten en het geladen bereik controleren

Gebruik hiervoor een map met meer dan 500 beschikbare berichten; bij een kleinere map stopt de lijst wanneer alle beschikbare regels zijn getoond.

1. Open de map en controleer of maximaal 100 berichten geladen worden.
2. Kies tweemaal **Meer laden (+100)**. Controleer of er maximaal 300 geladen regels staan.
3. Vernieuw de lijst, of laat de synchronisatie verversen. Het geladen bereik moet behouden blijven voor berichten die nog bij de map en het filter horen.
4. Laad door tot 500 regels. Kies **Verder naar oudere berichten** en controleer of je oudere mail bereikt terwijl de lijst maximaal 500 regels bevat.
5. Vernieuw ook dat oudere bereik. Wissel naar een ander account of een andere map en keer terug; controleer of het bewaarde bereik terugkomt.
6. Kies **Nieuwste berichten**. De lijst moet bewust teruggaan naar de nieuwste 100.
7. Controleer op een smal scherm of de knoppen onderaan zichtbaar en bedienbaar blijven.

Het getoonde aantal is geen limiet voor lokale opslag. De volledige synchronisatie blijft alle beschikbare pagina's met berichtinhoud en bijlagen verwerken. Het vakje **Alle geladen berichten** selecteert alleen het huidige lijstbereik.

## Nieuwsbriefopmaak controleren

1. Open een HTML-nieuwsbrief. Als die al met een oudere versie offline is bewaard, open hem eenmaal online om de berichtinhoud opnieuw op te halen. Alleen synchroniseren kan de oude inhoud blijven hergebruiken.
2. Controleer de standaard leesbare weergave met je ingestelde tekstgrootte en contrast. De compacte opmaakknop staat onder de afzender.
3. Kies **Originele opmaak** en bekijk de beschikbare kleuren, tabellen, tussenruimte en kolommen. Probeer een smal en een breed venster. Een nieuwsbrief zonder ondersteunde mobiele opmaak kan anders reageren dan het testvoorbeeld.
4. Kies **Leesbare opmaak** om terug te gaan naar je eigen leesinstellingen. Controleer op een smal scherm of de opmaak- en antwoordknoppen bereikbaar blijven.
5. Als het bericht externe afbeeldingen heeft, controleer of ze vóór toestemming geblokkeerd blijven. Kies alleen als je die afbeeldingen wilt ophalen **Afbeeldingen tonen** en controleer of de gekozen opmaak behouden blijft. Externe afbeeldingen vereisen verbinding; de weergaveknop alleen geeft geen toestemming.
6. Gebruik je de lokale mailstand, controleer dan de aanwezige berichtinhoud; ontbrekende oudere stijlen en externe afbeeldingen kunnen daarin niet opnieuw worden opgehaald.

CSS-achtergrondafbeeldingen, externe lettertypen en scripts worden niet ondersteund. De controle in de browser gebruikte een fictieve nieuwsbrief; de specifieke probleemnieuwsbrief van de gebruiker en een werkelijke externe afbeeldingsdownload zijn daarin niet bevestigd.

## Aangemeld blijven controleren

1. Open het aanmeldformulier. Controleer of **Aangemeld blijven op dit apparaat** standaard uit staat en de uitleg over je eigen apparaat, uitloggen en 30 dagen zonder gebruik zichtbaar is.
2. Vink de optie aan en log in met je appwachtwoord. Bij een eerste inrichting kun je dezelfde keuze maken. Dit is de aanmelding bij Webshade Mail, niet een nieuwe verbinding met een mailprovider.
3. Sluit de app en open haar opnieuw. Controleer of hetzelfde profiel bereikbaar blijft zonder opnieuw het appwachtwoord in te vullen.
4. Kies **Uitloggen** en open de app opnieuw. Controleer of je je opnieuw moet aanmelden; je accounts en opgeslagen mail moeten na inloggen nog aanwezig zijn.
5. Log zonder vinkje in als je een tijdelijke aanmelding wilt. De optie wordt niet automatisch ingeschakeld door een eerdere keuze.

Tijdens gebruik wordt de geldigheid verlengd; na 30 dagen zonder gebruik is opnieuw aanmelden nodig. Een profiel-export of -import neemt de bewaarde aanmelding niet mee. Bij verhuizen log je zelf in op het doelapparaat. De browser- en HTTP-controles van deze uitgave staan in de [release notes](RELEASE-NOTES-0.5.5.md); een fysieke Android-herstarttest is nog niet uitgevoerd.


## Accountinstellingen zoeken controleren

1. Open **Account toevoegen** en vul een e-mailadres in. Voor alleen het zoeken hoef je geen wachtwoord in te vullen.
2. Kies **Serverinstellingen zoeken**. Wacht tot **Instellingen zoeken…** verdwijnt en controleer de bron en het voorstel voor IMAP/SMTP, poorten, beveiliging en gebruikersnaam.
3. Waren de velden leeg, controleer dan de ingevulde waarden. Had je al zelf instellingen opgegeven, controleer dan of die blijven staan totdat je **Gevonden instellingen gebruiken** kiest.
4. Controleer ook een zoekopdracht zonder bruikbaar resultaat. Je moet de gegevens daarna nog handmatig kunnen invoeren.
5. Begin een zoekactie en wijzig het e-mailadres terwijl de melding **Instellingen zoeken…** zichtbaar is. Controleer of een later antwoord voor het oude adres niet wordt ingevuld.
6. Sluit het accountvenster als je alleen de opzoekfunctie test. Alleen zoeken verbindt geen mailbox, maakt geen account aan en verstuurt geen mail. Om later echt te verbinden, controleer je de gegevens en vul je zelf je wachtwoord in.

Adressen op gmail.com en googlemail.com gebruiken ingebouwde standaardinstellingen. Andere domeinen worden gezocht via beperkte HTTPS-providerbronnen en Thunderbird ISPDB; niet ieder domein wordt herkend. Exchange/EWS wordt niet ontdekt. In de online demo werkt uitsluitend een zichtbaar fictief voorbeeld met een `.example`-adres.

Geef bij een probleem de appversie, het apparaatmodel, Android-/ChromeOS-versie, de gebruikte stap en een schermafbeelding zonder privégegevens door. Als de app al vóór de mailinterface stopt, gebruik **Diagnose kopiëren** of **Diagnose opslaan** op het native startscherm.

De [release notes](RELEASE-NOTES-0.5.5.md) bevatten de precieze pakketversies, bestandshash en bevestigde bron-, regressie-, browser- en bouwcontroles: 231 tests, 229 geslaagd, 0 mislukt en 2 verwachte skips wegens geblokkeerde Unixsockets op de testhost. De browsercontrole gebruikte demogegevens; een fysieke Android-/Chromebook-test, echte mailboxaanmelding en verzending zijn voor 0.5.5 niet uitgevoerd.
