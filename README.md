# Webshade Mail

Een Nederlandstalige mailapp met afzonderlijke Gmail- en IMAP-accounts, lokale mailopslag, handtekeningen, Nederlandse typehulp en voorlezen. De online demo bevat fictieve berichten. Deze openbare repository biedt installatiebestanden en handleidingen; downloaden vereist geen GitHub-account.

## Reguliere downloads en testuitgave 0.5.5

De gewone Windows-installer en het afzonderlijke Chromebook/Linux-installatiepakket blijven **0.5.2**. Versie **0.5.5** is een Android-prerelease met een volledig bronpakket voor handmatige installaties. De gedeelde demo bevat dezelfde bediening, zonder echte mailboxverbinding.

| Installatie | Bestand en vindplaats |
| --- | --- |
| Windows 10/11, 64-bits Intel/AMD | **Webshade-Mail-Setup-0.5.2-x64.exe**, bij de [reguliere release](https://github.com/webshadenl/webshade-mail-releases/releases/latest) |
| Chromebook met Linux | **Webshade-Mail-ChromeOS-0.5.2.zip**, bij de reguliere release |
| Android-prerelease, ook voor geschikte Chromebooks met Android | **Webshade-Mail-0.5.5-Android.apk**, bij [v0.5.5](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.5) |
| Handmatige Node-installatie op Windows/Linux | [**webshade-mail-0.5.5.zip**](https://github.com/webshadenl/webshade-mail-releases/releases/download/v0.5.5/webshade-mail-0.5.5.zip), bij v0.5.5 |

De stabiele updater biedt de prerelease niet automatisch aan. GitHubs automatisch aangeboden **Source code**-archieven van deze release-repository zijn geen vervanging voor de installatiebestanden of het volledige bronpakket.

## Wat verandert in 0.5.5?

Het mobiele menu heeft een zichtbare **Sluiten**-knop boven het scrollende deel. Het sluit ook via het donkere vlak ernaast, met Escape en na het kiezen van een account, map, nieuw bericht of instellingenactie. De toetsenbordfocus en de open/dicht-melding van de menuknop worden bijgewerkt.

De berichtenlijst begint met maximaal **100 berichten**. **Meer laden (+100)** voegt telkens maximaal 100 oudere regels toe. Verversen behoudt het eerder geladen aantal en bereik; terugschakelen naar een account, map of filter herstelt het tijdens gebruik bewaarde bereik. Bij **500 zichtbare regels** schuift **Verder naar oudere berichten** het bereik op. **Nieuwste berichten** keert terug naar de nieuwste 100. Dit is geen opslaglimiet: de volledige synchronisatie loopt door alle beschikbare pagina's. **Alle geladen berichten** selecteert alleen het huidige lijstbereik.

HTML-nieuwsbrieven behouden meer van hun opmaak: tabellen, breedtes, tussenruimte, kleuren en ondersteunde aanpassingen voor smalle schermen. Onder de afzender staat een compacte knop **Originele opmaak** / **Leesbare opmaak**. Standaard gebruikt de app je bestaande tekstgrootte en contrastinstellingen. De keuze geldt voor het geopende bericht en blijft behouden als je daarna **Afbeeldingen tonen** kiest.

Toestemming voor externe afbeeldingen blijft apart geregeld; offline blijven die geblokkeerd. CSS-achtergrondafbeeldingen, externe lettertypen en scripts worden niet ondersteund. Opmaak die een eerdere versie al uit een lokale kopie heeft verwijderd, kan offline niet worden hersteld. Open zo'n bericht eenmaal online om de inhoud opnieuw op te halen; alleen een volledige synchronisatie kan bestaande berichtinhoud blijven hergebruiken.

Bij inloggen of de eerste inrichting kun je **Aangemeld blijven op dit apparaat** aanvinken. De keuze staat standaard uit. Als je haar inschakelt, blijft je appaanmelding bij sluiten en opnieuw openen behouden. De termijn wordt tijdens gebruik verlengd en vervalt na **30 dagen zonder gebruik**. **Uitloggen** trekt de aanmelding meteen in.

Dit is bedoeld voor je eigen apparaat. De app bewaart geen aanmeldgeheimen in browser-localStorage; de lokale registratie staat apart versleuteld. Een profiel-export of -import neemt deze aanmelding niet mee: op het doelapparaat log je zelf in. Je mailprofiel blijft bestaan wanneer je uitlogt.

Bij **Account toevoegen** zoekt **Serverinstellingen zoeken** naar IMAP-/SMTP-servers, poorten, beveiliging en gebruikersnamen. Adressen op gmail.com en googlemail.com hebben ingebouwde standaardinstellingen. Voor andere domeinen probeert de app beperkte HTTPS-providerbronnen en Thunderbird ISPDB; alleen het domein gaat naar externe configuratiebronnen. Niet ieder domein wordt herkend en Exchange/EWS valt erbuiten. Handmatige invoer blijft mogelijk.

Lege velden kunnen na de zoekactie worden ingevuld. Bestaande instellingen blijven staan tot je **Gevonden instellingen gebruiken** kiest. Je wachtwoord vul je zelf in. Zoeken meldt je niet aan, maakt geen account aan en verstuurt geen mail. De demo gebruikt uitsluitend fictieve `.example`-gegevens.

De volledige 0.5.5-regressiesuite telt **231 tests: 229 geslaagd, 0 mislukt en 2 overgeslagen**. De twee overgeslagen Android-runtime-integratietests vereisen Unixsockets die de testhost blokkeert. De broncontrole van **65 JavaScriptbestanden, HTML-verwijzingen en het appmanifest** is geslaagd. De APK is gebouwd; de geldige v2-handtekening gebruikt dezelfde updatesleutel als eerdere Android-uitgaven.

De browsercontroles omvatten het menu op 320/390/900 pixels, de lijst met 650 fictieve berichten, beide nieuwsbriefopmaakstanden en het aanmeldformulier op smalle schermen. Een fysieke Android-/Chromebook-test, echte mailboxaanmelding en verzending zijn niet uitgevoerd. De afbeeldingstoestemming is gecontroleerd; een werkelijke externe afbeeldingsdownload en de specifieke probleemnieuwsbrief zijn in deze browserronde niet bevestigd. Het openen van APK 0.5.4 is eerder door de gebruiker bevestigd. De [release notes](RELEASE-NOTES-0.5.5.md) bevatten de controles en bestandshash; de [testinstructies](ANDROID-TEST-0.5.5.md) beschrijven de stappen. De [opstartpatch 0.5.4](RELEASE-NOTES-0.5.4.md) blijft als historie beschikbaar.

## Installeren en je profiel behouden

Installeer een Android-update over de bestaande app met dezelfde appidentiteit en ondertekeningssleutel. **Verwijder de app niet en wis de appopslag niet.** Maak vooraf een profiel-export als de app bereikbaar is.

Een handmatige installatie gebruikt het volledige nieuwe bronpakket. Maak een profiel-export, sluit het lokale programma af, behoud profiel en configuratie, vervang programmabestanden en voer `npm ci --omit=dev` uit. Het bronpakket bevat de gedeelde fix voor alle handmatige installaties. De bestaande Windows-installer 0.5.2 wordt daarmee niet automatisch bijgewerkt.

De Android-app heeft haar eigen runtime en heeft tijdens gebruik geen Linux-omgeving of losse Node-installatie nodig. **Het installeren van een losse APK op een Chromebook blijft afhankelijk van het apparaat en beleid.** De app staat niet in de Play Store. De officiële ADB-route gebruikt Linuxinstellingen; zie [Android en Chromebook](ANDROID-APK.md).

## Lokaal werken

Alle toegevoegde accounts worden op de achtergrond gesynchroniseerd, inclusief beschikbare mappen, berichten en bijlagen. Controleer bij **Offline & verhuizen** of de lokale kopie compleet is voordat je zonder verbinding op alle mail rekent. Synchronisatie werkt zolang het lokale programma draait. Nieuwe mail, verzenden en acties op de mailserver vereisen verbinding; er is geen automatische verzendwachtrij.

Je profiel verhuist via een beveiligd **.wmprofile**-bestand. Pauzeer alle accounts en wacht op de bevestiging vóór export, import of bijwerken. Voorlezen vereist een geïnstalleerde lokale Nederlandse stem. Externe afbeeldingen staan standaard uit en blijven in de lokale mailstand geblokkeerd.

## Handleidingen

- [Android 0.5.5 installeren en controleren](ANDROID-TEST-0.5.5.md)
- [Wijzigingen en status 0.5.5](RELEASE-NOTES-0.5.5.md)
- [Windows installeren](WINDOWS-INSTALLER.md)
- [Android en Chromebook installeren](ANDROID-APK.md)
- [Chromebook met Linux installeren](CHROMEBOOK-INSTALLATIE.md)
- [Handmatige installatie](INSTALLATIE.md)
- [Windows met de terminal](WINDOWS-TESTEN.md)
- [Profiel en offline mail](PROFIEL-EN-OFFLINE.md)
- [Updates via GitHub](UPDATES.md)
- [Voorlezen](VOORLEZEN.md)
- [Nederlandse typehulp](TYPHULP.md)
