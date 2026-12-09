# Webshade Mail 0.6.4 — direct lokale mail, minder serververkeer

Deze uitgave van 9 december 2026 maakt de opgeslagen mail de bron voor de interface. Windows, Android, Chromebook/Linux en de handmatige Node-installatie delen dezelfde wijzigingen.

## Direct lezen vanaf je apparaat

Berichtenlijsten, zoeken, geopende berichten en opgeslagen bijlagen worden uit het lokale profiel gelezen. Deze leesacties vragen geen mail opnieuw op bij Gmail of de IMAP-server en vernieuwen ook geen Google-aanmeldtoken. Een onbereikbare mailserver verhindert daardoor niet dat reeds opgeslagen mail wordt geopend.

Synchronisatie haalt ontbrekende mail op en bewaart de inhoud eerst op het apparaat. Pas daarna komt het bericht in de leesbare berichtenlijst. Terwijl de eerste synchronisatie nog loopt, blijven reeds opgeslagen berichten beschikbaar; een nog niet opgeslagen bericht krijgt een duidelijke wachtmelding.

De interface hergebruikt eerder getoonde lijsten en berichtinhoud. Een lichte controle bij het lokale programma kijkt of de opgeslagen mail is gewijzigd. Alleen dan wordt de lijst bijgewerkt. Dit is geen controle bij de mailprovider.

## Minder verkeer naar de mailserver

Volgende synchronisatierondes gebruiken bewaarde mapgegevens om nieuwe berichten, gewijzigde leesstatus en verwijderde berichten te bepalen. Bij ondersteuning door de server worden alleen gewijzigde vlaggen opgehaald. Zonder die ondersteuning gebruikt de app een compacte controle van berichtnummers en vlaggen; volledige bestaande berichtinhoud wordt niet telkens gedownload.

Bij het ophalen van ontbrekende berichtinhoud worden de bijlagen uit dezelfde oorspronkelijke maildownload opgeslagen. Dezelfde volledige mail hoeft daardoor niet opnieuw te worden gedownload voor iedere bijlage.

De eerste synchronisatie moet de bestaande mailbox nog wel ophalen. Synchronisatie, verzenden en expliciete acties zoals archiveren hebben verbinding nodig. Externe afbeeldingen worden alleen volgens de bestaande afbeeldingsvoorkeur geladen en kunnen afzonderlijk internetverkeer veroorzaken.

## Bijwerken

Gebruik het passende 0.6.4-pakket op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.4). Een normale programma-update behoudt het bestaande lokale profiel en de opgeslagen mail. Verwijder de Android-app niet om een APK-update te installeren.

De compacte mobiele berichtlezer, de agendaweergaven, ICS-import, accountvolgorde en toegankelijkheidsinstellingen blijven beschikbaar.

## Controlebereik

Zie [de teststatus](TESTSTATUS-0.6.4.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md) voor de uitgevoerde controles en gebruiksgrenzen. Deze uitgave bevat geen vooraf geconfigureerde Google Cloud-appregistratie.
