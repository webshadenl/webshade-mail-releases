# Mailregels, afwezigheid en Google Contacten

Open **Instellingen → Accounts** en zoek het juiste e-mailadres. Onder dat adres staan **Regels en afwezigheid** en **Google Contacten**. Voor beide functies kies je zelf of je verbinding maakt. Bij het installeren of openen van Webshade Mail worden geen regels ingesteld en geen contacten naar een andere dienst gestuurd.

## Wat blijft werken als de computer uitstaat?

Na opslaan en activeren voert de maildienst de regels en automatische antwoorden uit bij nieuwe berichten. Daarvoor is geen achtergrondproces op je computer of telefoon nodig. De ophaalfrequentie van Webshade Mail heeft er geen invloed op. Voor het ophalen en wijzigen van deze instellingen heb je wel internet nodig. De app zet geen mislukte wijzigingen in een wachtrij.

| Dienst | Wat kan een regel doen? | Afwezigheid |
| --- | --- | --- |
| Gmail en Google Workspace | Archiveren, als gelezen markeren of een ster geven | Onderwerp, bericht, periode en optioneel alleen voor Google-contacten of de eigen Workspace-organisatie |
| Microsoft 365 en Outlook.com | Als gelezen markeren of hoge prioriteit geven | Doorlopend of ingepland, met afzonderlijke berichten binnen en buiten de organisatie |
| IMAP met ManageSieve | Verplaatsen naar een bestaande map als de server `fileinto` ondersteunt | Bericht via `vacation`. Voor een periode zijn ook `date` en `relational` nodig |

### Een afwezigheidsmelding instellen

1. Kies **Regels en afwezigheid** bij je e-mailadres. Controleer de geselecteerde maildienst.
2. Meld je zo nodig aan met hetzelfde e-mailadres als het mailaccount. Kies bij een bestaande koppeling **Instellingen ophalen**. Bij eigen hosting kies je **Server controleren**.
3. Vink **Automatisch antwoorden** aan en schrijf je tekst. De aanduiding **Op de server** geeft de laatst opgehaalde stand weer. Die wijzigt pas na opslaan en opnieuw ophalen.
4. Vul indien gewenst een begin- en eindtijd in. De tijden volgen de tijdzone van je apparaat. Als je tot en met zondag afwezig bent, kies dan bijvoorbeeld maandag 00.00 uur als eindtijd. Microsoft verlangt voor een nieuwe planning twee tijden in de toekomst. Laat beide velden leeg voor doorlopende antwoorden.
5. Kies bij Microsoft ook wie buiten de organisatie een antwoord krijgt. Wil je dat iedereen een bericht ontvangt, kies dan **Iedereen buiten de organisatie** en vul ook die tekst in. Controleer deze instelling ook bij een persoonlijk Outlook.com-account.
6. Kies **Melding opslaan** en bevestig het e-mailadres. Controleer na het opslaan of de melding op de server aanstaat of ingepland is. Met **Vernieuwen** lees je de actuele instellingen terug.

Voorbeeld van een korte tekst die ook geschikt is voor externe afzenders

> Bedankt voor je bericht. Vanaf maandag lees ik mijn mail weer. Voor dringende vragen kun je terecht bij mijn collega via kantoor@voorbeeld.nl.

Je kunt de melding eerder beëindigen door **Automatisch antwoorden** uit te zetten en opnieuw op te slaan. Alleen uitzetten behoudt de bestaande tekst. Bij het aanpassen van een bericht met HTML-opmaak vraagt Webshade Mail eerst toestemming om deze opmaak te vervangen door gewone tekst.

### Een regel maken

Vul een afzender, een deel van het onderwerp of beide in. Bij twee ingevulde voorwaarden moet het bericht aan beide voldoen. Kies de actie, kies **Regel toevoegen** en controleer de bevestiging. De regel is bedoeld voor nieuwe berichten. De bestaande inhoud van je inbox blijft staan.

