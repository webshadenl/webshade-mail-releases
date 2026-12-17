# Testresultaten voor Webshade Mail 0.6.82

## Adresvelden en onderwerp

De [browserproef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50063500921) gebruikte fictieve adressen en een testinbox. Op 360 × 360 pixels met extra grote tekst viel het invoerveld in 0.6.81 over een deel van het label **Onderwerp**. Met 0.6.82 bleven het label en het veld naast elkaar staan. De proef controleerde ook de afstand tot de andere labels, de adresvelden en de knop **Cc / Bcc**.

De vensterformaten waren 390 × 844, 360 × 360, 1440 × 900 en 980 × 360 pixels. De lage vensters simuleren de beperkte ruimte als het schermtoetsenbord open is. De test gebruikte onder meer lange adressen en controleerde de suggesties voor een tweede ontvanger.

## Berichtopmaak

| Proef | Uitkomst |
| --- | --- |
| Eén woord selecteren en de opmaak wijzigen | Alleen het geselecteerde woord werd vet, onderstreept en blauw, met een gele achtergrond in Georgia van 24 px. |
| Concept opslaan, heropenen en verzenden simuleren | De opmaak bleef staan na het opslaan en het opnieuw openen. De verzendaanvraag bevatte de opgemaakte HTML en de volledige platte tekst. |
| Voor het typen de opmaak kiezen | Het nieuwe woord verscheen in rood, met Arial van 18 px. Het bewaarde concept bevatte dezelfde opmaak. |
| Opgemaakte tekst opnieuw aanpassen | Na een groene markering klopten de groottes 12, 48, 32 en 14 px in die volgorde. Onderstrepen en doorhalen bleven tegelijk bewaard in Times New Roman. |
| Tekstopmaak wissen en de alinea wijzigen | De lettertypewijziging en onderstreping verdwenen. Een genummerde lijst en centreren werkten met klik en gesimuleerde aanraking. |

De [tests van de gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50063836772/job/154341306296) omvatten 688 geslaagde tests zonder overgeslagen onderdelen. Daaronder valt een proef met een handtekening en een lokaal opgebouwd en teruggelezen MIME-bericht. Er is geen externe e-mail verstuurd. De weergave van een lettertype hangt af van de beschikbare lettertypen en de mailapp van de ontvanger.

## Installatie

- **Android** · De APK heeft pakketnaam `nl.webshade.mail`, versiecode 6085 en hetzelfde certificaat als 0.6.81. De v2- en v3-handtekeningen en de uitlijning zijn gecontroleerd. De APK is niet op een fysieke telefoon of Chromebook geïnstalleerd.
- **Windows x64** · De oorspronkelijke Windows-test stopte bij het bijwerken van de virusdefinities, voordat de scan begon. Een tweede testmachine controleerde dezelfde MSI aan de hand van de SHA-256-waarde. Bij de [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50064795151/job/154344596757) bleven de testprofielgegevens behouden bij de upgrade van 0.6.81 naar 0.6.82. Installatie, herstel, snelkoppelingen, herstarten en verwijderen zijn gecontroleerd. Defender meldde bij deze test geen bedreigingen voor de MSI en de geïnstalleerde bestanden. De MSI en de systeemvakapp hebben geen digitale uitgevershandtekening van Webshade.
- **De vier reguliere pakketten** · De [pakketcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50065723203) vergeleek 157 gedeelde bestanden in de MSI, de APK en beide ZIP-bestanden. De downloads kwamen byte voor byte overeen met de geteste pakketten. De updater van 0.6.81 herkende de Windows- en Android-update en sloeg de Mac-testversie over.

## Mac

De [Mac-testversie voor macOS 14 en hoger](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.82-macos-preview.1) is beschikbaar als ZIP en DMG. De [Mac-controle](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50063500898) startte de app vanuit beide bestanden met een tijdelijk profiel op Intel. Het aanmeldscherm verscheen in WebKit. De downloads zijn na publicatie vergeleken met de geteste bestanden.

De app en de ingebouwde mailmotor bevatten code voor Intel en Apple Silicon. Alleen op Intel is het starten getest. De lokale ad-hocondertekening is gecontroleerd. Een Developer ID van Webshade en Apple-notarisatie ontbreken. De opmaakbalk is in Chrome getest. De Mac-proef omvatte geen echte provider, OAuth of native meldingen.
