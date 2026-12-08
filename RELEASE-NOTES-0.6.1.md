# Webshade Mail 0.6.1 — dag, week, werkweek en maand

Deze uitgave geeft de agenda echte kalenderweergaven in de gedeelde interface van Windows, Android, Chromebook/Linux en de handmatige broninstallatie.

## Vier kalenderweergaven

| Keuze | Wat je ziet |
| --- | --- |
| **Dag** | Eén dag met een verticale tijdschaal. |
| **Week** | Maandag tot en met zondag, met een tijdrooster per dag. |
| **Werkweek** | Maandag tot en met vrijdag, met een tijdrooster per dag. |
| **Maand** | Een kalenderrooster met zeven weekdagen en datumvakken. |

Afspraken staan in de tijdroosters op hun begintijd en hun hoogte volgt de duur. Heel korte afspraken houden ruimte om ze te openen. Overlappende afspraken staan naast elkaar en afspraken voor een hele dag hebben een aparte strook bovenaan. Een afspraak over middernacht is op de betreffende dagen zichtbaar.

De gekozen indeling blijft ook op een telefoon beschikbaar. Scroll binnen de agenda naar andere uren en, bij brede weekweergaven, naar andere dagen. Maand schakelt op een smal scherm niet over op een lijst.

## Bediening en bewaarde keuze

- Gebruik **Vandaag** en de vorige/volgende-periodeknoppen om te navigeren.
- Klik op een tijdvak om een nieuwe afspraak met ingevulde datum en begintijd te maken.
- Klik in Maand op een datum om de dagweergave te openen.
- Open een afspraakblok voor de bestaande detail- en bewerkfuncties.
- Open **⋯ Meer opties** voor ICS-import, Google Agenda, vernieuwen, exporteren en terug naar mail. Escape sluit het menu.
- De weergavekeuze wordt per mailaccount in het lokale profiel bewaard en gaat mee bij profielexport.

De agenda blijft bruikbaar met toetsenbordbediening, grotere tekst en hoog contrast. Lokale afspraken blijven offline beschikbaar. Zie [Agenda en ICS](CALENDAR.md) voor de bediening.

## Bijwerken

Gebruik het passende 0.6.1-pakket op de [releasepagina](https://github.com/webshadenl/webshade-mail-releases/releases/tag/v0.6.1). Windows en Android gebruiken hun bestaande updatefunctie; Chromebook/Linux en de handmatige broninstallatie volgen [de updatehandleiding](UPDATES.md). Een normale programma-update behoudt het lokale profiel.

De mailfuncties, ICS-import vanuit bestanden en mail, overlapcontrole en accountvolgorde uit 0.6.0 blijven beschikbaar. Bestaande afspraken hoeven niet opnieuw te worden geïmporteerd.

## Teststatus en gebruiksgrenzen

De [teststatus van 0.6.1](TESTSTATUS-0.6.1.md) beschrijft de controles en de grenzen daarvan. Oude testresultaten gelden niet automatisch voor deze uitgave.

De Google-koppeling verandert in deze uitgave niet. Google Agenda vereist eerst registratie van de app in Google Cloud; de download bevat geen vooraf geconfigureerde Google-client. Echte Google-toestemming en live synchronisatie zijn niet getest. Volg [Google Agenda instellen](GOOGLE-AGENDA.md).

ICS-import gaat naar de lokale agenda en verstuurt geen RSVP. Google-wijzigingen vereisen internet. De bestaande import-, herhalings- en opslaggrenzen staan in [de agendahandleiding](CALENDAR.md#grenzen-in-061).
