# Responsive en interactieve e-mail

## Responsive patronen

- Behoud de bestaande containerbreedte van doorgaans 640 px en mediaquerygrens tot 640 px.
- De bestaande utilities regelen onder andere 25%, 33%, 50% en 100% breedte, stapelen (`block`), zichtbaarheid, uitlijning, padding en marge.
- Houd desktopmaten en mobiele overrides coherent: controleer celbreedtes, afbeeldingsattributen en inline maten samen.
- Wijzig mobiele stapelvolgorde of afwijkende breakpoints alleen wanneer de opdracht dat vereist.

## Progressieve enhancement

`Interactive/` bevat afzonderlijke voorbeelden voor faux video, hover reveal, popup en tooltips. Ze gebruiken CSS-interactie, inputs/labels, animatie en/of Outlook-specifieke uitsluitingen. Behandel ze als experimentele voorbeelden, niet als universeel ondersteunde patronen.

- Maak basisinhoud en primaire actie beschikbaar zonder hover, animatie, CSS-interactie of externe afbeeldingen.
- Behoud de bestaande fallbackmarkup en MSO-uitsluitingen; verander een enhancement en zijn fallback in samenhang.
- Vermijd JavaScript en veronderstel niet dat input-, hover-, animatie- of positioneringsgedrag in iedere client werkt.
- Houd toegankelijke bediening en betekenisvolle inhoud beschikbaar; vraag `email-accessibility` voor een gerichte toegankelijkheidsbeoordeling.

## Verplichte randgevallen

Beoordeel bij wijzigingen op relevante wijze:

- afbeeldingen uitgeschakeld of niet geladen;
- gedeeltelijk of ontbrekend CSS;
- smalle viewport en bestaande mobiele breakpoint;
- lange koppen, CTA-labels en afwijkende tekstlengtes;
- lichte en donkere weergave.

Deze codechecks zijn niet gelijk aan daadwerkelijke rendering in e-mailclients. Raadpleeg `email-qa` voor testprocedures.
