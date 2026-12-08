# Teststatus — Webshade Mail 0.6.2

Deze uitgave maakt de mobiele agenda compacter, met behoud van Dag, Week, Werkweek, Maand, tekstvergroting en hoog contrast.

## Geautomatiseerde broncontroles

**41 gerichte tests voor de kalenderindeling en interface zijn geslaagd.** De broncontrole met `node scripts/check.mjs` heeft **86 JavaScript-bestanden** gecontroleerd; ook de HTML-verwijzingen en het appmanifest zijn in orde. Testaantallen uit eerdere uitgaven zijn niet als nieuwe resultaten overgenomen.

## Browsercontroles

De gedeelde interface is gecontroleerd in browservensters van **320 en 390 pixels** breed en op een desktopbreedte van **1.363 pixels**. Normale en de grootste tekstinstelling zijn meegenomen; hoog contrast bleef behouden. De pagina kreeg geen horizontale overloop.

| Onderdeel | Vastgestelde werking |
| --- | --- |
| Mobiel, normale tekst | Een uurvak is 48 pixels hoog. De basisbreedte van een dagkolom is 100 pixels; de gecontroleerde dag met twee overlappende afspraken is 104 pixels breed. |
| Zichtbaar agendagebied bij 390 pixels breed | Het tijdrooster begint ongeveer 297 pixels onder de bovenrand van het browservenster en het zichtbare agendagebied is 516 pixels hoog. |
| Mobiel, grootste tekstinstelling | Een uurvak is 54 pixels hoog en de basisbreedte van een dagkolom is 112,5 pixels. |
| Maand | Zeven kolommen. De datumvakken zijn 56 pixels hoog bij normale tekst en 63 pixels bij de grootste tekstinstelling. Het gecontroleerde decemberrooster is bij die grootste instelling 355 pixels hoog. |
| Hoofdknoppen | Minimaal 44 pixels hoog. |
| Geen afspraken voor hele dagen | De lege strook neemt 0 pixels hoogte in. |
| Datum en aantalbadge | Een datum met afspraakaantal opent de dagweergave. |
| Afspraakbediening | Afspraakdetails en het formulier voor een nieuwe afspraak openen. |
| Desktop, Werkweek | Vijf dagen; bij de grootste tekstinstelling zijn de uurvakken 94,5 pixels hoog. |

Deze afmetingen zijn metingen van de gecontroleerde browserindeling. De tekstinstelling en beschikbare schermruimte bepalen de indeling; de waarden zijn geen metingen van een fysieke Android- of Chromebook-installatie.

## Gebruiksgrenzen

- Er is geen fysieke installatie- en volledige updateronde van 0.6.2 op Windows, Android of Chromebook uitgevoerd.
- Echte Google-toestemming en live agendasynchronisatie zijn niet getest; de Google Cloud-appregistratie moet eerst worden ingericht.
- Er is tijdens deze ontwikkeling geen echte mailboxaanmelding of mailverzending uitgevoerd.

Bron-, browser- en pakketcontroles vervangen geen installatieproef op een doelapparaat. Historische release- en testnotities blijven ongewijzigd en gelden niet als nieuwe controles voor deze uitgave.
