# Testresultaten voor Webshade Mail 0.6.86

De [bouw en Windows-test](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50249918660) en de [browsertest](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50249918551) zijn geslaagd. De 49 afzonderlijk uitgevoerde tests voor ManageSieve, Gmail en Microsoft zijn ook geslaagd. Daaronder vallen het openen van een actief Webshade-script uit 0.6.85 met twee profielen en het blokkeren van wijzigingen vanuit een verouderde weergave.

De [publicatiecontrole](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50251342482) vergeleek de gedeelde bestanden van de vier reguliere pakketten, controleerde de Android-handtekening met het certificaat van 0.6.85 en vergeleek de downloads na publicatie byte voor byte met de gecontroleerde bestanden. De Windows-MSI is niet digitaal ondertekend.

De [Mac-testversie](https://github.com/webshadenl/webshade-mail-releases/actions/runs/50249918470) is apart gepubliceerd.

De tests gebruiken nagebootste maildiensten. Synchronisatie en bezorging via een echte mailbox op een fysieke telefoon en Chromebook zijn niet geverifieerd. Zie de [handleiding](MAILDIENSTEN.md) voor een proef met een tweede e-mailadres.
