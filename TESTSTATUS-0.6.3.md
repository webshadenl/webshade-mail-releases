# Teststatus — Webshade Mail 0.6.3

Deze uitgave maakt de mobiele berichtlezer compacter, met behoud van de ingestelde maillettergrootte en hoog contrast. De onderstaande bron- en browsercontroles zijn uitgevoerd op **9 december 2026**.

## Gerichte geautomatiseerde tests

De gerichte testselectie is afgerond met **47 geslaagde tests, 0 fouten en 0 overgeslagen tests**:

| Onderdeel | Geslaagde tests |
| --- | ---: |
| Lijst- en berichtnavigatie | 29 |
| HTML-nieuwsbrieven | 7 |
| Voorlezen | 11 |

Dit is een gerichte selectie voor de berichtlezer, HTML-weergave en voorlezen; het is geen claim dat de volledige testsuite is uitgevoerd. De broncontrole met `node scripts/check.mjs` heeft **86 JavaScript-bestanden** gecontroleerd; ook de HTML-verwijzingen en het appmanifest zijn in orde.

De geselecteerde tests controleren onder meer de bereikbaarheid van alle acties onder Meer, het behoud van bericht- en voorleesstatus bij een opmaakwijziging, het wachten op bevestiging bij archiveren of verwijderen, focusherstel na acties en het gedrag bij mislukte wijzigingen. De tests voor HTML-weergave en voorlezen behandelen de bestaande filtering van berichtinhoud en het gebruik van lokale Nederlandse stemmen. Deze geautomatiseerde tests vervangen geen proef met een stem op een echt apparaat.

## Browsercontroles

De interface is gecontroleerd in een beheerde Chrome-browser, met een responsieve iframe-weergave en **fictieve demomail**. De gecontroleerde breedtes zijn **320, 390 en 1.363 pixels**. Er was op deze breedtes geen horizontale overloop van de pagina.

| Instelling | Metingen en vastgestelde werking |
| --- | --- |
| 320 pixels, grootste tekstinstelling en hoog contrast | De berichtlezer is 312 pixels breed en de mailinhoud 280 pixels. De mail begint op circa 239,8 pixels onder de bovenrand, inclusief de demobanner. Terug, voorlezen en Meer hebben aanraakdoelen van 44 pixels. |
| 390 pixels, normale tekst | De berichtlezer is 382 pixels breed. Bij het gecontroleerde lange onderwerp begint de mail op circa 203,8 pixels en is de inhoud 350 pixels breed; bij het korte onderwerp zijn dit circa 180,4 en 360 pixels. Deze metingen bevatten de demobanner van 32 pixels hoog. De maillettergrootte is 18 pixels met een regelhoogte van 31,5 pixels. |
| 1.363 pixels, desktop | De berichtlezer is 743 pixels breed. De algemene appkop, afzendergegevens en opmaakknoppen blijven zichtbaar; de compacte mobiele detailweergave is verborgen. |
| Meer bij 320 pixels | Eén kolom, alle acties zichtbaar, knoppen minimaal 44 pixels hoog en geen horizontale overloop in het dialoogvenster. |

Deze afmetingen horen bij de gecontroleerde browserindeling en fictieve berichten. De demobanner is onderdeel van de metingen; het zijn geen afmetingen van een fysieke Android- of Chromebook-installatie.

### Bediening en focus

- Berichtdetails tonen afzender, ontvanger, datum en account. Escape sluit de details en herstelt de focus op de samenvattingsregel.
- Terug herstelt de algemene appkop, zoekbalk en focus op de geselecteerde berichtregel.
- Ctrl+K herstelt de berichtenlijst en richt de focus op zoeken. Een geopend dialoogvenster voorkomt dat deze sneltoets de berichtlezer verbergt.
- Een opmaakwijziging sluit het dialoogvenster en herstelt de focus op Meer. Ook na de steractie krijgt Meer opnieuw de focus.
- Archiveren rondt af voordat de lijst terugkomt; het gearchiveerde demobericht is daarna afwezig en de lijst heeft focus.

### Voorleesbediening tijdens actief voorlezen

De indeling van de statussen **Pauzeren** en **Hervatten** is afzonderlijk gecontroleerd bij 320 pixels breed en de grootste tekstinstelling, met **nagebootste voorleesstatussen**. De balk is daarbij 300 pixels breed en circa 104,1 pixels hoog; Terug blijft 44 pixels breed en de balk loopt horizontaal niet over.

Er was in deze browser geen lokale Nederlandse stem beschikbaar. Echte gesproken audio op een apparaat is daarom niet getest; deze controle betreft de indeling en bereikbaarheid van de bediening.

## Pakketcontroles

Alle vier platformpakketten zijn gecontroleerd tegen broncommit `7ea97b2dfca453b238b7ef804011fd5d9d2e7b5c`. De **volledige gedeelde set van 64 programmabestanden** heeft in Windows, Android, Chromebook/Linux en het handmatige bronpakket exact dezelfde bestandsnamen en inhoud als de bevroren bron. De bron bleef tijdens die vergelijking ongewijzigd.

