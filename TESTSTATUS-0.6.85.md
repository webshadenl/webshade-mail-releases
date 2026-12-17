# Testresultaten voor Webshade Mail 0.6.85

De actuele [handleiding voor de koppelingen](MAILDIENSTEN.md) beschrijft de benodigde toegang en de proef met een tweede e-mailadres. Tijdens de ontwikkeling is geen gebruikersaccount bij Google of Microsoft gekoppeld en is geen instelling van een echte mailbox gewijzigd.

## Regels, afwezigheid en contacten

Alle [762 geautomatiseerde tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50163326295/job/154691832472) slaagden, zonder overgeslagen onderdelen. De codecontrole bekeek 168 JavaScript-bestanden. De nieuwe modules zijn getest met nagebootste diensten en fictieve accounts.

| Onderdeel | Wat is gecontroleerd? |
| --- | --- |
| Google-aanmelding | Afzonderlijke rechten voor adresboek en Gmail, controle van e-mailadres en aanmeldsessie, verlopen aanmelding, annuleren en vernieuwen van toegang. |
| Google Contacten | Meerdere pagina's ophalen, offline zoeken, lokale kopie bij fouten behouden, primaire contactgegevens bijwerken zonder extra adressen of nummers te wissen en wijzigingen van anderen respecteren. |
| Gmail | Afwezigheid en periode, behoud van het oorspronkelijke antwoord bij uitschakelen, filteracties en verwijdering van eigen regels. |
| Microsoft | Apparaatcode, machtigingen, juiste mailbox, interne en externe antwoorden, tijdzone, controle op gelijktijdige wijzigingen en regels. |
| ManageSieve | Gesimuleerde verbindingen met en zonder STARTTLS, weigeren van een verkeerde serveridentiteit, controle van scripts, bescherming van een bestaand actief script en herstel na een onderbroken bevestiging. |
| Ontkoppelen | De lokale koppeling en het bijbehorende adresboek worden opgeruimd. Een lokale ontkoppeling schakelt de serverfuncties niet uit. |

De [browsertest](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50163326352) gebruikte Chrome op 1440 × 900 pixels en een gesimuleerd aanraakscherm op 360 × 844 pixels met donkere weergave en extra grote tekst. In beide weergaven zijn voor alle drie de diensten de formulieren, de planning, het bevestigen en afbreken, het toevoegen en verwijderen van regels en het uitzetten getest. Ook het koppelen van het adresboek, overschakelen van lezen naar beheer, zoeken, toevoegen, wijzigen, een bericht opstellen vanaf het bijbehorende account, adressuggesties en ontkoppelen zijn gecontroleerd. De test onderschepte alle externe aanvragen.

## Installatiebestanden

- **Windows x64** · De [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50163326295/job/154692851858) bevestigde installatie, herstel en verwijdering van de MSI. Na de upgrade van 0.6.84 naar 0.6.85 bleef het testprofiel behouden. De app vond 145 lokale lettertypefamilies op de testcomputer. Defender meldde bij deze controles geen bedreigingen. Er is geen digitale uitgevershandtekening van Webshade.
- **Android** · De APK met versiecode 6088 is gecontroleerd op uitlijning, v2- en v3-handtekeningen en hetzelfde certificaat als versie 0.6.84.
- **Chromebook en Linux** · De 422 bronbestanden in het Chromebook-pakket kwamen overeen met het universele pakket en met de lokaal gecontroleerde broncode.
- **Mac** · Op een Intel-Mac opende de app vanuit de ZIP en de DMG. De [Mac-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50163326306) controleerde onder meer de webweergave, de geladen contactmodule, lokale lettertypen, de afscherming van de Google-aanmelding en het opnieuw openen van het lokale profiel. De [Mac-testversie](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.85-macos-preview.1) bevat de app en de ingebouwde Node-runtime voor Intel en Apple Silicon. De app is lokaal ondertekend en niet genotariseerd door Apple.

De [controle bij publicatie](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50164787443) vergeleek 174 gedeelde bestanden van de vier reguliere pakketten. De gedownloade bestanden kwamen na publicatie overeen met de geteste pakketten. De updater van 0.6.84 herkende de Windows- en Android-update en sloeg de afzonderlijke Mac-testversie over.

## Grenzen van de controle

De verbinding met een echte Google- of Microsoft-omgeving en de rechten binnen een organisatie zijn niet getest. ManageSieve is met nagebootste verbindingen getest. De TLS-verbinding en uitvoering bij bezorging op een echte hostingserver zijn niet geverifieerd. De ingebouwde servercontrole geeft aan of instellingen kunnen worden opgehaald en opgeslagen. Met een proefbericht kun je daarna de bezorging en het automatische antwoord controleren.

Er is geen fysieke Android-telefoon of Chromebook gebruikt. De Mac-testversie is niet op Apple Silicon gestart.
