# Testresultaten voor Webshade Mail 0.6.79

## Synchronisatie per account

Alle [678 tests van de gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49898859335/job/153779784684) zijn geslaagd. Er zijn geen tests overgeslagen. De controles omvatten de automatische controle per kwartier, handmatig ophalen, pauzeren en het hervatten van een of alle accounts. Ook bij vertraagde antwoorden blijven de gegevens bij het juiste mailadres staan.

De [browsercontrole in Chrome](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49899015759/job/153780368966) gebruikte twee fictieve accounts op 1440 × 900 en 390 × 844 pixels. De mailserver en de Android-instelling voor achtergrondwerk zijn gesimuleerd.

- Bij een mislukte, gedeeltelijke of onderbroken controle en bij een onbereikbare status bleef de berichtenlijst op haar plaats. Het waarschuwingsicoon nam geen ruimte in. De melding bleef beschikbaar voor schermlezers.
- Tijdens het ophalen draaide de pijl. Bij een pauze bleef het pauzesymbool zichtbaar.
- Elk account toonde de eigen status, tijd, aantallen en foutdetails. Lange mapnamen pasten op het scherm. Ook de individuele en gezamenlijke acties en het opnieuw openen van Accounts zijn gecontroleerd.
- Bij **Offline & verhuizen** bleven de profielacties en de keuze **Alleen lokaal werken** bereikbaar. De synchronisatiepanelen en de accountkeuzelijst zijn daar verdwenen.

## Installatie

- **Windows x64** · De [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49898859335/job/153780760671) controleerde de MSI en de installatie met Defender. De scanner meldde geen bedreigingen. Installeren, starten, herstellen, afsluiten, herstarten en verwijderen zijn geslaagd. De upgrade van 0.6.78 naar 0.6.79 behield de markering in het proefprofiel en installeerde de nieuwe interfacebestanden. Webshade heeft de MSI en de systeemvakapp niet digitaal ondertekend.
- **Android** · De APK heeft pakketnaam `nl.webshade.mail`, versiecode 6082 en hetzelfde certificaat als 0.6.78. De v2- en v3-handtekeningen en de uitlijning zijn gecontroleerd. De APK is niet op een fysieke telefoon of Chromebook geïnstalleerd.
- **Windows, Android, ChromeOS en Linux** · De [pakketcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49900085368) vond dezelfde 155 gedeelde bestanden in de MSI, de APK en beide ZIP-bestanden. De SHA-256-waarden van de openbare downloads komen overeen met die van de gecontroleerde pakketten. De updater van 0.6.78 herkende de Windows- en Android-update en sloeg de Mac-testversie over.

## Mac

De [Mac-testversie voor macOS 14 en hoger](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.79-macos-preview.1) is beschikbaar als ZIP en DMG. De [ZIP](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49898232810/job/153777529006) is op Intel uitgepakt en geopend met een tijdelijk profiel. Het aanmeldscherm is in WebKit gecontroleerd. De eerste poging om daarna een schijfkopie te maken liep vast op een bezette schijf. Een [volgende Mac](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49899399852) heeft de DMG uit de gecontroleerde ZIP gemaakt en de app vanaf de schijfkopie geopend. Beide downloads zijn na publicatie vergeleken met de geteste pakketten.

De 154 gedeelde bestanden van de interface, de mailmotor en de pakketbeschrijving in de Mac-ZIP komen overeen met de reguliere uitgave. De app en de ingebouwde mailmotor bevatten code voor Intel en Apple Silicon. Alleen op Intel is het starten getest. De lokale ad-hocondertekening is gecontroleerd. Een Developer ID van Webshade en Apple-notarisatie ontbreken. Aanmelden bij een echte provider, OAuth en native meldingen zijn op de Mac nog niet in de praktijk getest.
