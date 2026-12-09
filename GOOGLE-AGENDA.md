# Google Agenda koppelen — Webshade Mail 0.6.7

Webshade Mail kan Google-agenda’s aan een afzonderlijk mailaccount koppelen. Je kiest welke agenda’s zichtbaar zijn. Afspraken worden lokaal bewaard, zodat de opgehaalde perioden ook zonder internet kunnen worden bekeken. Voor ophalen, toevoegen, wijzigen en verwijderen bij Google is internet nodig.

## Eenmalige inrichting en dagelijks gebruik

De beheerder moet Webshade Mail eerst als OAuth-app in een Google Cloud-project registreren en de Google Calendar API inschakelen. De download bevat geen vooraf geregistreerde Google-clientgegevens. Zonder deze inrichting kan de Google-aanmelding niet worden voltooid. Een Gmail-appwachtwoord geeft geen toegang tot Google Agenda.

Na de inrichting gebruikt iemand de knop **Agenda → Google Agenda → Aanmelden bij Google**. De persoon kiest bij Google een account, geeft toestemming en kiest vervolgens de agenda’s die Webshade Mail moet tonen. Een Google Cloud-project hoeft niet voor iedere gebruiker opnieuw te worden gemaakt; dezelfde ingerichte app kan voor de toegelaten gebruikers worden gebruikt.

De online webdemo gebruikt voorbeeldgegevens. Echt koppelen gebeurt in de geïnstalleerde app of in een eigen installatie met de lokale backend.

## 1. Google Cloud-project voorbereiden

