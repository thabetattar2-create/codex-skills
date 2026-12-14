---
name: lock-architectural-geometry
description: Preserve reference building geometry during architectural rerendering, facade restyling, material changes, environment edits, and matching multiple elevations. Use for قفل الهندسة، المحافظة الصارمة على تفاصيل البناء، تغيير الإكساء أو الطراز فقط، مطابقة الواجهات and geometry-locked visualization using different building references.
---

# Architectural geometry lock

Treat the supplied building reference as binding geometry. Change only what the current request explicitly permits. Respond concisely in the user's language, normally Arabic; do not require repeating the lock list.

## Establish references and scope

- Inspect available images. Distinguish geometry references, style/material references, and the latest approved result. Never import the style reference's building shape.
- Apply this method independently to each new building. Do not carry previous project dimensions, finishes, environment choices, or exceptions into another project.
- Establish an internal inventory of fixed elements and an explicit allowed-change list. Preserve viewpoint, perspective, framing, and aspect ratio unless changes are requested. Never stretch the building or crop it accidentally.
- Resolve image roles from context. Ask one focused question only when conflicting geometry references or an unclear exception blocks faithful work. Do not invent verified dimensions or unseen elevations.
- Honor requests to discuss, review, or write prompts without generating images. For actual editing, use the available image-editing capability with the real references attached.

## Lock geometry

Preserve exactly as represented:

- Massing, proportions, footprint, setbacks, projections, floor count, floor levels, and all heights.
- Every opening's count, position, width, height, shape, and alignment, including doors, windows, and entrances.
- Columns and their positions/dimensions; existing cornices, pilasters, frames, and facade relief geometry.
- Straight edges, curves, radii, fillets, transitions, and junctions. Never straighten curves or regularize asymmetry.
- Balconies and terraces, their radii, slab thicknesses, edges, parapets, and railings.
- Roofs, crowns, parapets, and rooflines.
- The complete stair tower, particularly tall curved glazing, its curvature, placement, subdivisions, and upper crown. Never delete or flatten its glass while restyling.

Do not redesign, simplify, beautify, correct, add symmetry, add floors, or move elements just to fit a style or improve the render.

## Apply authorized changes only

- For rerendering, improve realism and depiction without adding design features, landscape, fixtures, fences, or a new setting unless requested.
- For cladding or style changes, adapt materials, colors, textures, and permitted surface treatment to locked geometry. A named style does not authorize altering silhouettes, projections, openings, columns, cornices, or roof forms. Adapt motifs to existing surfaces; clarify a specific conflict only if the requested treatment necessarily changes locked geometry.
- For environment changes, modify only the requested ground, garden, street, planting, lighting, sky, or context. Avoid obscuring the architecture with new objects.
- Treat explicit geometric corrections as narrow exceptions. Change the named element only; retain all other locks. Apply the latest explicit correction without extending it to neighboring elements.
- Match a second elevation to an approved first through finishes, palette, lighting logic, and render quality. Retain the second elevation's own geometry and openings.
- Anchor iterative corrections to the original geometry reference and latest approved appearance. Never let a distorted intermediate become the geometry source.

## Compact instruction for edits

Populate this template and expand the lock inventory above where necessary:

“Use [geometry reference] as the exact architectural source. Preserve massing, proportions, floors, all heights, opening counts/dimensions/positions, columns, straight and curved edges and fillets, balconies/slabs/parapets, roofs, and the stair tower with curved glazing and crown. Apply only [authorized changes]. Use [style reference, if any] for appearance only. Geometry exceptions: [explicit exceptions, otherwise none]. Preserve everything else and the existing viewpoint/framing unless explicitly requested otherwise. Do not redesign or invent architecture.”

## Verify before delivery

- Inspect reference and result side by side: outline and floor levels; opening counts, alignments and dimensions; curves, fillets, balconies, roofs, and stair glazing; then confirm that changes stay within scope.
- Check each elevation separately and shared finishes across views. Aesthetic quality cannot substitute for fidelity.
- Correct observed drift through a targeted edit anchored to the original reference. Avoid repeated full regenerations that accumulate distortions. If a mismatch cannot be resolved, identify it plainly instead of claiming exact identity.
- Do not claim measured or pixel-exact equivalence from visual inspection. This method reduces drift; image generation cannot guarantee exact geometry.
- Deliver the requested image or prompt with only a short relevant note. Never claim inspection unless the result was actually inspected.

## Scope examples

- “أضف زجاج بيت الدرج المنحني”: restore glazing along the existing tower curvature; retain its crown and all other geometry.
- “شيل السبوت لايت فقط”: remove only that fixture, retaining all other elements and framing.
- “خلي البيئة حديقة بدل الشارع”: change the requested context without modifying architecture or adding an unrequested front fence.
- “طابق الواجهة الثانية بالأولى”: match appearance without copying the first elevation's opening layout.
