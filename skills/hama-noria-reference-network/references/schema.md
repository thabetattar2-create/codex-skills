# Network schema

## Node types

- `scene`: research-plan or final-montage unit.
- `claim`: evidence item such as E13.
- `source`: bibliographic or institutional source such as R02 or N03.
- `visual`: image, diagram, map, or archival frame such as V04.
- `asset`: local footage, generated media, PDF, map layer, or model output.

## Edge types

- `scene_supports_claim`
- `claim_cites_source`
- `visual_derived_from_source`
- `scene_uses_visual`
- `scene_uses_asset`
- `scene_corresponds_to_research_scene`
- `item_supersedes_item`

## Certainty

Preserve the evidence register's wording. For editorial filtering, group it as:

- `verified`
- `historical_snapshot`
- `conditional`
- `unverified`

Never convert a conditional or unverified item to verified because it appears in a finished montage.

## Carry-forward rule

A visual or claim used by an earlier approved version remains on the carry-forward checklist. It may be removed only when:

- the user explicitly removes it;
- a stronger source disproves it;
- rights prevent publication; or
- it is redundant and the replacement preserves the same evidence function.

Record the reason in the montage scene row.

