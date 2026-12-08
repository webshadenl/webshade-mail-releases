# Webshade Mail

Een Nederlandstalige app voor afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, agenda’s, handtekeningen, Nederlandse typehulp en voorlezen. Deze openbare repository biedt installatiebestanden en handleidingen. Je echte mail en lokale afspraken staan in het profiel op je eigen apparaat. De online demo gebruikt fictieve gegevens.

## Versie 0.6.1: dag, week, werkweek en maand

Open per account **Agenda** en kies **Dag**, **Week**, **Werkweek** of **Maand**. Dag, Week en Werkweek tonen afspraken op hun begintijd en duur. Week loopt van maandag tot en met zondag; Werkweek van maandag tot en met vrijdag. Overlappende afspraken staan naast elkaar en afspraken voor een hele dag staan in een aparte strook. Maand toont een rooster met zeven weekdagen.

Ook op een telefoon blijft de gekozen kalenderindeling behouden. Scroll binnen de agenda naar andere uren of dagen. Klik op een tijdvak om datum en begintijd voor een nieuwe afspraak in te vullen; klik in Maand op een datum om die dag te openen. De weergavekeuze wordt per mailaccount in het lokale profiel bewaard. **⋯ Meer opties** opent ICS-import, Google Agenda, vernieuwen, exporteren en terug naar mail.

De bestaande ICS-import vanuit bestanden en mail blijft beschikbaar, met controle vooraf en overlapcontrole tegen bekende afspraken. Ontbrekende of oude Google-gegevens worden als beperking gemeld. ICS-import gaat naar de lokale agenda en verstuurt geen RSVP.

**Google Agenda** biedt koppelen, agendakeuze, synchronisatie en online afspraken bewerken wanneer je schrijfrechten hebt. Eerder opgehaalde perioden blijven lokaal leesbaar. Een beheerder moet de app eerst in Google Cloud registreren en de Calendar API inschakelen; de download bevat geen vooraf geconfigureerde Google-client. Een Gmail-appwachtwoord regelt deze koppeling niet. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

Met **Volgorde wijzigen** onder de accountlijst of **Instellingen → Accounts → Accountvolgorde wijzigen** zet je accounts in je eigen volgorde. Gebruik **Omhoog/Omlaag** of het sleephandvat en kies **Volgorde opslaan**. Deze volgorde hoort bij je lokale profiel.

De bestaande mailbediening en het rustige opstartscherm blijven aanwezig. De gedeelde functies zitten in Windows, Android, Chromebook/Linux en de handmatige broninstallatie. Zie [de wijzigingsnotities](RELEASE-NOTES-0.6.1.md) en [Agenda en ICS](CALENDAR.md).

## Installatiebestanden

Beschikbaarheid en installatiebestanden staan bij [release v0.6.1](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.1). Je hebt geen GitHub-account nodig.

| Installatie | Download | Handleiding |
| --- | --- | --- |
| Windows 10/11, 64-bits Intel/AMD | [Webshade-Mail-Setup-0.6.1-x64.exe](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.1/Webshade-Mail-Setup-0.6.1-x64.exe) | [Windows installeren](WINDOWS-INSTALLER.md) |
| Android of geschikte Chromebook met Android | [Webshade-Mail-0.6.1-Android.apk](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.1/Webshade-Mail-0.6.1-Android.apk) | [Zelfstandige APK installeren](ANDROID-APK.md) |
| Chromebook met Linux | [Webshade-Mail-ChromeOS-0.6.1.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.1/Webshade-Mail-ChromeOS-0.6.1.zip) | [Chromebook/Linux installeren](CHROMEBOOK-INSTALLATIE.md) |
| Handmatige Node-installatie op Windows/Linux | [webshade-mail-0.6.1.zip](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.6.1/webshade-mail-0.6.1.zip) | [Lokale installatie](INSTALLATIE.md) |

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

De gerichte testreeks heeft **133 geslaagde tests**. De broncontrole omvatte **86 JavaScript-bestanden**, HTML-verwijzingen en het appmanifest. De kalenderbediening is gecontroleerd op desktop en mobiele breedtes van **390 en 320 pixels**, inclusief de grootste tekstinstelling en hoog contrast. De [teststatus van 0.6.1](TESTSTATUS-0.6.1.md) geeft de resultaten en maakt onderscheid tussen browser- en pakketcontroles. De releasepagina bevat de uitgavegegevens en controlecodes van de downloadbestanden.

Er is geen fysieke installatie- of volledige updateronde van 0.6.1 op Windows, Android of Chromebook uitgevoerd. Echte Google Cloud-consent en live Google-agendasynchronisatie zijn nog niet getest; de appregistratie moet eerst worden ingericht. De Google-tests gebruiken nagebootste providers. Eerdere apparaatresultaten gelden niet automatisch voor deze versie.

## Handleidingen

- [Wijzigingen in 0.6.1](RELEASE-NOTES-0.6.1.md)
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
