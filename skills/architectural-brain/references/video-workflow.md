# مخرجات العرض البصري وتسليم مواد البرومو

Run three sequential production stages for an architectural video presentation. Respect the user's stage/batch boundaries defined in SKILL.md and the resource-checkpoints reference. Complete one authorized stage or bounded batch, save reviewable outputs, and provide its checkpoint before advancing. Do not turn every still into a video or assume responsibility for the final edit.

## Brief and sequence

Resolve audience, project stage, delivery deadline, intended aspect ratio/resolution, available inputs and required outputs from existing context. Ask only for missing information that changes the next production decision. Set a proportionate number of stills and clips; mark essentials versus optional shots. Use current available media tools and guidance; state capability limits without claiming unavailable generation or native resolution.

Build a sequence serving understanding: site/context → land analysis → planning/architectural solution → user experience → closing hero. Adapt or omit sections to the actual brief; do not invent missing analysis or buildings to fill the sequence. Plan first; reuse valid approved imagery. A scene can be storyboarded while production is blocked.

Keep a provenance label in the shot register even for a visually clean image:
- EXISTING: source-supported current conditions; label any reconstruction, cleanup or enhancement.
- ANALYSIS: diagrams/inferences from specified files; show assumptions and unverified items explicitly.
- PROPOSAL: unbuilt or proposed planning/architecture.
- VISUALIZATION: illustrative depiction of the proposal; do not present it as site photography or approved execution detail.

## Stage 1 — الصور المرجعية المعتمدة

Create or reuse one still per selected scene, with additional frames only when a shot needs them. Use the user's dimensions, aspect ratio and resolution. Distinguish requested, actually produced and upscaled resolution; do not quietly substitute a cheaper final specification.

Tie each still to its project/geometry version and source IDs/locators. Verify relevant site boundaries, levels, known north, building identities/counts, roads, entries, pedestrian paths and building plans. Preserve the geometry/style separation and locks. Use deterministic drawing from engineering sources for precise analysis diagrams; image generation does not establish measurements.

Record conflicting sources and unresolved elements. Do not depict them as settled facts. Do not promote an image with a critical geometric error into video. If a view would expose unsupported facades, resolve them or select a supported camera path rather than inventing them.

For each image retain scene/frame ID, source, version, provenance class, actual specifications, review status and approval evidence. Separate REVIEWED from USER-APPROVED; an inspection PASS is not user approval. Reuse prior approval where valid, without asking again. If not yet approved, deliver the reviewed candidates at the stage checkpoint for selection/approval before their animation. Generate clean images; provide annotated companions only when the presentation needs diagrams or titles. Keep annotations editable/separate where feasible and their geometry aligned with the clean source.

## Stage 2 — لقطات الفيديو المستخرجة من الصور

Animate only images whose message benefits from motion and whose source frames are approved for the current geometry. Use one clear camera movement per shot: approach, descent, lateral translation or a limited orbit. Combine movements only when explicitly needed and well constrained. A wider orbit must not invent unseen geometry.

| Type | Purpose |
|---|---|
| Orientation | Establish site, surroundings and arrival |
| Reveal | Unveil project organization or a spatial relationship |
| Experience | Show use, movement and lifestyle |
| Technical | Explain a layer, circulation, level or assembly |
| Hero | Main identity shot and visual culmination |

Record shot ID, type, source frame ID/version, subject element IDs, purpose, duration, start/end camera, motion direction, invariant elements and acceptance criteria. Choose movement in relation to site axes; distinguish screen directions from site directions. Match start/end frames before interpolation. Maintain a coherent visual treatment across scenes without confusing existing and proposed states.

Preserve boundary, building geometry/identity/count, roads, entries and pedestrian paths throughout motion. Specify intentional people/foliage movement without extra elements or identity drift. Do not invent facades behind the camera. For technical exploded layers identify layers, fixed base, displacement axes and order; use an inexpensive motion preview when it resolves mechanics before production.

Inspect the start, middle and end of each actual clip, plus intermediate frames around transitions or motion events. Check warped ramps, drifting entrances, duplicated/disappearing masses, paths or people, altered boundaries and unintended movement. Sampling is sampled review, not proof about every frame. If inspection is unavailable, mark the clip unreviewed and exclude it from the ready-to-edit set.

Repair only affected clips before marking them READY. Retain valid clips and the last valid baseline; obey the existing bounded repair policy and resource cap. A critical defect stays ISSUE even if the budget is exhausted. Save it separately as rejected/draft, never as ready. If geometry changes, invalidate dependent frames/clips and stop using stale sources for new production.

## Stage 3 — حزمة التسليم لفريق المونتاج

Package the actual completed assets in presentation order. Reuse current saved outputs, without regenerating them for naming/packaging. Deliver:
1. Approved clean stills and annotated companions where needed.
2. Independent reviewed video clips. Do not add baked transitions, music, titles or final assembly unless requested; honor explicit title requests within their scope.
3. A concise shot list: order, shot ID, function, provenance class, source frame/source files, project version, actual clip duration and suggested edit duration, motion, specifications and approval/review status.
4. Clear notes identifying proposed/reconstructed content and unresolved or excluded elements so editors cannot mistake them for existing reality.

Use stable ASCII names such as `01_SITE_EXISTING_V03_clean.png`, `02_SITE_ANALYSIS_V03_annotated.png`, `05_CAFE_PROPOSAL_V03_SH05.mp4`. Keep file extension and recorded resolution/frame rate true to the actual file. Preserve original source identities in the register. Keep drafts/rejected/stale work outside the READY folders; list missing shots rather than implying a complete set.

A compact package can contain `01_stills_clean/`, `02_stills_annotated/` when needed, `03_video_clips/`, `shot-list.csv` and `editor-notes.md`. Use an archive when requested or helpful for the agreed handoff. Do not create empty folders, fabricated outputs or unnecessary documents. Inspect archive/file availability and register consistency; persist via the available file-saving mechanism.

At delivery distinguish COMPLETE from PARTIAL, state any omissions and retain the next action/checkpoint. A still-only handoff is valid when selected by the user. The final promo edit belongs to the editing team unless the user explicitly delegates it.
