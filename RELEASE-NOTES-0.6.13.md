# Webshade Mail 0.6.13 — Juiste Google-foutmelding op Android

## Google-aanmeldresultaat correct verwerken

De Android-app leest het teruggestuurde Google-resultaat voordat zij bepaalt of de aanmelding is afgebroken. Een resultaat met een concrete Google-fout wordt daardoor niet voortijdig als annulering behandeld. De echte numerieke Google-status blijft beschikbaar, zonder tokens, ruwe foutdetails of accountgegevens te tonen.

De communicatie tussen Android en de interface vervangt een Google-annulering niet meer door **Opslaan geannuleerd**. Bij een configuratiefout opent de app de uitleg voor de Android-registratie van Google Agenda.

Een oud Google-venster kan na het sluiten van een appscherm geen nieuwe aanmeldpoging afronden. Late resultaten worden genegeerd.

## Google-registratie blijft nodig

De appbeheerder moet de centrale Android OAuth-registratie in Google Cloud inrichten voor de pakketnaam en het certificaat van de APK, met de Calendar API, toestemmingen en toegelaten gebruikers. Zie [Google Agenda instellen](GOOGLE-AGENDA.md).

Deze reparatie bevestigt geen werkende live Google-koppeling. De werkelijke Cloud-registratie en een echte Google-toestemmingsronde op Chromebook zijn niet geverifieerd.

## Controles en bijwerken

Er zijn **76 TAP-tests geslaagd**: 65 JavaScript-tests met gesimuleerde Google-antwoorden en 11 tests rond de native host-JVM-controle. Die native controle omvat 10 scenario’s met 274 assertions. Ook zijn 96 JavaScript-bestanden, de HTML-verwijzingen en het appmanifest gecontroleerd. De definitieve pakketten zijn gebouwd, gecontroleerd en op 9 december 2026 gepubliceerd als [reguliere GitHub-release](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.13). GitHub biedt 0.6.13 als nieuwste release aan. De [teststatus](TESTSTATUS-0.6.13.md) beschrijft het bewijs en de grenzen.

De eerdere datumvolgorde, inklapbare mapsecties en interfaceverbeteringen blijven behouden. Volg de [updatehandleiding](UPDATES.md) voor jouw platform. Vanaf 0.6.9 kan de app bij openen en terugkeren automatisch controleren; downloaden en installeren beginnen na je eigen keuze. In 0.6.8 voer je één keer zelf **Controleren op updates** uit. De gepubliceerde release is beschikbaar via het reguliere updatekanaal.
