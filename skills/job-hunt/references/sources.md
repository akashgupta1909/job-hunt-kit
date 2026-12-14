# Job sources and how to read them

All of these are public, read-only endpoints. Last checked December 2026. Sites change, so if one stops working, say so and move on rather than retrying in a loop.

## Public ATS APIs (scan_ats.py handles these)

| ATS | Endpoint | Notes |
|---|---|---|
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true` | Slug is case-sensitive (`Pear-VC`). VC firms like Pear-VC host their portfolio's jobs here |
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true` | Some companies use EU boards (`job-boards.eu.greenhouse.io`), but the API slug is the same |
| Lever | `https://api.lever.co/v0/postings/{slug}?mode=json` | EU companies use `api.eu.lever.co` |

**Finding a slug:** open the company's careers page and look at where "Apply" goes: `jobs.ashbyhq.com/<slug>`, `job-boards.greenhouse.io/<slug>`, `jobs.lever.co/<slug>`. A web search for `site:jobs.lever.co <company>` also works.

## VC portfolio boards (Getro), via getro.py

These list jobs across a VC firm's whole portfolio, and the job URLs reveal ATS slugs to add to companies.txt.
- jobs.accel.com
- jobs.generalcatalyst.com
- jobs.insightpartners.com
- talent.emcap.com
- jobs.3one4capital.com

Filters go in a base64 JSON `filter` parameter (the script handles it). Only the first 20 results come back per query, so run several narrow queries.

## Workday, via workday.py

From a careers URL like `https://paypal.wd1.myworkdayjobs.com/jobs`:
- host = `paypal.wd1.myworkdayjobs.com`
- tenant = `paypal` (usually the subdomain)
- site = `jobs` (the first path segment)

Known working tenants: `paypal.wd1/jobs`, `visa.wd5/Visa`, `kla.wd1/Search`, `motorolasolutions.wd5/Careers`. If the POST returns 404, the tenant name differs from the subdomain. Open the careers page and look for `/wday/cxs/<tenant>/<site>/` in network requests or page source.

## Big tech

- **Amazon:** `https://www.amazon.jobs/en/search.json?base_query=software%20development%20engineer&loc_query=India&country=IND&sort=recent&result_limit=50`. Read `basic_qualifications` for "1+ years" style requirements.
- **Microsoft:** careers search rate-limits after about one page. Do one narrow query and stop.
- **Google:** careers search results are client-rendered. Use WebFetch on `https://www.google.com/about/careers/applications/jobs/results?location=India&q=software%20engineer&target_level=EARLY` and read what comes back.
- **Rippling:** `https://api.rippling.com/platform/api/ats/v1/board/rippling/jobs`.

## Y Combinator companies

Work at a Startup pages are client-rendered. Read `https://www.ycombinator.com/companies/<slug>/jobs` instead. The slug sometimes has a `-2` suffix.

## Web search queries that work

- `site:jobs.lever.co "SDE 1" Bengaluru`
- `site:jobs.ashbyhq.com "software engineer" India "0-2 years"`
- `site:job-boards.greenhouse.io "software engineer" Bengaluru "1+ years"`
- `site:keka.com careers "software engineer" Bengaluru`
- `site:darwinbox.in "SDE" Bengaluru`
- `site:kula.ai "software engineer"`

Many hits are closed postings, so open each one and confirm it's still live.

## Sites to check by hand

Naukri and Instahyre aren't indexed by search, and their internal APIs block scripts, so ask the user to check those themselves. Wellfound pages can be read with WebFetch. Check their JSON-LD for location limits.

## Cold email as a fallback

When a company you want has no matching opening, its careers page often names a talent email. Suggest a short cold email (the apply-writer skill can draft it).
