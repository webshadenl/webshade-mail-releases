# Webshade Mail 0.5.4 — Android-opstartpatch als testuitgave

**Alleen een Android-testuitgave, bedoeld voor publicatie als prerelease `v0.5.4`.** De reguliere Windows-, Chromebook/Linux- en websitedownloads blijven **0.5.2**. De stabiele updater biedt deze prerelease niet automatisch aan. De [diagnose-uitgave 0.5.3](RELEASE-NOTES-0.5.3.md) blijft als historie beschikbaar.

## Aanleiding en lokaal aangetoonde codefout

In een nieuw diagnoseverslag uit een **Android-omgeving met API 37 en ARM64** slaagt de voorafgaande Node-versiecontrole. Het eigenlijke mailproces stopt vervolgens na ongeveer 130 milliseconden met exitcode 0, zonder een bootstrapfase te melden. Dat verslag bevestigt op zichzelf niet welk bestandspad op dat apparaat de oorzaak is.

Met het ongewijzigde 0.5.3-startscript is lokaal een passende codefout gereproduceerd. De controle of het script rechtstreeks werd gestart, vergeleek twee paden als tekst. Hetzelfde bestand via een padalias kon daardoor als een gewone import worden behandeld. Node sloot dan zonder foutmelding af en het mailprogramma werd niet gestart.

De reproductie gebruikte bewust ongeldige testopslag, zodat er geen echt mailprofiel of mailserver hoefde te starten:

| Aanroep van hetzelfde bestand | Geobserveerd resultaat met 0.5.3 |
| --- | --- |
| Direct pad | Bootstrapfase en de verwachte configuratiefout, exitcode 1 |
| Symlink naar dezelfde programmamap | Exitcode 0, geen fase en geen uitvoer |

**De fout in de padvergelijking is hiermee lokaal aangetoond.** Dat precies deze padalias het nieuwe apparaatverslag verklaart, blijft een gevolgtrekking totdat de bijgewerkte APK op dat apparaat is getest.

## Wijziging in de patch

De patch gebruikt `import.meta.main` wanneer Node daarvoor een booleaanse waarde levert. Voor Node 24.0/24.1 vergelijkt de fallback de canonieke bestandspaden met `realpath`. Daardoor wordt hetzelfde rechtstreeks gestarte bestand ook via een padalias herkend. Een gewone import start het mailprogramma nog steeds niet automatisch.

**De lokale oplossing is bevestigd:** na de wijziging bereiken zowel het directe pad als de alias dezelfde bootstrapdiagnose en de verwachte exitcode 1 bij bewust ongeldige testopslag. Nieuwe subprocess-regressies controleren zowel de native herkenning als de fallback en het zonder starten importeren.

De bestaande native opstartfasen en de knoppen **Diagnose kopiëren** en **Diagnose opslaan** blijven beschikbaar. De afzonderlijke runtimecontrole heeft maximaal 20 seconden; voor de backendstart geldt maximaal 180 seconden. Er is voor deze test geen nieuwe Node-installatie in de Linux-omgeving nodig: de APK bevat haar eigen Android-runtime.

## Installeren als update

Het ondertekende en gecontroleerde bestand **Webshade-Mail-0.5.4-Android.apk** is voorbereid voor de afzonderlijke [0.5.4-prereleasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.4). Het is daar beschikbaar zodra de publicatie is afgerond. Gebruik uitsluitend die gepubliceerde APK.

Installeer over de bestaande 0.5.2- of 0.5.3-app met dezelfde appidentiteit en ondertekeningssleutel. **Verwijder Webshade Mail niet en wis de appopslag niet.** Een normale update behoudt het private profiel. Maak vooraf een profiel-export als de huidige app nog opent.

Op een Chromebook waarop ADB al is ingericht en deze installatie is toegestaan, voer je vanuit de map met de APK na elkaar uit:

```bash
adb connect arc
adb -s arc:5555 install -r Webshade-Mail-0.5.4-Android.apk
```

Bevestig de Android-toestemming voor de ADB-verbinding als die wordt gevraagd. `-s arc:5555` selecteert de Android-omgeving; `-r` vervangt de bestaande app met behoud van appgegevens. Bij een ondertekeningsfout stop je en bewaar je de melding. De [compacte testinstructies](ANDROID-TEST-0.5.4.md) beschrijven ook andere Android-apparaten en het bewaren van de diagnose.

## Teststatus en volgende controle

De lokale reproductie én de oplossing voor padaliases zijn bevestigd. De volledige Node-testsuite telt **196 gevallen: 194 geslaagd, 0 mislukt en 2 bestaande skips door AF_UNIX/EPERM-beperkingen van de testhost**. De gerichte Android-starttests geven **9 geslaagd en dezelfde 2 hostskips**; de nieuwe subprocess-regressies omvatten de native en fallbackvarianten. De controles van 56 JavaScriptbestanden, HTML en het appmanifest slagen. De code is daarnaast gereviewd.

De ondertekende release-APK is gebouwd en de APK-v2-signatuurcontrole slaagt. Het RSA-3072-certificaat is hetzelfde als bij 0.5.2 en 0.5.3. Pakket: `nl.webshade.mail`, versie **0.5.4**, buildnummer **5004**, architecturen **ARM64 en x86-64**, minimaal Android API **26**, target API **36**. De 2.994 bestanden in het ingebouwde programmapakket komen overeen met de bron; ook de archief-CRC is gecontroleerd.

Het gecontroleerde APK-bestand is **74.316.674 bytes** groot en heeft SHA-256:

```text
e42c93e5115ab046a02b77a9279e36fd2defbb56a7a66450b9ff34b02db111bd
```

Certificaat-SHA-256, gelijk aan de vorige twee APK-uitgaven:

```text
553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4
```

**Een succesvolle start en volledige werking van de 0.5.4-interface op het apparaat uit het API 37/ARM64-verslag of op een echte Chromebook zijn nog niet bevestigd.** De geslaagde bron-, bouw- en integriteitscontroles bewijzen niet de uitkomst op dat apparaat.

Open na installatie de Android-app en controleer de getoonde versie. Meld of de mailinterface opent. Zo niet, geef de laatste fase, foutcode en het gekopieerde of opgeslagen diagnoseverslag door. `node --version` in Linux en een localhost-adres in de gewone Chrome-browser testen deze APK niet: de Android-app gebruikt haar eigen runtime en een wisselende lokale poort.
