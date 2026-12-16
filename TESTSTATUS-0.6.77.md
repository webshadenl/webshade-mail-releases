# Webshade Mail 0.6.77 — Testresultaten

## To Do op de desktop

In Chromium is de extra lijst met voorbeeldmail getest bij een vensterbreedte van 981, 1024 en 1440 pixels. Op 384 en 760 pixels bleven de knop en het paneel buiten beeld. In de geteste standaardweergave waren de To Do-regels 43 pixels hoog. De gewone regels met berichtvoorbeeld en bijlage waren 125 pixels hoog.

- Via de knop naast de maptitel en via Instellingen kon de lijst aan en uit. De vier posities zijn met muisbewegingen en nagebootste aanraakgebaren getest. De plaats kon ook via de titel en de instellingen worden gekozen. Na opnieuw openen bleven de positie, zichtbaarheid en het filter behouden.
- Een test met drie gelijknamige accounts, berichten met gelijke nummers en een tijdelijk versleuteld profiel leverde 84 unieke inboxberichten op. Daarvan hadden er 63 een ster en 42 een openstaand vlaggetje. De 21 berichten met beide markeringen stonden één keer in de gecombineerde lijst. De controle omvatte berichten van ruim een jaar oud, een gemarkeerd bericht buiten de inbox en het laden van de volgende pagina.
- Het accountadres maakte accounts met dezelfde naam herkenbaar. Bij openen en beantwoorden werd het juiste account gekozen. De proef is herhaald met de app uit het Windows-pakket en gesimuleerde mailservers. Er is geen mail verzonden.
- In de voorbeeldomgeving bleef **Verzonden** staan tijdens archiveren en ongedaan maken vanuit een andere inbox. Ook **Alle inboxen**, de donkere weergave en het afzonderlijke leesvenster zijn gecontroleerd.

## Gedeelde onderdelen

De syntaxis van 146 JavaScript-bestanden, het appmanifest en de HTML-verwijzingen zijn gecontroleerd. De vier pakketten komen op alle 155 gedeelde bestanden overeen. Lokaal slaagden 666 tests. De twee Android-opstarttests die Unix-sockets vereisen zijn afzonderlijk uitgevoerd op GitHub. [De Android-interface en Windows-systeemvakapp](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49811489185) zijn gebouwd voor 0.6.77.

## Android en ChromeOS

De APK heeft versiecode 6080 en hetzelfde ondertekeningscertificaat als 0.6.76. De update vanaf 0.6.76, starten, herstarten, de terugknop en het teruggebaar zijn op [Android 12L](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49816163062/job/153485901158) en [Android 16](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49817638236/job/153491099900) geslaagd. Op [de eerste Android 16-emulator voor dit pakket](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49816163062/job/153485901753) blokkeerde een melding van Pixel Launcher de proef. De test is met dezelfde APK op een nieuwe emulator van 864 × 1920 pixels herhaald. De Linux-testmachines doorliepen elk 145 gerichte tests zonder overgeslagen onderdelen. De ChromeOS-zip is uitgepakt en gecontroleerd. De tests gebruikten geen fysieke telefoon of Chromebook.

## Windows

De [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49816163062/job/153485901744) draaide op een nieuwe Windows Server 2022 x64-testmachine. Installeren, de twee snelkoppelingen, herstel van een gewijzigd bestand, profielbehoud, openen via het systeemvak, herstarten en verwijderen zijn gecontroleerd. De 3.384 bestanden in de MSI kwamen overeen met het bouwresultaat.

Defender met definities 1.467.26.0 meldde geen bedreigingen bij de controle van de MSI en de geïnstalleerde bestanden voor en na herstel. De Node-runtime had een geldige OpenJS-handtekening. **De MSI en de systeemvakapp hebben geen digitale handtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Laat Defender ingeschakeld en laat een geblokkeerd bestand in quarantaine.

## Controlegetallen

| Bestand | SHA-256 |
| --- | --- |
| SHA256SUMS.txt | `51d61f8975f87a5fb0a99e6545c688bc831dab27a12ef980cd50c718db5ad19d` |
| Webshade-Mail-0.6.77-Android.apk | `f6f3cd1b96c884cf514bd5f1fd60fe6b0aa2dcf5c321164f618fe1a9c9c9763d` |
| Webshade-Mail-ChromeOS-0.6.77.zip | `d57e31d2fefd8779ab8c67acea4b54906164cf801354f9f08a78de6c2a5ea716` |
| Webshade-Mail-Setup-0.6.77-x64.msi | `ee61c1372afb9b1a47e4ba592f7802403f6f44e7d149cb8de383c78294f0172d` |
| webshade-mail-0.6.77.zip | `5df5afb07cf3bf74f01a039663468dcf2eaca9c7b0dbfcba39f2edf3c6614cdb` |
