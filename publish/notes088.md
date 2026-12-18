## Android en Chromebook met Android-ondersteuning

Download **Webshade-Mail-0.6.88-Android.apk** en installeer deze over je bestaande Webshade Mail-app. Verwijder de oude app niet. Gebruik je ADB op je Chromebook, voer dan in de map met het bestand `adb install -r Webshade-Mail-0.6.88-Android.apk` uit.

- Kies de tekstgrootte in punten bij Opstellen of in de werkbalk, ook 11 pt. Bestaande instellingen behouden hun zichtbare grootte.
- Open **Instellingen → Accounts → Google Contacten**. Bij een gekoppeld account zonder voltooide synchronisatie haalt de app de contacten opnieuw op zodra je het adresboek online opent. Met **Nu ophalen** kun je het zelf opnieuw proberen.
- Verschillende meldingen geven aan of Google om toestemming vraagt, de People API is uitgeschakeld of er te veel verzoeken zijn gedaan.

De [Android-bouw en 82 tests](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50273396441) zijn geslaagd. De APK gebruikt hetzelfde ondertekeningscertificaat als versie 0.6.86. De koppeling is getest met gesimuleerde Google-antwoorden. Een praktijktest met een echt account op een Chromebook staat nog open.

Deze afzonderlijke download voor Android laat het algemene updatekanaal voor de andere platforms intact.

SHA-256 `3acd633239fc108326761fff3933cf8c95baa436c820997d405b318b1fc575a5`
