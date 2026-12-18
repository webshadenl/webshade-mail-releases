# Testresultaten Webshade Mail 0.6.94

- [Windows, ChromeOS en bronpakket](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50314725410) — 791 tests geslaagd, geen fouten en geen overgeslagen tests. Op Windows x64 zijn installatie, reparatie, herstart, profielbehoud, snelkoppelingen, verwijderen en upgraden van 0.6.93 gecontroleerd. De Defender-controle gaf geen detectie. De MSI heeft geen uitgevershandtekening.
- [Android](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50318505418) — De APK is gebouwd en gecontroleerd. Het APK-certificaat komt overeen met versie 0.6.92.
- [Chrome](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50314725232) — getest met een lange mail in een testaccount op 390, 930, 1024 en 1360 pixels breed. Het schrijfvenster kon worden verplaatst, geschaald en hersteld. Het origineel bleef leesbaar en ging één keer mee. Ook het opslaan van concepten en teruglezen van antwoorden zijn gecontroleerd.
- [macOS](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50318505658) — universele app voor Intel en Apple Silicon. De ZIP en DMG zijn getest op een Intel-Mac. De Mac-testversie is lokaal ondertekend en niet door Apple genotariseerd. Er is geen praktijktest op Apple Silicon uitgevoerd.
- [Publicatiecontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50320184115) — de gedeelde bestanden in de APK, MSI en beide reguliere ZIP-pakketten zijn vergeleken. Alle zes downloads zijn na publicatie opnieuw opgehaald en byte voor byte gecontroleerd. De updater heeft de MSI en APK voor 0.6.94 herkend.

De tests gebruiken geen persoonlijk Google-account. Een fysieke Chromebook en de verschillende Linux-distributies zijn niet afzonderlijk getest.
