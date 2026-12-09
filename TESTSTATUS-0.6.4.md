# Teststatus — Webshade Mail 0.6.4

## Controlebereik

Deze uitgave verandert de mailweergave en synchronisatie: uitsluitend lokale leesaanvragen, beschikbaar maken na duurzaam opslaan, hergebruik van lokale lijsten en berichtinhoud, compacte wijzigingscontroles bij de mailprovider en één oorspronkelijke maildownload voor berichtinhoud en bijlagen.

Bij de controles horen accountisolatie, koude en bestaande profielen, ontbrekende bijlagen, veranderde mapidentiteit, leesstatus, verwijderingen, synchronisatiefouten en opnieuw starten. Normale lokale weergave mag niet worden behandeld als een verbod op online synchronisatie of verzenden.

## Gerichte geautomatiseerde tests

**183 verschillende tests zijn geslaagd**, verdeeld over twee afzonderlijke uitvoeringen:

| Uitvoering | Geslaagd | Fouten | Overgeslagen |
| --- | ---: | ---: | ---: |
| Gecombineerde gerichte testselectie | 182 | 0 | 0 |
| Aparte integratietest van mailgateway en lokale opslag | 1 | 0 | 0 |
| **Totaal** | **183** | **0** | **0** |

De broncontrole is geslaagd voor **87 JavaScript-bestanden**.

De integratietest gebruikt de productieimplementaties van de mailgateway en de lokale opslag. Hij controleert eenmalige import, lokaal uitlezen en het bewaren van controlepunten voor incrementele synchronisatie. De mailserverantwoorden zijn gesimuleerd; de test meldt niet aan bij een echte provider.

De gecombineerde selectie controleert onder meer lokale leesaanvragen vóór en na synchronisatie, accountisolatie, hergebruik van opgeslagen inhoud, bewaarde mapgegevens, wijzigingen en verwijderingen, synchronisatiefouten en het behoud van bruikbare lokale lijsten. Dit is een gerichte selectie; eerdere deelresultaten zijn niet nogmaals opgeteld en er wordt geen volledige testsuite geclaimd.

## Browsercontroles

De **productiefrontend** is in Chrome gecontroleerd op een breedte van **390 pixels**, met een tijdelijke, geïsoleerde simulatie van de lokale API via `fetch`. Alle mailgegevens waren fictief en stonden in het geheugen van de proef. Deze browsercontrole gebruikte geen echte mailprovider of productie-API.

| Scenario | Vastgesteld resultaat |
| --- | --- |
| Bericht openen, teruggaan en opnieuw openen | Het aantal aanvragen om de berichtinhoud bleef **1**; opnieuw openen hergebruikte de al geladen inhoud. |
| Wisselen tussen accounts | De privé- en werklijst bleven gescheiden; het aantal synchronisatiestarts bleef **0**. |
| Vernieuwen | De bestaande lijst met twee berichten bleef zichtbaar tijdens synchronisatie. Er was **1** synchronisatiestart. Pas na de gesimuleerde lokale opslagcommit met revisie 2 verscheen het derde bericht. |
| Synchronisatiefout | De foutstatus werd zichtbaar; reeds opgeslagen mail bleef lokaal te openen. |
| Ongewijzigde lokale revisie | Alleen het aantal statusaanvragen nam toe, van 7 naar 8. Het aantal lijstaanvragen bleef 5 en het aantal aanvragen om berichtinhoud bleef 2. |

Deze tellers horen bij de geïsoleerde lokale API-simulatie. Ze meten geen aanvragen of dataverkeer bij Gmail of een IMAP-provider. Er waren **0 JavaScript-fouten van de app**. Er verschenen enkele meldingen over browserextensiemetadata die buiten de app vallen.

## Meting met synthetische mail

Een gerichte proef in de ontwikkelwerkruimte gebruikte **1.200 synthetische berichten**. Er was geen echte mailserver verbonden. De meting onderscheidt de eerste lijstopening van herhaald lezen met opgewarmde lokale caches.

| Onderdeel | Gemeten waarde |
| --- | ---: |
| Eerste lokale lijstopening | 225,41 ms |
| Herhaalde lokale lijstopening, mediaan van 100 lezingen | 1,71 ms |
| Herhaalde lokale lijstopening, 95e percentiel | 2,17 ms |
| Provider-aanroepen vanuit de leesacties in deze proef | 0 |

Deze proef is uitgevoerd in de ontwikkelwerkruimte, niet op een telefoon, Chromebook of Windows-installatie. De cijfers zijn geen verwachting voor de snelheid van een gebruikersapparaat en geen meting van bespaard dataverkeer bij een echte provider. Een eerste synchronisatie moet de bestaande mailbox nog ophalen.

## Pakketcontroles

De vier pakketten zijn gecontroleerd tegen de bevroren broncommit `b07ed431c2de90b51ff92ceda06f1577d8272dee`. De **64 gedeelde programmabestanden** hebben in alle vier pakketten exact dezelfde bestandsnamen en inhoud als die bron. Testfixtures en privébestanden zijn uitgesloten.

