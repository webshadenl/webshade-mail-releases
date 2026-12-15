# Webshade Mail 0.6.73 — Testresultaten

## Terug op Android

De Android-interface is [met Gradle gebouwd](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49648188802) vanuit de gecontroleerde versie 0.6.72 met de wijzigingen in de Android-activiteit en het manifest. De ondertekeningssleutel blijft buiten de bouwomgeving van GitHub.

Een browserproef in Chromium met een nagebootste Android-verbinding doorliep 22 terugacties in de app. Deze proef controleerde onder meer de positie in de berichtenlijst, zoeken, selecties, menu’s, berichtgegevens, Instellingen, Agenda en Notities. Terug in de verzendvraag annuleerde het verzenden. Een volgende terugactie bewaarde de mail als concept. De app negeerde een dubbel ontvangen actie.

Een tweede browserproef gebruikte 23 terugacties op een andere schermbreedte zonder de nieuwere dialoogfunctie `requestClose`. Bij een nagebootste schrijffout bleef de mail met de ingevoerde tekst open. De volgende terugactie bewaarde het concept alsnog.

## Aanvullende controles

De syntaxis van 142 JavaScript-bestanden, het manifest en de HTML-verwijzingen zijn gecontroleerd. Lokaal zijn 649 tests geslaagd. De twee lokaal overgeslagen opstarttests zijn op GitHub met Unix-sockets geslaagd. Daarmee zijn alle 651 tests geslaagd.

De vier pakketten bevatten dezelfde 149 gecontroleerde programmabestanden. Beide ZIP-pakketten zijn in een lege map uitgepakt en na installatie van de afhankelijkheden op Linux gestart. De lokale server meldde versie 0.6.73 en leverde de bijgewerkte interface.

## Android

De APK gebruikt pakketnaam `nl.webshade.mail` en versiecode 6076. De twee runtimes voor arm64-v8a en x86_64 komen uit de gecontroleerde APK van 0.6.72. Het nieuwe programmapakket bevat de gewijzigde navigatie. De handtekening, het certificaat, de versie, de appmachtigingen en de controlesom van het ingesloten programma zijn gecontroleerd.

De emulators met [Android 12L](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49649827964/job/152919249707) en [Android 16](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49650991755/job/152923416648) hebben de update van 0.6.72 naar 0.6.73, de start en de herstart getest. Met een tijdelijk testprofiel sloot de Android-terugknop het venster voor het toevoegen van een account. Vanuit de lege berichtenlijst ging de app naar de achtergrond. Op beide emulators sloot ook een veeg vanaf de schermrand het venster.

Bij de eerste Android 16-proef meldde de emulator tijdens het opstarten dat Webshade Mail niet reageerde. Twee andere pogingen bleven steken op een melding van de Pixel Launcher. De precieze oorzaak van de eerste melding is niet vastgesteld. Dezelfde APK doorliep vervolgens de volledige proef op [twee Android 16-emulators](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49650991755) met extra opstarttijd voor de emulator. De proef controleerde ook op meldingen in het Android-log dat Webshade Mail niet reageerde. In de geslaagde proeven kwamen die niet voor.

## Windows

De MSI bevat 3.368 gecontroleerde bestanden. De [test op Windows Server 2022](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49649827964/job/152919249080) controleerde de installatie, de snelkoppelingen, het herstel, het starten en herstarten, het behoud van een versleuteld testprofiel en de verwijdering.

Microsoft Defender met definities 1.467.11.0 vond geen bedreigingen in de geteste MSI en de geïnstalleerde bestanden. Het resultaat geldt voor dit bestand en deze definities. De MSI heeft geen digitale handtekening van Webshade. Windows kan ‘Onbekende uitgever’ melden.

## Reikwijdte

De proeven gebruikten testgegevens. Er is geen test op een fysieke Android-telefoon, Chromebook of Windows-pc uitgevoerd.
