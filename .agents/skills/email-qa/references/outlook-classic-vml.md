# Outlook Classic en VML

## Bestaande code

Outlook-gerichte code is te vinden in de starttemplates, buttons en onder meer `object18a.html` en `Interactive/faux-video.html`. Voorbeelden zijn:

- MSO-conditional comments en `mso-*`-eigenschappen;
- Office XML-instellingen en VML-namespace-declaraties in de documentstart;
- VML-vormen en achtergronden (`v:rect`, `v:fill`, `v:textbox`, `v:image`, `v:group`);
- niet-Outlook HTML/CSS-fallbacks naast de VML-tak.

## Beoordelingsregels

- Lees de volledige conditional-commentstructuur; controleer open/dichte MSO- en niet-MSO-paden.
- Beoordeel VML steeds samen met de parallelle HTML/CSS-fallback en gedeelde links/inhoud.
- Controleer vaste VML-afmetingen, units, positionering, achtergrondbron en relatie met de tabelinhoud.
- Voeg VML alleen toe wanneer het benodigde effect voor Outlook Classic dit rechtvaardigt.
- Verwijder of herschrijf bestaande VML niet zonder expliciet verzoek en beoordeling van Outlook Classic-impact.
- Houd een browserweergave niet voor een Outlook Classic-render. Rapporteer daadwerkelijke Outlook-tests met product, versie en gebruikte omgeving.

Een statische conditional/VML-inspectie kan syntax- en paringsproblemen vinden, maar bewijst geen visueel correcte Outlook-render.
