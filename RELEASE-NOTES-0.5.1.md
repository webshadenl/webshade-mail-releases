# Webshade Mail 0.5.1

Versie 0.5.1 voegt automatische lokale synchronisatie, sneller wisselen tussen mailboxen, acties op meerdere berichten en een zelfstandige Android-app toe. De online demo blijft een omgeving met fictieve berichten; echte accounts en de blijvende offline kopie gebruik je in je lokale installatie.

## Alle accounts op de achtergrond bijhouden

Alle toegevoegde Gmail- en IMAP-accounts worden gesynchroniseerd, ook wanneer hun inbox niet geopend is. De app neemt alle beschikbare selecteerbare mappen, berichtinhoud en bijlagen mee. Na een geslaagde ronde volgt normaal ongeveer iedere vijf minuten een controle zolang het lokale programma draait. Al geldige lokale berichtinhoud en bijlagen worden hergebruikt.

Bij **Instellingen → Offline & verhuizen** zie je per account de voortgang en eventuele fouten. Je kunt één account of alle accounts pauzeren en hervatten. Kies vóór een profieloverdracht of update **Alle accounts pauzeren** en wacht op de bevestiging.

De eerste ronde kan bij een grote mailbox tijd en opslagruimte vragen. **Gedeeltelijke lokale kopie bewaard** betekent dat onderdelen ontbreken. De inkomende berichtbron is begrensd tot 35 MiB; verbindingsfouten, providerfouten en onvoldoende vrije ruimte kunnen eveneens een volledige kopie verhinderen. Controleer de status voordat je zonder verbinding op alle mail rekent.

## Sneller wisselen en meer mappen bereiken

Eerder geladen inboxen en mappen verschijnen direct uit het werkgeheugen. Daarna wordt op de achtergrond ververst. Een mislukte verversing laat de aanwezige lijst bruikbaar met een melding dat de gegevens verouderd kunnen zijn. Account, map, filters, zoekterm en offline stand blijven strikt gescheiden. Uitloggen en profiel- of accountgrenzen wissen relevante gegevens; late oude antwoorden kunnen geen andere mailbox overschrijven.

Alle beschikbare servermappen zijn bereikbaar; de lijst is niet meer beperkt tot twaalf extra mappen. **Concepten** zijn de eigen appconcepten. De providerconcepten verschijnen afzonderlijk als **Concepten op server**.

## Acties op meerdere berichten

Selectievakjes, Shift voor een bereik en Ctrl+A vanuit de berichtenlijst maken meervoudige acties mogelijk. **Alles selecteren** geldt uitsluitend voor de geladen berichten. **Meer laden** selecteert nieuwe regels niet automatisch.

Beschikbare acties zijn archiveren, naar de prullenbak verplaatsen, gelezen/ongelezen maken en sterren toevoegen/verwijderen. De app verwerkt maximaal 100 berichten per verzoek. Succesvolle regels worden bijgewerkt; mislukte regels blijven geselecteerd met een melding en worden niet automatisch opnieuw geprobeerd. De bulkverplaatsing vereist IMAP MOVE en voert geen algemene EXPUNGE op de bronmap uit. Serverwijzigingen vragen verbinding; er is geen offline actiewachtrij.

## Afbeeldingen en compacte voorleesbediening

Externe afbeeldingen staan standaard uit. Met **Afbeeldingen tonen** geef je toestemming voor het geopende bericht. Bij **Leesbaarheid & typen** kun je automatisch tonen inschakelen; deze voorkeur gaat mee in je profiel. Laden van externe afbeeldingen vereist internet en kan door de afbeeldingsserver worden waargenomen. In de lokale mailstand blijven ze geblokkeerd. Ingesloten afbeeldingen blijven ondersteund.

Het grote voorleesblok is vervangen door een kleine luidsprekerknop bij het bericht en concept. Pauze- en stopknoppen verschijnen tijdens gebruik; stem en snelheid blijven in Instellingen staan. De bestaande voorleeslogica gebruikt uitsluitend lokale Nederlandse stemmen. Op Android sluit deze aan op de native spraakmotor. Er moet een lokale Nederlandse stem op het apparaat geïnstalleerd zijn; de app kiest geen online vervangende stem.

