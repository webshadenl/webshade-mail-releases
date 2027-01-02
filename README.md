# Webshade Mail

Webshade Mail brengt aparte Gmail- en IMAP-accounts, een gecombineerde inbox, agenda’s, contacten en notities samen. De app bewaart het profiel en de lokale mail op je eigen apparaat.

**[Nieuwste reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/latest)** · [Versie 0.7.1 van 2 januari 2027](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.7.1) · [Bijwerken](UPDATES.md)

## Installatiebestanden

Kies hieronder het pakket voor **0.7.1**. Staat er inmiddels een nieuwere versie op GitHub? Gebruik dan de bestanden én de controlesommen onder **Assets** van die release.

| Apparaat | Download | Handleiding |
| --- | --- | --- |
| Windows 10 of 11 x64 met Microsoft Edge WebView2 Runtime | [Webshade-Mail-Setup-0.7.1-x64.msi](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-Setup-0.7.1-x64.msi) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of Chromebook met Android | [Webshade-Mail-0.7.1-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-Android.apk) | [APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.7.1.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-ChromeOS-0.7.1.zip) | [Linux op ChromeOS](CHROMEBOOK-INSTALLATIE.md) |
| Linux, eigen server of handmatige installatie met Node.js 24+ | [webshade-mail-0.7.1.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/webshade-mail-0.7.1.zip) | [Linux en server](INSTALLATIE.md) · [Windows met Node.js](WINDOWS-TESTEN.md) |

Vergelijk de SHA-256 van je download met de regel voor dezelfde bestandsnaam in [SHA256SUMS.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/SHA256SUMS.txt). **Stop bij een afwijking.** Voor de handmatige installatie heb je het bronpakket uit de tabel nodig. De automatisch gegenereerde GitHub-archieven **Source code** bevatten de bestanden van de releaserepository.

> [!WARNING]
> **Windows 0.7.1 heeft geen digitale uitgevershandtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Controleer het bestand via de SHA-256 op de releasepagina. Laat Microsoft Defender en alle beveiligingswaarschuwingen actief. Bij een virusmelding stop je de installatie en laat je het bestand in quarantaine. Gebruik de Windows-installer van 0.6.67 niet.

