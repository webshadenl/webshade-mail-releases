# Nederlandse typehulp en beter leesbare bediening

Webshade Mail 0.5.6 bevat Nederlandse spellinghulp in het schrijfvenster en een compacte voorleesknop. De hulp is bedoeld om fouten gemakkelijker op te merken en te verbeteren, ook wanneer kleine tekst of subtiele foutmarkeringen lastig te zien zijn. De app begint met grote tekst, meer contrast en automatische verbetering van duidelijke typefouten. Je kunt deze instellingen zelf aanpassen.

## Tijdens het schrijven

Open een nieuw bericht of een antwoord. Boven het tekstveld staan de bediening van de spellinghulp en de leesinstellingen.

- **Typfouten automatisch verbeteren:** herstelt duidelijke typefouten na een spatie, zoals `pakekn` → `pakken`. Alleen veilige, ondubbelzinnige correcties worden automatisch toegepast. Zet de optie uit wanneer je de tekst liever helemaal zelf aanpast.
- **Spellingvoorstellen tijdens het typen:** na ongeveer 1,2 seconde typepauze verschijnen voorstellen voor onbekende woorden, zonder je cursor te verplaatsen.
- **Controleer spelling:** controleert de geschreven tekst aan de hand van de Nederlandse woordenlijst. De voorstellen verschijnen in een afzonderlijk paneel met duidelijke tekstknoppen.
- **Ongedaan maken:** zet de laatste wijziging van de typehulp terug. Controleer belangrijke namen, bedragen, afspraken en andere inhoud ook zelf.

De correctiehulp maakt onderscheid tussen een duidelijke typefout en een woord dat zij niet herkent. Een onbekende naam of vakterm hoeft geen fout te zijn. Twijfelgevallen worden als voorstel aangeboden; de spellingcontrole bepaalt niet of de inhoud van je bericht klopt.

## Een voorstel beoordelen

In het correctiepaneel zie je het betreffende woord groot in beeld, met de zin eromheen. Kies een voorstel om het woord te vervangen. Gebruik **Negeren** om het woord te laten staan. Met **Woord onthouden** voeg je een eigen naam of vakterm toe aan je persoonlijke woordenlijst.

Je kunt de knoppen met de muis, het aanraakscherm of het toetsenbord bedienen. Met **Tab** en **Shift+Tab** ga je naar de volgende of vorige knop; **Enter** of **Spatie** activeert de knop. Een zichtbare focusrand laat zien welke knop actief is. Statusmeldingen zijn ook beschikbaar voor een schermlezer. De app spreekt niet automatisch ieder getypt teken of iedere suggestie uit.

Tijdens het schrijven start **F7** de spellingcontrole van onderwerp en berichttekst. Met **Alt+Shift+Z** maak je de laatste tekstcorrectie ongedaan. Dezelfde functies blijven beschikbaar via de tekstknoppen.

Na een wijziging vervallen oude voorstellen. Als spellingvoorstellen tijdens het typen aanstaat, volgt na een korte pauze een nieuwe controle. Je kunt ook zelf Controleer spelling kiezen. Een voorstel hoort altijd bij de tekst waarop de controle is uitgevoerd.

## Tekstgrootte en contrast

Gebruik **A+** om de tekst groter te maken en **A−** om een stap terug te gaan. De schrijf- en leestekst heeft drie standen: normaal (18 pixels), groot (22 pixels, de beginstand) en extra groot (26 pixels). De bijbehorende bediening wordt in de grotere standen ook ruimer weergegeven. Dit zijn de maten bij de standaardzoom van de browser.

Met **Meer contrast** worden onder meer tekst, randen, geselecteerde onderdelen en de toetsenbordfocus duidelijker. Kies wat je zelf prettig vindt. In de lokale installatie worden leesinstellingen en persoonlijke woorden in het lokale mailprofiel bewaard en meegenomen in een profiel-export. De online demo bewaart ze alleen in de gebruikte browser.

Je kunt daarnaast de vergroting van Chrome gebruiken. De app heeft een indeling voor kleinere vensters en biedt schuifruimte in het schrijfvenster, zodat tekst en knoppen bij vergroting bereikbaar blijven.

## Voorlezen

Start voorlezen met de kleine **luidsprekerknop** bij het bericht of concept. **Pauzeren/Hervatten** en **Stop** verschijnen tijdens gebruik. Bij **Instellingen → Leesbaarheid & typen** kies je de Nederlandse stem en de snelheid en kun je een voorbeeldtekst beluisteren. Het grote voorleesblok staat niet meer bij ieder bericht. Er wordt niet automatisch voorgelezen wanneer je typt of de controle start.

De app gebruikt uitsluitend lokale Nederlandse stemmen. Windows en de Linux/browserinstallatie gebruiken de stemmen die de browser aanbiedt; Android gebruikt geïnstalleerde stemmen van zijn native spraakmotor die geen netwerk vereisen. De lijst kan per apparaat verschillen. Ontbreekt een geschikte stem, dan kun je in Instellingen **Stemmen vernieuwen** gebruiken of een lokaal stempakket installeren. De app kiest geen externe spraakdienst als vervanging. [Voorlezen en meelezen](VOORLEZEN.md) legt de bediening en het toevoegen van stemmen op Windows, ChromeOS en Android uit.

## Waar de controle plaatsvindt

De ingebouwde woordenlijst en correctiehulp werken op het apparaat. Voor deze controle wordt je berichttekst niet naar een externe spelling- of AI-dienst verstuurd. De eigen woordenlijst en leesvoorkeuren worden lokaal bewaard. Dit staat los van eventuele taal- of spraakinstellingen die je zelf in Chrome of ChromeOS hebt ingeschakeld.

Je mailaccount, concepten en verzending blijven werken zoals beschreven in de installatiehandleiding. De spellinghulp verandert niet met welk account je schrijft en verstuurt geen bericht voor je.

De online demo gebruikt voorbeeldberichten. Alleen een echt adres invullen koppelt nog geen mailbox. Voor het ontvangen en versturen met echte Gmail- of IMAP-accounts is de lokale installatie nodig, met de accountverbindingen uit de installatiehandleiding.

## Aandachtspunten bij gebruik

De woordenlijst controleert spelling; zinsbetekenis en grammatica vragen soms een eigen beoordeling. Controleer vóór verzenden of een voorstel bij de bedoelde zin past. Gebruik de persoonlijke woordenlijst voor namen die je regelmatig gebruikt.

De bediening is met grotere tekst, duidelijke knoppen, toetsenbordfocus en statusmeldingen uitgewerkt. Dit is geen verklaring dat de volledige app formeel aan alle toegankelijkheidseisen is getoetst. De uiteindelijke ervaring hangt ook af van scherm, vergrotingsinstellingen, browser en eventuele schermlezer.

## Achtergrond van de bediening

De keuzes voor duidelijke, ruime knoppen en statusmeldingen sluiten aan bij de uitleg van W3C over [Target Size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum/) en [Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages/). Voor het onderscheid tussen lokale en externe stemmen gebruikt de browser de eigenschap [SpeechSynthesisVoice.localService](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/localService).
