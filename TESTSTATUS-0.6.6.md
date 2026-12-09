# Teststatus — Webshade Mail 0.6.6

Deze uitgave vervangt de zichtbare bijwerk- en synchronisatietekst bij het mailadres door een passief statusicoon. Hieronder staan de uitgevoerde controles voor 0.6.6.

## Gerichte geautomatiseerde tests

De gecombineerde navigatietestrun slaagde: **40 tests geslaagd, 0 fouten, 0 overgeslagen en 0 afgebroken**. Deze gerichte run controleert onder meer lokale mailnavigatie, accountwissels, vertraagde antwoorden, synchronisatiefouten en de bestaande berichtopmaakbediening. Dit is geen volledige test van alle functies of van een fysieke installatie.

## Browsercontrole

De productiefrontend is in de browser gecontroleerd met fictieve gegevens en een tijdelijke lokale API-fixture. De onderstaande maten bleven gelijk tussen de onderzochte toestanden; de berichtenlijst verschoof daarbij **0 px**.

| Venster en tekstinstelling | Onderzochte toestanden | Hoogte lijstkop | Bovenkant berichtenlijst | Hoogte statusrij |
| --- | --- | ---: | ---: | ---: |
| 390 px, grote tekst, hoog contrast | Bijwerken, waarschuwing, pauze en rust | 109,5 px | 333,5 px | 22,5 px |
| 320 px, extra grote tekst, hoog contrast | Gelijktijdig bijwerken en 6 seconden wachten op lokale mail, waarschuwing en daarna rust | 111 px | 348 px | 24 px |
| 1100 px, normale tekst, gewoon contrast | Bijwerken, pauze en rust | 104 px | 347 px | 18 px |

Bij 390 px ontstond geen horizontale pagina-overloop. De icoonmaat was daar 18,75 px en bij 320 px met extra grote tekst 20 px. De vaste maat betreft de **rijhoogte**: in rust verdwijnt het icoon en kan het mailadres de vrijgekomen horizontale ruimte gebruiken.

### Icoon en toegankelijke toelichting

- Bij bijwerken verschijnt één draaiend SVG-icoon. Waarschuwing en pauze tonen één stilstaand icoon; een waarschuwing krijgt voorrang op de draaiende toestand.
- Bij gelijktijdig wachten op lokale mail en synchroniseren bevat de titel beide verklaringen. Ook bij een waarschuwing blijft de volledige toelichting beschikbaar.
- In rust is het icoon verborgen, bevat het geen SVG en is de titel leeg.
- De volledige statustekst blijft in de toegankelijkheidsstructuur aanwezig met `role="status"` en `aria-live="polite"`. Visueel is deze tekst tot 1 × 1 px afgeschermd. Dit controleert de structuur voor schermlezers; gesproken uitvoer met een echte schermlezer is niet beproefd.
- De CSS voor minder beweging schakelt de draaianimatie uit. De CSS voor geforceerde systeemkleuren is eveneens gecontroleerd. Deze twee systeemvoorkeuren zijn bij deze browsercontrole niet geëmuleerd.

Tijdens deze fixturecontroles waren er **0 JavaScript-fouten van de app, 0 externe verzoeken en 0 synchronisatie-POST-verzoeken**. Dit beschrijft de geïsoleerde browsercontrole; het is geen meting van verkeer met een echte mailprovider.

## Bron- en pakketcontrole

De controle van **87 JavaScript-bestanden**, HTML-verwijzingen en het manifest slaagde. De pakketten zijn gebonden aan de schone, bevroren broncommit `c36be44a3ea64a13e77fc3f21c08f66f26e45f4a`.

Alle vier pakketten bevatten dezelfde **64 gedeelde runtimebestanden**, met exact dezelfde paden en bytes als de bevroren bron. QA-fixtures en privébestanden zijn uitgesloten.

