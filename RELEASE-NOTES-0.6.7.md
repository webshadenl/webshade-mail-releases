# Webshade Mail 0.6.7 — Windows-updateoverdracht

Deze kleine uitgave corrigeert de overdracht tussen de Windows-launcher en de updatehelper. Windows, Android, Chromebook/Linux en de handmatige broninstallatie krijgen hetzelfde versienummer; de reparatie zelf betreft de Windows-launcher.

## Wat verandert?

In de Windows-code is een timingprobleem gevonden: de huidige launcher kan stoppen voordat de updatehelper heeft gecontroleerd of de overdracht van de geïnstalleerde app komt. In 0.6.7 blijft de launcher draaien totdat de helper de herkomst heeft gecontroleerd en gereed heeft bevestigd. Daarna sluit de launcher af. De helper wacht op het afsluiten en doet de bestaande integriteitscontrole vóór installatie. Dit kan de gemelde herkomstfout verklaren; de exacte oorzaak op het getroffen apparaat is nog niet fysiek bevestigd.

Daarnaast is de Windows-mapvergrendeling aangescherpt: gecontroleerde mappen en hun bovenliggende mappen kunnen tijdens de vergrendeling niet worden hernoemd of verwijderd. De benodigde bestandsbewerkingen binnen die mappen blijven mogelijk.

Het kleine statusicoon, de standaardmailopmaak, het opmaakicoon naast voorlezen, lokale mailweergave, incrementele synchronisatie en de agenda blijven behouden. Deze uitgave verandert de Google-inrichting niet.

## Eén keer handmatig bijwerken bij de overdrachtsmelding

Krijg je **“de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app”**? Download **Webshade-Mail-Setup-0.6.7-x64.exe** op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.7) en installeer die één keer handmatig.

Bewaar je werk, pauzeer de synchronisatie en laat actieve handelingen afronden. Sluit een nog draaiende app af via **Instellingen → Offline & verhuizen → Lokale app afsluiten**. Installeer vervolgens over de bestaande installatie, voor dezelfde Windows-gebruiker. Verwijder de app of het profiel niet. Je accounts en opgeslagen mail staan buiten de programmamap en worden opnieuw gebruikt.

De helper komt uit de **huidige geïnstalleerde launcher**. De oude helper wordt dus niet vervangen door alleen de nieuwe installer in de oude app te downloaden. Na de handmatige installatie gebruiken volgende updates de vernieuwde launcher en helper. Volg [de volledige herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

Android gebruikt zijn bestaande update- en installatieprocedure. Chromebook/Linux en de handmatige broninstallatie volgen [de updatehandleiding](UPDATES.md).

## Controlebereik

De [teststatus van 0.6.7](TESTSTATUS-0.6.7.md) beschrijft het controlebereik en de gebruiksgrenzen. Testresultaten, pakketcontroles en updaterproeven van eerdere versies gelden niet automatisch voor deze uitgave. Een volledige fysieke Windows-updateronde is een afzonderlijke controle.
