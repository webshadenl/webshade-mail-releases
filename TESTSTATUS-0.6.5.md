# Teststatus — Webshade Mail 0.6.5

Deze uitgave past de vaste statusregel boven de berichtenlijst aan en voegt een standaardopmaakvoorkeur en een klein opmaakicoon naast voorlezen toe.

## Gerichte geautomatiseerde tests

De gecombineerde gerichte testselectie is afgerond met **45 geslaagde tests, 0 fouten en 0 overgeslagen tests**. De selectie controleert onder meer de positie en werking van het opmaakicoon, het bewaren van de standaardopmaak, een tijdelijke keuze voor het geopende bericht, een gewijzigde voorkeur tijdens een trage lokale leesactie en profielvoorkeuren bij export en import. Ook bestaande lokale lees-, cache- en navigatiepaden zijn meegenomen.

De broncontrole voor **87 JavaScript-bestanden**, de HTML-verwijzingen en het appmanifest is geslaagd.

Dit is een gerichte selectie. Testresultaten, snelheidsmetingen en pakketcontroles van eerdere versies zijn niet als nieuwe resultaten overgenomen; er wordt geen volledige testsuite geclaimd.

## Browsercontrole van de vaste statusregel

De **productiefrontend** is gecontroleerd met een tijdelijke, geïsoleerde simulatie van de lokale API en fictieve mailgegevens. De hoogtemetingen zijn per vaste vensterbreedte, tekstinstelling en contrastinstelling vergeleken tussen verschillende statussen.

| Browserinstelling | Gecontroleerde statussen | Hoogte lijstkop | Bovenkant berichtenlijst | Hoogte statusregel | Verschuiving tussen statussen |
| --- | --- | ---: | ---: | ---: | ---: |
| 390 pixels, grote tekst en hoog contrast | Bezig, fout, gepauzeerd en rust | 109,5 px | 333,5 px | 22,5 px | **0 px** |
| 320 pixels, grootste tekstinstelling en hoog contrast | Bezig, fout en rust; ook een lokale lijst die pas na 6 seconden beschikbaar komt | 111 px | 348 px | 24 px | **0 px** |
| 1.100 pixels, normale tekst en standaardcontrast | Bezig en rust | 104 px | 347 px | 18 px | **0 px** |

Bij de controle op 320 pixels was er geen horizontale overloop. Deze waarden beschrijven de gecontroleerde browserindeling, niet de uitvoering op een fysieke telefoon of Chromebook.

## Opmaakicoon en opgeslagen voorkeur

Het opmaakicoon naast voorlezen is gemeten op **44 × 44 pixels**. Op desktop stonden beide knoppen op dezelfde verticale positie. Op 320 pixels met de grootste tekstinstelling pasten zij zonder overlap binnen een bovenbalk van 310 pixels breed en 53 pixels hoog.

Bij **Instellingen → Leesbaarheid & typen** waren de twee keuzerondjes voor Leesbare opmaak en Originele opmaak aanwezig. De keuze **Originele opmaak** bleef behouden na sluiten en opnieuw openen van Instellingen.

Een wissel naar Leesbare opmaak voor alleen het geopende bericht wijzigde de toestand `aria-pressed` en de knoptoelichting (`title`). Tijdens die gemeten wissel bleven de aanvraagcounters gelijk:

| Counter in de geïsoleerde API-simulatie | Voor | Na |
| --- | ---: | ---: |
| Berichtinhoud ophalen | 1 | 1 |
| Berichtenlijst ophalen | 2 | 2 |
| Status ophalen | 30 | 30 |
| Synchronisatie starten | 0 | 0 |
| Externe aanvragen | 0 | 0 |

Het volgende geopende bericht gebruikte opnieuw de opgeslagen standaard **Originele opmaak**. De tijdelijke keuze voor het ene bericht wijzigde dus de standaardvoorkeur niet.

## Bouw- en pakketcontroles

De vier pakketten zijn gecontroleerd tegen de bevroren broncommit `c8df1a27474b41f849b8dd08ca8be251893144ac`. De **64 gedeelde programmabestanden** hebben in alle vier pakketten exact dezelfde bestandsnamen en inhoud als die bron. Testfixtures en privébestanden zijn uitgesloten.

| Pakket | Vastgesteld resultaat |
| --- | --- |
| Windows | Alle 3.130 uitgepakte installerbestanden komen overeen met manifest en bron. Het startprogramma is gebouwd uit de schone broncommit. Versie 0.6.5.0, runtime en serverimports zijn gecontroleerd. Het Windows-programma is bij deze controle niet uitgevoerd. |
| Android | 3.082 programmabestanden komen overeen met bron en productieafhankelijkheden. Versie 0.6.5, code 6005, `arm64-v8a` en `x86_64`; v2-ondertekening, 16 KiB ZIP-uitlijning en behoud van het bestaande certificaat gecontroleerd. De native bestanden zijn ongewijzigd. |
| Handmatig bronpakket | 218 archiefbestanden; de gedeelde programmabestanden komen exact overeen met de bron. |
| Chromebook/Linux | 219 archiefbestanden: dezelfde programmaboom van 218 bestanden plus de afzonderlijke LEES-MIJ. |

