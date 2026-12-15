# Webshade Mail 0.6.72 — Testresultaten

## Mobiele berichtweergave

- Met een nagebouwde nieuwsbrief liep een tabel van 660 pixels buiten een leesvenster van 330 pixels. Na de correctie bleef de volledige tekst binnen de beschikbare breedte.
- In de app zijn beide opmaakstanden en wisselende schermbreedtes van 320 tot 1440 pixels gecontroleerd in Chromium. De tekst behield de ingestelde grootte. Ook de laatste regel bleef bereikbaar.
- Een afzonderlijke browserproef omvatte 23 voorbeelden in twee weergaven bij zeven opeenvolgende paneelbreedtes. Alle 322 controles slaagden. Voorbeelden waren geneste tabellen, brede afbeeldingen, een klein logo, lange links, knoppen en later geladen afbeeldingen.
- De tests voor de inhoud van het bericht controleren de scheiding van de app en de mail, de beeldinstellingen en het opnieuw meten van de hoogte bij het aanpassen van de breedte.

## Aanvullende controles

De syntaxis van 141 JavaScript-bestanden, het manifest en de HTML-verwijzingen zijn gecontroleerd. Lokaal zijn 645 tests geslaagd. Twee lokaal overgeslagen opstarttests zijn op GitHub met Unix-sockets geslaagd. Samen zijn alle 647 tests geslaagd.

De vier pakketten bevatten dezelfde 149 gecontroleerde programmabestanden. Beide ZIP-pakketten zijn in een lege map uitgepakt en na installatie van de afhankelijkheden op Linux gestart. De lokale server meldde versie 0.6.72 en leverde de bijgewerkte berichtlezer.

## Android

De APK gebruikt pakketnaam `nl.webshade.mail` en versiecode 6075. De bestaande Android-shell en beide runtimes van 0.6.67 zijn hergebruikt met bijgewerkte versiegegevens en een nieuw programmapakket. De handtekening, het certificaat, de versie en de controlesom van het ingesloten programma zijn gecontroleerd.

De [Android-proef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49644352992/job/152899558012) controleerde de upgrade van 0.6.71 naar 0.6.72 op een emulator. Het instelscherm verscheen bij de start en na een herstart.

## Windows

De MSI bevat 3.366 gecontroleerde bestanden. De [test op Windows Server 2022](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49644352992/job/152899557723) controleerde de installatie, de snelkoppelingen, het herstel, het starten en herstarten, het behoud van een versleuteld testprofiel en de verwijdering.

Microsoft Defender met definities 1.467.11.0 vond geen bedreigingen in de geteste MSI en de geïnstalleerde bestanden. Het resultaat geldt voor dit bestand en deze definities. De MSI heeft geen digitale handtekening van Webshade. Windows kan ‘Onbekende uitgever’ melden.

## Reikwijdte

De proeven gebruikten testberichten. Niet elke opmaak van elke afzender is getest. Een fysieke Android-telefoon, een Chromebook en de overstap van een EXE-installatie op een fysieke Windows-pc zijn niet getest.
