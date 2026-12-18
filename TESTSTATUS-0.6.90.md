# Testresultaten Webshade Mail 0.6.90

- [Windows, ChromeOS en bronpakket](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50287080543) — 788 tests geslaagd, geen fouten en geen overgeslagen tests. Op Windows x64 zijn installatie, reparatie, herstart, profielbehoud, snelkoppelingen, verwijderen en upgraden van 0.6.89 gecontroleerd. De Defender-controle gaf geen detectie. De MSI heeft geen uitgevershandtekening.
- [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50285746688) — De APK is gebouwd en gecontroleerd. Het APK-certificaat komt overeen met versie 0.6.89. [Chrome](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50285950003) controleerde het contactbeheer en de navigatie met testcontacten op 390 en 1280 pixels breed.
- [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50287080382) — universele app voor Intel en Apple Silicon. De ZIP en DMG zijn getest op een Intel-Mac. De Mac-testversie is lokaal ondertekend en niet door Apple genotariseerd. Er is geen praktijktest op Apple Silicon uitgevoerd.
- [Publicatiecontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50288500275) — de gedeelde bestanden in de APK, MSI en beide reguliere ZIP-pakketten zijn vergeleken. Alle zes downloads zijn na publicatie opnieuw opgehaald en byte voor byte gecontroleerd.

De tests gebruiken geen persoonlijk Google-account. Een fysieke Chromebook en de verschillende Linux-distributies zijn niet afzonderlijk getest.
