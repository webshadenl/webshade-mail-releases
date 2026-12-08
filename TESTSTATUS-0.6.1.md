# Teststatus — Webshade Mail 0.6.1

Deze uitgave is gecontroleerd voor Dag, Week, Werkweek en Maand als kalenderweergaven, plaatsing van afspraakblokken en het bewaren van de gekozen weergave per mailaccount.

## Geautomatiseerde broncontroles

De gerichte testreeks is afgerond met **133 geslaagde tests, 0 fouten en 0 overgeslagen tests**. De broncontrole heeft **86 JavaScript-bestanden** gecontroleerd; ook de HTML-verwijzingen en het appmanifest zijn in orde.

De tests behandelen onder meer:

- Tijd en duur van afspraakblokken, overlapkolommen, minimumhoogte voor korte afspraken, afspraken over middernacht en eindtijden op een daggrens.
- Lokale tijdzones en zomertijdgrenzen, de maandagstart van Werkweek en navigatie met een hele week.
- Zeven kolommen in Maand, een maanddatum openen in Dag en een nieuwe afspraak vanuit een tijdvak.
- Toetsenbordnavigatie tussen tijdvakken, focusherstel na dialogen en het sluiten van het compacte optiemenu met Escape.
- De weergavekeuze per account, herstel na opnieuw openen en meeverhuizen met profielvoorkeuren.
- Bestaande ICS-import, overlapcontrole, accountvolgorde, mailcache en profieloverdracht. Google-tests gebruiken nagebootste providers.

## Browsercontroles

De gedeelde interface is gecontroleerd op een desktopbreedte van **1.363 pixels** en mobiele breedtes van **390 en 320 pixels**, inclusief de grootste tekstinstelling en hoog contrast. Het document bleef op die breedtes respectievelijk **1.363, 390 en 320 pixels** breed: de pagina zelf kreeg geen horizontale overloop.

| Onderdeel | Vastgestelde werking |
| --- | --- |
| Dag, Week en Werkweek | Een tijdrooster in Dag; zeven dagkolommen in Week en vijf in Werkweek. |
| Maand op mobiel | Zeven kolommen met 35 datumvakken in de gecontroleerde maand; scrollen blijft binnen de agenda. |
| Overlap | Twee afspraken met begintijden 10:30 en 11:00 staan naast elkaar waar ze overlappen. |
| Koppen en hele dagen | Dagkoppen en de strook voor hele dagen blijven bij scrollen zichtbaar. |
| Nieuwe afspraak | Een klik op het tijdvak 09:00 opent het formulier met 09:00–10:00. |
| Weergaveknoppen | De primaire knoppen hebben een hoogte van 44 pixels. |
| Meer agenda-opties | Het compacte menu opent ICS-, Google- en andere acties; Escape sluit het menu. |
| Bewaarde voorkeur | Werkweek voor account A en Dag voor account B blijven behouden bij accountwissel en na herladen van de pagina. |

## Pakketcontroles

De [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.1) bevat de uitgavegegevens voor Windows, Android, Chromebook/Linux en de handmatige broninstallatie. Controlecodes horen bij de uiteindelijke downloadbestanden. Een bestandshash van een installer wordt niet in de documentatie binnen diezelfde installer opgenomen.

## Niet op echte apparaten of accounts bevestigd

- Er is geen fysieke installatie- en volledige updateronde van 0.6.1 op Windows, Android of Chromebook uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de Google Cloud-appregistratie moet eerst worden ingericht.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.

Bron-, browser- en pakketcontroles vervangen geen installatieproef op een doelapparaat. Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
