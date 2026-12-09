# Webshade Mail 0.6.9 — Compactere app en eigen weergave

## Weergave naar eigen voorkeur

Open **Instellingen → Weergave**. Kies **Compact**, **Normaal** of **Extra leesbaar** als snelle instelling, of pas de onderdelen afzonderlijk aan:

| Onderdeel | Keuzes |
| --- | --- |
| Witruimte | Automatisch, Compact, Normaal of Ruim |
| Tekstgrootte van de app | Standaard, Groot of Extra groot |
| Thema | Licht, Donker of Volg het apparaat |
| Accentkleur | Blauw, Groen of Paars |
| Toegankelijkheid | Meer contrast en Minder beweging |

**Automatisch** gebruikt op een telefoon de compacte indeling en op een groter scherm de normale tussenruimte. De compactere kop, berichtenlijst en onderbalk geven de mail meer ruimte. Je kunt op ieder apparaat zelf een andere indeling kiezen.

De tekstgrootte van de app geldt voor menu’s, berichtenlijsten en instellingen. De grootte van de tekst in een geopend bericht stel je afzonderlijk in bij **Leesbaarheid & typen**. **Meer contrast** geldt voor zowel de app als de leesbare berichtopmaak. **Minder beweging** volgt ook een ingeschakelde voorkeur van het apparaat.

Je ziet wijzigingen direct. De voorkeuren worden automatisch in je lokale profiel bewaard en gaan mee bij profielexport en -import. De online demo bewaart de keuzes alleen in de voorbeeldbrowser. Met **Standaardweergave herstellen** zet je de weergavekeuzes terug.

## Updatecontrole bij openen en terugkeren

Op Windows en Android controleert 0.6.9 bij openen en bij terugkeren naar de app opnieuw op een nieuwere gepubliceerde versie, als **Automatisch controleren** aanstaat en de app online mag werken. Zo’n controle hoeft niet meer op de gebruikelijke termijn van zes uur te wachten. Tussen pogingen blijft minimaal één minuut zitten; een door GitHub opgelegde wachttijd en de lokale/offline stand blijven gelden.

Het **update-icoon in de hoofdbalk** opent de update-informatie. Bij een beschikbare versie verschijnt ook een markering bij **Instellingen**. Een al gevonden update blijft beschikbaar als een volgende controle tijdelijk mislukt. Downloaden en installeren beginnen pas na jouw keuze.

**Gebruik je nog 0.6.8?** Open één keer zelf **Instellingen → Updates → Controleren op updates** om 0.6.9 op te halen. De nieuwe controle bij openen en terugkeren gaat pas werken nadat 0.6.9 is geïnstalleerd. Dit is een handmatige *controle*, geen verplichte handmatige installatie; bij de oudere Windows-overdrachtsmelding volg je de afzonderlijke herstelstappen hieronder.

## Bijwerken met je bestaande profiel

Bewaar open concepten, afspraken en handtekeningwijzigingen. Laat actieve mail-, agenda- en profielacties afronden. Open **Instellingen → Updates**, download de update en pauzeer alle accounts voordat je installeert; wacht op de bevestiging.

- **Windows:** kies **Bijwerken en opnieuw starten**. Bij de oudere melding “de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app” sluit je de lokale app af en installeer je de nieuwe EXE één keer handmatig over de bestaande installatie, voor dezelfde Windows-gebruiker. De reparatie uit 0.6.7 is opgenomen.
- **Android/Chromebook met APK:** installeer de nieuwe APK over de bestaande app en bevestig de Android-installatievraag. Behoud de bestaande app en haar gegevens.
- **Chromebook/Linux of handmatige Node-installatie:** maak een profiel-export, sluit de app af en voeg de nieuwe programmabestanden samen met de bestaande map. Behoud `.env`, `.webshade-profile.json` en de profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw. Gebruik voor een bestaande installatie niet opnieuw `npm run setup`.

De [updatehandleiding](UPDATES.md) bevat de volledige stappen. De [teststatus van 0.6.9](TESTSTATUS-0.6.9.md) vermeldt de vastgelegde controles en hun grenzen. Een versie verschijnt pas in de updater nadat ze als reguliere release op GitHub is gepubliceerd.
