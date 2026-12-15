# Webshade Mail 0.6.70 — Testresultaten

## Lokale controles

- De syntaxiscontrole slaagde. De lokale tests gaven 638 geslaagde tests, twee overgeslagen en geen fouten.
- Chromium op 320, 390 en 1366 pixels breed. De thema’s, schermstanden, intensiteit, verhoogd contrast, grotere letters en herstel van de voorkeuren zijn gecontroleerd.
- Met een tijdelijk offline profiel op mobiel formaat zijn de instellingen voor het thema en de agenda opgeslagen. De proef omvatte een standaard van 30 minuten, een afspraak met 45 minuten, een wissel naar een hele dag, uitschakelen per afspraak en herladen.
- De geautomatiseerde tests controleren onder meer herhalingen, de planning van herinneringen en persoonlijke wijzigingen bij nagebootste Google-afspraken.
- Bij een afspraak over 45 minuten met een eigen herinnering van 45 minuten verscheen de melding in de app, ondanks de apparaatstandaard van 30 minuten. Na uitschakelen per afspraak was de planning leeg.

## Pakketten

Alle vier de pakketten zijn vergeleken met dezelfde 149 gedeelde programmabestanden. De ZIP-pakketten voor de handmatige installatie en ChromeOS zijn op Linux in lege mappen uitgepakt en na installatie van de afhankelijkheden opgestart. De versie, de interface en de nieuwe achtergrondbestanden zijn gecontroleerd.

## Android

De APK gebruikt pakketnaam `nl.webshade.mail` en versiecode 6073. De bestaande Android-shell en beide runtimes van 0.6.67 zijn hergebruikt met bijgewerkte versiegegevens en een nieuw programmapakket. De handtekening, het certificaat, de versie en de controlesom van het ingesloten programma zijn gecontroleerd.

De [Android-proef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49633551431/job/152860922371) controleerde de upgrade van 0.6.69 naar 0.6.70 op een emulator. Het instelscherm verscheen bij de start en na een herstart. Beide lokaal overgeslagen opstarttests zijn op Linux met Unix-sockets geslaagd. Over de twee omgevingen samen zijn alle 640 tests geslaagd.

## Windows

De MSI bevat 3.362 gecontroleerde bestanden. De [test op Windows Server 2022](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49633551431/job/152860923002) controleerde de installatie, de snelkoppelingen, het herstel, het starten en herstarten, het behoud van een versleuteld testprofiel en de verwijdering.

Microsoft Defender met definities 1.467.11.0 vond geen bedreigingen in de geteste MSI en de geïnstalleerde bestanden. Het resultaat geldt voor dit bestand en deze definities. De MSI heeft geen digitale handtekening van Webshade. Windows kan ‘Onbekende uitgever’ melden. Er is geen upgrade van EXE naar MSI op een fysieke Windows 10- of 11-pc uitgevoerd.

## Reikwijdte

Er is geen proef gedaan met een persoonlijk Google-account, een fysieke telefoon of een fysieke Chromebook. Het tijdstip van afleveren op een echt apparaat hangt ook af van meldingsrechten en energiebesparing. Probeer op je eigen apparaat **Agenda → Meer opties → Herinneringen → Testmelding**.
