# Webshade Mail 0.5.3 — Android-diagnosetest

**Alleen een Android-testuitgave, bedoeld voor publicatie als prerelease `v0.5.3`.** De reguliere downloads voor Windows, Chromebook/Linux en de website blijven **0.5.2**. De stabiele updater biedt deze prerelease niet automatisch aan.

## Waarom deze testuitgave?

Op een ASUS C433T is gemeld dat het Android-startscherm verschijnt en daarna verdwijnt. De exacte oorzaak is nog niet bevestigd. Versie 0.5.3 voegt zichtbare opstartinformatie en een diagnoseverslag toe om vast te stellen waar het starten stopt. **Dit is geen bevestiging dat het verdwijnen van het venster is opgelost of dat de oorzaak een crash is.**

Het native startscherm met versie en diagnoseknoppen wordt gemaakt vóór de WebView en de Node-runtime starten. Daardoor hangt die bediening niet af van een werkende mailinterface. **Diagnose kopiëren** en **Diagnose opslaan** zijn de namen van de knoppen.

De diagnose richt zich op:

- de geïnstalleerde appversie en het buildnummer;
- een afzonderlijke controle of de meegeleverde Node-runtime haar versie kan teruggeven, met een grens van maximaal 20 seconden;
- herkenbare opstartfasen voor runtimecontrole, programmavoorbereiding en backendstart, met maximaal 180 seconden voor de backendstart;
- vaste codes voor bootstrap, imports, profielvergrendeling, configuratie, serverstart en gereedmelding;
- een begrensd diagnoseverslag dat vanuit het native startscherm kan worden gekopieerd of opgeslagen.

Het verslag is bedoeld voor app-/runtimeversie, Android-API, architectuur, tijdstempels en vaste fase-/foutcodes. Er worden geen ruwe console-uitvoer, mailboxgegevens, installatiecode of profielpaden in opgenomen. De About-pagina gebruikt voortaan de versiemelding van de actieve lokale sessie; de online demo houdt 0.5.2 als fallback.

## Installeren als testupdate

Het bedoelde bestand is **Webshade-Mail-0.5.3-Android.apk** op de afzonderlijke [0.5.3-prereleasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.3). Gebruik alleen de ondertekende APK die daar daadwerkelijk wordt gepubliceerd. De [compacte testinstructies](ANDROID-TEST-0.5.3.md) beschrijven de installatie en het vastleggen van de laatste fase.

Bij een bestaande installatie moet de APK dezelfde appidentiteit en ondertekeningssleutel hebben. Installeer de update over de bestaande app. **Verwijder Webshade Mail niet en wis de appopslag niet:** daarmee zou ook het private mailprofiel verdwijnen. Maak vooraf een profiel-export als de huidige app nog bereikbaar is. Een melding over een afwijkende ondertekening is geen reden om de app te verwijderen.

### Chromebook met een al ingerichte ADB-route

Als ADB op je Chromebook al is ingericht en APK-installatie is toegestaan, voer je vanuit de map met de APK uit:

```bash
adb connect arc
adb -s arc:5555 install -r Webshade-Mail-0.5.3-Android.apk
```

Bevestig de Android-toestemming voor de ADB-verbinding als die wordt gevraagd. `-s arc:5555` kiest expliciet de Android-omgeving van de Chromebook. Voor een ander, via ADB aangesloten Android-apparaat volg je de [testinstructies](ANDROID-TEST-0.5.3.md).

De optie `-r` vraagt om vervanging van de bestaande app met behoud van de appgegevens. Android controleert de pakketidentiteit en ondertekening. ChromeOS-installatievoorwaarden en apparaatbeleid blijven gelden; de testuitgave staat niet in de Play Store. Zie ook [de Android-handleiding](ANDROID-APK.md).

## Teststatus

De Node-tests telden **194 gevallen: 192 geslaagd en 2 overgeslagen wegens een AF_UNIX-beperking van de testhost**. De afzonderlijke JVM-tests voor de diagnosehelpers hebben **21 geslaagde gevallen**. Dit zijn bron- en helpercontroles.

**De Java/APK-bouw is geslaagd en de ondertekende 0.5.3-APK is gecontroleerd.** De APK-signatuurcontrole met v2 slaagt en gebruikt hetzelfde RSA-3072-certificaat als 0.5.2. Het pakket is `nl.webshade.mail`, versie `0.5.3` met buildnummer `5003`, bevat ARM64 en x86-64 en heeft Android API 26 als minimum en API 36 als target. De native bestanden komen overeen met de gecontroleerde hashes. Het bestaande 0.5.2-APK-bestand is ongewijzigd.

Het gecontroleerde bestand is **74.316.482 bytes** groot en heeft SHA-256:

```text
a5c41edadbbbee0ee4f105ebcfbd4557a724e91d2baee2a1b318eb984693ace0
```

De publicatie van deze APK als afzonderlijke prerelease volgt apart. Een geslaagde bouw of runtimecontrole bewijst niet dat de volledige APK-interface werkt. Een succesvolle start en volledige werking op de ASUS C433T of een andere echte Chromebook zijn nog niet bevestigd.

Deze uitgave is bedoeld om de foutfase zichtbaar te maken. De bestaande functies, profielopslag en de opstartgrens van maximaal 180 seconden tijdens de backendstart blijven het uitgangspunt. De [algemene wijzigingen en grenzen van 0.5.2](RELEASE-NOTES-0.5.2.md) blijven van toepassing.
