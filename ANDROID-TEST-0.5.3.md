# Android 0.5.3 testen zonder je profiel te verwijderen

Deze instructie hoort uitsluitend bij de **Android-diagnosetest 0.5.3**. Het gemelde verdwijnen van het startscherm op de ASUS C433T is nog niet verklaard of aantoonbaar opgelost; een crash is daarmee niet bevestigd. De reguliere Windows-, Chromebook/Linux- en websitedownloads blijven 0.5.2.

## 1. Bereid de testupdate voor

Gebruik **Webshade-Mail-0.5.3-Android.apk** zodra die als ondertekend bestand op de [0.5.3-prereleasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.3) is gepubliceerd. Deze prerelease komt niet automatisch via de stabiele updater binnen.

Kan de huidige app nog openen, maak dan vooraf een beveiligde profiel-export. **Verwijder de huidige app niet en gebruik niet “Opslag wissen”.** De test-APK hoort dezelfde appidentiteit en ondertekeningssleutel te gebruiken, zodat Android de bestaande installatie en het private profiel kan bijwerken.

## 2. Installeer over de bestaande app

Op een Android-apparaat dat losse APK-installatie toestaat, open je het gepubliceerde bestand en bevestig je de update in het systeemvenster.

### Op een Chromebook met ADB

Gebruik deze stappen alleen wanneer de ADB-route op je Chromebook al is ingericht en toegestaan. Open een terminal in de map met de APK:

```bash
adb connect arc
adb -s arc:5555 install -r Webshade-Mail-0.5.3-Android.apk
```

Bevestig de Android-toestemming voor de ADB-verbinding als die wordt gevraagd. `-s arc:5555` kiest expliciet de Android-omgeving van deze Chromebook.

### Op een ander Android-apparaat via een aangesloten computer

Is één Android-apparaat via een al ingerichte ADB-verbinding aangesloten, voer dan vanuit de map met de APK uit:

```bash
adb install -r Webshade-Mail-0.5.3-Android.apk
```

`-r` vervangt de bestaande app met behoud van appgegevens. Wacht op de installatiereactie. Bij een fout over pakketidentiteit of ondertekening stop je en bewaar je de foutmelding; verwijder de app niet om dit te omzeilen. De [APK-handleiding](ANDROID-APK.md) beschrijft de installatievoorwaarden van ChromeOS. Deze test vereist geen nieuwe fabrieksreset of het wissen van je mailprofiel.

## 3. Open de app en noteer de fase

Open Webshade Mail vanuit de appstarter. Het native startscherm en de diagnoseknoppen worden vóór de WebView en Node-runtime gemaakt. Noteer de getoonde versie en de laatste zichtbare opstartfase. Na het controleren van de programmaonderdelen volgt een afzonderlijke runtimecontrole van maximaal **20 seconden**. Daarna geldt voor de backendstart maximaal **180 seconden**. De app gaat verder zodra een stap gereed is.

Laat het startscherm staan tot de mailinterface of een foutmelding verschijnt. Als het hele venster verdwijnt, noteer dan ongeveer hoe lang het zichtbaar was en welke fase je als laatste zag. Dat blijft een testbevinding, ook wanneer er geen diagnoseknop meer bereikbaar is.

## 4. Bewaar de diagnose als de knoppen bereikbaar zijn

Kies **Diagnose kopiëren** of **Diagnose opslaan** op het native startscherm. Bij opslaan kies je zelf een tekstbestand via de Android-bestandskiezer. Het verslag bevat de begrensde versie-, systeem-, fase- en foutgegevens van de opstartcontrole. Mailinhoud, accounts, installatiecodes en profielpaden horen niet in dit verslag.

Geef bij de testbevindingen het Chromebookmodel, de ChromeOS-versie, de getoonde appversie, de laatste fase of foutcode en het gekopieerde/opgeslagen diagnoseverslag. Meld afzonderlijk of het venster verdween, een fout bleef tonen of de mailinterface opende. Stuur geen wachtwoorden of profiel-export mee voor deze opstartdiagnose.

## Wat hiermee nog niet bewezen is

`node --version` in de Linux-terminal controleert een eventuele Linux-installatie van Node. Dit is geen test van de ingebouwde Android-runtime of van de APK. Ook een localhost-adres openen in de gewone Chrome-browser is hier geen automatische testmethode: deze app draait in de Android-omgeving en gebruikt een wisselende lokale poort. Test deze uitgave door de geïnstalleerde Android-app te openen en haar native opstartdiagnose te bekijken.

Een zichtbaar startscherm, een geslaagde Node-versiecontrole of een diagnosebestand bevestigt niet dat de volledige app op je Chromebook werkt. Een succesvolle start van de complete APK-interface, echte accounts, voorlezen, bestandskeuze en profielbehoud bij een volgende update moeten afzonderlijk worden bevestigd. De [release notes](RELEASE-NOTES-0.5.3.md) vermelden de status van deze testuitgave.
