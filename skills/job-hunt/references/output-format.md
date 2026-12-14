# Hunt results file format

File name: `jobs-hunt-YYYY-MM-DD.md` in the working directory. Every URL in it becomes part of the dedupe list for the next hunt, so always include the full posting URL.

```markdown
# Job hunt, <date>

<N> new roles. Filters: <families>, max <N> years, <locations>. Deduplicated against <list of earlier files>.
Sources run: ATS boards (<n> boards), Getro (<boards>), Workday (<tenants>), LinkedIn (<n> searches), web search.

## Apply first
1. **#<n> <Company>, <Role>.** <One line on why it fits, citing the work inventory.>
2. ...

## Frontend

| # | Company and role | Location | Posted | Years | Note | Resume | Status |
|---|---|---|---|---|---|---|---|
| 1 | [Company, Role](full-url) | Bengaluru (hybrid) | Dec 4 | 1+ yrs | Stack, anything unusual, "years is a guess" if so | FE | |

## Backend
...

## Full stack
...

## Stretch (slightly above the years limit, but a strong match)
...

## Read and skipped
- Company, Role (url): asks 4+ years
- Company, Role (url): US only, per JSON-LD
```

The **Resume** column names which tailored resume to send (FE, BE, FS, AI, Infra). The **Status** column is left blank for the user to fill in (applied, referred, rejected).
