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

## Grenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.7 op Windows, Android of Chromebook uitgevoerd.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; daarvoor moet de Google Cloud-appregistratie eerst worden ingericht.

Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
