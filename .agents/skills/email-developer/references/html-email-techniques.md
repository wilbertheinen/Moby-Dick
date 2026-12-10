# HTML-emailtechnieken in Moby-Dick

## Bestaande projectpatronen

- De meeste objecten zijn fragmenten met `START OBJECT`/`END OBJECT`-markeringen; het zijn geen zelfstandige documenten.
- `start.html` is de generieke basis voor globale reset-, responsive-, client- en dark-mode-stijlen.
- De gebruikelijke hoofdcontainer is 640 px (`w100pc`); componenten gebruiken nested presentatietabellen en inline stijlen.
- Tabellen zijn gemarkeerd als presentatie (`role="none"`). Behoud die rol wanneer je tabelstructuur toevoegt of wijzigt.
- Afbeeldingen hebben doorgaans expliciete HTML-afmetingen en inline fluid sizing. Houd die combinatie consistent met het omringende patroon.
- Buttons zijn tabelgebaseerd en bevatten onder meer `mso-padding-alt`, `mso-border-alt` en Outlook-conditionals.

## Implementatieregels

- Gebruik tabel-layout waar dit nodig is voor brede e-mailclientcompatibiliteit; behandel browsermoderne layoutondersteuning niet als bewijs voor e-mailclientondersteuning.
- Plaats kritieke presentatie inline en gebruik bestaande klassen voor optionele responsive overrides.
- Voeg globale reset- of client-CSS alleen toe aan de passende volledige template, niet aan losse fragmenten.
- Houd links en afbeeldingen inhoudelijk correct. Vervang demo-URLs alleen door overeengekomen, stabiele HTTPS-assets.
- Behoud bestaande kopieerbaarheid: objectfragmenten mogen geen afhankelijkheid krijgen van een buildstap of externe stylesheet die nergens wordt samengevoegd.

## Review

Controleer de relevante combinatie van fragment en template. Een los fragment kan buiten zijn bedoelde context afwijkend renderen; een browserpreview van dat fragment is daarom geen e-mailclientbewijs. Gebruik `email-qa` voor diepere compatibiliteits- en rendercontroles.