Bijvoorbeeld, vul bij een nieuwsbrief het afzenderadres in en kies op je eigen mailserver de map **Nieuwsbrieven**. Maak de map zo nodig eerst aan en vernieuw de instellingen. De eerste passende Webshade-regel op een Sieve-server bepaalt de doelmap. Bij Gmail kun je in plaats daarvan archiveren. Bij Microsoft kun je belangrijke mail een hoge prioriteit geven.

### Op een ander apparaat verder werken

Open hetzelfde account in Webshade Mail 0.6.86. Geef zo nodig per apparaat toestemming voor Google of Microsoft. Kies **Vernieuwen** als het scherm al openstaat. Als de servergegevens intussen zijn gewijzigd, kopieer dan eerst je eigen invoer, vernieuw en pas je wijziging opnieuw toe.

Bij Gmail kun je ook eenvoudige ondersteunde filters uit Gmail zelf beheren. Bij bewerken maakt de app eerst het nieuwe filter aan. Controleer bij een fout of beide filters er nog staan. Bij Microsoft kun je eenvoudige Webshade-regels beheren. Andere regels kunnen alleen ter informatie zichtbaar zijn.

### Controleren zonder pc

Sluit Webshade Mail op alle apparaten. Stuur vanaf een tweede adres dat onder de gekozen voorwaarden valt een nieuw bericht naar de ingestelde mailbox. Controleer in de webmail of de regel is toegepast en kijk op het tweede adres of het automatische antwoord aankomt. Gebruik voor een volgende proef zo nodig een ander afzenderadres. De maildienst kan herhaalde antwoorden aan dezelfde afzender beperken. Spam, mailinglijsten en automatische meldingen krijgen mogelijk geen antwoord.

**Let op bij ontkoppelen.** Als je een koppeling of account lokaal verwijdert, blijven de serverinstellingen actief. Schakel ongewenste automatische antwoorden en regels dus eerst uit. Voorkom dubbele antwoorden als je eerder ook in het hostingpaneel een autoresponder hebt aangezet.

## Google Contacten gebruiken

1. Kies **Google Contacten** bij het gewenste afzenderadres. Je mag hier een ander Google-account voor gebruiken. Zo kun je je Google-adresboek vanuit een eigen IMAP-mailbox gebruiken.
2. Kies **Alleen lezen** voor zoeken en adressuggesties. Met **Lezen en beheren** kun je daarnaast contacten toevoegen en wijzigen. Je kunt later **Beheer inschakelen** kiezen.
3. Geef Google toestemming. De app haalt je contacten op en bewaart de gegevens in het versleutelde appprofiel. Controleer het getoonde Google-adres en de datum van de laatste synchronisatie.
4. Zoek op naam, e-mailadres of telefoonnummer. Kies een e-mailadres om vanaf de geselecteerde mailbox een bericht te schrijven. Ook bij **Aan**, **Cc** en **Bcc** kun je een deel van de naam of het adres typen.
5. Met **Nieuw contact** of het potlood wijzig je de naam, het primaire e-mailadres en het primaire telefoonnummer bij Google. Extra adressen en nummers blijven staan. Gebruik het pictogram **Contacten synchroniseren** om wijzigingen uit andere apps op te halen.

De synchronisatie is handmatig. Offline kun je de laatst opgehaalde contacten doorzoeken. Webshade Mail verwijdert geen contacten bij Google. Als een contact intussen bij Google is gewijzigd, vernieuw dan het adresboek en open de contactkaart opnieuw. Bij **Ontkoppelen** verwijdert Webshade de lokale kopie van het adresboek. Recente geadresseerden uit verzonden mail kunnen nog steeds als suggestie verschijnen.

Per account is er ruimte voor maximaal 25.000 contacten en 12 MiB aan adresboekgegevens. Bij een onderbroken of te grote synchronisatie blijft de laatste volledige kopie beschikbaar.

## Eenmalige inrichting per dienst

### Google

