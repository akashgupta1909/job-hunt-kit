#!/usr/bin/env python3
"""Search a company's Workday careers site through its public JSON API.

Find the tenant and site from the careers URL:
  https://paypal.wd1.myworkdayjobs.com/jobs  ->  --host paypal.wd1.myworkdayjobs.com --tenant paypal --site jobs

Usage:
  python3 -I workday.py --host paypal.wd1.myworkdayjobs.com --tenant paypal --site jobs \
      --search "software engineer India" --details --max-years 2 --seen-dir .
"""

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (DEFAULT_TITLE_EXCLUDE, fetch_json, is_seen, seen_keys,  # noqa: E402
                    strip_html, years_required)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", required=True)
    ap.add_argument("--tenant", required=True)
    ap.add_argument("--site", required=True)
    ap.add_argument("--search", default="software engineer India")
    ap.add_argument("--pages", type=int, default=3)
    ap.add_argument("--details", action="store_true", help="open each job to read years required")
    ap.add_argument("--max-years", type=int, default=2)
    ap.add_argument("--seen-dir", default="")
    ap.add_argument("--out", default="workday.json")
    a = ap.parse_args()

    base = f"https://{a.host}/wday/cxs/{a.tenant}/{a.site}"
    public = f"https://{a.host}/{a.site}"
    urls, ids = seen_keys(a.seen_dir)
    exc = re.compile(DEFAULT_TITLE_EXCLUDE, re.I)
    rows = []
    for n in range(a.pages):
        d = fetch_json(f"{base}/jobs", data={"searchText": a.search, "limit": 20, "offset": n * 20, "appliedFacets": {}})
        posts = d.get("jobPostings") or []
        if not posts:
            break
        for p in posts:
            title = p.get("title", "")
            if exc.search(title):
                continue
            path = p.get("externalPath", "")
            url = public + path
            req_id = (p.get("bulletFields") or [""])[0]
            if is_seen(url, req_id, urls, ids):
                continue
            row = dict(company=a.tenant, title=title, location=p.get("locationsText", ""),
                       posted=p.get("postedOn", ""), url=url, id=req_id, min_years=None, years_evidence=[])
            if a.details:
                try:
                    info = fetch_json(base + path).get("jobPostingInfo") or {}
                    row["min_years"], row["years_evidence"] = years_required(strip_html(info.get("jobDescription", "")))
                    row["posted"] = info.get("startDate") or row["posted"]
                except Exception as e:
                    row["error"] = str(e)[:80]
                if row["min_years"] is not None and row["min_years"] > a.max_years:
                    continue
            rows.append(row)

    json.dump(rows, open(a.out, "w"), indent=1)
    for r in rows:
        y = "?" if r["min_years"] is None else f"{r['min_years']}+"
        print(f"{r['posted']} | {r['title']} | {r['location']} | {y} yrs | {r['url']}")


if __name__ == "__main__":
    main()
