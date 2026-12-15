# Webshade Mail 0.6.71 — Testresultaten

## Weeknummers

- In Chromium op 320, 390, 768, 1024 en 1366 pixels breed is de maand januari 2027 gecontroleerd, met de extra kolom links van maandag.
- In een tijdelijk offline profiel is de instelling aangezet, bewaard en na herladen weer uitgezet. De test controleerde ook de toetsenbordbediening en het wisselen van weergave.
- De geautomatiseerde tests controleren alle vijf weergaven, een schrikkeldag, de zomer- en wintertijd en de jaarwisseling in de tijdzones van Amsterdam, New York en Auckland.

## Aanvullende controles

In de donkere weergave met extra grote letters is dezelfde weergavetest herhaald. De functie in het ZIP-pakket is voor alle 146.097 datums van 2000 tot en met 2399 in elk van de drie tijdzones vergeleken met `date.isocalendar()` van Python. Het weeknummer en het bijbehorende weekjaar kwamen steeds overeen.

De syntaxis van 141 JavaScript-bestanden, het manifest en de HTML-verwijzingen zijn gecontroleerd. Lokaal zijn 642 tests geslaagd. Twee lokaal overgeslagen opstarttests zijn op GitHub met Unix-sockets geslaagd. Samen zijn alle 644 tests geslaagd.

De vier pakketten bevatten dezelfde 149 gecontroleerde programmabestanden. Beide ZIP-pakketten zijn in een lege map uitgepakt en na installatie van de afhankelijkheden op Linux gestart. De lokale server meldde versie 0.6.71 en leverde de gewijzigde agenda-interface.

## Android

De APK gebruikt pakketnaam `nl.webshade.mail` en versiecode 6074. De bestaande Android-shell en beide runtimes van 0.6.67 zijn hergebruikt met bijgewerkte versiegegevens en een nieuw programmapakket. De handtekening, het certificaat, de versie en de controlesom van het ingesloten programma zijn gecontroleerd.

De [Android-proef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49638268885/job/152877799864) controleerde de upgrade van 0.6.70 naar 0.6.71 op een emulator. Het instelscherm verscheen bij de start en na een herstart.

## Windows

De MSI bevat 3.364 gecontroleerde bestanden. De [test op Windows Server 2022](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49638268885/job/152877799056) controleerde de installatie, de snelkoppelingen, het herstel, het starten en herstarten, het behoud van een versleuteld testprofiel en de verwijdering.

Microsoft Defender met definities 1.467.11.0 vond geen bedreigingen in de geteste MSI en de geïnstalleerde bestanden. Het resultaat geldt voor dit bestand en deze definities. De MSI heeft geen digitale handtekening van Webshade. Windows kan ‘Onbekende uitgever’ melden.

## Reikwijdte

De tests gebruiken voorbeeldafspraken. Er is geen persoonlijk Google-account gebruikt. Een fysieke Android-telefoon, een Chromebook en de overstap van een EXE-installatie op een fysieke Windows-pc zijn niet getest.
