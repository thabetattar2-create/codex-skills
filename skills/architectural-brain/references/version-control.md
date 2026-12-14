# Version and dependency control

Create V01 for the initial major baseline and increment V02, V03… for major design changes, approvals or deliverable milestones. Keep local attempts tied to their parent (e.g. V03-view02-draft02), not as competing approved designs. Do not increment for every message.

For each version record parent, source revisions, request/approval, mode, changes, locks, checks and artifact identities:

| Field | Record |
|---|---|
| CHANGED | Actual element/property delta and reason |
| PRESERVED | Retained constraints and approvals; distinguish verified preservation from intended preservation |
| INVALIDATED | Dependent calculations, checks, drawings, renders or shots that no longer support the current state |

Example: enlarging CAFE-01 footprint invalidates its area, total investment calculation, local circulation clearance and every frame/shot showing that footprint. It does not automatically invalidate an unrelated northern entrance check. If the delta crosses a shared utility dependency, include that dependency too.

Before reusing an artifact compare its source/version dependencies with the current brain. Keep old artifacts with their old version; never silently relabel them as current. Restore a prior version by recording that decision, not by deleting intervening evidence.

Save brain updates at material milestones, before handoff and after consequential approvals/corrections using the environment's durable project storage. Preserve file identity on update and reconcile concurrent changes rather than overwriting another version. If saving fails, say continuity is only local/session-level and retain a recoverable handoff. Never store project brain files inside the skill package.

Do not reopen settled decisions absent new evidence or a user change. Do not turn a new render into design authority merely because it is the latest file.

For staged promo production, retain the shot/frame register, batch boundary, observed resource ledger and last saved checkpoint with the version. A resume starts from that checkpoint and checks pending job IDs before generating again. Preserve approved stills and clips across pauses; invalidate only those affected by later design/source changes.