De MSI bevat het installatiehulpprogramma uit 0.6.67 niet. Volg bij de eerste overstap [Van EXE naar MSI](WINDOWS-INSTALLER.md#van-exe-naar-msi).

## Bijwerken en je profiel bewaren

Maak waar mogelijk eerst een versleutelde export via **Instellingen → Offline & verhuizen**. Houd de export en wachtzin privé en bewaar ze apart.

- **Windows** — Sluit de app volledig af, ook via **Afsluiten** in het systeemvak. Installeer de MSI onder hetzelfde Windows-account. De profielmap blijft behouden.
- **Android** — Installeer de APK over de bestaande app. Versie 0.7.1 gebruikt hetzelfde ondertekeningscertificaat als 0.7.0. Verwijder de app niet en wis de opslag niet.
- **ChromeOS met Linux en handmatige installaties** — Bewaar je profiel en `.env`. Volg de [instructies voor handmatig bijwerken](INSTALLATIE.md#6-stoppen-bijwerken-en-een-reservekopie).

## Mac met Intel of Apple Silicon

Voor macOS 14 of hoger is er een universele preview van 0.7.1 als [DMG](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-macOS-universal-preview.1.dmg) en [ZIP](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/Webshade-Mail-0.7.1-macOS-universal-preview.1.zip). Controleer die bestanden met [SHA256SUMS-macOS-0.7.1.txt](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.7.1/SHA256SUMS-macOS-0.7.1.txt). Werk de testversie handmatig bij door de DMG te openen of de ZIP uit te pakken en Webshade Mail naar Programma’s te slepen.

> [!WARNING]
> Gebruik een IMAP-proefaccount. De Mac-testversie heeft alleen een ad-hocondertekening en is niet door Apple genotariseerd. Laat Gatekeeper ingeschakeld. Wacht bij een blokkade op een ondertekende en genotariseerde versie.

## Nieuw in 0.7.1

### Android-widgets

Houd op het startscherm een lege plek ingedrukt en kies **Widgets → Webshade Mail**. Kies **Vandaag** voor het gecombineerde overzicht of gebruik **E-mail**, **Agenda** en **Taken** als losse widgets. Open de app en meld je aan voor de eerste verversing.

Tik op het tandwiel van een widget om een van de zes achtergrondkleuren te kiezen, de transparantie in te stellen of details te tonen. Standaard zie je alleen tellers. Iedereen met zicht op het startscherm kan de ingeschakelde details lezen. Bij uitloggen of een profielwissel worden de details uitgeschakeld. Vergroot een widget om meer regels te zien.

Als je details inschakelt, zie je het volgende.

- **Vandaag** toont de eerstvolgende afspraak, maximaal drie ongelezen berichten en de eerstvolgende deadlines.
- **E-mail** toont de drie nieuwste lokaal beschikbare ongelezen berichten uit alle inboxen. Tik op een regel om de mail te openen.
- **Agenda** toont het aantal afspraken van vandaag en de komende drie afspraken binnen 30 dagen uit zichtbare lokale en lokaal opgeslagen Google-agenda’s. Tik op een regel voor de betreffende dag.
- **Taken** toont de eerste drie deadlines, inclusief verlopen taken en herinneringen. Tik om ze te beheren. Taakmeldingen zelf verschijnen in de geopende app.

De widget ververst lokaal op de achtergrond. Android bepaalt het exacte tijdstip. Activeer **Instellingen → Mailaccounts → Inbox bijwerken als de app gesloten is** als je ook nieuwe berichten wilt laten ophalen. Het tijdstip onderaan geeft aan wanneer de widget de lokale gegevens voor het laatst heeft gelezen. Een streepje staat voor een nog onbekend aantal.

[Widgettest op Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212667785)

## Sinds 0.7.0

### Vandaag en taken

Open **Vandaag** in het mappenmenu voor de lokale afspraken van vandaag, taken, geplande berichten, ongelezen mail en de synchronisatiestatus per account. Google-afspraken blijven in Agenda. Stel bij een afspraak een vertrekherinnering met reistijd in. Via **Vandaag → Taken** maak je ook terugkerende taken.

Bij een geopend bericht kies je **⋯ → Taak, sluimeren en meer**. Maak een taak, stel een antwoordherinnering in of sluimer de mail. Gesluimerde berichten blijven op de server staan. Via **Afzender en gesprek** zie je lokale berichten met hetzelfde onderwerp en dezelfde deelnemer. De vertaalfunctie gebruikt waar beschikbaar een lokaal taalpakket. Anders kun je de tekst zelf kopiëren of op Android delen.

### Verzenden en werkbalk

Onder **Instellingen → E-mail → Verzenden en werkbalk** kun je de verzending 5 tot 30 seconden uitstellen. Standaard is dit uit. Tijdens het aftellen kun je annuleren. De bijlageherinnering staat standaard aan. Je kunt ook Archiveren en Verwijderen op de werkbalk verbergen.

Gebruik **⋯** bij het opstellen om een tekstsjabloon te bewaren of later te verzenden. Voor geplande mail moet de app op de voorgrond, aangemeld en online zijn. Hervat de planning na een herstart via **Vandaag → Taken**. Na 24 uur vertraging vervalt de planning. Controleer bij twijfel eerst de map Verzonden. Een onzekere verzending wordt niet automatisch herhaald.

### Phishing en facturen

De app waarschuwt voor misleidende merklinks en nagemaakte domeinen. Onder **Links en betalingen** kun je linkbestemmingen bekijken, QR-afbeeldingen lokaal scannen en na onafhankelijke controle een IBAN per afzender en account bevestigen. Bij een ander herkend IBAN in de berichttekst krijg je een waarschuwing. Bijlagen worden hiervoor niet uitgelezen. **Phishing melden** verplaatst de mail na bevestiging naar je spammap. Er gaat geen externe melding uit.

Een vertrouwde mailserver kan een bericht afleveren zonder controle-uitslag. Ook een bekend adres of een actueel DNS-record bewijst op zichzelf niet dat deze afzender het bericht heeft verzonden.

### Postvakken beheren

**Vandaag → Postvakken → Opslag en opruimen** toont lokale opslag, grote berichten, mogelijke duplicaten en nieuwsbrieven. Controleer de voorbeelden voordat je iets verplaatst. De afmeldknop verschijnt alleen bij een herkende HTTPS-afmeldlink op het bevestigde afzenderdomein zonder waarschuwingen.

Het actieve account krijgt voorrang bij synchronisatie. De app zoekt sneller in lokale berichtkoppen en ververst het actieve postvak na een netwerkwisseling. Onder Postvakken zie je waar beschikbaar de synchronisatieduur en het dataverkeer van de laatste gemeten IMAP-sessie voor berichtkoppen.

## Overige functies

### Alternatieve DNS-service

Onder **Instellingen → E-mail → E-mailcontrole → Alternatieve DNS-service** kun je Cloudflare of Google kiezen. Standaard staat deze optie **uit**. Je hoeft de privé-DNS op je telefoon niet te wijzigen.

Tik bij een bericht op het schildje en kies **DNS controleren**. De app gebruikt eerst de DNS-service van je systeem. Alleen bij een technische storing probeert de app de mislukte opvraag via de gekozen dienst met DNS-over-HTTPS. Bij een ontbrekend record of een expliciete DNS-weigering blijft het oorspronkelijke antwoord staan. Bij elk resultaat zie je welke dienst is gebruikt.

De gekozen dienst kan je IP-adres en de opgevraagde domeinnaam zien, inclusief een eventuele DKIM-selector. De app stuurt geen e-mailadressen, berichtinhoud of bijlagen mee. De DNS-controle verandert de kleur van het schildje niet.

Android toont nu specifiekere foutmeldingen. Bij twee identieke retouradressen gebruikt de app het retourdomein voor de SPF-opvraag.

### Bekende afzenders herkennen

Bij de synchronisatie van **Verzonden** gebruikt Webshade Mail nu ook gewone uitgaande berichten om bekende adressen te herkennen. De app kijkt per account naar maximaal 5.000 recente berichten en de eerste 25 adressen in **Aan** per bericht. Bij bestaande profielen gebruikt de app hiervoor de lokaal opgeslagen berichtkoppen. Je hoeft je account niet opnieuw in te stellen.

Het schildje in een geopend bericht verandert mee zodra het adres wordt herkend, ook in **Alle inboxen**. Blauw betekent dat je het adres kent. Groen vereist een afzonderlijke bevestiging door de vertrouwde mailserver. Waarschuwingen blijven voorrang houden.

Kies **Instellingen → E-mail → E-mailcontrole → Alle berichten** om ook blauwe, groene en grijze schildjes in de lijst te tonen.

### Van e-mail naar afspraak

Open een bericht en kies **⋯ → Maak afspraak**. Het onderwerp wordt de titel. In Notities staan het afzenderadres en de datum van de mail. De agenda stelt het volgende hele uur voor, met een duur van één uur. Controleer datum en tijd zelf. De app kiest waar mogelijk de zichtbare lokale agenda van het ontvangende account. Je kunt zelf een andere agenda kiezen.

Met **Berichttekst toevoegen** neem je maximaal 2.000 tekens platte tekst over. Deze optie verschijnt alleen bij beschikbare tekst en zonder verhoogd risico. Controleer de notities voordat je opslaat in een gedeelde of Google-agenda. Bijlagen gaan niet mee en de afzender wordt niet automatisch uitgenodigd. Pas met **Opslaan** maak je de afspraak.

### Blauw schildje en serverdiagnose

**Blauw** betekent dat het adres in Contacten staat of dat je er eerder naartoe hebt gemaild. De identiteit is onbevestigd. Waarschuwingen blijven voorrang houden. Kies **Instellingen → E-mail → E-mailcontrole → Alle berichten** om blauwe, grijze en groene schildjes in de berichtenlijst te zien.

- Kies een account en tik op **Serverdiagnose** voor de opgeslagen controles van maximaal 50 recente inboxberichten. Je ziet onder andere voor hoeveel berichten de vertrouwde server uitslagen heeft meegegeven.
- Tik bij één bericht op het schildje en kies **Serverdiagnose**. De app haalt de berichtkoppen opnieuw op via IMAP, zonder extra DNS-opvraag. Je ziet of de servernaam overeenkomt en of er een SMTP-adres is vermeld. De app neemt geen servernamen uit mail over als vertrouwde instelling.

### DNS opnieuw controleren

Bij een tijdelijke fout probeert de app het per opvraag nog één keer. Met de alternatieve dienst uitgeschakeld gebruikt Android 10 of hoger voor die tweede poging een andere aanvraagvorm via dezelfde systeemdienst. **Opnieuw controleren** slaat de appcache over. Een time-out, een weigering en een ontbrekend record krijgen aparte meldingen. De actuele DNS-records bepalen de kleur van het schildje niet.

## Afzenders controleren

### Adres en domein

**Adres niet herkend** gaat over het volledige e-mailadres in Contacten of eerdere uitgaande mail. Als je al eens naar een medewerker hebt gemaild, herkent de app daardoor nog geen andere adressen van dezelfde organisatie.

**Afzenderdomein niet bevestigd** gaat over het bewijs voor dit bericht. Bij **Authentication-Results ontbreekt** ziet de app in de opgehaalde berichtkoppen geen uitslag van de ontvangende mailserver. Dat kan bijvoorbeeld voorkomen bij automatisch verzonden websiteberichten. Een actuele DNS-opvraag kan de ontbrekende uitslag bij ontvangst niet herstellen.

### Interne mail herkennen

Webshade Mail herkent bij IMAP ook lokale bezorging tussen verschillende klantdomeinen op dezelfde mailserver. Tik op het schildje en kijk bij **Controle bij ontvangst**. Voor een ouder bericht kun je via **Serverdiagnose** de berichtkoppen opnieuw ophalen.

- **Grijs** betekent bij een onbekend adres op een interne route dat de server het afzenderadres onvoldoende heeft bevestigd. Een SMTP-login of een bekend adres alleen is onvoldoende.
- **Groen** met **Interne afzender bevestigd** betekent dat de vertrouwde server het volledige adres van de SMTP-login bevestigt en dat dit overeenkomt met de afzender. De gewone controle via DMARC blijft daarnaast werken.
- **Oranje** waarschuwt voor een afwijkend inlog- of retouradres. Dit kan bijvoorbeeld een alias zijn. Waarschuwingen voor phishing, verdachte links en bijlagen blijven voorrang houden.

Kies onder **Instellingen → E-mail → E-mailcontrole** het ontvangende IMAP-account. Vul alleen de door de beheerder bevestigde servernaam in. De server moet zelf de uitslag toevoegen en vervalste uitslagen verwijderen. Kies **Alle berichten** om ook groene, blauwe en grijze schildjes in de lijst te zien.

#### Voor de mailbeheerder

De app herkent een lokale LMTP-aflevering direct na een beveiligde SMTP-aanmelding (ESMTPSA) op dezelfde server. Voor interne bevestiging moet deze server ook de ingestelde authserv-id zijn. Een voorbeeld van de vereiste berichtkop voor afzender `naam@klant.example` is `Authentication-Results: mx.example.org; auth=pass smtp.auth=naam@klant.example`. Gebruik uitsluitend de door de server geverifieerde inlogidentiteit. Verwijder binnenkomende claims met de eigen servernaam ook bij lokale inzendingen. Controleer met een testbericht dat de server de juiste waarde doorgeeft. De app bewaart de controle-uitkomst zonder de bezorgroute of een apart inlogadres op te slaan. De controle zegt niets over de bedoeling van de afzender.

### Merkherkenning

Webshade Mail herkent de afzendernamen van PostNL, DHL, UPS, Belastingdienst, DigiD en 25 banknamen. Een afwijkend domein geeft een oranje waarschuwing. Gaat het onderwerp ook over bijvoorbeeld betalen, inklaring of inloggen, dan wordt het schildje rood. Een passende domeinnaam levert nooit automatisch een groen schildje op. Tik op het schildje om de reden te lezen.

De controle werkt lokaal. Een vermelding van een merk in alleen het onderwerp is onvoldoende. De lijst is niet uitputtend en legitieme externe afzenders kunnen een waarschuwing krijgen. Controleer twijfelgevallen via de officiële app of een onafhankelijk gevonden contactadres.

### E-mailcontrole instellen

Onder **Instellingen → E-mail → E-mailcontrole** kun je per IMAP-account een vertrouwde ontvangende mailserver instellen. Gebruik uitsluitend de door je beheerder bevestigde servernaam. De server moet vervalste uitslagen met zijn naam verwijderen en zelf de controles uitvoeren. Laat het veld bij twijfel leeg. Kies **Alle berichten** voor groene, blauwe en grijze schildjes.

Het schildje legt uit welke controles meetellen. Groen bevestigt het domein of het interne afzenderadres. Een onbekend cijferadres met een organisatienaam die niet bij het domein past en een onderwerp over een regeling of betaling kan nu een waarschuwing voor mogelijke phishing geven.

[Alle wijzigingen](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.7.1) · [Vandaag, DNS en weergavetests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53267273374) · [Android en tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53212034272) · [Windows-upgrade, Defender en browsercontroles](https://github.com/webshadenl/webshade-mail-releases/actions/runs/53267273234)

## Handleidingen

- [Updates via GitHub](UPDATES.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Nederlandse typehulp](TYPHULP.md) en [Voorlezen](VOORLEZEN.md)
- [Agenda, ICS en afspraken uit mail](CALENDAR.md)
- [Google Agenda inrichten](GOOGLE-AGENDA.md) en [Google-aanmelding voor Gmail](GOOGLE-OAUTH.md)

Voor Google Agenda is een eigen appregistratie nodig. Een Gmail-appwachtwoord regelt die koppeling niet.

## Antwoorden met het origineel in beeld

Bij **Beantwoorden**, **Allen beantwoorden** en **Doorsturen** staat het schrijfvenster links en het oorspronkelijke bericht rechts. Je kunt door de oorspronkelijke mail scrollen terwijl je schrijft.

- Sleep de titelbalk om het schrijfvenster te verplaatsen. Sleep de rechteronderhoek om het te vergroten of te verkleinen.
- Klik op **Naast elkaar** of dubbelklik op de titelbalk om de beginindeling terug te zetten.
- Met de knop voor maximaliseren gebruik je het hele scherm voor je antwoord. Klik opnieuw om het origineel terug te halen.
- Met de focus op de titelbalk verplaatsen de pijltjestoetsen het venster. Houd Shift ingedrukt om de grootte te veranderen.

Bij minder dan 930 pixels breed staat het origineel boven je antwoord. Klik op **Oorspronkelijk bericht** om het in of uit te klappen.

## Verzonden reacties teruglezen

Klik op de pijl naast de afzender of op **Beantwoord** onder het onderwerp. Je ziet de tekst, datum, ontvanger en eventuele cc van je verzonden antwoord. Bij meerdere reacties kun je bovenaan wisselen.

Bij de eerste synchronisatie zoekt Webshade Mail in **Verzonden** naar directe verwijzingen naar oudere berichten. De koppelingen blijven versleuteld op je apparaat. Als de verzonden kopie of de verwijzing ontbreekt, kan de app het antwoord niet altijd terugvinden.

## Zo zie je hoe je op een e-mail hebt gereageerd

Kijk in de berichtenlijst naast de afzender van het **oorspronkelijke bericht**.

| Pijl | Actie |
| --- | --- |
| Eén paarse pijl naar links | Beantwoord |
| Dubbele paarse pijl naar links | Allen beantwoord |
| Blauwe pijl naar rechts | Doorgestuurd |

Onder het onderwerp zie je de actie en, indien beschikbaar, de datum en tijd. Een bericht kan meerdere pijlen hebben.

Als een verzonden kopie niet te koppelen is, kan de mailserver toch een markering doorgeven. IMAP maakt doorgaans geen onderscheid tussen beantwoorden en allen beantwoorden. Ook wordt doorsturen niet overal geregistreerd. Zonder pijl kun je in **Verzonden** controleren of je hebt gereageerd.

## Mobiele navigatie

Open **Accounts en mappen**. Onderaan staan nu **E-mail, Agenda, Contacten en Notities**. Met **Contacten** open je het adresboek. **Instellingen** vind je onder de drie puntjes bij **Meer opties**.

## Contactbeheer

Open **Contacten** tussen Agenda en Notities. Beheer lokale contacten met meerdere adressen en telefoonnummers, zoek in je gekoppelde adresboeken en filter op groepen of favorieten. Kies bij een contact direct met welk account je mailt. Instellingen vind je bij het tandwiel bovenin of op je telefoon onder Meer opties.

Gebruik Google Contacten vanuit alle mailaccounts in één profiel. Bij het opstellen kies je nu lettergroottes in punten, ook 11 pt. In Windows opent de snelkoppeling het bestaande venster als de app al in het systeemvak draait.

Beheer dezelfde regels en afwezigheidsmelding op je telefoon, Chromebook en computer. Open **Instellingen → Accounts → Regels en afwezigheid** bij hetzelfde e-mailadres. Webshade haalt de actuele gegevens van de mailserver op. Kies **Vernieuwen** als het scherm al openstaat. Bij een conflict blijft je invoer zichtbaar zodat je die eerst kunt kopiëren.

## Maildiensten en contacten

Bij **Instellingen → Accounts** vind je twee nieuwe knoppen per e-mailadres.

- **Regels en afwezigheid** laat de maildienst nieuwe berichten verwerken, ook wanneer je computer uitstaat. De app ondersteunt Gmail, Microsoft en eigen mailservers met ManageSieve. De beschikbare acties verschillen per dienst.
- **Google Contacten** geeft je bij alle afzenders binnen hetzelfde profiel adressuggesties bij Aan, Cc en Bcc. Kies zelf of je ook namen, adressen en telefoonnummers wilt kunnen wijzigen.

Bekijk [de handleiding voor mailregels, automatische antwoorden en Google Contacten](MAILDIENSTEN.md) voor de vereiste rechten en een proef met een tweede e-mailadres.

## Standaardopmaak per account

**Kies een vaste opmaak voor je e-mails.** Ga naar **Instellingen → Opstellen** en kies **Alle accounts**. Stel het lettertype, de grootte en de tekstkleur apart in voor **Nieuwe berichten** en **Antwoorden en doorsturen**. Controleer het voorbeeld en kies **Opslaan**.

Wil je bijvoorbeeld alleen je zakelijke berichten in een ander lettertype schrijven? Kies je zakelijke account en geef **Nieuwe berichten** een eigen opmaak. Je antwoorden kunnen gewoon de algemene instellingen blijven volgen. [Standaardopmaak per account instellen](INSTALLATIE.md#standaardopmaak-per-account).

## Lettertypen van je apparaat

**Zoek een lettertype van je apparaat.** Selecteer een woord in je bericht, open de lettertypeknop links van de grootte en typ een deel van de naam. Kies bijvoorbeeld Aptos als dit op je computer staat. Met **Vet** of **Cursief** pas je de stijl aan.

De lokale Windows-versie zoekt ook naar lettertypen die alleen voor jouw Windows-account zijn geïnstalleerd. Op de Mac levert de app de lijst. Op een Chromebook hangt de lijst af van je installatie. De APK gebruikt de namen die Android beschikbaar stelt. Gebruik je de Linux-versie in Chrome? Met **Browserlettertypen laden** kun je, als de knop beschikbaar is, ook Chrome om lettertypen vragen. [Zo werkt de lijst per apparaat](INSTALLATIE.md#lettertypen-per-apparaat).

## Een e-mail opmaken

**Geef je e-mail kleur.** Selecteer bijvoorbeeld een datum, kies **18 pt** en maak de tekst blauw met de **A**. Gebruik de markeerstift voor een kleur achter de tekst. Je kunt ook eerst de opmaak kiezen en daarna typen.

Boven de berichttekst kies je uit lettergroottes in punten (pt). Op je telefoon vind je onder **Meer opmaak (⋯)** ook vet, cursief, onderstrepen, doorhalen, uitlijnen, lijsten, links en **Tekstopmaak wissen**.

Kies een van de zestien kleuren of gebruik **Andere kleur** voor een eigen tint. Bij **Meer contrast**, **Groot** of **Extra groot** kun je tijdens het schrijven wisselen tussen **Werkelijke opmaak** en **Leesweergave**. Zo controleer je de gekozen kleuren en groottes zonder je eigen leesinstellingen te veranderen. De mailapp van de ontvanger kan een ontbrekend lettertype vervangen.

**Aan**, **Cc**, **Bcc** en **Onderwerp** hebben elk een eigen rij. Kies **Cc / Bcc** om de extra adresvelden te openen. In een laag venster kun je door het formulier scrollen. [Lees hoe je een bericht opmaakt](INSTALLATIE.md#een-bericht-opmaken).

## Berichten selecteren op je telefoon

**Houd in de mobiele berichtenlijst een bericht ingedrukt.** Zodra het vinkje verschijnt, kun je loslaten. Tik op andere berichten om ze ook te selecteren. Tik nogmaals op een geselecteerd bericht om het vinkje weg te halen.

Met **Klaar** beëindig je de selectie. In de Android-app kan dat ook met de terugknop. Met een korte tik open je daarna weer een bericht. Op de desktop opent de rechtermuisknop het vertrouwde contextmenu.

## Synchronisatie per account

Open **Instellingen → Accounts** om de status en het tijdstip direct bij elk mailadres te zien. Klap **Synchronisatie** open voor de volgende controle, de voortgang per map en eventuele fouten. Je kunt één account pauzeren of hervatten. Onder de accountlijst staan de knoppen voor alle accounts tegelijk.

Met **Status vernieuwen** bekijk je de huidige stand. Met **Nu synchroniseren** haal je meteen mail op voor dat account. Standaard controleert de app periodiek op nieuwe mail. Kies bij **Nieuwe mail ophalen** desgewenst **Direct via IMAP IDLE + periodiek**. De periodieke controle blijft actief als de verbinding wegvalt.

Op Android staat **Inbox bijwerken als de app gesloten is** onder de accountlijst. Bij **Offline & verhuizen** kun je **Alleen lokaal werken** inschakelen en je profiel exporteren of importeren.

## To Do op de desktop

Klik op de desktop naast de maptitel op **To Do**, of kies **Instellingen → Weergave → Deelvensters → To Do**. De extra lijst staat standaard uit en verschijnt bij het inschakelen onder je gewone berichtenlijst.

**Sleep To Do aan de zes puntjes naast de titel.** Laat los boven of onder de berichtenlijst, of links of rechts van het leesvenster. Je kunt ook op de titel klikken of bij **Deelvensters** de positie kiezen. De app onthoudt de plek, het filter en de zichtbaarheid op dit apparaat.

- **Alles** toont berichten met een openstaand vlaggetje, een ster of beide. Met **Vlaggetjes** en **Sterren** bekijk je ze apart. Een bericht met beide markeringen staat één keer in de lijst.
- Alleen de inboxen van alle accounts tellen mee. Je ziet de accountnaam en accountkleur bij elk bericht. Bij gelijke namen verschijnt het accountadres.
- Klik op een regel om de mail te openen in het leesvenster. Bij antwoorden is het bijbehorende account geselecteerd. De map en filters van je gewone lijst blijven staan.
- De lijst gebruikt de lokaal gesynchroniseerde berichtkoppen, ook van ouder dan 30 dagen. De compacte lijst verschijnt bij een vensterbreedte vanaf 981 pixels.

## Handtekeningen per account

Open **Instellingen → Accounts** en kies **Handtekeningen** onder het gewenste e-mailadres. De editor selecteert meteen het bijbehorende account. Deze knop vind je ook in **Account bewerken** bij de accountkleur.

## Windows en de berichtenlijst

- **Windows** · Open Webshade Mail (MSI) vanuit Start of het bureaublad. Een pictogram bij de klok vervangt het opdrachtvenster. Dubbelklik erop om je mail opnieuw te openen. Rechtsklik en kies **Afsluiten** om ook het lokale mailprogramma te stoppen.
- **Opschonen** · Klik op de bezem links van het plusje. Bij een ingeklapte zijbalk staat de bezem naast de mapnaam. Op je telefoon vind je hem onder **Meer opties**.
- **Synchronisatie** · Na een onderbreking zie je hoeveel mappen nog niet volledig zijn gecontroleerd, met waar mogelijk de mapnaam en de foutcode. Probeer het opnieuw via **Instellingen → Accounts → Synchronisatie → Nu synchroniseren**. [Lees wat de rode melding betekent](PROFIEL-EN-OFFLINE.md#wat-betekent-de-rode-melding).

## Zachte meldingsgeluiden

Open op je telefoon **Meer opties (⋮) → Instellingen → Meldingen**. Kies bij **Meldingen** een geluid voor nieuwe mail en een ander voor afspraakherinneringen. Druk op **Luister** om een melodie te horen, ook als je meldingen nog uitstaan. De app bewaart je keuze op dit apparaat. Met **Mail testen** of **Agenda testen** stuur je een lokale testmelding. Er wordt geen e-mail verzonden.

- **Dauw** speelt één heldere noot boven een zacht akkoord.
- **Zijde** laat twee noten rustig omhoog gaan.
- **Luwte** daalt in drie stappen.
- **Linnen** speelt vier noten en eindigt iets lager.

Met **Stil** houd je de melding in beeld zonder een geluid te vragen. **Systeemgeluid** blijft de standaard. Een geluid kiezen zet meldingen niet automatisch aan. Je kunt het agendageluid ook wijzigen via **Agenda → Meer opties → Herinneringen**.

## Terug op Android

Met de Android-terugknop of een veeg vanaf de schermrand ga je vanuit een bericht terug naar de berichtenlijst. Heb je het bericht vanuit een zoekopdracht geopend, dan kom je eerst terug bij de resultaten. Met nog een keer Terug sluit je de zoekopdracht.

- Een geopend menu of venster sluit eerst. Bij een bevestigingsvraag annuleert Terug de actie.
- Heb je berichten geselecteerd, dan wist **Terug** de selectie. Je blijft in de berichtenlijst.
- Tijdens het schrijven bewaart de app je mail als concept. Als opslaan mislukt, blijft je tekst in beeld.
- Vanuit Agenda of Notities keer je terug naar Mail. Heb je een notitie of afspraak aangepast, dan vraagt de app eerst of je de wijzigingen wilt verlaten.
- In de berichtenlijst zonder open menu, zoekopdracht of selectie gaat Webshade Mail naar de achtergrond.

Android kan eerst het schermtoetsenbord sluiten. De terugactie werkt automatisch in de APK.

## Nieuwsbrieven op mobiele schermen

Brede HTML-berichten en nieuwsbrieven passen zich automatisch aan de breedte van het leesvenster aan. Tekst loopt door op de volgende regel en grote afbeeldingen schalen mee. Als een brede tabel daarna nog niet past, zet de app de zichtbare cellen onder elkaar.

Dit werkt in de originele en de leesbare weergave. Bij het draaien van je telefoon of het wijzigen van de paneelbreedte berekent de app de beschikbare ruimte opnieuw. De ingestelde lettergrootte en de keuze voor externe afbeeldingen blijven behouden. De app wijzigt alleen de weergave van de mail.

## Weeknummers

Open **Agenda → Meer opties (⋯)** en vink **Weeknummers tonen** aan. In de maandweergave komt links van maandag een kolom **Wk**. Bij Dag, Week en Werkweek staat het weeknummer bij de datum. In de Lijst staat het bij elke dag met afspraken.

De keuze staat standaard uit en geldt voor alle agenda’s in je lokale profiel. Je kunt de weeknummers in hetzelfde menu weer uitzetten. Je afspraken, herinneringen en Google-agenda’s blijven ongewijzigd.

## Achtergrond en herinneringen

**Kies een achtergrond.** Ga naar **Instellingen → Weergave → Thema**. Probeer Zijde, Hoogtelijnen, Cirkelspel of Vouwlijnen en stel de intensiteit in. Standaard zie je Zijde op 85%. Pastel en Effen zijn ook beschikbaar. De tekeningen werken offline, in de lichte en de donkere weergave.

**Kies wanneer je een herinnering krijgt.** Ga naar **Agenda → Meer opties (⋯) → Herinneringen**. Zet **Afspraakherinneringen** aan en kies de standaardtijd voor dit apparaat. Open een afspraak om onder **Herinnering** een eigen tijd te kiezen of de herinnering uit te zetten.
