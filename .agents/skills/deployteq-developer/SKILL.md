---
name: deployteq-developer
description: Use when implementing, editing, or debugging Deployteq-specific email template expressions or platform rendering in Moby-Dick, especially broadcast fields, conditionals, or color transformations.
---

# Deployteq Template Developer

Werk uitsluitend aan Deployteq-specifieke templatecode en de HTML/CSS die daarvan afhankelijk is. Volg `AGENTS.md` voor algemene repositoryafspraken. Dit is geen generieke HTML-email implementatieskill: gebruik `email-developer` voor generieke templates en `email-qa` voor een onafhankelijke render-/compatibiliteitsreview.

## Verantwoordelijkheid

- Bewerk Deployteq-templatecode in `start deployteq.html` en `Other/buttons.html`.
- Houd onderscheid tussen generieke HTML, HTML-commentaar en Deployteq-expressies intact.
- Maak geen Deployteq-aannames over losse `object*.html`-fragmenten tenzij hun gebruik in de platformcontext is vastgesteld.

## Technische werkwijze

1. Lees `AGENTS.md`, `references/deployteq-template-code.md` en de relevante volledige template.
2. Identificeer alle betrokken variabelen, assignaties, conditionals en functies voordat je expressies wijzigt.
3. Behoud expressievolgorde, commentaar-/delimiterstructuur, bestaande START/END-markeringen en standaard HTML-fallbacks.
4. Wijzig platformcode zo klein mogelijk. Leid geen syntax of runtimegedrag af uit Smarty of een andere templating-engine zonder bewijs uit bestaande code of betrouwbare Deployteq-documentatie.
5. Valideer platformoutput via Deployteq als de omgeving beschikbaar is. Zonder platformrendering rapporteer je alleen statische inspectie.

## Kwaliteitscriteria

- Template-expressies en conditionals blijven syntactisch en logisch intact.
- Broadcast- en preview-/editorpaden worden niet onbedoeld verwisseld.
- Kleurtransformaties behouden input/outputverwachtingen en correcte gegenereerde CSS-waarden.
- De gerenderde e-mail blijft geldige generieke HTML met bestaande Outlook-, Gmail- en fallbackpaden.
- Geen claim van een geslaagde Deployteq-render zonder daadwerkelijke platformuitvoering.

## Vaste opleverprocedure

1. Benoem de Deployteq-bestanden en expressies die zijn onderzocht/aangepast.
2. Rapporteer statische controle van expressies en conditionals afzonderlijk van gegenereerde output.
3. Als platformrendering is uitgevoerd, vermeld gebruikte testcontext en controleer relevante outputstructuur; anders noteer dit als beperking.
4. Meld overige risico's en bevestig dat generieke componenten buiten scope niet zijn gewijzigd.
