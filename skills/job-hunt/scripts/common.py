"""Shared helpers for the job-hunt scripts. Standard library only."""

import html
import json
import os
import re
import urllib.request

UA = "Mozilla/5.0 (job-hunt-kit)"

# Titles that are almost never open to people with under ~3 years of experience.
DEFAULT_TITLE_EXCLUDE = (
    r"\b(senior|sr\.?|staff|lead|principal|manager|director|head|architect|"
    r"vp|chief|intern|internship|iii|iv|sde\s*-?\s*3|sde\s*iii|level\s*[3-9])\b"
)
DEFAULT_TITLE_INCLUDE = (
    r"(engineer|developer|sde|swe|programmer|full[\s-]?stack|front[\s-]?end|back[\s-]?end)"
)

UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)
NUM_ID_RE = re.compile(r"(?<![\d.])\d{6,}(?![\d.])")
URL_RE = re.compile(r"https?://[^\s)\]>|\"']+")

YEARS_RE = re.compile(
    r"(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*(\d{1,2})\s*\+?)?\s*(?:years?|yrs?)",
    re.I,
)


def fetch(url, data=None, headers=None, timeout=25):
    h = {"User-Agent": UA, "Accept": "application/json, text/html;q=0.9"}
    if headers:
        h.update(headers)
    body = None
    if data is not None:
        body = json.dumps(data).encode()
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def fetch_json(url, data=None, headers=None, timeout=25):
    return json.loads(fetch(url, data, headers, timeout))


def strip_html(s):
    s = html.unescape(s or "")
    s = re.sub(r"<(br|/p|/li|/div|/h\d)[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"[ \t]+", " ", s)


def years_required(text):
    """Return (min_years, snippets). min_years is the smallest lower bound found
    near an experience phrase, or None when the posting states no number."""
    found = []
    snippets = []
    for m in YEARS_RE.finditer(text or ""):
        ctx = text[max(0, m.start() - 60): m.end() + 60].replace("\n", " ")
        if not re.search(r"experience|exp\b|professional|industry|working|building|shipping|engineering", ctx, re.I):
            continue
        lo = int(m.group(1))
        if lo > 25:
            continue
        found.append(lo)
        snippets.append(" ".join(ctx.split()))
    return (min(found) if found else None), snippets[:3]


def seen_keys(seen_dir):
    """Collect every URL and job ID already recorded in earlier results files."""
    urls, ids = set(), set()
    if not seen_dir or not os.path.isdir(seen_dir):
        return urls, ids
    for root, _, files in os.walk(seen_dir):
        if any(p.startswith(".") for p in root.split(os.sep) if p):
            continue
        for f in files:
            if not f.endswith((".md", ".mdx", ".txt")):
                continue
            try:
                text = open(os.path.join(root, f), encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for u in URL_RE.findall(text):
                urls.add(normalize_url(u))
            ids.update(x.lower() for x in UUID_RE.findall(text))
            ids.update(NUM_ID_RE.findall(text))
    return urls, ids


def normalize_url(u):
    u = u.strip().rstrip(".,;")
    u = re.sub(r"[?#].*$", "", u)
    return u.rstrip("/").lower()


def is_seen(url, job_id, urls, ids):
    if normalize_url(url) in urls:
        return True
    keys = set(x.lower() for x in UUID_RE.findall(url)) | set(NUM_ID_RE.findall(url))
    if job_id:
        keys.add(str(job_id).lower())
    return bool(keys & ids)
