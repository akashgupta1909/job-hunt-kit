# job-hunt-kit

A Claude Code plugin for running a job search: finding openings that match your experience, tailoring resumes, and writing application text that's specific and honest.

Everything is grounded in **your own work inventory**, a detailed file of what you've built and the numbers behind it. Claude never invents a metric. It flags any wording it chose for you so you can check it before sending.

## What's inside

| Skill | Say something like | What it does |
|---|---|---|
| `job-profile` | "Set up my job profile" | Creates `profile/` from your resume and an interview: preferences, work inventory, contact details |
| `job-hunt` | "Hunt for frontend roles under 2 years in Bengaluru" | Scans 90+ public job boards, VC portfolio boards, Workday sites and more. Filters by years and location, skips roles from earlier hunts, writes `jobs-hunt-YYYY-MM-DD.md` |
| `resume-tailor` | "Make a backend resume" or "tailor my resume to <link>" | Builds one-page LaTeX resumes per role family or per posting, and compiles them to PDF |
| `apply-writer` | Paste an application question, recruiter email or job link | Writes form answers, cover notes, referral paragraphs (in the referrer's voice), recruiter replies and video scripts, then copies them to the clipboard |

## Install

```
/plugin marketplace add akashgupta1909/job-hunt-kit
/plugin install job-hunt-kit@job-hunt-kit
```

Then start a fresh folder for your search (for example `~/job-search`), open Claude Code there, and say **"set up my job profile"**. Have your current resume handy.

### Requirements
- **Python 3.9+** for the job-board scripts. They use only the standard library, so there's nothing to `pip install`.
- **LaTeX** for PDF resumes: MacTeX (`brew install --cask mactex-no-gui`), TeX Live, or MiKTeX. Without it, paste the `.tex` into Overleaf.
- **Optional:** a LinkedIn MCP server. Read `skills/job-hunt/references/linkedin-safety.md` first. LinkedIn restricts automated access, so the kit uses it read-only and at low volume.

## How your data is handled

- Your details live in `profile/` in **your** folder, never in the plugin. `profile/` is in `.gitignore` by default. Keep it that way if your search folder is a git repo you might push.
- The job-board scripts only read public job APIs. They never send your name, email or anything from your profile.
- Nothing is ever sent, submitted or applied for automatically. You copy, paste and send.

## A typical week

1. "Hunt again." You get `jobs-hunt-<date>.md` with an **Apply first** shortlist. Roles from earlier files are skipped automatically.
2. "Which resume for #3?" or "tailor a resume to #3."
3. Paste each application question. The answer comes back grounded in your inventory and copied to your clipboard.
4. When you learn a new fact about your work ("I also cut p95 latency by 30%, here's the dashboard"), tell Claude to add it to the inventory. Every later answer can then use it.

## Keeping the company list fresh

`skills/job-hunt/data/companies.txt` is a starter list of boards that responded in December 2026. On first use it's copied to `profile/companies.txt`, which is the list you grow. Each hunt reports boards that stopped responding, and the VC-board script prints new slugs to add.
