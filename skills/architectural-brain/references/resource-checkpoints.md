# إدارة الاستهلاك والتوقف بين المراحل

Use for visual production batches and consumption-sensitive work, not simple architectural questions or every low-risk edit. This user's default is staged delivery with a pause between stills, video and editor handoff, and earlier pauses for large batches. These pauses are intentional task boundaries; do not override them with a generic instruction to persist through all production.

## Establish a bounded batch

Reuse any stated budget, stage limit, deadline, resolution, duration and pause preference. Separate the full scene plan from the next executable batch. Identify essential scenes first and defer optional variants.

If no numeric cap is given, start conservatively with up to two stills OR one clip per production batch, one candidate per scene, and at most one local repair within that batch. These are adjustable operational defaults, not scientific thresholds or platform limits. Count any repair against both the batch attempts and remaining cap. A requested total of eight scenes is a project target, not automatically an eight-output batch; honor an explicitly requested batch size. For a small one-image task, finish it without an artificial three-stage ceremony.

Before starting, briefly state the batch output IDs, intended count, resolution/duration, maximum attempts and next pause. Proceed within existing authorization; do not ask for approval of the same batch again. If a financial ceiling is binding and price/balance cannot be established, do only supported preparation without chargeable media generation (planning itself may consume model usage), and ask only for the decisive budget information or permission to use a count-based cap; do not spend against a fabricated estimate.

## Track distinct resources

Keep a compact resource ledger in PROJECT BRAIN:

| Field | Meaning |
|---|---|
| stage / batch_id / state | Current stage and PLANNED, RUNNING, REVIEW, PAUSED or COMPLETE |
| authorized_scope | Output IDs, counts, specifications and stage boundary |
| caps | Known tool-call/attempt count, credits/money if verifiable, deadline |
| usage | Observed calls, attempts including failed calls, generated assets, actual video seconds |
| metering_source | Tool/provider returned usage, user-reported balance/time or UNKNOWN |
| remaining | Derive only within the same resource/unit with supported inputs |
| reserve | Explicit operational allowance for necessary review, repair and saving, if estimable |
| next_action / resume_point | Precise pending action and artifact/source versions |

Do not equate output count with call count: one call can generate multiple candidates. Separate generation attempts, provider credits, model tokens, rate limits, context capacity and elapsed time. If a tool reports usage, record it; if not, report only observed counts and say cost/quota is unknown. Account for retries and any delegated work when known. A failed request may consume credits; mark charge UNKNOWN until evidenced.

Never invent a remaining subscription percentage, reset time, token budget or provider price. Never assume API usage fields reveal the user's ChatGPT or third-party account balance. Do not change account spend limits, buy credits, switch accounts or bypass rate limits as part of this workflow.

## Save before risk, not only after completion

Before each costly call, retain a small checkpoint with source/version, locks, exact prompt/settings/reference identities, output target and attempt number. After the result, save its identity/path and actual review status. For asynchronous jobs retain the returned job ID/state; on resumption inspect that job before submitting a duplicate. Do not log credentials or temporary signed URLs in the handoff.

At a stage/batch boundary save the brain and available assets using durable storage where supported. Record confirmed saved locations; if saving fails, keep the available artifacts/session handoff and state that persistence failed. Do not claim a durable checkpoint from an unsaved chat summary alone.

Use this user-facing checkpoint, adapting brevity:
- Completed: IDs/counts, actual review/approval status and accessible outputs.
- Consumption: observed attempts or supported cost; identify unknown balance.
- Remaining: missing or failed outputs, preserved locks and next batch.
- Pause: state the next stage and a concrete continuation command, e.g. «توقفنا بعد الصور؛ بعد اعتمادها قل: ابدأ فيديو SH01 فقط».

Stop after presenting the checkpoint. Do not launch the next production stage, enqueue it in the background or treat silence as approval. If the user says “continue”, resume the next scoped batch from saved state; do not restart the project or regenerate valid assets. If approval of source images is still ambiguous, ask only which candidates are approved. A clear instruction to animate identified reviewed frames can establish that approval.

## Stop and recovery rules

Pause before the next costly call if it would exceed a known cap, consume a necessary known reserve, cross the selected stage boundary, or continue after the provider reports quota exhaustion. Keep readiness and budget status separate: low resources never justify calling a faulty render final or skipping critical geometry checks.

For a transient error, check returned job/status and use only bounded documented retry behavior within the cap. For quota/credit errors, do not loop retries. Report the provider-supported reason without guessing replenishment; preserve progress and wait for the user's next instruction. Do not promise scheduled automatic resumption without an actual authorized automation.

If resources are tight, finish review/save of existing results before optional production; propose fewer shots, fewer variants, shorter clips or supported previews. Do not silently lower the user's final delivery specifications. A preview can be lower-cost when disclosed, with final output still pending. No automatic upgrade or upscale of every scene.

Pausing does not replenish credits, reset limits or guarantee that abrupt platform termination will never occur. Checkpointing reduces lost work; a preflight cannot predict hidden quotas or external outages. The capability to enforce a money cap requires actual metering/control; this skill's instructions alone are not a billing controller.

## Explicit overrides

A user instruction such as “continue all three stages without stopping, up to four generation calls” authorizes that bounded sequence and supersedes default stage pauses. Keep checkpoints and the call cap; stop if the next action exceeds it or needs unresolved critical evidence. Without such authorization, maintain this user's stage pauses. Do not confuse a general request for a complete promo with permission to ignore the established pause preference.
