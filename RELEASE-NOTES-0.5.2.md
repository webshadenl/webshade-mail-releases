# Webshade Mail 0.5.2

Versie 0.5.2 corrigeert de opstartwachttijd van de Android-app. De Windows-, Android- en Chromebook/Linux-pakketten krijgen hetzelfde versienummer en bevatten alle functies van 0.5.1. De gepubliceerde release 0.5.1 blijft ongewijzigd beschikbaar.

## Android krijgt meer tijd om te starten

De native app wachtte maximaal 45 seconden op het ingebouwde mailprogramma. Bij een controle in een trage software-emulator hadden de geïnstalleerde runtime en productieafhankelijkheden ongeveer 73 seconden nodig om onder de identiteit van de app de gereedstatus te bereiken. De eerdere grens brak die start voortijdig af.

In 0.5.2 is deze maximale wachttijd **180 seconden**. De app gaat verder zodra het lokale programma gereed is; drie minuten is de bovengrens. De opstartcorrectie betreft de Android-app en verwijdert geen mailprofiel.

## Alle functies uit 0.5.1 blijven beschikbaar

- **Automatische lokale synchronisatie:** alle Gmail- en IMAP-accounts, beschikbare selecteerbare mappen, berichtinhoud en bijlagen worden bijgehouden. Na een geslaagde ronde volgt normaal ongeveer iedere vijf minuten een controle zolang de app draait. Geldige lokale inhoud wordt hergebruikt. Voortgang, fouten, pauzeren en hervatten staan bij **Instellingen → Offline & verhuizen**.
- **Sneller wisselen:** eerder geladen inboxen en mappen verschijnen direct uit het werkgeheugen en verversen daarna op de achtergrond. Alle servermappen zijn bereikbaar; **Concepten op server** staat los van de eigen appconcepten.
- **Meerdere berichten behandelen:** selectievakjes, Shift-bereiken en Ctrl+A vanuit de berichtenlijst. **Alles selecteren** geldt voor geladen regels; **Meer laden** selecteert nieuwe regels niet automatisch. Archiveren, naar de prullenbak verplaatsen, gelezen/ongelezen maken en sterren wijzigen gebeuren in groepen van maximaal 100. Mislukte regels blijven geselecteerd; er is geen automatische herhaling. Bulkverplaatsingen vereisen IMAP MOVE.
- **Afbeeldingen:** kies **Afbeeldingen tonen** per bericht of automatisch tonen bij **Instellingen → Leesbaarheid & typen**. De voorkeur gaat mee in je profiel. Externe afbeeldingen vragen verbinding en blijven in de lokale mailstand geblokkeerd.
- **Compact voorlezen:** een kleine luidsprekerknop bij het bericht of concept, met pauze en stop tijdens gebruik. Stem en snelheid blijven in Instellingen. Een geïnstalleerde lokale Nederlandse stem is nodig; Android gebruikt zijn native spraakmotor.
- **Zelfstandige Android-app:** ingebouwd lokaal mailprogramma, private profielopslag en de Android-bestandskiezer voor bijlagen en beveiligde, gestreamde profielexports. Tijdens normaal gebruik is geen aparte Linux-omgeving of Node-installatie nodig.

De [uitgebreide wijzigingen in 0.5.1](RELEASE-NOTES-0.5.1.md) blijven als historische release-informatie beschikbaar.

## Downloaden en bijwerken

| Platform | Bestand |
| --- | --- |
| Windows 10/11, 64-bits Intel/AMD | `Webshade-Mail-Setup-0.5.2-x64.exe` |
| Android / geschikte Chromebook met Android | `Webshade-Mail-0.5.2-Android.apk` |
| Chromebook met Linux | `Webshade-Mail-ChromeOS-0.5.2.zip` |
| Handmatige Node-installatie | `webshade-mail-0.5.2.zip` |

Download via [GitHub Releases](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.2); een GitHub-account is niet nodig. Windows 0.5.0 en 0.5.1 kunnen via **Instellingen → Updates** bijwerken. Windows 0.4.0 vraagt eenmalig de nieuwe installer. Android vraagt naast je keuze in de app een systeembevestiging voor de APK-installatie. Downloaden en installeren beginnen nooit automatisch. Je profiel blijft bij een normale update bewaard.

Kies vóór bijwerken, exporteren of importeren **Alle accounts pauzeren** en wacht op de bevestiging. Rond verzendingen en berichtacties af. Een handmatige Node/Linux-installatie vervangt programmabestanden handmatig met behoud van profiel en configuratie. Zie [Updates](UPDATES.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md).

**APK-installatie op een Chromebook blijft afhankelijk van het apparaat.** De app is niet in de Play Store gepubliceerd. ChromeOS kan voor een losse APK extra toestemming, ADB of ontwikkelaarsmodus vereisen; de officiële ADB-route gebruikt Linuxinstellingen. Er is geen algemene installatie met één klik op iedere Chromebook. Zie [Android en Chromebook](ANDROID-APK.md); de [Linux-route](CHROMEBOOK-INSTALLATIE.md) blijft beschikbaar.

## Teststatus en gebruiksgrenzen

**Android 0.5.2 blijft een bèta-uitgave.** De geïnstalleerde runtime en productieafhankelijkheden zijn in een software-emulator onder de identiteit van de app gestart, zoals hierboven beschreven. TLS 1.2/1.3, vertrouwde certificaatautoriteiten (CA) en hostnaamcontrole zijn eveneens in de emulator gecontroleerd. Een volledige test van de APK-interface en een test op een echte Chromebook zijn nog niet bevestigd. Installatie/update, echte providers, lokale stemmen en bestandskeuze vragen afzonderlijke apparaatcontroles. De Windows-installer heeft momenteel geen uitgeverscertificaat.

Laat de eerste synchronisatie afronden en controleer per account de status voordat je zonder verbinding op alle mail rekent. **Gedeeltelijke lokale kopie bewaard** betekent dat onderdelen ontbreken. Inkomende berichten zijn begrensd tot 35 MiB; providerfouten of onvoldoende opslagruimte kunnen eveneens onderdelen blokkeren. Bij schrijven/verzenden mogen bijlagen samen maximaal 20 MiB zijn; appconcepten hebben gezamenlijk een grens van 100 MiB. Er is geen automatische verzend- of offline actiewachtrij. De online demo bevat uitsluitend fictieve gegevens.
