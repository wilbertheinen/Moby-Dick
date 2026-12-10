# Deployteq-templatecode in Moby-Dick

## Waar de code staat

- `start deployteq.html` is de platformgerichte starttemplate.
- `Other/buttons.html` is een uitgebreider voorbeeld dat ook Deployteq-templatecode bevat.
- Losse `object*.html`-bestanden zijn HTML-fragmenten; behandel ze niet automatisch als platformtemplates.

## Waargenomen expressies

De templates bevatten onder andere:

- `strip`- en `broadcast`-expressies;
- toewijzingen voor broadcastvelden zoals `broadcastdate` en `subject`;
- `eval`-gebruik en conditionals rond broadcast- en preview-/editorcontext;
- een templatefunctie `invertColor` met verwerking van hexkleurwaarden;
- expressies binnen HTML-comments en template-delimiters.

Deze observaties leggen geen volledige Deployteq-grammatica vast. Bepaal de betekenis en syntaxis aan de hand van bestaande context en betrouwbare, actuele platformdocumentatie.

## Wijzigingsregels

- Verwijder of herschrijf geen delimiters, extra accolades, comments of volgorde zonder eerst de bestaande constructie en verwachte renderer vast te stellen.
- Onderscheid commentaar dat Deployteq verwerkt van commentaar dat in de uiteindelijke e-mail hoort te blijven.
- Controleer alle paden in conditionals, inclusief preview/editorweergave en broadcast-output.
- Behoud generieke HTML-fallbacks en clientgerichte MSO/VML-code in de gegenereerde output.
- Inspecteer het resultaat van de daadwerkelijke Deployteq-renderer wanneer beschikbaar. Een ruwe bronpreview is geen bewijs van correcte template-expansie.

## Acceptatie

Rapporteer welke templatevariabelen/functies zijn gecontroleerd, of platformoutput echt is gegenereerd, en of de resulterende HTML statisch is gecontroleerd. Claim geen correcte runtime-uitkomst zonder platformtest.
