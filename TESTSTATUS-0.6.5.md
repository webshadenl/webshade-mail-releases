# Teststatus — Webshade Mail 0.6.5

Deze uitgave past de vaste statusregel boven de berichtenlijst aan en voegt een standaardopmaakvoorkeur en een klein opmaakicoon naast voorlezen toe.

## Gerichte geautomatiseerde tests

De gecombineerde gerichte testselectie is afgerond met **45 geslaagde tests, 0 fouten en 0 overgeslagen tests**. De selectie controleert onder meer de positie en werking van het opmaakicoon, het bewaren van de standaardopmaak, een tijdelijke keuze voor het geopende bericht, een gewijzigde voorkeur tijdens een trage lokale leesactie en profielvoorkeuren bij export en import. Ook bestaande lokale lees-, cache- en navigatiepaden zijn meegenomen.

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

## Grenzen

- De browsercontrole gebruikte fictieve lokale API-data, geen echte mailbox of mailprovider. De counters zijn geen meting van het netwerkverkeer bij Gmail of een IMAP-provider.
- Er is geen fysieke installatie- en volledige updateronde van 0.6.5 op Windows, Android of Chromebook uitgevoerd. De browsermetingen bevestigen geen native uitvoering op die apparaten.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; daarvoor moet de Google Cloud-appregistratie eerst worden ingericht.

Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
