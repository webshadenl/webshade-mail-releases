# Teststatus — Webshade Mail 0.6.1

Deze uitgave is gecontroleerd voor Dag, Week, Werkweek en Maand als kalenderweergaven, plaatsing van afspraakblokken en het bewaren van de gekozen weergave per mailaccount.

## Geautomatiseerde broncontroles

De gerichte testreeks is afgerond met **133 geslaagde tests, 0 fouten en 0 overgeslagen tests**. De broncontrole heeft **86 JavaScript-bestanden** gecontroleerd; ook de HTML-verwijzingen en het appmanifest zijn in orde.

De tests behandelen onder meer:

- Tijd en duur van afspraakblokken, overlapkolommen, minimumhoogte voor korte afspraken, afspraken over middernacht en eindtijden op een daggrens.
- Lokale tijdzones en zomertijdgrenzen, de maandagstart van Werkweek en navigatie met een hele week.
- Zeven kolommen in Maand, een maanddatum openen in Dag en een nieuwe afspraak vanuit een tijdvak.
- Toetsenbordnavigatie tussen tijdvakken, focusherstel na dialogen en het sluiten van het compacte optiemenu met Escape.
- De weergavekeuze per account, herstel na opnieuw openen en meeverhuizen met profielvoorkeuren.
- Bestaande ICS-import, overlapcontrole, accountvolgorde, mailcache en profieloverdracht. Google-tests gebruiken nagebootste providers.

## Browsercontroles

De gedeelde interface is gecontroleerd op een desktopbreedte van **1.363 pixels** en mobiele breedtes van **390 en 320 pixels**, inclusief de grootste tekstinstelling en hoog contrast. Het document bleef op die breedtes respectievelijk **1.363, 390 en 320 pixels** breed: de pagina zelf kreeg geen horizontale overloop.

| Onderdeel | Vastgestelde werking |
| --- | --- |
| Dag, Week en Werkweek | Een tijdrooster in Dag; zeven dagkolommen in Week en vijf in Werkweek. |
| Maand op mobiel | Zeven kolommen met 35 datumvakken in de gecontroleerde maand; scrollen blijft binnen de agenda. |
| Overlap | Twee afspraken met begintijden 10:30 en 11:00 staan naast elkaar waar ze overlappen. |
| Koppen en hele dagen | Dagkoppen en de strook voor hele dagen blijven bij scrollen zichtbaar. |
| Nieuwe afspraak | Een klik op het tijdvak 09:00 opent het formulier met 09:00–10:00. |
| Weergaveknoppen | De primaire knoppen hebben een hoogte van 44 pixels. |
| Meer agenda-opties | Het compacte menu opent ICS-, Google- en andere acties; Escape sluit het menu. |
| Bewaarde voorkeur | Werkweek voor account A en Dag voor account B blijven behouden bij accountwissel en na herladen van de pagina. |

## Pakketcontroles

De vier platformpakketten zijn opgebouwd uit broncommit `a8fa90bbcddbfc22c9e571a916e79e11b106b50b`. **Alle 64 gecontroleerde gedeelde programmabestanden zijn byte voor byte gelijk** in Windows, Android, het Chromebook/Linux-pakket en het handmatige bronpakket, en komen overeen met de bevroren bron. De pakketversies zijn overal **0.6.1**.

| Pakket | Uitgevoerde controle |
| --- | --- |
| Windows | 3.122 uitgepakte bestanden vergeleken met manifest en bron; programmaversie en startprogramma gecontroleerd, evenals de vastgelegde Node-runtime en het oplossen van serverimports. De installer vermeldt 0.6.1.0. Het Windows-programma is bij deze controle niet uitgevoerd. |
| Android | 3.082 bestanden in het ingebedde programma vergeleken met de bron; programmamanifest en archief-CRC geldig. APK-ondertekening gecontroleerd. `versionName` is 0.6.1, `versionCode` is 6001; beide meegeleverde ABI's zijn aanwezig. |
| Handmatig bronpakket | 209 bestanden; ZIP-integriteit en overeenkomst met de bron gecontroleerd. |
| Chromebook/Linux | 210 bestanden; ZIP-integriteit en de programmaboom vergeleken met het handmatige bronpakket. |

De Windows-installer en het startprogramma hebben geen uitgeverscertificaat. De SHA-256-vingerafdruk van het gecontroleerde Android-ondertekeningscertificaat is:

`553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`

De online demo is gepubliceerd als siteversie **14** op dezelfde broncommit. De demo gebruikt fictieve gegevens.

### Grootte en SHA-256 van de releasebestanden

Deze waarden horen bij de gecontroleerde releasebestanden. GitHub bevestigt voor alle zeven gepubliceerde assets dezelfde bestandsgrootte en SHA-256. De downloadpagina is [release v0.6.1](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.1).

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-0.6.1-Android.apk` | 77083554 | `5232f5256d3fa48c2489101a33caab06b62d206c801952ce0428ba4a659a53aa` |
| `Webshade-Mail-0.6.1-LEES-MIJ.txt` | 9480 | `b5e700435528dee8711fd95e6bc2726b0ce35c68651fe0e28675225e9017a95a` |
| `Webshade-Mail-ChromeOS-0.6.1-LEES-MIJ.txt` | 9926 | `961c34e53d1195a1eb48894f7108d002bfb5b5e37e23ed69cc31003d456dd4c0` |
| `Webshade-Mail-ChromeOS-0.6.1.zip` | 1761051 | `589ba0d05412032ee03195d9a80e8c8f532a03ca5b7cf0ce72000c7deb590058` |
| `Webshade-Mail-Setup-0.6.1-x64.exe` | 29076883 | `7258b1bd06ef8d0bd2b355e4eb4e89eac3c5fc3e24b87b62344ade1b5471c692` |
| `webshade-mail-0.6.1.zip` | 1756596 | `dbb0fcfa8935f4b76d49e0988375ab4fbe35a4c0c05ea0712e5a488d5c99823b` |
| `SHA256SUMS.txt` | 594 | `e0b589dcf16febd233812234600edc29bd1aaaac93b97d1bc7036125bfac86e1` |

## Gepubliceerde release en updateherkenning

De GitHub-API bevestigt v0.6.1 als de laatste reguliere release: geen concept of prerelease, met alle zeven assets in status `uploaded`. De gepubliceerde releasebeschrijving komt overeen met de voorbereide tekst.

De ongewijzigde updater uit versie 0.5.2 is daarna met deze opgeslagen, actuele GitHub-releasegegevens gecontroleerd. Voor zowel Windows als Android geeft hij `available` terug voor het juiste 0.6.1-pakket, met de verwachte grootte en SHA-256. De testprofielen en profielverwijzingen bleven ongewijzigd. Deze controle voert geen download of installatie uit.

## Niet op echte apparaten of accounts bevestigd

- Er is geen fysieke installatie- en volledige updateronde van 0.6.1 op Windows, Android of Chromebook uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de Google Cloud-appregistratie moet eerst worden ingericht.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.

Bron-, browser- en pakketcontroles vervangen geen installatieproef op een doelapparaat. Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
