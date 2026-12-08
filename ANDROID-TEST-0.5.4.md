# Android 0.5.4 testen met je bestaande profiel

**0.5.4 is een afzonderlijke Android-testuitgave.** De patch herstelt een lokaal gereproduceerde fout waarbij hetzelfde startscript via een ander pad stil kon afsluiten; de oplossing is met lokale regressietests bevestigd. Of dit ook het ontvangen API 37/ARM64-diagnoseverslag verklaart en de app op dat apparaat laat openen, moet nog worden getest. Windows-, Chromebook/Linux- en websitedownloads blijven 0.5.2.

## 1. Gebruik de ondertekende testupdate

De ondertekende en gecontroleerde **Webshade-Mail-0.5.4-Android.apk** is voorbereid. Gebruik het bestand zodra het op de [0.5.4-prereleasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.5.4) is gepubliceerd. De stabiele updater biedt deze test niet automatisch aan. Bouw en signatuurcontrole zijn geslaagd; de APK gebruikt hetzelfde ondertekeningscertificaat als 0.5.2 en 0.5.3.

De update moet dezelfde appidentiteit en ondertekeningssleutel gebruiken als je bestaande app. **Verwijder de huidige app niet en kies niet “Opslag wissen”.** Maak een beveiligde profiel-export als de huidige app nog bereikbaar is. Installeer de test over de bestaande versie, zodat Android het private profiel kan behouden.

## 2. Installeer over de bestaande app

### Chromebook met een al ingerichte ADB-route

Gebruik deze stappen alleen als de ADB-route al is ingericht en APK-installatie is toegestaan. Open een terminal in de map met de APK en voer de opdrachten na elkaar uit:

```bash
adb connect arc
adb -s arc:5555 install -r Webshade-Mail-0.5.4-Android.apk
```

Bevestig eventuele Android-toestemming na de eerste opdracht. `-s arc:5555` kiest expliciet de Android-omgeving van de Chromebook. `-r` vraagt om vervanging van de bestaande app met behoud van appgegevens.

### Ander Android-apparaat

Open de ondertekende APK via de bestandsapp als jouw apparaat dat toestaat en bevestig de update. Gebruik je één Android-apparaat via een al ingerichte ADB-verbinding met een computer, voer dan vanuit de map met de APK uit:

```bash
adb install -r Webshade-Mail-0.5.4-Android.apk
```

Bij een fout over pakketidentiteit of ondertekening stop je en bewaar je de melding. Verwijder de app niet om dit te omzeilen. De [Android-handleiding](ANDROID-APK.md) beschrijft de installatievoorwaarden; deze test vraagt geen fabrieksreset of nieuwe Linux-Node-installatie.

## 3. Open de Android-app en controleer de versie

Start Webshade Mail vanuit de appstarter. Op het native scherm hoort **Versie 0.5.4** te staan. Noteer de laatste zichtbare fase. Na controle van de programmaonderdelen volgt een runtimecontrole van maximaal **20 seconden**; de daaropvolgende backendstart heeft maximaal **180 seconden**. De app gaat verder zodra een stap gereed is.

Meld of de mailinterface opent. Bij een fout of stilstaand startscherm kies je **Diagnose kopiëren** of **Diagnose opslaan**. Bewaar bij opslaan het tekstbestand via de Android-bestandskiezer. Verdwijnt het venster, noteer dan welke fase je nog zag en ongeveer na hoeveel tijd dat gebeurde.

Geef de getoonde appversie, het apparaatmodel, Android-/ChromeOS-versie, de laatste fase of foutcode en het diagnoseverslag door. Deel geen wachtwoorden of profiel-export voor deze opstartcontrole. Beschrijf afzonderlijk of de interface opende, een fout bleef tonen of het venster verdween.

## Geen aanvullende Node-installatie nodig

De APK bevat haar eigen Android-runtime. `node --version` in de Linux-terminal controleert een eventuele Linux-installatie van Node en is geen APK-test. Ook localhost in de gewone Chrome-browser is hier geen automatische testroute: de app draait in de Android-omgeving en gebruikt een wisselende lokale poort. Test via de geïnstalleerde Android-app en haar native diagnoseknoppen.

De [release notes en teststatus](RELEASE-NOTES-0.5.4.md) onderscheiden de lokaal bevestigde codefout van de nog onbevestigde uitkomst op het gebruikersapparaat.
