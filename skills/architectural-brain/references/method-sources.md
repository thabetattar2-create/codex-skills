# Method sources and limits

Consult this file when revising or explaining orchestration. These are primary technical practices and documentation reviewed on 2026-09-25, not proof that this skill is universally optimal, architectural standards or a comparative ranking of companies.

| Primary source | Practice applied here |
|---|---|
| [Google Research code: Budget-Aware Tool-Use Enables Effective Agent Scaling](https://github.com/google-research/budget-aware-agent), [original paper, arXiv:2511.17006](https://arxiv.org/abs/2511.17006) | Explicit resource accounting and adapting work to a known remaining budget; evidence concerns web-search agents, not image/video quota guarantees |
| [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | Incremental progress, durable progress records and clean handoffs between sessions; adapted here to production checkpoints |
| [OpenAI: Observability and usage](https://developers.openai.com/api/docs/guides/agents-api/observability) | Use reported usage rather than guesswork; distinguish root/delegated work, retries and other charges; API telemetry is not ChatGPT or third-party balance access |
| [OpenAI / Eric Provencher: Rethinking skills and prompts for GPT-6 Astra, 2026-09-11](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) | Narrow trigger descriptions, a minimal router, task-relevant reference loading and explicit completion boundaries without routine permission pauses |
| [Agent Skills specification](https://agentskills.io/specification) | Portable SKILL.md structure, concise metadata, resources loaded on demand |
| [Agent Skills: Best practices for skill creators](https://agentskills.io/skill-creation/best-practices) | Real domain examples, calibrated specificity, procedures, focused references and validation |
| [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Compact relevant context and structured notes for long tasks; PROJECT BRAIN is this skill's architectural adaptation |
| [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Simple composable workflows and routing; add complexity only when justified |
| [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Evaluate concrete outcomes and failure paths, inspect traces rather than trusting claims of success |
| [OpenAI: Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) | Repeatable workflow evaluation and trace-level diagnosis |

The user supplies architectural scope, element locks, source hierarchy and project modes. These sources inform modularity, context management and evaluation; they do not supply local legal rules or guarantee geometry preservation by a generative model.

When evolving the skill, retain lean routing, test near-miss triggers as well as expected activations, and assess behavior on fresh task-local inputs. Evaluate state changes and artifacts rather than the presence of desired words. Separate structural validation, simulated workflow behavior and real CAD/image/video integration; passing one does not imply the others. Keep development test logs outside the installable package.

The three-stage promo handoff and mandatory stage pauses are user requirements. Small batch defaults and repair allowances are design choices for this workflow, not thresholds measured in the cited studies. No claimed percentage of credit savings or prevention of hard cutoffs is supported.
