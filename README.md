# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. De online demo gebruikt fictieve gegevens.

## Versie 0.6.4: direct lokale mail, minder serververkeer

**De mailweergave gebruikt altijd de opgeslagen mail op je apparaat, ook wanneer je online bent.** Berichtenlijsten, zoeken, geopende berichten en opgeslagen bijlagen worden uit je lokale profiel gelezen. Deze leesacties vragen geen mail opnieuw op bij Gmail of de IMAP-provider. Synchronisatie kan ondertussen nieuwe mail ophalen.

Nieuwe berichtinhoud wordt eerst op het apparaat opgeslagen en verschijnt daarna in de leesbare berichtenlijst. Bij een nieuw account kan de lijst aanvankelijk leeg zijn terwijl de eerste berichten worden bewaard. Wat al is opgeslagen blijft leesbaar wanneer de mailserver onbereikbaar is. De app hergebruikt eerder getoonde lijsten en berichtinhoud; een lichte controle bij het lokale programma kijkt of de opgeslagen gegevens veranderd zijn.

Volgende synchronisatierondes gebruiken bewaarde mapgegevens om nieuwe mail, gewijzigde leesstatus en verwijderingen te verwerken. Waar de server dit ondersteunt worden alleen gewijzigde vlaggen opgehaald; anders blijft een compacte controle van berichtnummers en vlaggen nodig. Bestaande volledige berichtinhoud wordt hergebruikt. Ontbrekende bijlagen worden samen met de berichtinhoud uit dezelfde oorspronkelijke maildownload opgeslagen.

De eerste synchronisatie moet de mailbox nog opbouwen. **Synchronisatie pauzeren (lokale modus)** pauzeert het online mailwerk; je hoeft deze optie niet aan te zetten om mail lokaal te lezen. Synchroniseren, verzenden en acties zoals archiveren hebben verbinding nodig. Externe afbeeldingen kunnen volgens je afbeeldingsvoorkeur afzonderlijk internetverkeer veroorzaken.

Deze wijziging zit in Windows, Android, Chromebook/Linux en de handmatige broninstallatie. De compacte mobiele berichtlezer, agenda en toegankelijkheidsinstellingen blijven beschikbaar. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.4.md) en [Profiel en offline mail](PROFIEL-EN-OFFLINE.md).

## Installatiebestanden

Beschikbaarheid en installatiebestanden staan bij [release v0.6.4](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.4). Je hebt geen GitHub-account nodig.

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.4-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.4/Webshade-Mail-Setup-0.6.4-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.4-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.4/Webshade-Mail-0.6.4-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.4.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.4/Webshade-Mail-ChromeOS-0.6.4.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.4.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.4/webshade-mail-0.6.4.zip) | [Lokale installatie](INSTALLATIE.md) |

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de vier pakketten hierboven. De Windows-installer heeft geen uitgeverscertificaat.

## Bijwerken met behoud van je profiel

**Windows:** vanaf installer 0.5.0 gebruik je **Instellingen → Updates**. Vanaf 0.4.0 voer je de nieuwe installer eenmalig uit over de volledig afgesloten installatie. De gegevensmap staat buiten de programmamap. Een eerdere handmatige broninstallatie gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie) bij de overstap naar de installer.

**Android/Chromebook met APK:** gebruik **Instellingen → Updates** of installeer de nieuwe APK over de bestaande app. Android vraagt installatiebevestiging. Verwijder de bestaande app of haar gegevens niet voor een normale update. Pakketidentiteit en ondertekeningssleutel moeten overeenkomen.

**Chromebook/Linux en handmatige Node-installaties:** maak een profiel-export, pauzeer de synchronisatie en sluit de lokale app af. Voeg de nieuwe programmabestanden samen met de bestaande map; behoud `.env`, `.webshade-profile.json` en alle profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

Bewaar open afspraken en concepten en laat lopende mail- en agenda-acties afronden. De ingebouwde updater haalt hogere gepubliceerde reguliere releases op. Automatisch controleren betekent geen automatisch downloaden of installeren. De Linux-route werkt handmatig bij. Zie [Updates via GitHub](UPDATES.md).

## Chromebook: twee installatieroutes

De **APK** bevat haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. Het installeren van een losse APK hangt af van Android-ondersteuning en het beleid op het apparaat. De app staat niet in de Play Store; de officiële ADB-route gebruikt Linuxinstellingen. Zie [Android en Chromebook](ANDROID-APK.md).

Het **Chromebook/Linux-ZIP** draait in de Linux-omgeving en wordt in Chrome bediend. Je installeert Node.js 24+ en de serveronderdelen eenmalig zelf. Een snelkoppeling naar de online demo is geen lokale mailinstallatie.

## Profiel, agenda en Google-inrichting

Voor offline gebruik en het verhuizen van een bestaand profiel volg je [Profiel en offline mail](PROFIEL-EN-OFFLINE.md). De kalenderbediening staat in [Agenda en ICS](CALENDAR.md).

Deze uitgave wijzigt de Google-inrichting niet. Google Agenda vereist registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Een Gmail-appwachtwoord regelt deze koppeling niet. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

## Teststatus

De [teststatus van 0.6.4](TESTSTATUS-0.6.4.md) beschrijft het controlebereik en de gebruiksgrenzen. Eerdere testresultaten gelden niet automatisch voor deze uitgave. De releasepagina is de bron voor de downloadbestanden en hun controlecodes.

Er is geen fysieke installatie- of volledige updateronde van 0.6.4 op Windows, Android of Chromebook uitgevoerd. Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de appregistratie moet eerst worden ingericht.

## Handleidingen

- [Wijzigingen in 0.6.4](RELEASE-NOTES-0.6.4.md)
- [Windows installeren](WINDOWS-INSTALLER.md)
- [Android en Chromebook installeren](ANDROID-APK.md)
- [Chromebook met Linux installeren](CHROMEBOOK-INSTALLATIE.md)
- [Handmatige installatie](INSTALLATIE.md)
- [Windows met de terminal](WINDOWS-TESTEN.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Updates via GitHub](UPDATES.md)
- [Nederlandse typehulp](TYPHULP.md)
- [Voorlezen](VOORLEZEN.md)
- [Agenda, ICS en afspraken uit mail](CALENDAR.md)
- [Google Agenda inrichten](GOOGLE-AGENDA.md)
- [Google-aanmelding voor Gmail](GOOGLE-OAUTH.md)

Deel met een andere persoon het oorspronkelijke installatiebestand. Die maakt een eigen profiel. Deel geen persoonlijke profielmap, configuratie of mailbackup.
