## Webshade Mail 0.6.85

Ga naar **Instellingen → Accounts** en kies bij het afzenderadres **Regels en afwezigheid** of **Google Contacten**. Voor het koppelen en wijzigen heb je internet nodig. Er worden geen regels of automatische antwoorden geactiveerd als je alleen de update installeert.

### Regels en afwezigheid

De mailserver verwerkt nieuwe berichten, ook als je computer en telefoon uitstaan. Kies de maildienst, koppel je account of controleer de server en haal de instellingen op. Sla de gewenste wijziging op en controleer de teruggelezen status. Test met een nieuw bericht vanaf een ander adres.

- **Gmail en Google Workspace** ondersteunen filters op afzender of onderwerp. Kies archiveren, als gelezen markeren of een ster toevoegen. Voor de afwezigheidsmelding kun je het doelpubliek en een periode kiezen. De Gmail API en toestemming voor Gmail-instellingen zijn nodig.
- **Microsoft 365 en Outlook.com** bieden regels voor gelezen markeren of hoge prioriteit. Je kunt verschillende antwoorden binnen en buiten de organisatie instellen. Gebruik een openbare Microsoft-client die apparaataanmelding ondersteunt met de gedelegeerde rechten User.Read en MailboxSettings.ReadWrite.
- **Eigen hosting** kan via ManageSieve op de IMAP-server met STARTTLS op poort 4190 berichten naar een bestaande map verplaatsen en automatisch antwoorden. De beschikbare opties hangen van de server af. De server moet Sieve bij bezorging uitvoeren. Een bestaand actief script van bijvoorbeeld Roundcube wordt niet vervangen.

Bij Google en Microsoft beheer je vanuit Webshade alleen de regels die je met dit profiel hebt toegevoegd. Ontkoppelen zet regels en automatische antwoorden niet uit. Zet ze zo nodig eerst uit voordat je het lokale profiel of account verwijdert.

### Google Contacten

Kies **Alleen lezen** of **Lezen en beheren**. Haal de contacten op, zoek op naam, adres of telefoonnummer en stel een bericht op vanuit het adresboek. Ook de velden Aan, Cc en Bcc gebruiken de lokale kopie. Met beheer kun je contacten bij Google toevoegen en de naam en het primaire e-mailadres of telefoonnummer wijzigen. Gebruik **Vernieuwen** om externe wijzigingen op te halen. De People API moet aanstaan in het Google Cloud-project. Contacten en Gmail-instellingen vragen apart toestemming.

> [!WARNING]
> **Windows x64** · De MSI en de systeemvakapp hebben geen digitale uitgevershandtekening van Webshade. Windows kan ‘Onbekende uitgever’ melden. Laat Defender ingeschakeld. Stop bij een virusmelding en laat het bestand in quarantaine. Sluit Webshade Mail bij een handmatige upgrade eerst af via het pictogram bij de klok.

De [afzonderlijke Mac-testversie voor Intel en Apple Silicon](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.85-macos-preview.1) is lokaal ondertekend en niet door Apple genotariseerd.

[Installatiebestanden](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.85) · [Koppelingen instellen](https://github.com/webshadenl/webshade-mail-releases/blob/main/MAILDIENSTEN.md) · [Testresultaten](https://github.com/webshadenl/webshade-mail-releases/blob/main/TESTSTATUS-0.6.85.md)
