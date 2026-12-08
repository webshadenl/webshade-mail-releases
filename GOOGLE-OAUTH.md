# Gmail aanmelden via Google

Webshade Mail kan Google OAuth gebruiken voor Gmail. De gebruiker meldt zich bij Google aan en geeft toestemming; het gewone Google-wachtwoord wordt niet in de app ingevoerd. Voor deze lokale versie configureer je een eigen OAuth-client. Rond eerst de [lokale installatie](INSTALLATIE.md) af op `http://localhost:3000`. Dezelfde aanpak kan optioneel op een eigen HTTPS-server worden gebruikt.

## 1. Kies het juiste Google-project

Maak een project in de [Google Cloud Console](https://console.cloud.google.com/) en configureer de Google Auth Platform-instellingen. Kies de doelgroep die bij je gebruik past:

| Gebruik | Geschikte instelling en aandachtspunt |
| --- | --- |
| Alleen één eigen Google-account | **Personal** kan geschikt zijn. Dit is gebonden aan het Google-account dat de app aanmaakt en kan later niet naar External/Internal worden omgezet. Andere Gmail-accounts kunnen deze OAuth-client niet gebruiken. |
| Meerdere afzonderlijke Google-accounts tijdens ontwikkeling | **External / Testing**, met elk te koppelen account expliciet als testgebruiker. Voor deze Gmail-toegang verlopen testautorisaties en refresh tokens na zeven dagen. |
| Accounts binnen één Google Workspace-organisatie | **Internal**, als jouw organisatie/project hiervoor in aanmerking komt. De Workspace-beheerder kan aanvullende beperkingen instellen. |
| Duurzaam gebruik met meerdere Google-accounts of verspreiding naar anderen | Beoordeel **External / In production** en de geldende verificatievoorwaarden. Een productie-instelling alleen betekent niet dat Google de app heeft geverifieerd. |

Google beschrijft de verschillen, de beperkingen van Personal en de zeven dagen in [Manage App Audience](https://support.google.com/cloud/answer/15549945). Deze versie is een eigen installatie, geen vooraf door Google geverifieerde openbare maildienst.

## 2. OAuth-client en toestemming

1. Stel appnaam, ondersteuningsadres en contactgegevens in. Gebruik bijvoorbeeld **Webshade Mail** als naam.
2. Schakel de **Gmail API** in voor het project. De app gebruikt die om na de toestemming het gekoppelde Gmail-adres vast te stellen.
3. Configureer de benodigde Gmail-toegang. Voor IMAP en SMTP met OAuth is de scope `https://mail.google.com/` vereist. Deze toestemming is breed; Google kan haar op het toestemmingsscherm als toegang tot lezen, schrijven, versturen en verwijderen beschrijven. De huidige app biedt zelf geen permanente wisactie. Zie [Google: OAuth voor IMAP en SMTP](https://developers.google.com/workspace/gmail/imap/xoauth2-protocol).
4. Maak een OAuth-client van het type **Web application**. De OAuth-callback wordt door het serverdeel afgehandeld, ook wanneer je de interface als ChromeOS-app installeert.
5. Voeg als toegestane redirect-URI het exacte adres van je installatie toe, bijvoorbeeld:

```text
http://localhost:3000/api/oauth/gmail/callback
```

Protocol, domein, poort en pad moeten exact overeenkomen. Bij de lokale installatie is dit het localhost-adres; bij een optionele serverinstallatie gebruik je het eigen HTTPS-adres. Het clientsecret blijft in het lokale programmaonderdeel en wordt niet naar de browser gestuurd.

## 3. Het lokale profiel configureren en koppelen

Sluit de lokale app volledig af via **Instellingen → Offline & verhuizen → Lokale app afsluiten**. Zet de gegenereerde waarden in je eigen `.env`:

```dotenv
GOOGLE_CLIENT_ID=jouw-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=jouw-clientsecret
PUBLIC_ORIGIN=http://localhost:3000
```

Bewaar de Google-configuratie vervolgens expliciet in het actieve profiel:

```bash
npm run configure-google
npm start
```

Op Windows kun je `npm.cmd` gebruiken. De configuratieopdracht toont geen sleutels. De gegevens gaan daarna mee in de beveiligde profiel-export. Bij import krijgen de Google-instellingen uit dat profiel voorrang op een oude `.env`, zodat bestaande koppelingen bij de juiste OAuth-client blijven horen. Alleen `.env` wijzigen is bij een reeds bestaand profiel daarom niet genoeg.

Open Webshade Mail, log in met je appwachtwoord en kies bij Gmail **Aanmelden met Google**. Selecteer bewust het Gmail-account dat je wilt koppelen en geef toestemming. Herhaal dit voor een volgend Google-account als de gekozen OAuth-doelgroep dat toestaat.

De app vraagt offline toegang zodat zij een verlopen toegangstoken kan vernieuwen, en vraagt toestemming bij het koppelen. Tokens worden in het versleutelde gegevensbestand in je lokale profiel bewaard. Google-toestemming kan desondanks vervallen, bijvoorbeeld na intrekken van toegang of bepaalde accountwijzigingen. Koppel het account dan opnieuw. De [OAuth-documentatie van Google](https://developers.google.com/identity/protocols/oauth2) beschrijft tokenverval en de beperkingen van External/Testing.

## 4. Controle bij ingebruikname

Na koppelen moet het juiste Gmail-adres als afzonderlijk account zichtbaar zijn. Controleer of de inbox opent, of antwoorden het juiste afzenderadres gebruiken, en of de gewenste handtekening wordt ingevoegd. Verstuur vervolgens zelf één testbericht naar een adres dat je beheert en controleer ontvangen, beantwoorden en Verzonden. De ontwikkeling van deze versie heeft geen proefverzending vanuit jouw Gmail-account uitgevoerd.

Veelvoorkomende oorzaken van een mislukte Google-aanmelding:

- **Redirect URI mismatch:** het callbackadres verschilt van de Google-configuratie of `PUBLIC_ORIGIN`.
- **Toegang geweigerd in Testing:** het Gmail-adres staat niet bij de testgebruikers.
- **Client user mismatch:** een Personal-project wordt gebruikt met een ander Google-account dan de maker.
- **Aanmelding werkt na zeven dagen niet meer:** de app staat op External/Testing. Opnieuw koppelen is dan een tijdelijke ontwikkeloplossing.
- **Organisatie blokkeert de koppeling:** de Google Workspace-beheerder moet de gekozen app/scopes beoordelen.

Voor openbare verspreiding is een afzonderlijke beoordeling nodig van Google's voorwaarden voor beperkte Gmail-scopes en mogelijke verificatie of security assessment. Zie [Google: OAuth-productiebeleid](https://developers.google.com/identity/protocols/oauth2/production-readiness/policy-compliance). Alleen het bezit van een client-ID maakt deze eerste versie niet geschikt als openbare maildienst.
