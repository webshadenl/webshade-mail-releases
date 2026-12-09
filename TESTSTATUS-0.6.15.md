# Teststatus — Webshade Mail 0.6.15

## Wijziging en controlebereik

De wijziging voorkomt op Android 10 en nieuwer dat de native container en WebView dezelfde ruimte dubbel reserveren.

| Android-versie | Afhandeling |
| --- | --- |
| Android 11 en nieuwer, API 30+ | De bestaande native opvulling voor `systemBars` en `displayCutout` blijft behouden. Deze afgehandelde typen worden als nul doorgegeven; `ime` en andere typen blijven intact. |
| Android 10, API 29 | De oorspronkelijke native opvulling uit `getSystemWindowInset*` blijft behouden, inclusief de oudere gecombineerde toetsenbordruimte. `WindowInsets.inset(...)` drukt de resterende insets uit ten opzichte van het kleinere binnenvlak. |
| Android 8 en 9, API 26–28 | Bestaande opvulling en doorgegeven insets blijven ongewijzigd. |

Er zijn geen nieuwe schermvullende vensterinstellingen of afhankelijkheden toegevoegd. De app geeft insetwijzigingen door en stopt de doorgifte niet met `CONSUMED`.

De HTML-onderbalk behoudt zijn bestaande afmetingen: 49 CSS-pixels zonder afzonderlijke systeemruimte, of 57 bij **Ruim**. De tikvlakken zijn respectievelijk 44 en 52 CSS-pixels hoog. De correctie hoort bij de Android-container, niet bij een kleinere browsermenubalk.

## Controle van de aanpak

