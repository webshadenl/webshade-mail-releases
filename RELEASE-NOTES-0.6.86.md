# Webshade Mail 0.6.86

## Dezelfde regels en afwezigheidsmelding op al je apparaten

Werk Webshade Mail bij op je telefoon en je Chromebook of computer. Open **Instellingen → Accounts → Regels en afwezigheid** bij hetzelfde e-mailadres. Webshade haalt de instellingen op bij de mailserver. Het tijdstip naast **Vernieuwen** geeft aan wanneer dat voor het laatst is gebeurd. Je hoeft geen profiel over te zetten.

- **DirectAdmin met ManageSieve** — Een actief Webshade-script uit 0.6.85 wordt herkend. Je kunt regels bewerken zonder de volgorde te veranderen. Als je in 0.6.86 de afwezigheidsmelding uitzet, blijft de tekst op de server beschikbaar. Een uitgeschakelde tekst die in 0.6.85 alleen lokaal stond, is op andere apparaten niet beschikbaar. Een actief script van bijvoorbeeld Roundcube of een onbekende aanpassing blijft ongemoeid.
- **Gmail en Google Workspace** — Na toestemming op elk apparaat kun je eenvoudige ondersteunde filters beheren, ook als je ze in Gmail hebt gemaakt. Bij bewerken maakt Webshade eerst het nieuwe filter aan en verwijdert daarna het oude. Beide kunnen even actief zijn. Controleer bij een fout via **Vernieuwen** of beide filters er nog staan.
- **Microsoft 365 en Outlook.com** — Na koppeling op elk apparaat kun je ondersteunde Webshade-regels bewerken en verwijderen. Andere of complexere regels zie je alleen ter informatie.

**Samenwerken tussen apparaten.** Sla wijzigingen op één apparaat op en kies op het andere **Vernieuwen** als het scherm al openstaat. Bij een gedetecteerde wijziging vraagt Webshade je om de nieuwe servergegevens op te halen. Kopieer eventuele eigen invoer voordat je die vervangt. Bewerk dezelfde instelling bij voorkeur op één apparaat tegelijk.

De mailserver verwerkt nieuwe berichten ook als je apparaten uitstaan. Test een regel met een bericht vanaf een ander adres. Een los ingestelde autoresponder in het DirectAdmin-paneel valt buiten ManageSieve.

[Handleiding](https://github.com/webshadenl/webshade-mail-releases/blob/main/MAILDIENSTEN.md) · [Testresultaten](https://github.com/webshadenl/webshade-mail-releases/blob/main/TESTSTATUS-0.6.86.md)

## Installeren

- **Android** — Gebruik de ondertekende APK. Installeer deze over de bestaande app.
- **ChromeOS en Linux** — Voor de Linux-omgeving gebruik je de ChromeOS-zip. Gebruik je de Android-app op je Chromebook, werk dan die app bij.
- **Windows x64** — Gebruik de MSI. Deze is niet digitaal ondertekend. Windows kan een onbekende uitgever melden. Controleer de SHA-256 en de herkomst van het bestand.
- **Mac** — [Aparte testversie voor Apple Silicon en Intel](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.86-macos-preview.1). Deze is niet door Apple genotariseerd.
