#!/usr/bin/env python3
"""Read a VC portfolio job board built on Getro (jobs.accel.com and similar).

The page embeds its results in __NEXT_DATA__. This prints the jobs and, more
usefully, the ATS slugs behind them, which you can add to companies.txt.

The server-rendered page holds only the first 20 matches, so run several narrow
queries ("frontend engineer", "backend engineer", "sde 1", "full stack")
instead of trying to page through one broad query.

Usage:
  python3 -I getro.py --board jobs.accel.com --query "software engineer" \
      --locations India --out getro.json
"""

import argparse
import base64
import json
import os
import re
import sys
import urllib.parse
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch  # noqa: E402

ATS_RE = re.compile(
    r"(jobs\.ashbyhq\.com|boards\.greenhouse\.io|job-boards(?:\.eu)?\.greenhouse\.io|jobs(?:\.eu)?\.lever\.co)/([A-Za-z0-9._-]+)"
)
PROVIDER = {"jobs.ashbyhq.com": "ashby", "jobs.lever.co": "lever", "jobs.eu.lever.co": "lever"}


def page(board, query, locations, n):
    q = {"q": query}
    if locations:
        # Getro reads its filters from a base64-encoded JSON "filter" parameter.
        f = {"searchable_locations": [x.strip() for x in locations.split(",") if x.strip()]}
        q["filter"] = base64.b64encode(json.dumps(f).encode()).decode()
    if n > 1:
        q["page"] = str(n)
    html = fetch(f"https://{board}/jobs?" + urllib.parse.urlencode(q), headers={"Accept": "text/html"})
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return []
    data = json.loads(m.group(1))
    jobs = (((data.get("props") or {}).get("pageProps") or {}).get("initialState") or {}).get("jobs") or {}
    return jobs.get("found") or []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--board", required=True, help="e.g. jobs.accel.com")
    ap.add_argument("--query", default="software engineer")
    ap.add_argument("--locations", default="India", help="comma-separated, as Getro names them, e.g. 'India' or 'Bengaluru, Karnataka, India'")
    ap.add_argument("--pages", type=int, default=1, help="extra pages are tried but usually repeat page 1")
    ap.add_argument("--out", default="getro.json")
    a = ap.parse_args()

    seen, rows = set(), []
    for n in range(1, a.pages + 1):
        found = page(a.board, a.query, a.locations, n)
        new = [j for j in found if j.get("url") not in seen]
        if not new:
            break
        for j in new:
            seen.add(j.get("url"))
            org = j.get("organization") or {}
            locs = j.get("searchableLocations") or j.get("locations") or []
            ts = j.get("createdAt")
            posted = datetime.fromtimestamp(ts, tz=timezone.utc).date().isoformat() if isinstance(ts, int) else str(ts or "")[:10]
            rows.append(dict(
                company=org.get("name", ""), title=j.get("title", ""),
                location=", ".join(locs if isinstance(locs, list) else [str(locs)]),
                url=j.get("url", ""), posted=posted,
                seniority=j.get("seniority", ""), work_mode=j.get("workMode", ""),
            ))

    slugs = set()
    for r in rows:
        m = ATS_RE.search(r["url"] or "")
        if m:
            host, slug = m.groups()
            slugs.add(f"{PROVIDER.get(host, 'greenhouse')}:{slug}")

    json.dump(dict(jobs=rows, ats_slugs=sorted(slugs)), open(a.out, "w"), indent=1)
    for r in rows:
        print(f"{r['posted']} | {r['company']} | {r['title']} | {r['location'][:50]} | {r['url']}")
    print("\nATS slugs to add to companies.txt:", " ".join(sorted(slugs)) or "(none)")


if __name__ == "__main__":
    main()
