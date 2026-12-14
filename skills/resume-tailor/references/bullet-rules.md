# Writing resume bullets

## Shape
**Action verb + what you built + with what + measured result.** One or two lines at most.

- Good: `Cut checkout page load time by 55% (4.4s to 2s) by code-splitting the payment SDK and lazy-loading reviews.`
- Weak: `Worked on improving performance of the onboarding flow.`

## Rules
- **Lead with impact the reader cares about:** users, latency, money, reliability, time saved for other teams. Bold the number (`\textbf{70\%}`).
- **Use scale honestly.** "Used by 2M+ users" only if the user's code actually serves them. Otherwise name what they owned.
- **One idea per bullet.** Two strong results from different projects make two bullets.
- **Use strong verbs:** built, designed, led, cut, migrated, shipped, automated, owned. Avoid "helped", "worked on", "involved in" unless it's honest and nothing stronger fits.
- **Name tech that matters for the role,** inside the bullet, not as a trailing list.
- **Escape LaTeX:** `\%`, `\&`, `\$`, `\#`, `\_`. Use the template's `\plus{}` for "2M+" so plus signs look consistent.

## What to lead with, by role family
| Family | Lead with |
|---|---|
| Frontend | UI performance (load time, bundle size), design systems, complex interactive UIs, accessibility, frontend observability, mobile (React Native) |
| Backend | Services and APIs, data migrations and backfills, queues and batch jobs, reliability (zero-incident launches), policy and security work, throughput |
| Full stack | Features owned end to end across UI, API and data, cross-team rollouts |
| AI | Agents with tools, MCP servers, LLM features in production, evals and their scores, RAG with retrieval metrics, guardrails |
| Infra | Decommissions and cutovers, CI/CD, Kubernetes, scheduled jobs, dashboards and alerts, service rollouts across many repos |

## Projects section
Include it for AI roles, early-career resumes, or when side projects show skills the job history doesn't. Every project needs a repo link and a measured result (tests, eval score, users, stars).

## One page
Cut the weakest bullet first, then older roles' bullets, then the achievements section. Don't shrink fonts or margins below the template's values.
