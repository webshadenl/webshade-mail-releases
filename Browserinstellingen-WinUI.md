# Browserinstellingen in WinUI: aanvulling voor de volgende release

Deze wijziging is een testaanvulling op de bestaande 0.6.138-kandidaat (commit `082781f9a880883f410eccdf7168f7cfcdb75d89`), geen reguliere release en geen nieuw installatiebestand.

- In de native Windows-app: **Instellingen → Systeem & beheer → Browserinstellingen overnemen**, ook vindbaar via zoeken. Het systeemvak blijft beschikbaar.
- Bij overgang van een bestaande desktopconfiguratie naar een nieuw WebView2-profiel verschijnt één wegklikbare tip na het laden van de bruikbare interface en aanmelden. Geen tip bij een schone installatie of gewone browser. Geen verplichte wizard, vaste wachttijd of wijzigingen aan mailaccounts.
- Dezelfde lokale overdracht blijft van kracht. Er wordt niet automatisch geëxporteerd of geïmporteerd; de gebruiker kiest zijn oude Chrome- of Edge-profiel. Wachtwoorden, cookies en sessies worden niet geëxporteerd. De nieuwe toegangsroute wacht op het opslaan van openstaande profielvoorkeuren en blokkeert bij een open concept of onopgeslagen wijziging.
- Alle andere platformen behouden hun bestaande bediening. De lokale serviceworker-cache krijgt een eigen testidentiteit.

## Reproduceren

Download en controleer het bronpakket van 0.6.136 zoals beschreven in `Prestatiemetingen-0.6.138.md`. Pak uit. Voer eerst `patch -p1 --fuzz=0 < ../ci/perf138.patch` uit en vervolgens `patch -p1 --fuzz=0 < ../ci/browser-preferences-settings.patch` vanuit `webshade-mail`. Pas de aanvulling niet toe op 0.6.136 zonder de 0.6.138-patch.

`node scripts/check.mjs` en `node --test test/windows-migration-tip.test.mjs` controleren syntaxis, eenmalige tip, platformafbakening, hostbericht en de bescherming van open wijzigingen. `scripts/test-windows-migration.py` controleert de instellingenroute en het bestaande export/importproces met twee geïsoleerde bronprofielen. Windows CI gebruikt echte Chrome en Edge als bronbrowsers en een gesimuleerde WinUI-brug in Edge; de native WinUI-starttest draait afzonderlijk met een wegwerpprofiel. Dit is geen fysieke Windows 11-gebruikerstest.

**Status (28 december 2026):** [GitHub Actions-run 52263472092](https://github.com/webshadenl/webshade-mail-releases/actions/runs/52263472092) is volledig geslaagd. 201 JavaScript-bestanden gecontroleerd, beide tiptests geslaagd, voorkeuren uit aparte echte Chrome- en Edge-profielen overgenomen (zonder sessiegegevens), een gewone browser blijft ongewijzigd. WinUI is gecompileerd en het native venster, de dubbele start, het testprofiel, herstarten en afsluiten zijn getest via de meegeleverde Node-runtime. De eerste run mislukte doordat de test de systeemruntime gebruikte; de herstelde workflow is geslaagd zonder wijziging van de app-code. De browserproef simuleert de WinUI-brug, geen volledige fysieke Windows 11-overstap. Voor een reguliere release blijft de bestaande ondertekende Android-update en volledige Mac-bouw noodzakelijk; publiceer de ongetekende testversie niet als standaardupdate.