| Pakket | Uitgevoerde controle |
| --- | --- |
| Windows | Alle 3.126 uitgepakte installerbestanden gecontroleerd tegen manifest en bron. Het startprogramma is gebouwd uit de schone broncommit. De programmaversie, startprogrammaversie en vastgelegde Node.js 24.23.0-runtime zijn gecontroleerd; de installer vermeldt 0.6.3.0. De verpakte serverimports worden opgelost. Het Windows-programma is bij deze controle niet uitgevoerd. |
| Android | Alle 3.082 bestanden in het ingebedde programma komen overeen met bron en productieafhankelijkheden. APK-versie 0.6.3, versiecode 6003, pakket `nl.webshade.mail`, ABI's `arm64-v8a` en `x86_64`. De v2-ondertekening en 16 KiB ZIP-uitlijning zijn gecontroleerd; de APK is niet debuggable en gebruikt het bestaande certificaat. De meegeleverde native bestanden zijn ongewijzigd. |
| Handmatig bronpakket | 213 archiefbestanden; de volledige gedeelde programmabestandenset komt overeen met de bron. |
| Chromebook/Linux | 214 archiefbestanden, waaronder de afzonderlijke LEES-MIJ. De programmaboom van 213 bestanden komt overeen met die van het handmatige bronpakket. |

Testfixtures en privébestanden zijn uitgesloten van de gecontroleerde pakketten. De Windows-installer en het startprogramma hebben geen uitgeverscertificaat. De gecontroleerde SHA-256-vingerafdruk van het behouden Android-ondertekeningscertificaat is:

`553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`

### Grootte en SHA-256 van de releasebestanden

Deze waarden horen bij de gecontroleerde lokale releasebestanden. Zij bevestigen de pakketidentiteit; fysieke installatie, GitHub-publicatie en het live updatepad vallen buiten deze pakketcontrole. De downloadpagina is [release v0.6.3](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.3).

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-0.6.3-Android.apk` | 77085910 | `5e4c2c432a064ab4f5af64297dfe75377c92a5970fcf1f00e80b4f0b4d630c74` |
| `Webshade-Mail-Setup-0.6.3-x64.exe` | 29062974 | `46aa9923e7caf80b4c346ea58926e7b36c8dea8ea4171c23836dc8b7dca51b48` |
| `Webshade-Mail-ChromeOS-0.6.3.zip` | 1771120 | `f606ba6a366c7d93ff526cabdbfdedf1405ced9703ad7ed3016f4bd9a10592dc` |
| `webshade-mail-0.6.3.zip` | 1766676 | `569a59be2b2f5f16ba25165505b5df5325eb417e881981b1f7546ac96455317e` |
| `Webshade-Mail-0.6.3-LEES-MIJ.txt` | 5608 | `38f1fe09c849c8e4da21952e3dba3f96207a8e1f703c3da2e91fb0a4409c2e29` |
| `Webshade-Mail-ChromeOS-0.6.3-LEES-MIJ.txt` | 9813 | `168b99d5c630f69072472174f220ca1c276cafa34085af975985715368ba9488` |
| `SHA256SUMS.txt` | 594 | `99c2dad98bf7da851d08a1cd3565d1a9582f75c4d0d03c995cf04bc82e55d630` |

## Gepubliceerde bestanden en updatercontrole

Release **v0.6.3** is op **9 december 2026 om 09:17 Nederlandse tijd** gepubliceerd als reguliere nieuwste release (GitHub-release-ID `474864048`). De zeven gepubliceerde assets hebben exact dezelfde namen, bestandsgrootten en SHA-256-digests als de gecontroleerde lokale releasebestanden hierboven. De gepubliceerde wijzigingsnotities komen overeen met de voorbereide tekst. De webdemo is eveneens bijgewerkt naar de bron van 0.6.3.

De echte JSON-response van GitHub is daarna ongewijzigd door de Windows-updater verwerkt in een afzonderlijke test op Linux. De gebruikte updater-, beveiligings- en configuratiebestanden zijn byte voor byte gelijk aan die uit 0.6.2. Zowel de handmatige als de automatische controle vanuit geïnstalleerde versie 0.6.2 meldt `available` voor 0.6.3 en kiest de juiste x64-installer, inclusief asset-ID, grootte en SHA-256. De selectie blijft na een gesimuleerde herstart uit de cache beschikbaar. Een installatie die al op 0.6.3 staat meldt `up-to-date`.

De productiecontrole van de installer accepteert de lokale definitieve EXE tegen de gepubliceerde grootte, bestandsherkenning en digest. Deze controle heeft geen installer gedownload of uitgevoerd en is geen fysieke Windows- of Android-updatetest.

## Gebruiksgrenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.3 op Windows, Android of Chromebook uitgevoerd.
- De nieuwsbrief van de gebruiker is niet met dezelfde HTML gereproduceerd; de browsercontrole gebruikt fictieve demomail. Maillettergroottes en de filtering van HTML-berichtinhoud zijn niet gewijzigd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de Google Cloud-appregistratie moet eerst worden ingericht.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.

Bron-, browser- en pakketcontroles vervangen geen installatieproef op een doelapparaat. Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