| Pakket | Vastgesteld resultaat |
| --- | --- |
| Windows | Alle 3.128 uitgepakte installerbestanden komen overeen met manifest en bron. Het startprogramma is gebouwd uit de schone broncommit; versie 0.6.4.0, runtime en serverimports zijn gecontroleerd. De onderdelen voor lokale mail en incrementele synchronisatie zijn aanwezig. Het Windows-programma is bij deze controle niet uitgevoerd. |
| Android | 3.082 programmabestanden komen overeen met bron en productieafhankelijkheden. Versie 0.6.4, code 6004, `arm64-v8a` en `x86_64`; v2-ondertekening, 16 KiB ZIP-uitlijning en behoud van het bestaande certificaat gecontroleerd. De native bestanden zijn ongewijzigd. |
| Handmatig bronpakket | 216 archiefbestanden; de gedeelde programmabestanden komen exact overeen met de bron. |
| Chromebook/Linux | 217 archiefbestanden: dezelfde programmaboom van 216 bestanden plus de afzonderlijke LEES-MIJ. |

Het behouden Android-certificaat heeft SHA-256-vingerafdruk `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De Windows-installer en het startprogramma hebben geen uitgeverscertificaat. Siteversie **17** is vanuit dezelfde broncommit gepubliceerd met behoud van de bestaande aangepaste doelgroep (`custom`).

### Grootte en SHA-256

Deze waarden horen bij de gecontroleerde lokale releasebestanden. `SHA256SUMS.txt` bevat de controlesommen van de **zes overige downloadbestanden**; de hash van het checksumbestand zelf staat alleen in de onderstaande tabel. Deze pakketcontrole bevestigt geen fysieke installatie, GitHub-publicatie of live updaterwerking.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.4-x64.exe` | 29071046 | `b6261ff6ec874c1e65a23b424aa909b64c2fcded380bcb77a8ededcc7e134373` |
| `Webshade-Mail-0.6.4-Android.apk` | 77093610 | `336fd3b4db67a90d3d3dd979ad13341a07bb85bd52bf0e2332e78a6325f1474b` |
| `Webshade-Mail-ChromeOS-0.6.4.zip` | 1792197 | `f20e05e77b3a415b1b47e8b7ff0d86e4999572f85397749d43c93c2e54693e15` |
| `webshade-mail-0.6.4.zip` | 1787815 | `e71f2a2ed739b94157c440221667cf9157d177a14aed5f3b0d8c29f974802466` |
| `Webshade-Mail-0.6.4-LEES-MIJ.txt` | 6766 | `0b1b678aab00ec724c3f8fbbe55139e54832f91fbbac5dd64bbe508031f4de3f` |
| `Webshade-Mail-ChromeOS-0.6.4-LEES-MIJ.txt` | 9775 | `0a392eaf9d3448a854edd5d8ca74326bf4a0c06b91c5a1a96e1c21234edcbaba` |
| `SHA256SUMS.txt` | 594 | `0a209ae332171d10e11f88975bb1de2e5cbf551bee2c22b1962d998a319f188e` |

## Gepubliceerde bestanden en updatercontrole

De reguliere [GitHub-release v0.6.4](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.4) is gepubliceerd op **9 december 2026 om 10:04:49 Nederlandse tijd**. De GitHub-API bevestigt de release als `latest`, zonder concept- of prereleasestatus, met **zeven geüploade assets**. Alle zeven bestandsnamen, groottes en door GitHub gemelde SHA-256-waarden komen overeen met de hierboven gecontroleerde bestanden.

De werkelijk opgehaalde GitHub-respons is vervolgens door de ongewijzigde Windows-updatercode uit 0.6.3 verwerkt in een geïsoleerde proef. Zowel een handmatige als een automatische controle vanuit 0.6.3 herkent **0.6.4 beschikbaar** en selecteert de juiste installer. Een controle met de geïnstalleerde versie ingesteld op 0.6.4 geeft **bijgewerkt**. De geselecteerde bestandsgrootte en SHA-256 komen overeen met de finale installer; de bewaarde updatemetadata blijft na herstart beschikbaar.

Dit was een controle van de updaterlogica met de opgeslagen echte GitHub-respons op de ontwikkelhost. Er is daarbij geen installer gedownload of gestart, geen echt mailprofiel geopend en geen native Windows-update uitgevoerd. De Android-pakketcontrole hierboven bevestigt de versie en behouden ondertekening; een volledige Android-updateronde is niet uitgevoerd.

## Grenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.4 op Windows, Android of Chromebook uitgevoerd.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd. De tests gebruiken gesimuleerde mailserverantwoorden; dit is geen meting van het netwerkgebruik bij jouw provider.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; daarvoor moet de Google Cloud-appregistratie eerst worden ingericht.

Eerdere release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
