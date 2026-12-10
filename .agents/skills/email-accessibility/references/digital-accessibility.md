# Digitale toegankelijkheid voor e-mail

## Projectconventies

- Presentatietabellen gebruiken `role="none"`/`presentation`; behoud dit wanneer tabellen uitsluitend layout verzorgen.
- De starttemplate bevat een e-mailwrapper met `role="article"` en taalmetadata. Behoud correcte `lang`- en `dir`-waarden.
- Veel objecten gebruiken voorbeeldafbeeldingen met `alt=""`. Beoordeel bij echte content of die afbeelding decoratief of informatief is.
- De interactieve voorbeelden gebruiken verborgen checkboxes/radio's en labels; hun aanwezigheid alleen bewijst geen toetsenbord- of screenreaderbruikbaarheid.

## Controles

- **Afbeeldingen:** beschrijf informatieve betekenis kort en contextueel; lege alt bij decoratie; zorg dat essentiële informatie niet uitsluitend in beeld zit.
- **Tabellen en structuur:** markeer layouttabellen presentatief; behoud een begrijpelijke document- en leesvolgorde.
- **Koppen en links:** gebruik zinvolle kopniveaus en link-/CTA-tekst die zonder omliggende visuele aanwijzingen begrijpelijk blijft.
- **Kleur en contrast:** controleer tekst, links en CTA's in licht en donker; kleur mag niet de enige informatiedrager zijn.
- **Interactie:** controleer focus, toetsenbordbediening, labels, bedieningsdoelen en bruikbaarheid wanneer CSS/animatie niet werkt.
- **Fallbacks:** controleer dat verborgen/optionele inhoud geen essentiële boodschap of actie wegneemt.
- **Taal:** stel `lang`/`dir` passend in en behoud ze waar fragmenten in de hoofdtemplate worden opgenomen.

Een HTML-review kan markuprisico's signaleren, maar bewijst geen bruikbaarheid met screenreaders of in e-mailclients. Rapporteer afzonderlijk welke hulpmiddelen en clients daadwerkelijk zijn getest.