De uiteindelijke platformimplementatie is onafhankelijk gereviewd en vergeleken met [Googles WebView-documentatie over het op nul zetten van afgehandelde insets](https://developer.android.com/develop/ui/views/layout/webapps/understand-window-insets) en de [API-documentatie voor `WindowInsets.inset`](https://developer.android.com/reference/android/view/WindowInsets#inset(int,%20int,%20int,%20int)). De versiecontroles houden nieuwere API-aanroepen buiten oudere Android-versies. Dit is bronreview, geen uitvoering op een Android-apparaat.

## Uitgevoerde controles

`node scripts/check.mjs` heeft 96 JavaScript-bestanden, de HTML-verwijzingen en het appmanifest gecontroleerd.

De bestaande Android-opstart- en bridgetestsets bevatten samen 25 tests: **23 geslaagd, 2 overgeslagen en 0 mislukt**. De twee Unix-socketintegratietests zijn overgeslagen omdat de uitvoeromgeving die voorziening niet ondersteunt. Deze tests voeren de native scherminsets niet uit.

De browsercontrole gebruikte de werkelijke app in een venster van 720 CSS-pixels hoog bij breedtes van 320, 360 en 412 CSS-pixels. Bij automatische witruimte was de onderbalk 49 pixels hoog, hadden alle drie de knoppen een tikvlak van 44 pixels en was de onderste opvulling 2 pixels. De onderkant sloot exact aan op de vensterrand en er was geen horizontale overloop. Wisselen tussen Mail en Agenda behield dezelfde menubalkhoogte. Bij **Ruim** en 412 pixels breed waren de onderbalk en tikvlakken respectievelijk 57 en 52 pixels hoog.

Deze browsercontrole bevestigt de bestaande CSS-indeling. Zij is geen uitvoering van de native Android-correctie en bewijst niet dat systeemruimte, toetsenbord of gebaren op een fysiek apparaat zijn getest.

Deze bronnotitie legt de bronreview en interfacecontroles vast. De definitieve pakketversies, bestandsgroottes, controlecodes en bouwcontroles staan hieronder. De resultaten uit [0.6.14](TESTSTATUS-0.6.14.md) blijven uitsluitend bij die uitgave horen.

## Gecontroleerde installatiepakketten

Alle zeven bestanden zijn opgebouwd uit de vastgezette broncommit `2930d5cd32233bdb8997af404ed3262f85f0e16d`. De bouw- en verificatiebewijzen komen overeen met die bronversie. Na de bouw is de bron schoon gebleven.

### Android

- Pakketnaam `nl.webshade.mail`, versie **0.6.15**, versiecode **6015**, niet debuggable.
- Geldige APK-v2-ondertekening met hetzelfde releasecertificaat als 0.6.14. Certificaat-SHA-256: `553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4`.
- Alle **3.090** programmabestanden en productieafhankelijkheden komen overeen met het vastgezette bron- en afhankelijkheidsmanifest.
- De gewijzigde `MainActivity` is opnieuw gecompileerd; bron, klasse en aanwezigheid van de insetcorrectie in de DEX zijn gecontroleerd. Dit is een bouwcontrole, geen uitvoering van de native schermbediening.
- De Google-aanmeldbron is behouden en opnieuw gecompileerd. De **20** native bibliotheken voor ARM64 en x86-64 zijn bytegelijk aan 0.6.14; de 16-KiB-uitlijning is gecontroleerd.
- Geen privéprofielen, sleutelmateriaal of tijdelijke QA-pagina’s in het pakket.

### Windows en ZIP-pakketten

De Windows-installer en launcher bevatten versie **0.6.15**; de installer-PE-versie is **0.6.15.0**. De launcher is gebouwd uit de schone broncommit. Alle **3.158** uitgepakte payloadbestanden komen overeen met manifest en bron. Installer en launcher hebben geen Windows-uitgeverscertificaat; de meegeleverde Node-runtime heeft zijn eigen certificaat.

De bron-ZIP bevat **256** bytegelijke bronbestanden. Het Chromebook/Linux-pakket bevat dezelfde bestanden plus de uitgewerkte LEES-MIJ, dus **257 ZIP-items**. De bron-ZIP is bytegelijk aan het bronpakket in de Site. De losse LEES-MIJ-bestanden en controlecodes zijn eveneens gecontroleerd.

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.6.15-x64.exe` | 29127656 | `764bd2483cb76387a6f297a83d73ccab697b95c86f892e6987586401e9a046b9` |
| `Webshade-Mail-0.6.15-Android.apk` | 77125774 | `c83f9aab4b95e2dd4785b9b8ecae794a28766aea1b152dcb90b9dce65b95612b` |
| `Webshade-Mail-ChromeOS-0.6.15.zip` | 1915609 | `766edb5daec678c231eeda5ff098656a975160444bbd748b90e92c2113243d25` |
| `webshade-mail-0.6.15.zip` | 1909191 | `06948d3753935a6254fb917ca4cc4f18a1b81c5fa69a4d099e661efd3b6e8d39` |
| `Webshade-Mail-0.6.15-LEES-MIJ.txt` | 20306 | `aa7d84fdb5d5bd54e175609325a862a7cc64e535359d68f807ca2e4dd2870ea3` |
| `Webshade-Mail-ChromeOS-0.6.15-LEES-MIJ.txt` | 14973 | `a74d91a0e925f2e4f819ab0737e1bd21bc362383563eab995a8ed111a0a01e22` |
| `SHA256SUMS.txt` | 600 | `f4aed142754e2767db3d4f95f15325b0ec93e2f5b005a4bc3399166f075e4b8e` |

De Sites-demo is succesvol bijgewerkt naar **versie 28** op het bestaande [demo-adres](https://webshade-mail-raymond-8dec.twiggyrhino8.chatgpt.site). Deze pakketcontrole houdt geen fysieke installatie of native uitvoering in. De publicatie- en updatercontrole staan hieronder.

## Niet op een fysiek apparaat gecontroleerd

- Installeren en bijwerken op een Android-telefoon, Chromebook of Windows-pc.
- Toetsenbord openen en sluiten bij een invoerveld onderaan.
- Android-gebarennavigatie en navigatie met drie knoppen.
- Schermrotatie, schermuitsparingen en wijzigen van een Chromebook-appvenster.

De vergelijking met documentatie en een geslaagde bouw vervangen deze apparaattests niet. Een echte Google-aanmelding en live mail- of agendasynchronisatie zijn geen onderdeel van deze afgebakende correctie.

## Publicatie

**0.6.15 is openbaar gepubliceerd als nieuwste reguliere GitHub-release.** Release-ID: **475733821**, tag **v0.6.15**, `draft: false`, `prerelease: false`. De publicatietijd is **9 december 2026, 20:50:08 CET** (`2026-12-09T19:50:08Z`). De tag verwijst naar publieke documentatiecommit `386bd664cc33159185af655d8a419a6436e49237`; de broncommit van de pakketten is ongewijzigd.

Alle **zeven** publieke assets hebben status `uploaded`. Namen, bestandsgroottes en SHA-256 komen exact overeen met het goedgekeurde manifest, de bouwbewijzen en de voor upload klaargezette bestanden. De werkelijk opgehaalde GitHub-response heeft SHA-256 `9ffc22eb707878668cff5eeb12fb5167e3d920d548218b0d6f39b582bf71c484`. De bestanden staan op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.15).

## Updatercontrole met opgeslagen publicatiemetadata

Na publicatie zijn **14 Windows-/Android-scenario’s en 4 cache-/opstartscenario’s geslaagd**. De controle gebruikt de werkelijke updater uit 0.6.14, geladen uit broncommit `c25016c658746bddc88c5e8fb7a1798cd008a7c4`, en de vastgezette 0.6.15-updater. Beide verwerken de werkelijk opgeslagen GitHub-metadata.

- De 0.6.14-updater biedt 0.6.15 aan bij handmatig controleren, automatisch controleren zonder eerdere status en de opstartcontrole. Hij kiest het juiste APK- of EXE-bestand. Een gesimuleerde installatie die al op 0.6.15 staat krijgt **up-to-date**.
- Beide implementaties herkennen formaat, grootte en SHA-256 van de gecontroleerde lokale pakketten.
- Bij een recente 0.6.14-cache gebruikt de periodieke controle de cache; de opstartcontrole haalt na 60 seconden en 1 milliseconde in de gesimuleerde klok de actuele 0.6.15-metadata op. De minimale wachttijd van één minuut blijft behouden.
- De servercode van de updater is bytegelijk aan 0.6.14. Dit bevestigt behouden metadata-compatibiliteit; 0.6.15 introduceert geen nieuwe updaterreparatie.

**De herhaling was lokaal, met opgeslagen metadata en gesimuleerde installatieversies.** Tijdens die herhaling waren er **0 echte netwerkpogingen, 0 downloads en 0 installaties**. Er is geen native app gestart. De bestandscontrole gebruikte lokale pakketten; tijdelijke geïsoleerde statusbestanden zijn daarna verwijderd. De controle vervangt geen volledige update op een fysiek apparaat.