Gebruik op de desktop de client uit **Agenda → Google Agenda → Google-koppeling instellen**. Je hoeft geen agenda te koppelen. Voor de APK gebruikt Webshade Mail de Android-client van het project. Zie [Google-client en omleidingsadres instellen](GOOGLE-AGENDA.md). Een Gmail-appwachtwoord geeft geen toegang tot deze instellingen.

Schakel in het [Google Cloud-project](https://console.cloud.google.com/apis/library) de gewenste API in. De aanmelding controleert ook het e-mailadres. Iedere functie vraagt afzonderlijk toestemming.

| Functie | API | OAuth-toegang naast de identiteit |
| --- | --- | --- |
| Contacten raadplegen | People API | `https://www.googleapis.com/auth/contacts.readonly` |
| Contacten toevoegen en wijzigen | People API | `https://www.googleapis.com/auth/contacts` |
| Gmail-filters en automatische antwoorden | Gmail API | `https://www.googleapis.com/auth/gmail.settings.basic` |

Controleer of de app toegang heeft tot de gevraagde rechten en of je account tijdens de testfase als testgebruiker is toegelaten. Google kan voor publicatie verificatie vereisen. Zie [de Google-autorisatieniveaus](https://developers.google.com/workspace/gmail/api/auth/scopes), [Gmail-vakantiebericht](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings/updateVacation), [Gmail-filters](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.filters/create) en [Google People API](https://developers.google.com/people/api/rest/v1/people.connections/list).

### Microsoft

Gebruik een geregistreerde openbare client in Microsoft Entra die aanmelden via apparaatcode ondersteunt. De organisatie moet de gedelegeerde toestemmingen **User.Read** en **MailboxSettings.ReadWrite** toelaten. Webshade vraagt ook **offline_access** om de toegang te kunnen vernieuwen. De koppeling voor Teams staat hier los van. Het mailaccount moet al in Webshade Mail staan.

Vul de toepassings-id in. **common** ondersteunt persoonlijke en zakelijke accounts als de registratie beide typen toestaat. Gebruik desgewenst **consumers**, **organizations** of de eigen tenant-id. Kies **Aanmelden bij Microsoft** en volg de stappen in de browser. Voer uitsluitend de code in die je zelf in Webshade Mail hebt aangevraagd. Kies het account van de mailbox die je wilt beheren.

Zie [Microsoft Graph voor automatische antwoorden](https://learn.microsoft.com/graph/api/user-update-mailboxsettings?view=graph-rest-1.0) en [inboxregels](https://learn.microsoft.com/graph/api/mailfolder-post-messagerules?view=graph-rest-1.0).

### DirectAdmin, Plesk en andere IMAP-hosting

Het hostingpaneel bepaalt op zichzelf niet of de koppeling werkt. Vraag de beheerder of **ManageSieve op de IMAP-host via poort 4190** beschikbaar is met STARTTLS, een geldig certificaat en SASL PLAIN binnen die beveiligde verbinding. Webshade gebruikt de bestaande mailboxlogin. Er wordt geen wachtwoord voor het beheer van de server gevraagd. Alleen IMAP en SMTP zijn onvoldoende.

Webshade controleert welke functies beschikbaar zijn en laat het script door de server controleren voordat het wordt geactiveerd. Als er al een ander script actief is, beheer dat dan via het bestaande programma, bijvoorbeeld Roundcube. Webshade vervangt het niet. Webshade leest actieve Webshade-scripts uit 0.6.85 ook op een nieuw apparaat. Uitgeschakelde antwoorden die alleen lokaal in 0.6.85 stonden, zijn daar niet beschikbaar.

Een geslaagde controle bevestigt de toegang tot de instellingen. De beheerder moet ook zorgen dat de bezorgdienst de Sieve-regels uitvoert. Doe daarom de proef met een tweede adres. Zie [Dovecot ManageSieve](https://doc.dovecot.org/main/core/config/sieve/managesieve.html).
