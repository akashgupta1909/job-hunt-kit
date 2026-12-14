#!/usr/bin/env python3
"""Scan public Ashby, Greenhouse and Lever job boards in parallel.

Keeps roles whose location matches --locations, whose title looks like an
individual-contributor engineering role, whose stated experience is at most
--max-years (or unstated), and that are not already listed in any results file
under --seen-dir.

Usage:
  python3 -I scan_ats.py --companies companies.txt --seen-dir . \
      --locations "india|bengaluru|bangalore|remote" --max-years 2 --out new.json

companies.txt has one "provider:slug" per line, provider in ashby|greenhouse|lever.
Lines starting with # are ignored.
"""

import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (DEFAULT_TITLE_EXCLUDE, DEFAULT_TITLE_INCLUDE, fetch_json,  # noqa: E402
                    is_seen, seen_keys, strip_html, years_required)


def ms_to_date(ms):
    try:
        return datetime.fromtimestamp(int(ms) / 1000, tz=timezone.utc).date().isoformat()
    except (TypeError, ValueError):
        return ""


def ashby(slug):
    d = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true")
    out = []
    for j in d.get("jobs", []):
        locs = [j.get("location") or ""] + [x.get("location", "") for x in j.get("secondaryLocations") or []]
        if j.get("isRemote"):
            locs.append("Remote")
        comp = (j.get("compensation") or {}).get("compensationTierSummary") or ""
        out.append(dict(
            company=slug, title=j.get("title", ""), location=" / ".join(x for x in locs if x),
            url=j.get("jobUrl", ""), id=j.get("id", ""), posted=(j.get("publishedAt") or "")[:10],
            team=j.get("department") or j.get("team") or "", comp=comp,
            text=j.get("descriptionPlain") or strip_html(j.get("descriptionHtml", "")),
        ))
    return out


def greenhouse(slug):
    d = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true")
    out = []
    for j in d.get("jobs", []):
        offices = ", ".join(o.get("name", "") for o in j.get("offices") or [])
        loc = (j.get("location") or {}).get("name", "")
        out.append(dict(
            company=slug, title=j.get("title", ""), location=" / ".join(x for x in [loc, offices] if x),
            url=j.get("absolute_url", ""), id=j.get("id", ""),
            posted=(j.get("first_published") or j.get("updated_at") or "")[:10],
            team=", ".join(x.get("name", "") for x in j.get("departments") or []), comp="",
            text=strip_html(j.get("content", "")),
        ))
    return out


def lever(slug):
    d = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    out = []
    for j in d if isinstance(d, list) else []:
        c = j.get("categories") or {}
        locs = [c.get("location") or ""] + list(c.get("allLocations") or [])
        if (j.get("workplaceType") or "").lower() == "remote":
            locs.append("Remote")
        lists = " ".join(strip_html(x.get("content", "")) for x in j.get("lists") or [])
        sr = j.get("salaryRange") or {}
        comp = f"{sr.get('currency','')} {sr.get('min','')}-{sr.get('max','')}" if sr else ""
        out.append(dict(
            company=slug, title=j.get("text", ""), location=" / ".join(dict.fromkeys(x for x in locs if x)),
            url=j.get("hostedUrl", ""), id=j.get("id", ""), posted=ms_to_date(j.get("createdAt")),
            team=c.get("team", ""), comp=comp,
            text=" ".join([j.get("descriptionPlain") or "", lists, j.get("additionalPlain") or ""]),
        ))
    return out


PROVIDERS = {"ashby": ashby, "greenhouse": greenhouse, "lever": lever}


def load_companies(path):
    items = []
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        p, s = line.split(":", 1)
        if p.strip() in PROVIDERS:
            items.append((p.strip(), s.strip()))
    return list(dict.fromkeys(items))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--companies", required=True)
    ap.add_argument("--seen-dir", default=".", help="folder whose .md files list jobs already seen")
    ap.add_argument("--locations", default=r"india|bengaluru|bangalore|remote")
    ap.add_argument("--exclude-locations", default="",
                    help="regex; drop roles whose location matches, e.g. 'united states|usa|europe'")
    ap.add_argument("--max-years", type=int, default=2)
    ap.add_argument("--title-include", default=DEFAULT_TITLE_INCLUDE)
    ap.add_argument("--title-exclude", default=DEFAULT_TITLE_EXCLUDE)
    ap.add_argument("--also-exclude", default="",
                    help="extra title regex to drop, e.g. 'qa|support|sap|hardware|network|sales'")
    ap.add_argument("--since", default="", help="only roles posted on/after YYYY-MM-DD")
    ap.add_argument("--out", default="new-jobs.json")
    ap.add_argument("--workers", type=int, default=16)
    a = ap.parse_args()

    companies = load_companies(a.companies)
    urls, ids = seen_keys(a.seen_dir)
    loc_re = re.compile(a.locations, re.I)
    xloc_re = re.compile(a.exclude_locations, re.I) if a.exclude_locations else None
    inc_re = re.compile(a.title_include, re.I)
    exc_re = re.compile(a.title_exclude, re.I)
    also_re = re.compile(a.also_exclude, re.I) if a.also_exclude else None

    def run(pair):
        p, s = pair
        try:
            return p, s, PROVIDERS[p](s), None
        except Exception as e:  # board missing, renamed or rate limited
            return p, s, [], str(e)[:80]

    with ThreadPoolExecutor(a.workers) as ex:
        results = list(ex.map(run, companies))

    kept, stats = [], dict(boards=len(companies), failed=0, jobs=0, seen=0, too_senior=0)
    failed = []
    for p, s, jobs, err in results:
        if err:
            stats["failed"] += 1
            failed.append(f"{p}:{s} ({err})")
        for j in jobs:
            stats["jobs"] += 1
            if not loc_re.search(j["location"]) or (xloc_re and xloc_re.search(j["location"])):
                continue
            if not inc_re.search(j["title"]) or exc_re.search(j["title"]) or (also_re and also_re.search(j["title"])):
                continue
            if a.since and j["posted"] and j["posted"] < a.since:
                continue
            if is_seen(j["url"], j["id"], urls, ids):
                stats["seen"] += 1
                continue
            yrs, snips = years_required(j["text"])
            if yrs is not None and yrs > a.max_years:
                stats["too_senior"] += 1
                continue
            j["provider"] = p
            j["min_years"] = yrs
            j["years_evidence"] = snips
            j["text"] = j["text"][:4000]
            kept.append(j)

    kept.sort(key=lambda j: j["posted"] or "", reverse=True)
    json.dump(kept, open(a.out, "w"), indent=1)
    stats["kept"] = len(kept)
    print(json.dumps(stats))
    if failed:
        print("failed boards (renamed or removed, safe to drop from the list):", ", ".join(failed[:40]))
    for j in kept:
        y = "?" if j["min_years"] is None else f"{j['min_years']}+"
        print(f"{j['posted']} | {j['company']} | {j['title']} | {j['location'][:60]} | {y} yrs | {j['url']}")


if __name__ == "__main__":
    main()
