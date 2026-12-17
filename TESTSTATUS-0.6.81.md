# Testresultaten voor Webshade Mail 0.6.81

## Berichten selecteren op de telefoon

In de [browserproef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50014680537) gebruikte Chrome een inbox met fictieve berichten. De proef stuurde aanraakgebeurtenissen naar de mobiele weergave en controleerde de aangevinkte berichten, het aantal in de werkbalk en de aanvragen om een bericht te openen.

| Handeling | Resultaat |
| --- | --- |
| Een bericht vasthouden en loslaten | Het bericht kreeg een vinkje. Het contextmenu bleef dicht en het bericht bleef ongeopend. |
| Tijdens het vasthouden al een menuverzoek van de browser ontvangen | Het eerste bericht werd precies één keer geselecteerd. |
| Een tweede bericht aantikken en het eerste opnieuw aantikken | Het aantal geselecteerde berichten ging van één naar twee en terug naar één. |
| Op **Klaar** tikken | De selectiebalk en vinkjes verdwenen. |
| Twee berichten selecteren en **Terug** gebruiken | Beide vinkjes verdwenen en de inbox bleef open. |
| Door de lijst scrollen of een korte veeg opzij maken | Er verscheen geen menu of selectie. |
| Kort tikken buiten de selectiestand | Alleen het aangetikte bericht ging open. |
| Rechtsklikken of Shift+F10 gebruiken op de desktop | Het contextmenu verscheen. |

De proef gebruikte vensters van 390 × 844, 360 × 800 en 1440 × 900 pixels. Voor **Terug** stuurde een gesimuleerde Android-app een bericht naar de meegeleverde WebView-koppeling. Dit controleert hoe de interface de terugactie verwerkt. Er is geen fysieke telefoon of Chromebook gebruikt.

[Bekijk de berichtenlijst met twee aangevinkte proefberichten](screenshots/0.6.81-mobiel.png)

Alle [685 tests van de gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50013782215/job/154169695562) zijn geslaagd. Er zijn geen tests overgeslagen. De browserproef controleerde ook dat wachtrijmeldingen en mislukte synchronisaties geen pictogram naast de accountnaam tonen en dat de synchronisatiegegevens bij het juiste account staan.

In een aanvullende proef met de vrijgegeven broncode hadden twee berichten in **Alle inboxen** hetzelfde interne berichtnummer bij verschillende accounts. Ze konden onafhankelijk van elkaar worden geselecteerd. Een vertraagde selectie na het wisselen van map werd genegeerd.

## Installatie

- **Android** · De APK heeft pakketnaam `nl.webshade.mail`, versiecode 6084 en hetzelfde certificaat als 0.6.80. De v2- en v3-handtekeningen en de uitlijning zijn gecontroleerd.
- **Windows x64** · De [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50013782215/job/154170598283) controleerde installatie, herstel, snelkoppelingen, herstarten en verwijderen. Bij de upgrade van 0.6.80 naar 0.6.81 bleef het proefprofiel behouden. Defender meldde bij deze test geen bedreigingen voor de MSI en de geïnstalleerde bestanden. De MSI en de systeemvakapp hebben geen digitale uitgevershandtekening van Webshade.
- **Alle vier de reguliere pakketten** · De [pakketcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50014873733) vergeleek 155 gedeelde bestanden in de MSI, de APK en beide ZIP-bestanden. De openbare downloads kwamen byte voor byte overeen met de geteste pakketten. De updater van 0.6.80 herkende de Windows- en Android-update en sloeg de Mac-testversie over.

## Mac

De [Mac-testversie voor macOS 14 en hoger](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.81-macos-preview.1) is beschikbaar als ZIP en DMG. De [Mac-controle](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50013782372) opende de app vanuit beide bestanden met een tijdelijk profiel op Intel. Het aanmeldscherm verscheen in WebKit. De downloads zijn na publicatie vergeleken met de geteste bestanden.

De app en de ingebouwde mailmotor bevatten code voor Intel en Apple Silicon. Alleen op Intel is het starten getest. De lokale ad-hocondertekening is gecontroleerd. Een Developer ID van Webshade en Apple-notarisatie ontbreken. Aanmelden bij een echte provider, OAuth en native meldingen zijn op de Mac nog niet in de praktijk getest.
