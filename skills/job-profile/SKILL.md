---
name: job-profile
description: Set up or update the job seeker's profile folder (target roles, experience, locations, salary, writing preferences, and a detailed work inventory) that the job-hunt, resume-tailor and apply-writer skills read from. Use when the user starts a job search with this kit, says "set up my profile", shares a resume or LinkedIn export to import, or when another skill finds profile/ missing.
---

# Job profile

Every other skill in this kit reads from a `profile/` folder in the user's working directory. Nothing personal lives inside the plugin itself. This skill creates and maintains that folder.

## Files it creates

| File | What it holds | Template |
|---|---|---|
| `profile/preferences.md` | Target roles, years of experience, locations, salary, notice period, visa, dealbreakers, and writing-style rules | `templates/preferences.md` |
| `profile/work-inventory.md` | Every project, metric and tool, in detail, with sources. The single source of truth for resumes and answers | `templates/work-inventory.md` |
| `profile/contact.md` | Name, phone, email, links. Used only for resume headers and signatures, never sent to any website or API | `templates/contact.md` |

## Workflow

1. **Check what exists.** If `profile/` already has these files, read them and ask only what's missing or stale.
2. **Import before interviewing.** Ask the user for whatever they already have: an existing resume (PDF or LaTeX), a LinkedIn profile PDF export, performance reviews, design docs, project READMEs. Read them and draft the inventory from them first. This is far faster than an interview and far more accurate.
3. **Interview for the gaps,** a few questions at a time (use AskUserQuestion for choices like role families and locations). The questions that matter most:
   - Which role families, in order (frontend, backend, full stack, AI, infra, mobile)?
   - How many years of experience do they have, and what's the maximum a posting can ask for before it's not worth applying?
   - Which cities, and is remote acceptable? Remote only inside their country, or global?
   - Current and expected compensation, and notice period. They can leave these as placeholders.
   - Any writing preferences (no semicolons, British spelling, tone)?
4. **Push for numbers with sources.** For each project in the inventory, ask: what changed, by how much, measured how, and where's the proof (dashboard, doc, PR)? Record the source next to the number. Mark anything unmeasured as unmeasured. Never invent or round up a number. The resume and answer skills will only use numbers that are written here.
5. **Write the files** from the templates, then show the user a short summary and ask them to correct anything wrong.
6. **Remind them** that `profile/` holds personal data. If the working directory is a git repo that might be pushed somewhere public, suggest adding `profile/` to `.gitignore`.

## Rules

- The work inventory is the only place facts come from. If the user tells you something new in a later session ("I also cut p95 latency by 30%"), add it to the inventory with its source before using it anywhere.
- Keep the inventory detailed and unpolished. It's raw material, not a resume. Polishing happens in resume-tailor.
- Contact details stay local. Never put them into a web search, URL, API call or job-board query.