1. Open [Google Cloud Console](https://console.cloud.google.com/) en selecteer of maak het project voor Webshade Mail.
2. Open **APIs en services → Bibliotheek**, zoek **Google Calendar API** en schakel deze API in.
3. Open **Google Auth Platform** en configureer de appnaam, het supportadres en de contactgegevens. Gebruik bijvoorbeeld **Webshade Mail** als naam.
4. Kies bij **Audience / Doelgroep** de toepasselijke doelgroep. Voor gewone Gmail-accounts is een externe doelgroep nodig. Gebruik tijdens het testen de teststatus en voeg de Google-accounts van de testers toe bij de testgebruikers.
5. Voeg bij **Data Access / Gegevenstoegang** deze scopes toe:

   - `https://www.googleapis.com/auth/calendar.calendarlist.readonly`
   - `https://www.googleapis.com/auth/calendar.events`

De eerste toestemming leest de agendalijst; de tweede leest en bewerkt afspraken in agenda’s waarvoor de gebruiker rechten heeft. Webshade Mail vraagt geen recht om Google-agenda’s zelf te verwijderen. De selectie in Webshade Mail bepaalt welke agenda’s worden opgehaald en getoond; de door Google verleende OAuth-toestemming geldt op accountniveau.

Voor verspreiding buiten de toegelaten testgebruikers moeten de appstatus en eventuele verificatie bij Google worden afgerond. Google bepaalt welke controles nodig zijn. Tijdens de testfase kan Google opnieuw om aanmelden vragen; een werkende testaanmelding betekent nog niet dat de app voor iedere Google-gebruiker is vrijgegeven.

## 2. Android en Chromebook met de APK

De zelfstandige APK gebruikt Google Play-services voor de toestemming. Er wordt geen Google-wachtwoord in Webshade Mail ingevoerd en de aanmelding vindt niet in het ingebouwde mailscherm plaats.

Maak in hetzelfde Google Cloud-project bij **Clients → Client maken** een client van het type **Android**:

| Instelling | Waarde voor de ondertekende Webshade Mail-release |
| --- | --- |
| Pakketnaam | `nl.webshade.mail` |
| SHA-1 | `16:D0:4B:66:35:3E:2D:33:AF:57:8A:3E:EE:65:F0:FF:20:AF:B5:2D` |

Deze SHA-1 hoort bij het blijvende releasecertificaat. Controleer de waarden ook op het apparaat onder **Agenda → Google Agenda → Google-koppeling op Android**. Een zelfgebouwde of anders ondertekende APK heeft een ander certificaat en vereist een bijpassende registratie.

De directe Android-koppeling heeft geen webclient-ID of clientgeheim in de app nodig. Google herkent de Android-client aan pakketnaam en ondertekeningscertificaat. Google Play-services moet beschikbaar en bijgewerkt zijn. Op een Chromebook wordt hiervoor de Android-versie van de app gebruikt.

Open daarna **Aanmelden bij Google**, kies een Google-account en geef toestemming. Kies de gewenste agenda’s. Als Google later opnieuw toestemming moet bevestigen, gebruik je **Opnieuw aanmelden bij Google**. De eerder opgehaalde afspraken blijven lokaal beschikbaar terwijl de koppeling moet worden vernieuwd.

## 3. Windows en de Linux-versie

Maak bij **Google Auth Platform → Clients** een OAuth-client van het type **Desktop-app**. Bewaar het client-ID en het bijbehorende clientgeheim.

1. Open Webshade Mail en kies het mailaccount waarbij je de agenda wilt gebruiken.
2. Open **Agenda → Google Agenda → Google-koppeling instellen**.
3. Kies **Desktop-app (Windows / Linux)**.
4. Vul het client-ID en clientgeheim in en kies **Koppelinstellingen opslaan**.
5. Kies **Aanmelden bij Google** en daarna **Verder naar Google**.
6. Rond de toestemming af in de gewone browser. Het browservenster meldt wanneer de koppeling is voltooid. Ga terug naar Webshade Mail.
7. Kies de agenda’s en sla de agendakeuze op.

De desktopversie ontvangt het antwoord op een lokaal loopbackadres. De poort kan per installatie verschillen. Gebruik daarom voor de gewone lokale Windows- en Linux-app het clienttype **Desktop-app**. Neem clientgegevens niet op in openbare documenten, broncode of screenshots. Webshade Mail bewaart de ingevoerde gegevens in het versleutelde lokale profiel.

Bij een bestaande configuratie mag het veld voor het clientgeheim leeg blijven om het bewaarde geheim te behouden, zolang het client-ID gelijk blijft.

## 4. Eigen serverinstallatie via HTTPS

Een eigen serverinstallatie gebruikt een OAuth-client van het type **Webapplicatie**. Registreer bij Google exact de omleidings-URI die Webshade Mail toont onder **Google-koppeling instellen**. Deze eindigt op:

```text
/api/oauth/calendar/callback
```

Vul in Webshade Mail het client-ID en clientgeheim van die webclient in. Het adres moet horen bij de eigen installatie; gebruik niet het adres van de online webdemo. De Android-APK gebruikt de native methode uit stap 2.

## Synchronisatie en offline gebruik

**Nu synchroniseren** haalt de gekozen periode van de geselecteerde agenda’s op. Bij het openen van een agendaperiode kan de app online een ontbrekende of verouderde lokale kopie op de achtergrond bijwerken. Alleen perioden die werkelijk zijn opgehaald, kunnen offline worden getoond. Afspraken uit eerder opgehaalde perioden blijven bewaard binnen de opslaggrenzen.

De app toont wanneer de gegevens voor de gekozen periode voor het laatst zijn gesynchroniseerd. Een andere maand synchroniseren maakt een oude lokale maand niet automatisch actueel. Een onvolledige of oude kopie kan geen definitieve beschikbaarheidscontrole geven. Open de betreffende periode en synchroniseer voordat je op een conflictvrije planning vertrouwt.

Nieuwe Google-afspraken en wijzigingen worden meteen online uitgevoerd. Er is in 0.6.7 geen wachtrij voor offline wijzigingen aan Google-afspraken. Je kunt offline wel een afspraak in de **Lokale agenda** opslaan.

Een wijziging aan een herhalende Google-afspraak geldt alleen voor de geopende afzonderlijke afspraak. Bewerk de volledige herhalingsregel in Google Agenda. Agenda’s waarvoor je alleen leesrechten hebt, blijven hier ook alleen leesbaar.

## Import, ontkoppelen en verhuizen

Een `.ics`-import, ook vanuit een mailbijlage, gaat in 0.6.7 naar de **Lokale agenda van het gekozen mailaccount**. Hij wordt niet automatisch naar Google gekopieerd. In het formulier voor een nieuwe afspraak kun je wel een geselecteerde, schrijfbare Google-agenda kiezen.

**Ontkoppelen** verwijdert de Google-koppeling en de lokale Google-kopie voor dit mailaccount. De afspraken bij Google blijven bestaan. Je kunt de verleende Google-toestemming daarnaast beheren via [de verbindingen van je Google-account](https://myaccount.google.com/connections).

Een volledige profielbackup bevat de lokale agenda’s, Google-configuratie en lokale Google-kopieën. De backup is versleuteld. Na verhuizen kan opnieuw aanmelden bij Google nodig zijn, vooral op Android. Een losse ICS-export bevat afspraken en is geen versleutelde profielbackup.

## Als koppelen niet lukt

- **App niet geregistreerd / developer error:** controleer de Android-pakketnaam en SHA-1, het juiste project en de ingeschakelde Calendar API.
- **App in testmodus / toegang geweigerd:** voeg het gekozen Google-account als testgebruiker toe en controleer eventuele organisatiebeperkingen.
- **Redirect mismatch:** controleer of desktop versus webapplicatie correct is gekozen. Gebruik bij een webclient exact de getoonde omleidings-URI.
- **Onvoldoende toestemming:** geef toestemming voor zowel de agendalijst als de afspraken, en controleer of je schrijfrechten hebt op de betreffende agenda.
- **Koppeling verlopen:** kies opnieuw aanmelden. Je lokale agenda en eerder bewaarde Google-kopie blijven beschikbaar.
- **Afspraak ondertussen gewijzigd:** synchroniseer en open de afspraak opnieuw. Webshade Mail overschrijft een nieuwere Google-versie niet stilzwijgend.

## Technische bronnen

- [Google OAuth voor desktop-apps en beperkingen voor Android-loopback](https://developers.google.com/identity/protocols/oauth2/native-app)
- [Google AuthorizationClient voor Android](https://developers.google.com/android/reference/com/google/android/gms/auth/api/identity/AuthorizationClient)
- [Android-client registreren met pakketnaam en SHA-1](https://codelabs.developers.google.com/sign-in-with-google-android)
- [Calendar API, Google Auth Platform en clients voorbereiden](https://developers.google.com/workspace/calendar/api/quickstart/js)
- [Google Calendar events.list en paginering](https://developers.google.com/workspace/calendar/api/v3/reference/events/list)
