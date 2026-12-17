# Testresultaten voor Webshade Mail 0.6.83

## Lettertypen kiezen

De [browsertest](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50072384970) draaide in Chrome 159 met een testinbox en fictieve adressen. De test gebruikte zowel een echt lokaal lettertype via de browser als nagebootste lijsten voor Windows, macOS en Android. De verzendaanvraag werd onderschept. Er is geen externe e-mail verstuurd.

| Proef | Uitkomst |
| --- | --- |
| Grote lijst | De testlijst had na ontdubbeling 605 families. Zoeken vond ook de laatste genummerde naam. Arial stond maar één keer in de lijst. |
| Zoeken en kiezen | Zoeken op `cafe edition` vond **Café Édition**. Enter paste het lettertype toe op het geselecteerde woord. Ook **Rock & Roll** en **東京書体** bleven behouden. |
| Tekst invoeren en bewaren | De keuze werkte vóór het typen en op afzonderlijke woorden. De lettertypen bleven behouden na het opslaan en heropenen van het concept en in de uitgaande HTML. |
| Browsertoegang | Het opvragen van browserlettertypen volgde op een klik. Na een weigering en in een browser zonder die mogelijkheid bleven de negen standaardkeuzes bruikbaar. |
| Andere opmaak | Tekstgrootte, kleur, markering, vet, onderstrepen, doorhalen, lijsten, uitlijning en opmaak wissen zijn met de muis en gesimuleerde aanraking getest. |
| Toetsenbord en Terug | Met de pijltjestoetsen veranderde de actieve regel. Escape en de nagebootste Android-terugknop sloten alleen de lijst. |
| Gegevens op het apparaat | De 600 ongebruikte testnamen stonden niet in het opgeslagen concept of de verzendaanvraag. |

De [gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50072384846/job/154371006893) doorstond alle 700 tests. De test van een lokaal opgebouwd en teruggelezen MIME-bericht controleerde dat de familienamen behouden bleven en dat er geen lettertypebestanden werden bijgevoegd. De tests controleerden ook de toegangsbeperking van de lokale dienst, de filters op onveilige opmaak en het sorteren van een lijst met 2.000 families.

## Installatie en apparaten

- **Windows x64** · Bij een eerste MSI-upgrade vond de app op de testmachine Arial niet terug. Een [controle op een andere machine](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50072065053) vond 145 families. De eerste opvraag duurde daar 4,27 seconden. De precieze oorzaak van de eerdere testfout is niet vastgesteld. Windows krijgt nu bij de eerste poging tot 25 seconden. Als er geen bruikbare lijst komt, probeert de app het één keer opnieuw. Bij de [nieuwe MSI-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50072384846/job/154372010121) verliep de upgrade van 0.6.82 naar 0.6.83 met behoud van het testprofiel. De geïnstalleerde app vond 145 families in 2,37 seconden, waaronder Arial. Installatie, snelkoppelingen, herstel, herstart en verwijdering zijn gecontroleerd. De Defender-scan meldde geen bedreigingen voor de MSI en de geïnstalleerde bestanden. De MSI en de systeemvakapp hebben geen digitale uitgevershandtekening van Webshade.
- **Linux en Chromebook** · Op de Linux-testmachine leverde de app negen families op uit Fontconfig. Een tweede Linux-omgeving leverde 290 unieke families op, evenveel als rechtstreeks via `fc-list`. De lijst is afhankelijk van de installatie en van de lettertypen die de browser kan weergeven.
- **Android** · De APK heeft pakketnaam `nl.webshade.mail`, versiecode 6086 en hetzelfde certificaat als 0.6.82. De v2- en v3-handtekeningen en de uitlijning zijn gecontroleerd. In een [aparte testapp op Android 14](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50072991117) vond de lettertypemodule 33 familienamen en aliassen. Dezelfde voorbeeldtekst had in WebView vier verschillende breedtes bij vier geteste lettertypen. De volledige mailapp is voor deze proef niet geïnstalleerd.
- **Mac** · De [Mac-testversie](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.83-macos-preview.1) is beschikbaar als ZIP en DMG. Bij de [Mac-controle](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50070333208) startte de app vanuit beide bestanden met een tijdelijk profiel op een Intel-Mac. Het aanmeldscherm en de lokale lijst van macOS waren in WebKit beschikbaar. De app en de ingebouwde Node-runtime bevatten zowel x86_64 als arm64. De arm64-uitvoering is niet op Apple Silicon gestart. De app heeft een lokale ad-hocondertekening en is niet door Apple genotariseerd.

De controles gebruikten geen fysieke Chromebook of telefoon. Een lettertype dat alleen in Office beschikbaar is, verschijnt mogelijk niet. Een ontvanger zonder het gekozen lettertype kan een vervangend lettertype zien.

## Vrijgegeven bestanden

De [pakketcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50073839036) vergeleek 160 gedeelde bestanden in de MSI, de APK, het Chromebook-pakket en de universele ZIP. De downloads van GitHub kwamen byte voor byte overeen met de geteste pakketten. De updater van 0.6.82 herkende de Windows- en Android-update en sloeg de Mac-testversie over.
