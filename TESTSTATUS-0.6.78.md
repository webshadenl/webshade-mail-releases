# Testresultaten voor Webshade Mail 0.6.78

## Mail ophalen

Alle [671 tests van de gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49880337899/job/153713898215) zijn geslaagd. Er zijn geen tests overgeslagen. De syntaxis van 147 JavaScript-bestanden, de bestandsverwijzingen en het appmanifest zijn gecontroleerd.

De 16 tests voor synchronisatie gebruiken een gesimuleerde klok. De controles omvatten het moment vlak voor en op de grens van 15 minuten, een handmatige controle na 5 minuten bij twee accounts, een herstart, fouten en gedeeltelijke resultaten. Ook pauzeren, offline werken, nieuwe berichtkoppen bij het openen van een map en hervatten zijn getest.

## Installatie

De Windows-, Android-, ChromeOS- en Linux-pakketten zijn gebouwd vanuit de gecontroleerde broncode van versie 0.6.77 met de aanpassingen voor To Do en het ophalen van mail.

- **Windows x64** · [De MSI-test en upgrade](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49881298251/job/153717323901) zijn geslaagd. Defender meldde bij de MSI en de geïnstalleerde bestanden geen bedreigingen. Installeren, herstellen, afsluiten, herstarten en verwijderen werkten in de test. Bij de upgrade van 0.6.77 naar 0.6.78 bleef de markering in het proefprofiel behouden. De test controleerde ook de nieuwe interfacebestanden, de zes stippen en de positiekeuze. De MSI en de systeemvakapp hebben geen digitale uitgevershandtekening van Webshade.
- **Android** · De APK heeft pakketnaam `nl.webshade.mail`, versiecode 6081 en hetzelfde ondertekeningscertificaat als versie 0.6.77. De controles van de v2- en v3-handtekeningen en de uitlijning zijn geslaagd. Er is geen fysieke telefoon gebruikt.
- **Alle vier de pakketten** · [De inhoudscontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49881298251/job/153720192385) vond dezelfde 155 gedeelde bestanden in de MSI, de APK en beide ZIP-bestanden.

Na het bijwerken van de handleidingen in de ZIP-bestanden zijn de [openbare downloads](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49882435353) teruggelezen en vergeleken met de vrijgegeven bestanden. De vier SHA-256-waarden kloppen.

## Aparte testversie voor de Mac

De [Mac-testversie 0.6.77](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.77-macos-preview.1) bevat dezelfde aanpassing voor het ophalen van mail. De [DMG](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49879998604/job/153712712579) en [ZIP](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49881902520/job/153719469298) zijn op Intel geopend met een tijdelijk profiel. Het aanmeldscherm is in WebKit gecontroleerd. De app en de ingebouwde mailmotor hebben beide een Intel- en een Apple Silicon-uitvoering. De app heeft alleen een lokale ad-hocondertekening en is niet door Apple genotariseerd.

De [downloadcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49882774351/job/153722572345) bevestigde dat de DMG en de ZIP dezelfde SHA-256-waarden hebben als de geteste pakketten. De updater uit 0.6.77 herkende voor Windows en Android de stabiele versie 0.6.78.

Op Apple Silicon is het opstarten nog niet getest. GitHub heeft de drie aangevraagde tests geannuleerd voordat een Apple Silicon-Mac was toegewezen. Op Intel is het eerste aanmeldscherm getest. Voor het aanmelden bij een echte mailprovider, OAuth en native meldingen is nog geen praktijktest op de Mac uitgevoerd.
