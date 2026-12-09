# Webshade Mail 0.6.12 — Volledige datumsortering en inklapbare mappen

De interface-, bron- en pakketcontroles voor deze wijziging zijn afgerond. De GitHub-publicatie en daaropvolgende livecontrole volgen nog; de resultaten staan in de teststatus.

## Nieuwste berichten eerst, ook over jaargrenzen

De berichtenlijst sorteert op de volledige datum en tijd, inclusief het jaar, van nieuw naar oud. Bij een gelijke datum en tijd zorgt de bericht-UID voor een vaste volgorde. Ontbrekende of onbruikbare datums komen onderaan.

Die volgorde geldt voor het hele bereik van de lijst en voor vervolgpagina’s. **Meer laden** en **Verder naar oudere berichten** sluiten aan via een cursor met datum en UID. De bestaande lokale mailcache, opgeslagen berichtinhoud en bijlagen blijven behouden.

## Mapsecties inklappen

Klik op de kop **Mappen** van het actieve account of op **Overige mappen op de server** om de bijbehorende lijst in of uit te klappen. Beide secties zijn afzonderlijk te bedienen. De app onthoudt hun stand per account in het profiel.

De accounticonen, de vaste actieknoppen rechtsboven, de beschikbare agendahoogte en de instelbare weergave uit eerdere versies blijven onderdeel van de app.

## Bijwerken

Vanaf **0.6.9** controleert de app bij openen en terugkeren automatisch op updates als die voorkeur aanstaat en de app online mag werken. Downloaden en installeren beginnen na je eigen keuze. Gebruik je nog **0.6.8**? Open één keer zelf **Instellingen → Updates → Controleren op updates** om een nieuwere gepubliceerde versie op te halen.

Bij de oudere Windows-overdrachtsmelding blijft één handmatige installatie nodig; volg de [herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding). De bestaande configuratie en het mailprofiel blijven bij een normale update bewaard. De actuele Linux/ADB-route voor het installeren van de APK op een Chromebook staat nu ook in de meegeleverde [Android-handleiding](ANDROID-APK.md).

Volg de [updatehandleiding](UPDATES.md) voor jouw platform. Het controlebereik en de later bevestigde resultaten staan in [TESTSTATUS-0.6.12](TESTSTATUS-0.6.12.md). De updater kan 0.6.12 pas aanbieden na publicatie als reguliere release op GitHub.