Het behouden Android-certificaat heeft SHA-256-vingerafdruk `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De Windows-installer en het startprogramma hebben geen uitgeverscertificaat. Siteversie **18** is gepubliceerd vanuit dezelfde broncommit, met behoud van de bestaande doelgroep.

### Grootte en SHA-256

Deze waarden horen bij de gecontroleerde releasebestanden en komen overeen met de bestandsgroottes en SHA-256-digests die GitHub voor alle zeven gepubliceerde assets teruggeeft. `SHA256SUMS.txt` bevat de controlesommen van de zes overige downloadbestanden; de hash van dat checksumbestand zelf staat hieronder. De onderstaande publicatie- en updatercontrole staat los van een fysieke installatie op een doelapparaat.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.5-x64.exe` | 29073055 | `064c25cb6db4c546c0eba50d2aa77d2a2014548938794a9fef1dec86a6ae6a12` |
| `Webshade-Mail-0.6.5-Android.apk` | 77094666 | `be80f405d0a02ab7f43ffbdf6be26a33c2eba9ab543ac1c84bec2f74014ba521` |
| `webshade-mail-0.6.5.zip` | 1793082 | `aa9cd0e5afa2295cf0eed548e184418118c5e5e33b68249ca19b2b4331996de4` |
| `Webshade-Mail-ChromeOS-0.6.5.zip` | 1797552 | `f14b34f4df17a020d63454e2fc6889b47e25cfc88890b25d30e6afcb6d133a07` |
| `Webshade-Mail-0.6.5-LEES-MIJ.txt` | 7762 | `e828ad9a1e60e6d7a0e5a9c47b045cfb10008d6e8646465f3480895ce81bb809` |
| `Webshade-Mail-ChromeOS-0.6.5-LEES-MIJ.txt` | 9950 | `738531d00151c4157aaae7ab4d5b72b1590c3f0469546e79ef23bf14405758a9` |
| `SHA256SUMS.txt` | 594 | `33af303d9837086921534c40191ff55ee0ef3a28745d44da64fd635528062308` |

## GitHub-publicatie en Windows-updateherkenning

[Release v0.6.5](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.5), met release-ID **474942623**, is op **9 december 2026 om 10:29 Nederlandse tijd** gepubliceerd als reguliere uitgave. De live API voor de nieuwste release gaf v0.6.5 terug: geen concept en geen prerelease. Alle **zeven assets** hebben de status `uploaded`; namen, bestandsgroottes en SHA-256-digests komen overeen met de gecontroleerde releasebestanden.

De Windows-productie-updater is lokaal uitgevoerd met het opgeslagen live GitHub-antwoord. De gebruikte updater- en beveiligingscode zijn bytegelijk aan die uit 0.6.4.

| Controle | Resultaat |
| --- | --- |
| Handmatig controleren vanuit 0.6.4 | 0.6.5 beschikbaar; de juiste Windows-installer geselecteerd. |
| Automatisch controleren vanuit 0.6.4 | 0.6.5 beschikbaar; dezelfde Windows-installer geselecteerd. |
| Controleren vanuit 0.6.5 | Versie is actueel (`up-to-date`). |

Elke herhaalde controle gebruikte één nagebootste `GET` voor de releasemetadata. De bewaarde updategegevens bleven na herstart van de updatecomponent beschikbaar. De productiecontrolefunctie bevestigde bestandstype, grootte en SHA-256 van de lokale Windows-installer.

Het GitHub-antwoord was vooraf live opgehaald. De lokale updaterproef draaide in de Linux-ontwikkelomgeving en deed **0 echte netwerkverzoeken, 0 downloads en 0 installeruitvoeringen**. Er is hiermee geen native Windows-uitvoering of fysieke installatie-/updateronde getest.

## Grenzen

- De browsercontrole gebruikte fictieve lokale API-data, geen echte mailbox of mailprovider. De counters zijn geen meting van het netwerkverkeer bij Gmail of een IMAP-provider.
- Er is geen fysieke installatie- en volledige updateronde van 0.6.5 op Windows, Android of Chromebook uitgevoerd. De browsermetingen bevestigen geen native uitvoering op die apparaten.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; daarvoor moet de Google Cloud-appregistratie eerst worden ingericht.

Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
