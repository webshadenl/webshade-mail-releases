# Teststatus — Webshade Mail 0.6.2

Deze uitgave maakt de mobiele agenda compacter, met behoud van Dag, Week, Werkweek, Maand, tekstvergroting en hoog contrast.

## Geautomatiseerde broncontroles

**41 gerichte tests voor de kalenderindeling en interface zijn geslaagd.** De broncontrole met `node scripts/check.mjs` heeft **86 JavaScript-bestanden** gecontroleerd; ook de HTML-verwijzingen en het appmanifest zijn in orde. Testaantallen uit eerdere uitgaven zijn niet als nieuwe resultaten overgenomen.

## Browsercontroles

De gedeelde interface is gecontroleerd in browservensters van **320 en 390 pixels** breed en op een desktopbreedte van **1.363 pixels**. Normale en de grootste tekstinstelling zijn meegenomen; hoog contrast bleef behouden. De pagina kreeg geen horizontale overloop.

| Onderdeel | Vastgestelde werking |
| --- | --- |
| Mobiel, normale tekst | Een uurvak is 48 pixels hoog. De basisbreedte van een dagkolom is 100 pixels; de gecontroleerde dag met twee overlappende afspraken is 104 pixels breed. |
| Zichtbaar agendagebied bij 390 pixels breed | Het tijdrooster begint ongeveer 297 pixels onder de bovenrand van het browservenster en het zichtbare agendagebied is 516 pixels hoog. |
| Mobiel, grootste tekstinstelling | Een uurvak is 54 pixels hoog en de basisbreedte van een dagkolom is 112,5 pixels. |
| Maand | Zeven kolommen. De datumvakken zijn 56 pixels hoog bij normale tekst en 63 pixels bij de grootste tekstinstelling. Het gecontroleerde decemberrooster is bij die grootste instelling 355 pixels hoog. |
| Hoofdknoppen | Minimaal 44 pixels hoog. |
| Geen afspraken voor hele dagen | De lege strook neemt 0 pixels hoogte in. |
| Datum en aantalbadge | Een datum met afspraakaantal opent de dagweergave. |
| Afspraakbediening | Afspraakdetails en het formulier voor een nieuwe afspraak openen. |
| Desktop, Werkweek | Vijf dagen; bij de grootste tekstinstelling zijn de uurvakken 94,5 pixels hoog. |

Deze afmetingen zijn metingen van de gecontroleerde browserindeling. De tekstinstelling en beschikbare schermruimte bepalen de indeling; de waarden zijn geen metingen van een fysieke Android- of Chromebook-installatie.

## Pakketcontroles

De vier platformpakketten zijn opgebouwd uit broncommit `7a4f2a4995bab56bf24cc7c7623b588cb957109c`. **Alle 64 gecontroleerde gedeelde programmabestanden zijn byte voor byte gelijk** in Windows, Android, het Chromebook/Linux-pakket en het handmatige bronpakket, en komen overeen met de bevroren bron. Alle gecontroleerde pakketversies zijn **0.6.2**.

| Pakket | Uitgevoerde controle |
| --- | --- |
| Windows | 3.124 uitgepakte bestanden vergeleken met manifest en bron. Het startprogramma is gebouwd uit de schone broncommit. Programmaversie, startprogrammaversie, vastgelegde Node-runtime en het oplossen van serverimports zijn gecontroleerd. De installer vermeldt 0.6.2.0. Het Windows-programma is bij deze controle niet uitgevoerd. |
| Android | 3.082 bestanden in het ingebedde programma vergeleken met de bron; programmamanifest en archief-CRC geldig. APK-versie 0.6.2 met `versionCode` 6002 en de meegeleverde arm64- en x86-varianten. |
| Handmatig bronpakket | 211 bestanden; ZIP-integriteit en overeenkomst met de bron gecontroleerd. |
| Chromebook/Linux | ZIP-integriteit gecontroleerd; de programmaboom komt overeen met die van het handmatige bronpakket. |

De Windows-installer en het startprogramma hebben geen uitgeverscertificaat. De APK gebruikt het bestaande Android-ondertekeningscertificaat met SHA-256-vingerafdruk:

`553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`

### Grootte en SHA-256 van de releasebestanden

Deze waarden horen bij de gecontroleerde releasebestanden en komen overeen met de bestandsgroottes en SHA-256-digests die GitHub voor alle zeven gepubliceerde assets teruggeeft. De downloadpagina is [release v0.6.2](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.2).

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-0.6.2-Android.apk` | 77084346 | `086848406575f2dcea638ddddda731174a902332a2c78be137f97a4c37cf351f` |
| `Webshade-Mail-0.6.2-LEES-MIJ.txt` | 9657 | `0e40b71ff1299659a6c96a1041fcd0abfd42e3de74e7d925da0564387348b502` |
| `Webshade-Mail-ChromeOS-0.6.2-LEES-MIJ.txt` | 10138 | `f2ce8f55a111321f168c174e851c9caa282acd136430a0b6e8e33436aab6900b` |
| `Webshade-Mail-ChromeOS-0.6.2.zip` | 1765191 | `25bcead4b137a1d8db1ebeb8efbe543991bc0f160399d7db445e73f3c488b60d` |
| `Webshade-Mail-Setup-0.6.2-x64.exe` | 29065730 | `df7d3ee3d7602b9e619892adc9bfbff8fdbda4eb12fa9d8b8670a862530ededb` |
| `webshade-mail-0.6.2.zip` | 1760643 | `6db104346a06357e9c8db2745eeb89f707a734d6a1cd05caf059317486e7c0a0` |
| `SHA256SUMS.txt` | 594 | `58ae629792b0b4020afea829e2125b68dcc895c1d69116aa065b158938789e49` |

## GitHub-publicatie en updateherkenning

Op **8 december 2026** gaf de live GitHub-API voor de nieuwste release **v0.6.2** terug, met release-ID **474357092**. De release is gepubliceerd als reguliere uitgave: geen concept en geen prerelease. Alle **zeven assets** hebben de status `uploaded`; de bestandsgrootte en SHA-256-digest van iedere asset komen overeen met het gecontroleerde lokale bestand.

De ongewijzigde updatercode uit **0.5.2** is lokaal uitgevoerd met deze opgeslagen live GitHub-metadata. Beide controles slaagden:

| Doelplatform | Herkende update | Geselecteerd bestand |
| --- | --- | --- |
| Windows | 0.6.2, status `available` | `Webshade-Mail-Setup-0.6.2-x64.exe` |
| Android | 0.6.2, status `available` | `Webshade-Mail-0.6.2-Android.apk` |

De geselecteerde bestanden, groottes en SHA-256-waarden kwamen overeen met de releasebestanden. De gebruikte testprofielen en profielselectie bleven ongewijzigd. Deze controle bevestigt de updateherkenning door de oude code op basis van de gepubliceerde metadata. Tijdens deze lokale uitvoering zijn **0 netwerkverzoeken, 0 downloads en 0 installaties** uitgevoerd; de oorspronkelijke live metadata is vooraf afzonderlijk opgehaald.

## Gebruiksgrenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.2 op Windows, Android of Chromebook uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de Google Cloud-appregistratie moet eerst worden ingericht.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.

Bron-, browser- en pakketcontroles vervangen geen installatieproef op een doelapparaat. Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
