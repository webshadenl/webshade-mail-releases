# Instelwizards voor alle koppelingen

In 0.6.110 is de accountwizard voor Gmail en IMAP/SMTP toegevoegd. De volgende stap is de wizard voor agenda en contacten. Elke koppeling krijgt een eigen stappenplan via Instellingen, ook bij het herstellen of aanpassen van een bestaande verbinding.

## Voorgestelde volgorde

1. E-mailaccounts, inclusief automatisch zoeken van instellingen, Gmail, IMAP en SMTP.
2. Agenda en contacten, inclusief toestemming voor Google Agenda en Google Contacten en een keuze uit de beschikbare bronnen.
3. Gedeelde notities, inclusief de synchronisatiemap, serverregel en een test met toestemming van de gebruiker.
4. Regels en afwezigheid via ManageSieve, vergaderdiensten zoals Jitsi en alle overige bestaande koppelingen. Controleer per release de volledige lijst in Instellingen en neem nieuwe koppelingen meteen mee.

## Voor elke wizard

- Laat eerst de dienst en het bijbehorende account kiezen. Hergebruik bestaande gegevens en toon alleen relevante velden.
- Licht toe welke toegang nodig is. Toon handmatige opties als automatische detectie niet lukt.
- Test de verbinding en vereiste rechten per onderdeel. Leg fouten in het Nederlands uit met een concrete herstelactie en een knop om opnieuw te testen.
- Geef vóór opslaan een overzicht van het account, de rechten en de synchronisatie. Vraag apart toestemming voor een testmail of serverwijziging.
- Houd de werkende instellingen intact bij annuleren of een mislukte test. Neem geen geheimen op in logboeken.
- Controleer de stappen op mobiel en desktop met toetsenbordbediening, zonder automatisch het schermtoetsenbord te openen.
