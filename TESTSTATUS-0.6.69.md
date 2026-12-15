# Teststatus Webshade Mail 0.6.69

## App en voorkeuren

Op Linux zijn 630 tests geslaagd en geen tests mislukt. De twee lokaal overgeslagen Android-opstarttests zijn met Unix-sockets op GitHub Actions alsnog geslaagd. Daarmee zijn alle 632 tests over de twee omgevingen geslaagd. De syntaxis van 141 JavaScript-bestanden, het appmanifest en de HTML-verwijzingen zijn gecontroleerd.

In Chromium zijn het instellen, bewaren en herstellen van het rechtermuisknopmenu, lang indrukken en Shift + F10 getest. De tests voor de eigen veegactie omvatten beide richtingen, de veegdrempel, het juiste account in Alle inboxen, het gekozen icoon, de ontvanger, de bijlage, het aftellen en annuleren. Voor de e-mailtests zijn een demo en een gesimuleerde mailserver gebruikt. Er is geen echte mail verstuurd.

## Android en Chromebook

De ondertekende APK heeft pakketnaam `nl.webshade.mail` en versiecode 6072. De bestaande Android-shell en beide runtimes van 0.6.67 zijn hergebruikt met bijgewerkte versiegegevens en een nieuw programmapakket. De APK-handtekening, de identiteit van het certificaat, de versie in de app, de controlesom van het ingesloten programma en de gedeelde bestanden zijn gecontroleerd. De APK is voor arm64-v8a en x86_64.

Op de [Android-emulator](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49618553076) is de app bijgewerkt van 0.6.66 naar 0.6.69. Het instelscherm verscheen bij de eerste start en na een herstart. Een fysieke Android- of Chromebook-update is niet getest.

## Linux en ChromeOS

De twee ZIP-pakketten zijn in een lege map uitgepakt. De productieafhankelijkheden zijn geïnstalleerd en de lokale app is gestart. De versie, de webinterface en de nieuwe instellingen zijn gecontroleerd. De 133 gedeelde programmabestanden zijn in de vier platformpakketten vergeleken.

## Windows

De MSI bevat 3.343 gecontroleerde bestanden. De MSI heeft geen digitale uitgevershandtekening van Webshade. Windows kan daarom een onbekende uitgever melden. De meegeleverde Node-runtime heeft wel een geldige handtekening van de OpenJS Foundation.

De [installatieproef op Windows Server 2022](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49616729982) controleerde installatie, snelkoppelingen, herstel, starten, herstarten, profielbehoud en verwijderen. Defender meldde bij twee controles van de geïnstalleerde map geen bedreigingen. De losse MSI werd bij de eerste scan op de testmachine overgeslagen. De controle is daarom aangescherpt.

Bij de [herhaalde Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49618605160) is gecontroleerd dat de MSI buiten de scanuitzonderingen viel. Microsoft Defender met definities 1.467.11.0 meldde geen bedreigingen bij het scannen van de losse MSI en de geïnstalleerde bestanden. De installatietests en de controle op behoud van het versleutelde testprofiel zijn geslaagd. Dit resultaat geldt voor het geteste bestand en de gebruikte virusdefinities.

Een upgrade van een bestaande EXE-installatie op een fysieke Windows 10- of 11-pc is niet getest. Gebruik de eerder geblokkeerde installatie van 0.6.67 niet.
