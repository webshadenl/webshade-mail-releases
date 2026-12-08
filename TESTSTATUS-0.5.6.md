# Webshade Mail 0.5.6 — pakketcontroles en teststatus

Datum: **8 december 2026**. Dit document beschrijft de controles van de gezamenlijke Windows-, Android-, Chromebook/Linux- en bronuitgave, inclusief de nieuwe opstartweergave en wijzigingen aan het starten. Broncontroles en het controleren van gebouwde bestanden zijn afzonderlijke controles; ze zijn geen installatieproef op een fysiek apparaat.

## Uitgevoerde controles

| Controle | Resultaat en betekenis |
| --- | --- |
| API-, Android-bridge-, sessie- en updatebedieningstests | **47 geslaagd, 0 mislukt.** Deze gerichte regressietests bevatten ook de versie-identiteit van de lokale server. |
| Gerichte updatertests | **29 geslaagd, 0 mislukt, 0 overgeslagen.** Onder meer vaste bron, versie-/assetkeuze, grootte en SHA-256, bewaren vóór installatie, blokkeren tijdens profiel- of mailwerk en Windows-/Android-overdracht zijn gecontroleerd. |
| Android-starttests | **11 geslaagd, 2 overgeslagen** omdat de testhost de vereiste Unixsockets blokkeert. |
| Android-runtimecache | **17 controles geslaagd**, waaronder ongeldig worden van de cache na installatie-/runtimewijzigingen en opnieuw controleren wanneer de cache niet bruikbaar is. |
| Bestaande diagnose-/protocolcontroles | **21 controles geslaagd.** De technische diagnostiek blijft intern; de diagnoseknoppen staan niet meer op het normale startscherm. |
| Windows-launchertests op de bouwomgeving | **15 top-leveltests met 21 subtests geslaagd.** Dit zijn de overdraagbare Go-tests. |
| Windows-specifieke tests | De testbinary is gecompileerd voor Windows AMD64, maar niet op Windows uitgevoerd. |
| Windows-installer en launcher | Installer uitgepakt; **3.033 payloadbestanden** komen byte voor byte overeen met manifest en bouwmap. De appbestanden zijn gelijk aan de vrijgegeven bron. PE-versies en architectuur zijn gecontroleerd; de installer is niet op Windows uitgevoerd. |
| Android-bouw | Nieuwe Java-broncode en Android-resources zijn succesvol gecompileerd met Android API 36. De release-APK is gebouwd en ondertekend. |
| Android-APK | Versie **0.5.6**, versiecode **5006**. De ingesloten programmabundel bevat **2.999 bestanden** die byte voor byte overeenkomen met de bouwbron. Testinstrumentatie is niet meegeleverd. |
| Android-handtekening | Geldige **v2-handtekening**, RSA 3072, met dezelfde updatesleutel als de eerdere Android-uitgaven. |
| Universeel bron-ZIP | **179 bestanden**, CRC-controle geslaagd, inhoud komt overeen met de vrijgegeven bron. |
| Chromebook/Linux-ZIP | **180 bestanden**, CRC-controle geslaagd. Het pakket bevat exact het universele bronpakket plus de Chromebook-LEES-MIJ. |
| Gedeelde Android-/bronbestanden | Alle **52 gedeelde programmabestanden buiten de serverafhankelijkheden** komen byte voor byte overeen tussen APK, bronpakket en Linux-pakket. |

De uitgave hoort bij broncommit `cff20033111ab3985a6c60541ca8f2d93b434497`. Alle installatievormen gebruiken dezelfde gedeelde bediening en mailkern. De zelfstandige Android-app bevat daarnaast het nieuwe native startscherm en de aangepaste runtimevoorbereiding.

### Nieuwe opstartweergave in de browser

De gedeelde loader is in Chrome gecontroleerd op schermbreedtes van **390 en 320 pixels**. Extra grote tekst met hoog contrast bleef binnen de breedte van 320 pixels. De foutknop was **53 pixels hoog** en opnieuw proberen werkte. De overgang naar de demo rondde af met een gereedmelding van de bediening. Er zijn tijdens deze controle geen fouten uit de appconsole gezien; een melding van een browserextensie viel buiten de app.

De ondersteuning voor minder beweging is in de CSS gecontroleerd. De besturingssysteemvoorkeur is tijdens deze browserronde niet omgeschakeld. De native Android-loader is gecompileerd en via broncontroles beoordeeld; hij is niet op een fysieke Chromebook of telefoon bekeken.

### Wat is er aan het starten veranderd?