## Zelfstandige Android-app (eerste bèta-uitgave)

**Webshade-Mail-0.5.1-Android.apk** bevat de lokale runtime, de mailinterface en de Nederlandse woordenlijst. De app bewaart het profiel in private appopslag en heeft tijdens normaal gebruik geen aparte Node-installatie, terminal of Linux-omgeving nodig. Bijlagen en beveiligde profielexports worden via de Android-bestandskiezer opgeslagen. De export schrijft in kleine delen rechtstreeks naar het gekozen document; de 256 MiB-geheugengrens van de gewone browserfallback geldt daar niet.

Updates komen via de vaste openbare GitHub-repository. Controleren kan automatisch; downloaden en installeren beginnen pas na je eigen klik. Android vraagt daarna systeembevestiging voor de installatie.

**Op Chromebook blijft de installatie een afzonderlijke voorwaarde.** Het apparaat moet geschikte Android-ondersteuning hebben. De app is niet in de Play Store gepubliceerd. ChromeOS kan voor een losse APK extra toestemming, ADB of ontwikkelaarsmodus vereisen; de officiële ADB-route gebruikt Linuxinstellingen. Er is daarom geen algemene installatie met één klik op iedere Chromebook. Zie [Android en Chromebook](ANDROID-APK.md). De [Linux-installatie](CHROMEBOOK-INSTALLATIE.md) blijft beschikbaar.

## Installatiebestanden en overstappen

| Platform | Bestand |
| --- | --- |
| Windows 10/11, 64-bits Intel/AMD | `Webshade-Mail-Setup-0.5.1-x64.exe` |
| Android / geschikte Chromebook met Android | `Webshade-Mail-0.5.1-Android.apk` |
| Chromebook met Linux | `Webshade-Mail-ChromeOS-0.5.1.zip` |

Download via [GitHub Releases](https://github.com/webshadenl/webshade-mail-releases/releases/latest). Een GitHub-account is niet nodig. De Windows-installer van 0.5.0 kan via **Instellingen → Updates** bijwerken. Gebruikers van 0.4.0 voeren eenmalig de nieuwe 0.5.1-installer uit nadat de oude lokale app volledig is afgesloten. De bestaande profielmap blijft bij die programma-update bewaard.

Handmatige Node/Linux-installaties vervangen hun programmabestanden handmatig. Maak daarvoor een profiel-export, sluit het programma af en behoud je profiel en configuratie. Zie [Installatie](INSTALLATIE.md), [Updates](UPDATES.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md).

## Teststatus en gebruiksgrenzen

Gerichte geautomatiseerde tests controleren onder meer synchronisatie en hergebruik, accountscheiding en late netwerkreacties, gedeeltelijke bulkresultaten, offline afbeeldingen, voorleespauze/hervat, native bridgebegrenzing, bestandsstreams en updaterstatus. De broncontroles en tests zijn geen bewijs dat een APK of Windows-installer op ieder apparaat werkt.

**Android 0.5.1 is de eerste bèta-uitgave van het Android-pakket.** De TLS-tests van de Android-runtime zijn in de emulator geslaagd voor TLS 1.2 en 1.3, inclusief controle van vertrouwde certificaatautoriteiten (CA) en hostnamen. Een volledige test van de APK-interface en een test op een echte Chromebook zijn nog niet bevestigd.

Een volledige native installatie- en updateronde, echte providerverbindingen, offline stemmen en bestandskeuze moeten afzonderlijk op het doelapparaat worden bevestigd. De Windows-installer heeft momenteel geen uitgeverscertificaat. Android/ChromeOS kan APK-installatie door apparaatbeleid beperken.

Bewaarde appconcepten worden niet naar de conceptmap van de provider gesynchroniseerd. De app synchroniseert niet wanneer het lokale programma afgesloten is. Er is geen automatische verzendwachtrij. De bestaande grenzen van gezamenlijk 20 MiB aan bijlagen per uitgaand bericht en 100 MiB aan appconcepten blijven gelden.
