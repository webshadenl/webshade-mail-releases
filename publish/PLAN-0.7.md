# Route naar Webshade Mail 0.7.0

Doel: een stabiele, consistente dagelijkse mail- en agenda-app. Versie 0.7.0 is geen 1.0; grote nieuwe functies hoeven niet vóór 0.7.

1. 0.6.132: agendamenu en passende werkuren; regressietest op mobiel, desktop, thema’s, meerdere agenda’s en offline.
2. 0.6.133: synchronisatie en herstel. IMAP IDLE per account met intervalvangnet, geen dubbele meldingen, Google Agenda met wachttijd en back-off, herstel na het wisselen van netwerk en slaapstand.
3. 0.6.134: snelheid. Met acht accounts en minstens 30.000 berichtkoppen meten op een Chromebook en Android, openings- en zoekprestaties verbeteren, geheugenverbruik en oude mail buiten de bewaartermijn controleren.
4. 0.6.135: instellingen en koppelingen. Een consistente instellingenstructuur, wizards voor koppelingen, import/export met beveiligde gegevens en heldere foutmeldingen; toegankelijkheid en onderbalk behouden.
5. 0.7.0 RC: beveiligings- en bestandscontrole, profielherstel en upgrade vanaf 0.6.131/132, test met verschillende accounts en echte apparaten; gecontroleerde reguliere release indien de acceptatiecriteria slagen.

## Acceptatiecriteria (voorstel)
- Geen bekende blokkerende crashes, mailverlies of dubbele verzending.
- Betrouwbare meldingen en offline lezen; opnieuw verbinden zonder herhaalde sync-stormen.
- Alle primaire scenario's getest op Android, ChromeOS, Windows, Linux en de macOS-preview.
- Meetbare opstart-/zoekprestaties; ten minste één praktijktest met acht accounts en grote mailboxen.
- Bestaande gebruikersgegevens, accounts, instellingen en installatiecertificaten behouden bij upgraden.
- De normale Android-upgrade blijft ondertekend met het bestaande certificaat; Windows Defender blijft actief. MSI-ondertekening en macOS-notarisatie zijn afzonderlijke distributieverbeteringen zodra de juiste certificaten beschikbaar zijn.

Geen datums of extra features vastgelegd zonder overleg. 0.7.0 pas publiceren na groen licht op de releaseproeven.
