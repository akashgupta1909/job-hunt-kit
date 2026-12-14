---
name: resume-tailor
description: Build or update one-page LaTeX resumes tailored to a role family (frontend, backend, full stack, AI, infra) or to a specific job posting, using only facts from the user's work inventory, then compile them to PDF. Use when the user asks for a resume, wants to tailor a resume to a job link, wants role-specific resume variants, or asks which resume to send.
---

# Resume tailor

Produces one-page resumes in `resumes/` (LaTeX source) and `pdfs/` (compiled), one per role family, plus one-off versions for specific postings when asked.

## Inputs

- `profile/work-inventory.md`: the only source of facts and numbers. If it's missing or thin, run the **job-profile** skill first.
- `profile/contact.md`: the header.
- `profile/preferences.md`: role families and writing rules.
- The job posting, if tailoring to one. Read it in full with WebFetch, or the ATS API for Ashby, Greenhouse and Lever links.

## Workflow

1. **Start with a master resume** (`resumes/<name>-master.tex`) from `templates/resume-template.tex` that holds every strong bullet. It can run past one page. Each variant is cut from it.
2. **For each role family, choose what to lead with.** Pick the 3–8 bullets from the inventory that best match that family, following `references/bullet-rules.md`. Reorder skills rows so the family's row comes first.
3. **When tailoring to a posting,** list the posting's must-haves, map each to inventory evidence, and use the posting's own words for skills the user really has. Report the must-haves the user has no evidence for. Never add them to the resume.
4. **Compile and check length:**
   ```
   cd resumes && pdflatex -interaction=nonstopmode -output-directory=../pdfs <file>.tex
   ```
   Then check it's one page: `pdfinfo ../pdfs/<file>.pdf | grep Pages`. If it spills over, cut the weakest bullet rather than shrinking margins or fonts. If `pdflatex` is missing, tell the user to install TeX Live, MacTeX or MiKTeX, or to paste the .tex into Overleaf.
5. **Report what changed:** which bullets were added, cut or reworded, and any wording that goes beyond the inventory, so the user can confirm or revert it.

## Hard rules

- **No invented facts.** Every number, tool, scale and outcome must be in the work inventory. If a stronger bullet needs a number the inventory lacks, ask the user for it instead of estimating.
- **No skill the user can't discuss in an interview.** If the inventory lists it only in passing, leave it off or ask.
- **Merging two inventory items into one bullet is fine. Mixing their numbers is not.** Each number must stay attached to the work it came from.
- Follow the writing preferences in `profile/preferences.md` (for example, no semicolons).
- Never commit or push unless the user asks.
