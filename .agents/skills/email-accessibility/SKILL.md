---
name: email-accessibility
description: Use when asked to audit or improve digital accessibility of Moby-Dick HTML email markup, including image alternatives, semantics, reading order, link clarity, contrast, and interactive fallbacks.
---

# E-mailtoegankelijkheid

Beoordeel of verbeter de toegankelijkheid van e-mailmarkup. Volg `AGENTS.md` voor algemene projectafspraken. Deze skill richt zich op toegankelijkheid; zij vervangt geen brede clientcompatibiliteitsreview door `email-qa`.

## Verantwoordelijkheid

- Beoordeel semantiek, alternatieve teksten, leesvolgorde, links, contrast en interactie.
- Pas alleen de gevraagde bestanden aan; behoud de tabel-layout en clientgerichte uitzonderingen tenzij een concrete toegankelijkheidsfout dat noodzakelijk maakt.
- Laat Deployteq-expressies aan `deployteq-developer` en algemene visuele compatibiliteitsreviews aan `email-qa`.

## Werkwijze

1. Lees `AGENTS.md` en bekijk de volledige component en zijn bedoelde templatecontext.
2. Bepaal inhoudsrol en leesvolgorde van elke afbeelding, tabel, kop, link en interactieve affordance.
3. Raadpleeg `references/digital-accessibility.md` voor controles en projectconventies.
4. Maak gerichte wijzigingen; vraag zo nodig de betekenisvolle alt-tekst of inhoud van de gebruiker in plaats van die te verzinnen.
5. Controleer ook de fallback zonder CSS, afbeeldingen of interactieve enhancement.

## Kwaliteitscriteria

- Informatieve afbeeldingen hebben contextuele alt-tekst; decoratieve afbeeldingen blijven leeg.
- Presentatietabellen blijven als zodanig gemarkeerd; inhoudelijke semantiek blijft begrijpelijk.
- Koppen, linkteksten en CTA's zijn begrijpelijk zonder visuele context.
- Interactieve bediening heeft bruikbare labels, zichtbare/bruikbare bediening en een inhoudelijke fallback.
- Toegankelijkheidsverbeteringen behouden e-mailclientfallbacks en wijzigen geen niet-gerelateerde layout.

## Vaste opleverprocedure

1. Benoem de onderzochte componenten en de gevonden toegankelijkheidsrisico's.
2. Rapporteer wijzigingen en controleer alt-tekst, semantiek, leesvolgorde, bediening en fallback.
3. Noem handmatige toetsenbord-, screenreader- of contrastcontroles alleen als ze daadwerkelijk zijn uitgevoerd.
4. Maak beperkingen expliciet: een statische code-inspectie is geen screenreader- of clientrender-test.
