# Webshade Mail 0.6.76 — Testresultaten

## Handtekeningen per account

In Chromium is de knop getest bij drie voorbeeldaccounts op 320, 384, 760, 1024 en 1440 pixels breedte. De controles omvatten de accountlijst, **Account bewerken**, het wisselen van account in de editor, het opslaan van een handtekening en annuleren bij onopgeslagen wijzigingen. Bij een nieuw account blijft de knop verborgen totdat het account is opgeslagen.

In een extra proef met het programma uit het Windows-pakket zijn drie testaccounts met dezelfde weergavenaam gebruikt. Vanuit **Alle inboxen** is de eerste handtekening voor het tweede account gemaakt. Na het opslaan en opnieuw laden stond de wijziging in het versleutelde profiel van het juiste account. De andere handtekeningen bleven gelijk. De gecombineerde inbox bleef open. Deze proef gebruikte een lokale testomgeving met gesimuleerde mailservers.

## Gedeelde onderdelen

De syntaxis van 145 JavaScript-bestanden, het appmanifest en de HTML-verwijzingen zijn gecontroleerd. De vier pakketten komen op alle 153 gedeelde bestanden overeen. Lokaal slaagden 662 tests. De twee Android-opstarttests die Unix-sockets vereisen zijn afzonderlijk uitgevoerd op GitHub. [De Android-interface en de Windows-systeemvakapp](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49807290937) zijn gebouwd voor 0.6.76.

## Android en ChromeOS

De APK heeft versiecode 6079 en hetzelfde ondertekeningscertificaat als 0.6.75. De update vanaf 0.6.75, starten, herstarten en de terugknop zijn op [Android 16](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49808818355/job/153460076287) en [Android 12L](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49809837955/job/153463650851) geslaagd. Bij de eerste 12L-proef liep Pixel Launcher vast voordat Webshade opende. De herhaling gebruikte dezelfde APK en een nieuwe emulator. De twee Linux-testmachines doorliepen elk 139 gerichte tests. De ChromeOS-zip is uitgepakt en gecontroleerd. Er is geen fysieke telefoon of Chromebook gebruikt.

## Windows

De [Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49808818355/job/153460075639) draaide op een nieuwe Windows Server 2022 x64-testmachine. Installeren, de twee snelkoppelingen, herstel van een gewijzigd bestand, profielbehoud, openen via het systeemvak, herstarten en verwijderen zijn gecontroleerd. De 3.380 bestanden in de MSI kwamen overeen met het bouwresultaat.

Defender met definities 1.467.24.0 meldde geen bedreigingen bij de controle van de MSI en de geïnstalleerde bestanden voor en na herstel. De Node-runtime had een geldige OpenJS-handtekening. **De MSI en de systeemvakapp hebben geen digitale handtekening van Webshade.** Windows kan ‘Onbekende uitgever’ melden. Laat Defender ingeschakeld en laat een geblokkeerd bestand in quarantaine.

## Controlegetallen

| Bestand | SHA-256 |
| --- | --- |
| SHA256SUMS.txt | `7a50722d62b78e240eec6d9301b1f65784a7d746b402b89cc960c90c2ebc6306` |
| Webshade-Mail-0.6.76-Android.apk | `df1a995d5ba14305f04e4f38ad2df1b9f3d4676b2cba0e6ae5e86e9554c7b52d` |
| Webshade-Mail-ChromeOS-0.6.76.zip | `cc5dc471132cd11facb7beba7495701497d39a70c9350fa5c466f8358b670719` |
| Webshade-Mail-Setup-0.6.76-x64.msi | `0cb848a3f5c0eca05e471d09efb618755ffbb4986d2516064858dcf146f4ab4d` |
| webshade-mail-0.6.76.zip | `8a1728fd359336af7a24b5f328c11c40ae91c005a0f463720bcaa94c99407bdc` |
