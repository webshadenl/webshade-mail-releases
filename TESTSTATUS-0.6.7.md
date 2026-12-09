# Teststatus — Webshade Mail 0.6.7

## Controlebereik

Deze uitgave richt zich op de Windows-updateoverdracht tussen de geïnstalleerde launcher en de gekopieerde updatehelper. Het controlebereik omvat mapvergrendeling en het vrijgeven daarvan, de gereedbevestiging na herkomstcontrole en vóór afsluiten, geldige en ongeldige overdrachten, foutafhandeling en het uitblijven van een onterechte installatiestart. De beveiligingscontrole op de herkomst blijft onderdeel van de overdracht.

De gemelde fout kan samenhangen met het gevonden timingprobleem in de code. De exacte oorzaak op het getroffen Windows-apparaat is daarmee nog niet bevestigd. Bij oudere getroffen installaties blijft één handmatige installatie nodig, omdat de helper uit de al geïnstalleerde launcher wordt gekopieerd.

De vier installatievormen horen bij versie 0.6.7. Deze meegeleverde notitie bevat geen overgenomen testaantallen, pakketmetingen of updaterresultaten van eerdere uitgaven. De [publieke teststatus](https://github.com/webshadenl/webshade-mail-releases/blob/main/TESTSTATUS-0.6.7.md) is de plaats voor de werkelijk uitgevoerde controles en gegevens van de downloadbestanden.

## Uitgevoerde broncontroles

De gerichte combinatie van `test/updates.test.mjs` en `test/windows-start.test.mjs` slaagde op Linux: **27 tests geslaagd, 0 fouten, 0 overgeslagen en 0 afgebroken**. Deze run controleert de updater en de opstart-/profielwerking met de betreffende testinvoer. Hij is geen uitvoering van de native Windows-launcher of een volledige installatie- en updateronde op Windows.

`node scripts/check.mjs` slaagde voor **87 JavaScript-bestanden**, de HTML-verwijzingen en het manifest. Dit zijn broncontroles; native Windows-regressietests en een fysieke installatie worden hiermee niet bevestigd.

## Native Windows-regressie

De definitieve [Windows-testrun](https://github.com/webshadenl/webshade-mail-releases/actions/runs/48289775857) slaagde op **Windows Server 2022, Windows/amd64, Go 1.26.11**: **24 tests op hoofdniveau geslaagd, 0 mislukt en 0 overgeslagen**, met aanvullende subtests. De CI-commit is `09c3a9838fc0ee71237306fcbcf743eb90b469f9`; alle 15 Go-/modulebestanden zijn via SHA-256 gelijk bevonden aan de lokale bron voor deze reparatie.

De native tests gebruiken echte Windows-processen en bestandsvergrendelingen. Zij bevestigen:

- Het oude foutpad is reproduceerbaar: na bevestigd afsluiten van het ouderproces faalt het opvragen van diens programmabestand met **Windows-code 31**.
- De nieuwe overdracht houdt het ouderproces in leven tot de herkomst is gecontroleerd en de helper gereed heeft bevestigd. Daarna werkt het wachten op afsluiten. Ongeldige signalen en verkeerde herkomst worden afgewezen; helperuitval en de begrensde wachttijd zijn gecontroleerd.
- De aangescherpte mapvergrendeling blokkeert hernoemen en verwijderen van de gecontroleerde map en bovenliggende mappen. Benodigde bestandsbewerkingen binnen de map blijven mogelijk. Vrijgave van vergrendelingen, opruimen bij fouten en logrotatie slaagden eveneens.

De eerste native run slaagde als geheel niet: naast de al geslaagde herkomst- en overdrachtstests vond die een fout in de logrotatie-testfixture en een werkelijk probleem met de mapvergrendeling. De fixture is hersteld; de productiecode opent de map nu met de benodigde lees-/lijsttoegang in plaats van alleen metadatatoegang. De definitieve run hierboven controleert beide correcties.

Dit bevestigt het foutmechanisme en de reparatie op de Windows-testomgeving. De exacte aanleiding op de getroffen gebruikers-pc is niet onderzocht. Er is geen volledige installer-, gebruikersinterface- of updateronde met een echt mailprofiel uitgevoerd.

## Gebouwde pakketten

De vier pakketten zijn gebonden aan de schone, bevroren broncommit `26a7e0ff8ba9a5572bd03e5a0b50d7a9a828bcf5`. In alle vier zijn de **64 gedeelde runtimebestanden** op exact dezelfde paden en bytes vergeleken met de bron. Deze controle slaagde; QA-fixtures en privébestanden zijn uitgesloten.

| Pakket | Gecontroleerde inhoud |
| --- | --- |
| Windows-installer | 3134 uitgepakte bestanden, exact gelijk aan manifest en bron. Launcher gebouwd vanuit de schone commit; installerversie `0.6.7.0` en vastgelegde Node-runtime gecontroleerd. |
| Android-APK | 3082 programmabestanden; versie `0.6.7`, code `6007`; `arm64-v8a` en `x86_64`. De 20 native bestanden zijn bytegelijk aan 0.6.6. V2-handtekening, 16 KiB-uitlijning en niet-debugbare build gecontroleerd. |
| Broncode-zip | 226 bestanden; complete gedeelde runtime gelijk aan de bron. |
| ChromeOS/Linux-zip | 227 bestanden inclusief extra installatie-uitleg; complete gedeelde runtime gelijk aan de bron. |

De APK gebruikt het bestaande ondertekeningscertificaat: SHA-256 `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`. De uiteindelijke Windows-installer en Android-APK zijn bij deze pakketcontrole niet uitgevoerd. De geslaagde native Windows-proces- en vergrendelingstests hierboven zijn een afzonderlijke controle.

De webversie is succesvol uitgerold als **siteversie 20**, op **9 december 2026 om 12:20:01 uur Amsterdamse tijd**. De bestaande aangepaste doelgroepinstelling is behouden.

## Bestanden en SHA-256

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.7-x64.exe` | 29087675 | `0006203fbe617ccc3400c6fc1e4675f76cbd31f743c30fdc19de4e720512327e` |
| `Webshade-Mail-0.6.7-Android.apk` | 77095046 | `3321c0870db02381aa8e80d01322112d9e1fcdabdfb248986821e5b2c1c15dc5` |
| `webshade-mail-0.6.7.zip` | 1809873 | `ddca37364e8228e9afc64aab6b758b70b21506227a22ae101a765bc24cd07172` |
| `Webshade-Mail-ChromeOS-0.6.7.zip` | 1814574 | `823ae82fe889f11286d574b9909687ee2eb61ceb3facffa1d1e8e05328097ecc` |
| `Webshade-Mail-0.6.7-LEES-MIJ.txt` | 9892 | `82146823702524f71c2ef3927232b77cdcd514a89ca216e94665f4a8fa5d268f` |
| `Webshade-Mail-ChromeOS-0.6.7-LEES-MIJ.txt` | 10595 | `d0ae7713c2f07b55b70f6d226b911c8d19c090c910968b326c2c997dc85b01c9` |
| `SHA256SUMS.txt` | 594 | `f398595085f20a56d4f5b31bb4964ed40582ce787a6137b5a7320b372371234d` |

`SHA256SUMS.txt` bevat de controlesommen van de zes andere bestanden. De eigen controlesom van dat bestand staat alleen in bovenstaande tabel.

## GitHub-publicatie en metadatareplay

[Release v0.6.7](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.7) is op **9 december 2026 om 12:24:46 uur Amsterdamse tijd** gepubliceerd als nieuwste release (ID `475076865`). De live GitHub-API bevestigt dat dit geen concept of prerelease is. Alle **zeven** bestanden staan op `uploaded`; namen, bestandsgroottes en de door GitHub gemelde SHA-256-digests zijn exact gelijk aan de bevroren lokale bestanden in bovenstaande tabel.

De afzonderlijke metadatareplay slaagde op **Linux x64**, met de opgeslagen live GitHub-JSON en Windows x64/versienummers als testinvoer. De servermodules voor updatecontrole en beveiliging en de updateconfiguratie zijn bytegelijk aan 0.6.6. Deze controle betreft dat servergedeelte, niet het uitvoeren van de native launcher:

- Handmatig en automatisch controleren vanuit 0.6.6 levert `available` voor 0.6.7 op en kiest `Webshade-Mail-Setup-0.6.7-x64.exe` met de juiste grootte en SHA-256.
- Controleren vanuit 0.6.7 levert `up-to-date` op.
- Elke controle doet één nagebootste metadata-GET. De metadata blijft na herstart beschikbaar; alleen updatemetadata wordt opgeslagen.
- De productiecontrole voor de installer accepteert het lokale bestand op basis van bestandskenmerk, grootte en SHA-256.

Binnen deze replay waren er **0 echte netwerkverzoeken, 0 installerdownloads en 0 installerstarts**. Dit bewijst geen geslaagde volledige upgrade via de oude native helper. **Bij de overdrachtsmelding blijft één handmatige 0.6.7-installatie nodig**, omdat de helper uit de huidige geïnstalleerde launcher wordt gekopieerd. Volg [de herstelstappen](UPDATES.md#eenmalig-handmatig-herstellen-bij-de-overdrachtsmelding).

## Grenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.7 op Windows, Android of Chromebook uitgevoerd.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; daarvoor moet de Google Cloud-appregistratie eerst worden ingericht.

Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
