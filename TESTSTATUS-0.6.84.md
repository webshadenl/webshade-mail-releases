# Testresultaten voor Webshade Mail 0.6.84

## Opmaak per account

De [browsertest](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50082333599) gebruikte een testinbox met twee fictieve accounts. In Chrome op 1440 × 900 en op een gesimuleerd telefoonscherm van 390 × 844 pixels zijn de opmaak, het bewaren van concepten en de verzendaanvraag gecontroleerd. De test onderschepte de verzendaanvraag. Er is geen externe e-mail verstuurd.

| Proef | Uitkomst |
| --- | --- |
| Algemene opmaak | Beide voorbeelden veranderden direct bij de keuze van lettertype, grootte of kleur. Na opslaan en opnieuw laden bleven de instellingen staan. |
| Afzonderlijke accounts | Het eerste account gebruikte een eigen stijl voor nieuwe berichten en de algemene stijl voor antwoorden. Bij het tweede account was dit omgekeerd. |
| Terug naar de algemene opmaak | Na het uitzetten van de eigen opmaak volgden nieuwe berichten van het eerste account de algemene keuze. De afwijkende antwoordstijl van het tweede account bleef staan. |
| Concepten | Na het wijzigen van de voorkeuren behield een concept de oorspronkelijke opmaak en een afwijkend lettertype op één woord. Ook een ouder concept met deels opgemaakte tekst bleef ongewijzigd. |
| Antwoorden en doorsturen | De eigen tekst kreeg de antwoordstijl bij beantwoorden, allen beantwoorden en doorsturen. De handtekening en het geciteerde bericht behielden hun eigen lettertype, kleur en grootte. |
| Verzenden | De opgemaakte HTML bevatte de gekozen stijl. Ook de gewone tekst, handtekening en eerdere berichttekst zijn gecontroleerd. |
| Snelkoppeling en navigatie | Via **Accounts → Opstellen** opende het juiste account. Bij niet-opgeslagen wijzigingen kon de gebruiker blijven of de wijzigingen verwerpen. |
| Opslagfout | Bij een gesimuleerde opslagfout bleven de gekozen waarden zichtbaar. Na opnieuw opslaan bleven ze ook na herladen behouden. |
| Terug naar standaard | Het herstellen van lettertype, lettergrootte en tekstkleur voor nieuwe berichten liet de algemene antwoordstijl intact. |
| Kleine schermen | De instellingen pasten ook in de donkere weergave met extra grote tekst op 360 × 844 pixels. |

De [703 tests van de gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50081957073/job/154404838874) slaagden zonder overgeslagen onderdelen. Ze controleerden onder meer ongeldige waarden, het behoud van opmaak bij een oudere opslagaanvraag, het wissen van één account en het meenemen van de opmaak bij een versleutelde profielverhuizing.

## Installatie

- **Windows x64** · De [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50081957073/job/154405852053) bevestigde installatie, herstel en verwijdering van de MSI. Na de upgrade van 0.6.83 naar 0.6.84 bleef het testprofiel behouden. De geïnstalleerde app vond 145 lokale lettertypefamilies op de testcomputer. Defender meldde bij deze controles geen bedreigingen. De MSI heeft geen digitale uitgevershandtekening van Webshade.
- **Android** · De APK heeft versiecode 6087 en hetzelfde certificaat als 0.6.83. De v2- en v3-handtekeningen en de uitlijning zijn gecontroleerd.
- **Chromebook en Linux** · De bestanden in de Chromebook-ZIP zijn vergeleken met de universele ZIP. Er is voor deze versie geen installatie op een fysieke Chromebook of telefoon getest.
- **Mac** · Bij de [Mac-controle](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50081957017) bleven beide standaardstijlen bij het herstarten van de lokale mailservice behouden. Op een Intel-Mac startte de app vanuit de ZIP en de DMG. Beide pakketten bevatten de app en de ingebouwde Node-runtime voor Intel en Apple Silicon. De arm64-versie is niet op Apple Silicon gestart. De [Mac-testversie](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.84-macos-preview.1) heeft een lokale ad-hocondertekening en is niet door Apple genotariseerd.

## Vrijgegeven bestanden

De [pakketcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50083610209) vergeleek 162 gedeelde bestanden in de MSI, de APK, het Chromebook-pakket en de universele ZIP. De downloads van GitHub kwamen byte voor byte overeen met de geteste pakketten. De updater van 0.6.83 herkende de Windows- en Android-update en sloeg de Mac-testversie over.