| Pakket | Gecontroleerde inhoud |
| --- | --- |
| Windows-installer | 3132 uitgepakte bestanden; inhoud gelijk aan manifest en bron. Launcher gebouwd vanuit de schone commit; installerversie `0.6.6.0` en vastgelegde Node-runtime gecontroleerd. |
| Android-APK | 3082 programmabestanden; versie `0.6.6`, code `6006`; `arm64-v8a` en `x86_64`. V2-handtekening, 16 KiB-uitlijning en niet-debugbare build gecontroleerd. Native bestanden zijn ongewijzigd. |
| Broncode-zip | 220 bestanden; complete gedeelde runtime gelijk aan de bron. |
| ChromeOS/Linux-zip | 221 bestanden inclusief extra installatie-uitleg; complete gedeelde runtime gelijk aan de bron. |

De APK gebruikt hetzelfde ondertekeningscertificaat als de vorige uitgaven: SHA-256 `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. Deze controles betreffen pakketinhoud en buildmetadata; de native apps zijn hierbij niet fysiek gestart of geïnstalleerd.

De webversie is succesvol uitgerold als **siteversie 19**, om 10:51:49 uur Amsterdamse tijd. De bestaande doelgroepinstelling is behouden.

## Gebouwde bestanden en SHA-256

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.6-x64.exe` | 29093743 | `7039cecbd14b78a2b744d923b0a154ca384da6356b639319ce49ab6d0e2a3eb0` |
| `Webshade-Mail-0.6.6-Android.apk` | 77095046 | `0dc2628c0981f8851e07dc37fd334eb2f071dace55f6d414b774fa25e3b61cc6` |
| `webshade-mail-0.6.6.zip` | 1795945 | `94cf8235f21f85ee5acf1e08663d88a6e3f28522369c7efb97e00a668bba907d` |
| `Webshade-Mail-ChromeOS-0.6.6.zip` | 1800510 | `6cee8795a578c5af918bf5dc8b552d4a68c0df2cc9b4487e9019ce93211ea40f` |
| `Webshade-Mail-0.6.6-LEES-MIJ.txt` | 8012 | `cfdfa9808a05a098a8b70b35ad682d221a8230cb98b4b3a7e822093095fab49b` |
| `Webshade-Mail-ChromeOS-0.6.6-LEES-MIJ.txt` | 10207 | `670fab7c8662233160626fdea2d07dc867e1494e33d14290d37edd947b0b79a6` |
| `SHA256SUMS.txt` | 594 | `00401c711e6d018cf4b4df4ff79244230ed46b69696161e799157bca7aae15fe` |

`SHA256SUMS.txt` bevat de controlesommen van de zes andere bestanden. De eigen controlesom van dat bestand staat alleen in bovenstaande tabel.

## GitHub-publicatie en updatercontrole

[Release v0.6.6](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.6) is op **9 december 2026 om 10:55:10 uur Amsterdamse tijd** gepubliceerd als nieuwste release (ID `474972329`). De live GitHub-metadata bevestigt dat dit geen concept of prerelease is. Alle **zeven** bestanden staan op `uploaded`; namen, bestandsgroottes en SHA-256 komen exact overeen met bovenstaande bestanden.

De Windows-updatercontrole slaagde met de opgeslagen live GitHub-JSON. De productie-updater is bytegelijk aan die van 0.6.5. De replay is uitgevoerd op **Linux x64**, met Windows x64 en de geïnstalleerde versie als testinvoer:

- Handmatig en automatisch controleren vanuit 0.6.5 levert `available` voor 0.6.6 op en kiest `Webshade-Mail-Setup-0.6.6-x64.exe` met de juiste grootte en SHA-256.
- Controleren vanuit 0.6.6 levert `up-to-date` op.
- Elke controle doet één nagebootste metadata-GET. De metadata blijft na herstart beschikbaar; alleen updatemetadata wordt opgeslagen.
- De productiecontrole voor de installer accepteert het lokale bestand op basis van bestandskenmerk, grootte en SHA-256.

De replay deed **0 echte netwerkverzoeken, 0 installerdownloads en 0 installerstarts**. Er is geen native Windows-uitvoering of fysieke updateronde mee getest; de live publicatiecontrole en deze lokale replay zijn afzonderlijke controles.

## Grenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.6 op Windows, Android of Chromebook uitgevoerd.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; daarvoor moet de Google Cloud-appregistratie eerst worden ingericht.

Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
