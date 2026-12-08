# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. Je echte mail en lokale afspraken staan in het profiel op je eigen apparaat. De online demo gebruikt fictieve gegevens.

## Versie 0.6.2: compactere agenda op mobiel

De agenda neemt op een telefoon minder ruimte in. De kop en periodebediening zijn compacter; lagere uurvakken en smallere dagkolommen laten meer agenda tegelijk zien. Een dag met overlappende afspraken krijgt zo nodig extra breedte. De strook voor hele dagen verschijnt alleen wanneer die nodig is.

Maand heeft compacte datumvakken met één datumknop en een badge met het aantal afspraken. Open de datum om de afspraken in Dag te bekijken. Dag, Week, Werkweek en Maand blijven beschikbaar, evenals grotere tekst, hoog contrast en toetsenbordbediening. De weergavekeuze blijft per mailaccount in je profiel bewaard.

**⋯ Meer opties** opent ICS-import, Google Agenda, vernieuwen, exporteren en terug naar mail. De gedeelde aanpassing zit in Windows, Android, Chromebook/Linux en de handmatige broninstallatie. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.2.md) en [Agenda en ICS](CALENDAR.md).

De bestaande mailfuncties, ICS-import vanuit bestanden en mail, overlapcontrole en accountvolgorde blijven beschikbaar. **Google Agenda** vereist nog steeds registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Een Gmail-appwachtwoord regelt deze koppeling niet. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

## Installatiebestanden

Beschikbaarheid en installatiebestanden staan bij [release v0.6.2](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.2). Je hebt geen GitHub-account nodig.

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.2-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.2/Webshade-Mail-Setup-0.6.2-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.2-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.2/Webshade-Mail-0.6.2-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.2.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.2/Webshade-Mail-ChromeOS-0.6.2.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.2.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.2/webshade-mail-0.6.2.zip) | [Lokale installatie](INSTALLATIE.md) |

GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de vier pakketten hierboven. De Windows-installer heeft geen uitgeverscertificaat.

## Bijwerken met behoud van je profiel

**Windows:** vanaf installer 0.5.0 gebruik je **Instellingen → Updates**. Vanaf 0.4.0 voer je de nieuwe installer eenmalig uit over de volledig afgesloten installatie. De gegevensmap staat buiten de programmamap. Een eerdere handmatige broninstallatie gebruikt [profiel-export en -import](WINDOWS-INSTALLER.md#4-overstappen-van-de-eerdere-handmatige-installatie) bij de overstap naar de installer.

**Android/Chromebook met APK:** gebruik **Instellingen → Updates** of installeer de nieuwe APK over de bestaande app. Android vraagt installatiebevestiging. Verwijder de bestaande app of haar gegevens niet voor een normale update. Pakketidentiteit en ondertekeningssleutel moeten overeenkomen.

**Chromebook/Linux en handmatige Node-installaties:** maak een profiel-export, pauzeer de synchronisatie en sluit de lokale app af. Voeg de nieuwe programmabestanden samen met de bestaande map; behoud `.env`, `.webshade-profile.json` en alle profielmappen. Voer `npm ci --omit=dev` uit en maak zo nodig de Linux-snelkoppeling opnieuw met `npm run desktop`. Voer voor een bestaande installatie niet opnieuw `npm run setup` uit. Volg [de Linux-updatehandleiding](CHROMEBOOK-INSTALLATIE.md#8-bijwerken-met-behoud-van-je-profiel).

Bewaar open afspraken en concepten en laat lopende mail- en agenda-acties afronden. De ingebouwde updater haalt hogere gepubliceerde reguliere releases op. Automatisch controleren betekent geen automatisch downloaden of installeren. De Linux-route werkt handmatig bij. Zie [Updates via GitHub](UPDATES.md).

## Chromebook: twee installatieroutes

De **APK** bevat haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. Het installeren van een losse APK hangt af van Android-ondersteuning en het beleid op het apparaat. De app staat niet in de Play Store; de officiële ADB-route gebruikt Linuxinstellingen. Zie [Android en Chromebook](ANDROID-APK.md).

Het **Chromebook/Linux-ZIP** draait in de Linux-omgeving en wordt in Chrome bediend. Je installeert Node.js 24+ en de serveronderdelen eenmalig zelf. Een snelkoppeling naar de online demo is geen lokale mailinstallatie.

## Offline gebruik en verhuizen

Alle toegevoegde mailaccounts worden op de achtergrond gesynchroniseerd met beschikbare mappen, berichten en bijlagen. Controleer bij **Offline & verhuizen** of de lokale kopie compleet is voordat je offline op alle mail rekent. Nieuwe mail, verzenden en acties bij de provider vragen verbinding; er is geen automatische verzendwachtrij.

Lokale afspraken blijven offline bewerkbaar. Van Google zijn alleen eerder opgehaalde perioden lokaal leesbaar; Google synchroniseren of wijzigen vereist internet. ICS-import gaat naar de lokale agenda. Herhalende lokale reeksen bewerk je in de oorspronkelijke agenda en importeer je opnieuw. Google-bewerkingen aan een herhaling gelden alleen voor de geopende afzonderlijke afspraak. ICS-alarmen starten geen automatische meldingen.

Met een beveiligd **.wmprofile**-bestand neem je mail, lokale agenda’s, opgeslagen Google-afspraken, accountvolgorde en de agendaweergave per account mee. Google kan opnieuw aanmelden vragen. Een onthouden appaanmelding verhuist niet mee. De losse ICS-export bevat alleen lokale afspraken en is geen volledige profielbackup.

## Teststatus

De [teststatus van 0.6.2](TESTSTATUS-0.6.2.md) beschrijft het controlebereik en de gebruiksgrenzen. Eerdere testresultaten gelden niet automatisch voor deze uitgave. De releasepagina is de bron voor de downloadbestanden en hun controlecodes.

Er is geen fysieke installatie- of volledige updateronde van 0.6.2 op Windows, Android of Chromebook uitgevoerd. Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de appregistratie moet eerst worden ingericht.

## Handleidingen

- [Wijzigingen in 0.6.2](RELEASE-NOTES-0.6.2.md)
- [Agenda, ICS en afspraken uit mail](CALENDAR.md)
- [Google Agenda inrichten](GOOGLE-AGENDA.md)
- [Windows installeren](WINDOWS-INSTALLER.md)
- [Android en Chromebook installeren](ANDROID-APK.md)
- [Chromebook met Linux installeren](CHROMEBOOK-INSTALLATIE.md)
- [Handmatige installatie](INSTALLATIE.md)
- [Windows met de terminal](WINDOWS-TESTEN.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Updates via GitHub](UPDATES.md)
- [Nederlandse typehulp](TYPHULP.md)
- [Voorlezen](VOORLEZEN.md)
- [Google-aanmelding voor Gmail](GOOGLE-OAUTH.md)

Deel met een andere persoon het oorspronkelijke installatiebestand. Die maakt een eigen profiel. Deel geen persoonlijke profielmap, configuratie of mailbackup.
