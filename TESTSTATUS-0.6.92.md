# Testresultaten Webshade Mail 0.6.92

- [Windows, ChromeOS en bronpakket](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50294430352) — 789 tests geslaagd, geen fouten en geen overgeslagen tests. Op Windows x64 zijn installatie, reparatie, herstart, profielbehoud, snelkoppelingen, verwijderen en upgraden van 0.6.90 gecontroleerd. De Defender-controle gaf geen detectie. De MSI heeft geen uitgevershandtekening.
- [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50293561577) — De APK is gebouwd en gecontroleerd. Het APK-certificaat komt overeen met versie 0.6.91. [Chrome](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50293561577) controleerde het contactbeheer en de navigatie met testcontacten op zes schermbreedtes van 320 tot 1280 pixels.
- [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50294430356) — universele app voor Intel en Apple Silicon. De ZIP en DMG zijn getest op een Intel-Mac. De Mac-testversie is lokaal ondertekend en niet door Apple genotariseerd. Er is geen praktijktest op Apple Silicon uitgevoerd.
- [Publicatiecontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50295851630) — de gedeelde bestanden in de APK, MSI en beide reguliere ZIP-pakketten zijn vergeleken. Alle zes downloads zijn na publicatie opnieuw opgehaald en byte voor byte gecontroleerd.

De tests gebruiken geen persoonlijk Google-account. Een fysieke Chromebook en de verschillende Linux-distributies zijn niet afzonderlijk getest.