De gedeelde bediening haalt lokale voorkeuren en accounts parallel op en houdt het startscherm niet open voor een daaropvolgende mailboxverversing. Android bereidt de webweergave tegelijk met het lokale mailprogramma voor en stelt het voorbereiden van voorleesonderdelen uit totdat zij nodig zijn. Een geslaagde runtimecontrole kan bij een ongewijzigde installatie worden hergebruikt; een update of gewijzigde runtime controleert opnieuw. Node kan voorbereide programmacode bewaren in een wegwerpbare privé-appcache. Cacheproblemen blokkeren starten niet.

Een beperkte meting op de bouwomgeving vergeleek alleen het importeren van programma-afhankelijkheden: de mediaan over vijf runs ging van **288 ms naar 198 ms** met de compilecache. Dit is **geen meting van de volledige appstart** en geen gemeten snelheidswinst op een Chromebook of telefoon. Er is geen vaste minimumduur toegevoegd om de loader langer te tonen.

De volledige functionele regressiesuite en eerdere browsercontroles van 0.5.5 blijven als historische resultaten in [de 0.5.5-release notes](RELEASE-NOTES-0.5.5.md) staan. Ze worden hier niet als opnieuw uitgevoerde volledige 0.5.6-suite gepresenteerd.

## Definitieve installatiebestanden

Deze waarden horen bij de losse assets van [release v0.5.6](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.6).

| Bestand | Grootte in bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-Setup-0.5.6-x64.exe` | 28.865.798 | `6a64962a5eef79dfacdcded09ead607e8b95eb4980ec5aff3820826dd9ae6ac3` |
| `Webshade-Mail-0.5.6-Android.apk` | 74.479.074 | `6c912f625f6bdadb844f96e7c79a313176f989f4490d8d195f77bc08a20d1c0b` |
| `Webshade-Mail-ChromeOS-0.5.6.zip` | 1.596.642 | `6687621d90210316f829f4548757075d92444fa1f2e3f1cb38477d2ec5a22f06` |
| `webshade-mail-0.5.6.zip` | 1.593.375 | `31d0846f3893d22bba5a45edf2d01a7a1ae43da21695e4e5d48e6058761e3ff7` |

De Android-APK bevat `arm64-v8a` en `x86_64`, met minimum Android-API **26** en target-API **36**. De SHA-256-vingerafdruk van het ondertekeningscertificaat is:

```text
553d109112d03a12545664f4268d7f1c5d9a4396afe8981efd1fe4a28b912ad4
```

De Windows-installer heeft geen Windows-uitgeverscertificaat. Een geslaagde SHA-256-controle bevestigt dat het bestand overeenkomt met de gepubliceerde waarde; zij vervangt geen uitgeverscertificaat. Android controleert bij bijwerken zijn eigen pakketidentiteit, versiecode en ondertekening.

## Wat hiermee niet is aangetoond

Er is **geen fysieke installatie- of volledige updateronde van 0.5.6 op Windows, Android of Chromebook uitgevoerd**. De Windows-specifieke testbinary is alleen gecompileerd. Een geslaagde build en bytevergelijking bewijzen niet dat een concreet apparaat iedere installatiehandeling toestaat.

Er is geen echte mailboxaanmelding of mailverzending uitgevoerd. De vorige browsercontrole bevestigde de bediening en afbeeldingstoestemming, maar de externe testafbeelding werd in die omgeving niet daadwerkelijk geladen. De specifieke probleemnieuwsbrief van de gebruiker is niet als testvoorbeeld aangeleverd. Het openen van APK 0.5.4 is eerder door de gebruiker bevestigd; dat is geen volledige apparaattest van 0.5.6.

De APK heeft tijdens gebruik geen Linux nodig. APK-installatie op een Chromebook blijft afhankelijk van Android-ondersteuning en het toegestane apparaatbeleid. Het afzonderlijke Chromebook/Linux-pakket gebruikt tijdens gebruik wel Linux en vereist een geschikte Node.js-installatie. De ingebouwde native updater installeert dat ZIP-pakket niet.

## Controle op je eigen apparaat

Na bijwerken hoort de app **0.5.6** te tonen. Controleer je bestaande accounts, handtekeningen, concepten en enkele bewaarde berichten en bijlagen. Open de app opnieuw en bekijk het rustige startscherm. Probeer het mobiele menu, laad extra berichten en ververs de lijst, wissel bij een nieuwsbrief tussen de opmaakstanden en controleer de optionele onthouden aanmelding na volledig afsluiten en opnieuw starten.

De stappen per platform staan in [de updatehandleiding](UPDATES.md). Je hoeft voor een normale update je profiel niet te verwijderen of je accounts opnieuw toe te voegen. Voor offline gebruik moet de lokale synchronisatie eerst zijn afgerond.
