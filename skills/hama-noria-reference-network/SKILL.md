---
name: hama-noria-reference-network
description: Link Hama Governorate noria research claims, sources, PDFs, visuals, maps, and montage scenes into one traceable evidence network. Use for revising the noria UNESCO project, checking a montage against its references, tracing the impact of a corrected claim, or preventing previously approved visuals and facts from disappearing between versions.
---

# Hama Noria Reference Network

Treat the project as a traceability graph, not as separate reports and montage folders.

## Required outcome

For every public claim or montage scene, preserve a path:

`scene -> claim -> source -> page or figure -> local PDF or visual -> rights and certainty`

If any link is absent, mark the item as a gap. Do not invent a link from visual similarity.

## Workflow

1. Find the latest project evidence register, source register, visual index, research scene plan, and montage timeline.
2. Run `scripts/build_reference_network.py` with the archive root and a task-local output folder.
3. Read the generated summary before editing a report, map, film, or presentation.
4. When changing a claim, inspect every connected scene and visual. Carry forward approved material unless the user explicitly removes it or the source is disqualified.
5. When adding a scene, require at least one claim or a clear label such as atmosphere, transition, generated illustration, or archival context.
6. Keep facts, interpretations, hypotheses, and generated reconstruction visually distinct.

## Project invariants

- The inventory scope is Hama Governorate. The Orontes basin is comparative context unless a component is inside the governorate and selected for nomination.
- City of Hama is the principal cluster, not the automatic full boundary of the nomination.
- Do not treat the 1999 or 2006 count of 17 norias as a current inventory.
- Keep the fourth-century Apamea mosaic distinct from the mosaic dated 469 CE.
- Keep the Ma'muriyya inscription date 857 AH / 1453 CE distinct from a proven construction or restoration interpretation.
- Do not present the Golden Hall fountain siphon, Pythagorean cup, 53 outlets, or district indicator as established archaeology.
- Google Earth points are review locations, not surveyed axes or nomination boundaries.
- Preserve the gardens layer, the Apamea evidence, and precise element masks when they remain relevant and sourced.

## Using the outputs

- `scene-reference-matrix.csv`: editorial checklist for every montage scene.
- `reference-network.json`: machine-readable graph for later automation.
- `reference-network.html`: browsable project map showing scenes, claims, sources, visuals, and gaps.
- `network-summary.json`: counts, missing links, and affected scenes.

Read [references/schema.md](references/schema.md) only when changing the graph structure or interpreting the generated fields.

