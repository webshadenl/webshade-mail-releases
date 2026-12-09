# Teststatus — Webshade Mail 0.6.16

## Gecontroleerde lokale pakketten

| Bestand | Bytes | SHA-256 |
| --- | ---: | --- |
| `Webshade-Mail-0.6.16-Android-opstartherstel.apk` | 77129951 | `349bdc3c800739e83b45d12961a0512bbcf34c345e7414fe393141efdbc74379` |
| `Webshade-Mail-0.6.16-broncode.zip` | 1919045 | `a1a2273a462026b7fda37fa3a8dd02fc1a33002c1566076cd14e3f6a4615fa94` |
| `Webshade-Mail-ChromeOS-0.6.16.zip` | 1925621 | `d0e82e920250d86e1cce1eee76314454c33aa5caa793a7ce4a23f5729f6a747c` |

De exacte bestandsnamen en SHA-256 hierboven horen bij de *herstelde* 0.6.16-bouw, niet bij de eerdere 0.6.16-APK die vastliep. De APK is momenteel geen publiek GitHub-releaseasset.

## Android-validatie

- Pakketnaam: `nl.webshade.mail`.
- Versienaam: `0.6.16`.
- Android-buildcode: **6019**. Deze code is hoger dan die van de eerder gebouwde 0.6.17-kandidaat om een update zonder dataverlies mogelijk te maken.
- De native opstartcode en het meegeleverde Node-programma gebruiken dezelfde versienaam.
- Ondertekend met het bestaande Android-releasecertificaat. De APK-v2-handtekening, contentdigest, ZIP-integriteit, ingebouwd programmamanifest en APK-uitlijning zijn gecontroleerd.
- De controle van de ingebouwde programmabestanden toont geen notitiemodule.

## Tests en praktijkwaarneming

De ontwikkelronde meldde **43 gerichte tests geslaagd** en controle van **97 JavaScript-bestanden**. Deze cijfers zijn uit de bronontwikkeling en vervangen geen apparaatvalidatie.

**Door de gebruiker bevestigd op 9 december 2026:** de herstelde APK start normaal, Gmail-berichten verschijnen direct en volledige berichtinhoud wordt bij openen goed getoond.

**Nog niet bevestigd:** volledige regressiesuite, automatische update via GitHub, fysieke installatie op andere apparaten, alle IMAP-providers, bijlagen in grote mailboxen, achtergrondgedrag en duurzame betrouwbaarheid.

## GitHub-publicatie

De documentatie is bijgewerkt. Een publieke release van 0.6.16 is **niet aangemaakt** zolang de exacte werkende APK niet op GitHub is geüpload. De voorlopig nieuwste publieke release blijft **v0.6.15**. Zo blijft de automatische updater betrouwbaar.
