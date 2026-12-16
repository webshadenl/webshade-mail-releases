# Testresultaten voor Webshade Mail 0.6.80

## Het pictogram naast de accountnaam

In de [browserproef](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49902457133) op 390 × 844 en 1440 × 900 pixels stond dezelfde testinbox in beide versies. De telefoonweergave toonde **Webshade** onder **Inbox**. De proef gebruikte fictieve accounts en gesimuleerde mailgegevens.

| Situatie | 0.6.79 | 0.6.80 |
| --- | --- | --- |
| Het account staat in de wachtrij | Omcirkelde i | Geen pictogram |
| De lokale lijst wordt opgebouwd | Omcirkelde i | Geen pictogram |
| De inhoud van berichten wordt pas bij openen opgehaald | Omcirkelde i | Geen pictogram |

In 0.6.80 verdwijnt ook de ruimte die het pictogram innam. Het draaien van de pijl tijdens het ophalen en het tonen van het pauzesymbool zijn gecontroleerd. De statustekst blijft in de pagina aanwezig voor schermlezers. Bij een mislukte of onderbroken synchronisatie blijft het waarschuwingsicoon verborgen.

De proef controleerde ook het pauzeren en hervatten per account, de foutmeldingen bij de juiste accountnaam en het opnieuw openen van **Instellingen → Accounts**. Voor de Android-instelling voor achtergrondwerk gebruikte de proef een gesimuleerde koppeling.

Alle [681 tests van de gedeelde code](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49902457189/job/153792991247) zijn geslaagd. Er zijn geen tests overgeslagen.

## Installatie

- **Windows x64** · Bij de [installatietest](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49902457189/job/153793941841) meldde Defender geen bedreigingen voor de MSI en de geïnstalleerde bestanden. Installatie, herstel, afsluiten, herstarten en verwijderen zijn geslaagd. Bij de upgrade van 0.6.79 naar 0.6.80 bleef de markering in het proefprofiel behouden. De test controleerde ook de nieuwe interfacebestanden. Webshade heeft de MSI en de systeemvakapp niet digitaal ondertekend.
- **Android** · De APK heeft pakketnaam `nl.webshade.mail`, versiecode 6083 en hetzelfde certificaat als 0.6.79. De v2- en v3-handtekeningen en de uitlijning zijn gecontroleerd. De APK is niet op een fysieke telefoon of Chromebook geïnstalleerd.
- **Alle vier de reguliere pakketten** · De [pakketcontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49903374989) vond dezelfde 155 gedeelde bestanden in de MSI, de APK en beide ZIP-bestanden. De SHA-256-waarden van de openbare downloads komen overeen met die van de gecontroleerde pakketten. De updater van 0.6.79 herkende de Windows- en Android-update en sloeg de Mac-testversie over.

## Mac

De [Mac-testversie voor macOS 14 en hoger](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.80-macos-preview.1) is beschikbaar als ZIP en DMG. Tijdens de [Mac-controle](https://github.com/webshadenl/webshade-mail-releases/actions/runs/49902457357) zijn de ZIP en de DMG op Intel geopend met een tijdelijk profiel. Het aanmeldscherm is in WebKit gecontroleerd. De app en de ingebouwde mailmotor bevatten code voor Intel en Apple Silicon. Beide downloads zijn na publicatie vergeleken met de geteste pakketten.

Alleen op Intel is het starten getest. De lokale ad-hocondertekening is gecontroleerd. Een Developer ID van Webshade en Apple-notarisatie ontbreken. Aanmelden bij een echte provider, OAuth en native meldingen zijn op de Mac nog niet in de praktijk getest.
