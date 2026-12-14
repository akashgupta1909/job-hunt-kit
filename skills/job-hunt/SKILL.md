---
name: job-hunt
description: Run a job hunt across public ATS boards (Ashby, Greenhouse, Lever), VC portfolio boards, Workday sites, big-tech careers APIs, LinkedIn (read-only) and web search, filter by the user's experience and location, drop anything already listed in earlier hunt files, and write a dated markdown file of new roles. Use when the user asks to find jobs, hunt again, look for new openings, or check a company's careers page for a suitable role.
---

# Job hunt

Finds new, relevant openings and writes them to `jobs-hunt-YYYY-MM-DD.md` in the working directory. Each hunt only shows roles that aren't already in an earlier hunt file.

## Before you start

1. Read `profile/preferences.md`. If it's missing, run the **job-profile** skill first. Take from it: role families, max years, location regex, title words to drop, and which sources to run.
2. Copy `data/companies.txt` (in this skill's folder) to `profile/companies.txt` the first time, so the user's own additions survive plugin updates. Use the profile copy from then on.
3. Make a scratch folder for raw JSON output. Don't put raw output in the user's repo.

## Sources, in order

Run **every** source the preferences list ticks, not just the easy ones. Users notice when a hunt skips sources.

1. **Public ATS boards** (the bulk of the results):
   ```
   python3 -I <skill>/scripts/scan_ats.py --companies profile/companies.txt --seen-dir . \
     --locations "<regex from preferences>" --max-years <N> \
     --also-exclude "<title words to drop>" --out <scratch>/ats.json
   ```
   - `--seen-dir .` reads every `.md` file in the working directory and skips any role whose URL or job ID already appears. That's how earlier hunts stay deduplicated.
   - It prints boards that failed (404 means the company moved ATS or renamed its slug). Remove those lines from companies.txt or look up the new slug.
   - Roles marked `?` years stated no number. Keep them, but read the description before recommending.
2. **VC portfolio boards (Getro):** run `scripts/getro.py` for each board in `references/sources.md` with a few narrow queries. Its main value is the `ATS slugs` line. Append new slugs to companies.txt and rerun step 1 for those.
3. **Workday sites:** `scripts/workday.py --details` for each tenant in preferences (see `references/sources.md` for how to find a tenant).
4. **Big tech APIs:** see `references/sources.md` (Amazon, Microsoft, Rippling).
5. **LinkedIn**, only if the user has a LinkedIn MCP server installed. Follow `references/linkedin-safety.md` strictly.
6. **Web search** with `site:` queries (examples in `references/sources.md`). Many hits are closed postings, so open each one and confirm it's live before listing it.
7. **Links the user pastes** (Wellfound, company pages): read them with WebFetch or the web-fetch agent. Check the page's JSON-LD `applicantLocationRequirements`, because "Remote" on the page often means "US and Singapore only" in the data.

## Reading results

The scripts filter by title, location and the smallest years number they find. That's a first pass, not a verdict. For every role you plan to list:
- **Read the description.** Confirm years required, the stack, and that it's an engineering role in the user's families.
- **Check the location really works.** Watch for "Remote (US)", "must be based in", visa notes, and JSON-LD location limits.
- **Check freshness.** Prefer roles posted in the last 2–3 weeks. A role from 9 months ago is often stale even if the board still lists it.
- **Check for duplicates by hand when the URLs differ.** The same role can appear on LinkedIn, Workday and the company site. Match on the requisition ID (R0138639, 8432528, a UUID) as well as the URL.

## Output file

Write `jobs-hunt-YYYY-MM-DD.md` using `references/output-format.md`. Group by role family. Put an **Apply first** shortlist (3–5 roles) at the top with one line on why each fits, citing the work inventory. List roles you read and rejected at the bottom with the reason ("asks 4+ years", "US only"). That stops the next hunt re-reading them.

## Rules

- Never put the user's name, email or phone into a search query, URL or API call.
- Never apply, message, connect or save on the user's behalf. This skill only reads.
- If a years number in the file is your guess, say so in the note column.
- Don't commit the results file unless the user asks.
