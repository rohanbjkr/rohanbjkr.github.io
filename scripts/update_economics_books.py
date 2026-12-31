#!/usr/bin/env python3
"""
Automatically discovers newly available, legally open-access economics,
econometrics, finance, statistics, and mathematical economics books and
free PDF lecture notes, and writes them to _data/economics_books_new.yml.

Sources (all free, no API keys required):
  1. Open Textbook Library JSON API (open.umn.edu)
  2. arXiv API (econ.EM, econ.TH, econ.GN, q-fin.GN, stat.ME) — textbooks,
     lecture notes, primers, and introductions only
  3. Crossref REST API — type:book works with Creative Commons licenses

Only legitimate open-access URLs are kept, every link is checked for HTTP
reachability, and items already present in _data/economics_books.yml are skipped.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML is required. Install with: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

REPO_ROOT = Path(__file__).resolve().parent.parent
CURATED_PATH = REPO_ROOT / "_data" / "economics_books.yml"
NEW_DATA_PATH = REPO_ROOT / "_data" / "economics_books_new.yml"

USER_AGENT = "rohanbjkr-econ-books-updater/1.0 (+https://rohanbjkr.github.io/economics-books/)"
TODAY = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
CURRENT_YEAR = dt.datetime.now(dt.timezone.utc).year
MAX_ITEMS = 45

EXCLUDE_TERMS = (
    "erratum",
    "errata",
    "corrigendum",
    "retraction",
    "editorial",
    "foreword",
    "preface",
    "proceedings of",
    "abstracts",
    "reinforcement learning",
    "offline rl",
    "retrieval augmented",
    "large language model",
    "neural network architecture",
    "emarketing",
    "marketing in a digital",
    "business communication",
    "human resource",
    "management principles",
    "world history",
    "psychology",
    "sociology",
    "nursing",
    "chemistry",
    "biology",
    "anatomy",
    "physics for",
    "accounting principles",
    "financial accounting",
    "bookkeeping",
)

ECON_RELEVANCE_TERMS = (
    "econom",
    "econometr",
    "macro",
    "micro",
    "monetary",
    "inflation",
    "central bank",
    "finance",
    "asset pricing",
    "derivative",
    "portfolio",
    "corporate finance",
    "trade",
    "gravity model",
    "exchange rate",
    "causal inference",
    "instrumental variable",
    "panel data",
    "time series",
    "forecasting",
    "regression",
    "difference-in-differences",
    "regression discontinuity",
    "game theory",
    "optimization",
    "probability",
    "statistics",
    "statistical",
    "bayesian",
    "stochastic",
    "dynamic programming",
    "linear algebra",
    "double/debiased",
    "structural estimation",
    "demand estimation",
    "welfare",
    "equilibrium",
    "fiscal",
    "managerial",
)

CATEGORY_RULES = [
    ("econometrics", "Panel Econometrics", ("panel data", "fixed effect", "random effect", "dynamic panel", "longitudinal")),
    ("econometrics", "Time Series Econometrics", ("time series", "arima", "var ", "garch", "forecasting", "unit root", "cointegration", "kalman")),
    ("econometrics", "Microeconometrics", ("causal inference", "instrumental variable", "difference-in-differences", "did ", "regression discontinuity", "double/debiased", "treatment effect", "propensity", "microeconometr", "DAG", "directed acyclic")),
    ("econometrics", "Core Econometrics", ("econometr", "ols", "gmm", "maximum likelihood", "regression model", "structural estimation")),
    ("monetary-economics", "Monetary Policy", ("monetary", "central bank", "inflation", "interest rate", "money and banking", "new keynesian", "liquidity trap", "phillips curve")),
    ("international-economics", "International Trade & Finance", ("international trade", "international econom", "gravity model", "exchange rate", "balance of payments", "open economy", "tariff", "sovereign default", "globalization")),
    ("financial-economics", "Finance & Markets", ("asset pricing", "corporate finance", "financial econom", "quantitative methods in finance", "portfolio", "derivative", "black-scholes", "options", "fixed income", "bond", "valuation", "capm", "stochastic discount")),
    ("managerial-economics", "Managerial & Strategy", ("managerial econom", "pricing strategy", "business strategy", "industrial organization", "firm strategy", "oligopoly")),
    ("mathematical-economics", "Math for Economics", ("convex optimization", "dynamic optimization", "mathematical econom", "real analysis", "topology", "linear algebra", "calculus", "optimal control", "fixed point")),
    ("macroeconomics", "Macroeconomics", ("macroeconom", "economic growth", "business cycle", "fiscal policy", "gdp", "solow", "ramsey", "hank", "aggregate demand", "unemployment")),
    ("microeconomics", "Microeconomics", ("microeconom", "consumer theory", "producer theory", "game theory", "auction", "mechanism design", "contract theory", "market design", "general equilibrium", "welfare econom")),
    ("statistics", "Statistics & Probability", ("statistic", "probability", "bayesian", "bootstrap", "inference", "random variable", "conformal")),
]


TITLE_ECON_TERMS = (
    "econom",
    "econometr",
    "macro",
    "micro",
    "monetary",
    "inflation",
    "central bank",
    "finance",
    "financial",
    "asset pricing",
    "derivative",
    "portfolio",
    "international trade",
    "gravity model",
    "exchange rate",
    "causal inference",
    "instrumental variable",
    "panel data",
    "time series",
    "forecast",
    "regression",
    "difference-in-differences",
    "discontinuity",
    "game theory",
    "optimization",
    "probability",
    "statistic",
    "bayesian",
    "stochastic",
    "dynamic programming",
    "linear algebra",
    "debiased machine learning",
    "optimal transport",
    "dutch disease",
)

PAPER_EXCLUDE_TERMS = (
    "evidence from",
    "examining ",
    "case of ",
    "empirical analysis of",
    "impact student outcomes",
    "lower bound for",
    "legal aspects of",
    "good corporation, bad corporation",
    "corporate social responsibility",
    "ap® courses",
)


def norm_title(s: str) -> str:
    s = (s or "").lower()
    # Strip trailing edition tags so "OpenIntro Statistics (4th ed.)" matches "OpenIntro Statistics"
    s = re.sub(r"\([^)]*(?:ed\.?|edition|revised|islr|stat 110|on this site|book & slides)[^)]*\)", " ", s)
    s = re.sub(r"\b\d+(?:st|nd|rd|th)\s+ed(?:ition|\.)?\b", " ", s)
    s = re.sub(r"\b\d+e\b", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def clean_text(s: str, max_len: int = 260) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"\bSubtitle:\s*", " — ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) > max_len:
        s = s[: max_len - 1].rsplit(" ", 1)[0] + "…"
    return s


def classify(title: str, summary: str, default_cat: str = "microeconomics") -> tuple[str, str, str]:
    title_blob = f" {title} ".lower()
    full_blob = f" {title} {summary} ".lower()
    cat, subtopic = default_cat, "Open Access"

    matched = False
    for c, sub, kws in CATEGORY_RULES:
        if any(k.lower() in title_blob for k in kws):
            cat, subtopic = c, sub
            matched = True
            break

    if not matched:
        for c, sub, kws in CATEGORY_RULES:
            if any(k.lower() in full_blob for k in kws):
                cat, subtopic = c, sub
                break

    if any(k in title_blob for k in ("beginner", "principles of", "introductory", "for beginners", "gentle introduction")):
        level = "Beginner"
    elif any(k in full_blob for k in ("phd", "doctoral", "advanced", "research monograph", "asymptotic", "measure-theoretic", "debiased machine learning", "weak-instrument", "optimal transport")):
        level = "PhD / Research"
    elif any(k in full_blob for k in ("graduate", "master", "lecture notes", "theory of", "econometric analysis", "bayesian", "dynamic programming", "quantitative methods")):
        level = "Graduate"
    else:
        level = "Undergraduate"

    return cat, subtopic, level


def http_get(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json,application/xml,text/html,*/*",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def url_is_reachable(url: str, timeout: int = 8) -> bool:
    if not url or not url.startswith(("https://", "http://")):
        return False
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(
                url,
                method=method,
                headers={"User-Agent": "Mozilla/5.0 (compatible; LinkChecker/1.0)"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if 200 <= resp.status < 400:
                    return True
        except urllib.error.HTTPError as e:
            if e.code in (405, 403) and method == "HEAD":
                continue
            if e.code in (404, 410):
                return False
        except Exception:
            if method == "HEAD":
                continue
            return False
    return False


def upgrade_https(url: str) -> str:
    if url.startswith("http://arxiv.org/"):
        return url.replace("http://arxiv.org/", "https://arxiv.org/", 1)
    return url


def is_excluded(title: str, summary: str, require_title_match: bool = False) -> bool:
    tblob = title.lower()
    blob = f"{title} {summary}".lower()
    if any(t in blob for t in EXCLUDE_TERMS):
        return True
    if any(t in tblob for t in PAPER_EXCLUDE_TERMS):
        return True
    if require_title_match and not any(t in tblob for t in TITLE_ECON_TERMS):
        return True
    if not any(t in blob for t in ECON_RELEVANCE_TERMS):
        return True
    return False


def fetch_open_textbook_library() -> list[dict]:
    items: list[dict] = []
    queries = [
        ("economics", "microeconomics"),
        ("microeconomics", "microeconomics"),
        ("macroeconomics", "macroeconomics"),
        ("econometrics", "econometrics"),
        ("statistics", "statistics"),
        ("finance", "financial-economics"),
        ("managerial economics", "managerial-economics"),
        ("international trade", "international-economics"),
    ]
    seen_ids: set[str] = set()
    for q, fallback_cat in queries:
        try:
            url = "https://open.umn.edu/opentextbooks/textbooks.json?" + urllib.parse.urlencode({"q": q})
            data = json.loads(http_get(url))
        except Exception as e:
            print(f"[WARN] OTL query '{q}' failed: {e}")
            continue

        for b in data.get("data", []):
            bid = str(b.get("id") or b.get("url") or "")
            if not bid or bid in seen_ids:
                continue
            seen_ids.add(bid)

            title = clean_text(b.get("title") or "", 160)
            summary = clean_text(b.get("description") or "", 260)
            year = b.get("copyright_year")
            if not title or (isinstance(year, int) and year < 2012):
                continue
            if is_excluded(title, summary, require_title_match=True):
                continue

            contributors = b.get("contributors") or []
            authors = ", ".join(
                f"{c.get('first_name', '')} {c.get('last_name', '')}".strip()
                for c in contributors[:4]
                if isinstance(c, dict)
            ) or "Open Textbook Library"

            formats = b.get("formats") or []
            direct_pdf = ""
            online_url = b.get("url") or ""
            for fmt in formats:
                furl = (fmt.get("url") or "").strip()
                if not furl:
                    continue
                if "amazon.com" in furl or "lulu.com" in furl or "barnesandnoble" in furl:
                    continue
                if furl.lower().endswith(".pdf") and not direct_pdf:
                    direct_pdf = furl
                elif not online_url:
                    online_url = furl

            target_url = direct_pdf or online_url
            if not target_url:
                continue

            cat, subtopic, level = classify(title, summary, fallback_cat)
            items.append({
                "title": title,
                "authors": authors,
                "category": cat,
                "subtopic": subtopic,
                "level": level,
                "source": "Open Textbook Library",
                "institution": "Open Textbook Library",
                "year": int(year) if isinstance(year, int) else None,
                "date_added": TODAY,
                "description": summary or f"Peer-reviewed open-access textbook in {subtopic.lower()}.",
                "url": upgrade_https(target_url),
                "page_url": upgrade_https(b.get("url") or target_url),
                "is_pdf": bool(direct_pdf),
            })
    return items


def fetch_arxiv_guides() -> list[dict]:
    items: list[dict] = []
    search = (
        '(cat:econ.EM OR cat:econ.TH OR cat:econ.GN OR cat:q-fin.GN) '
        'AND (ti:"lecture notes" OR ti:"textbook" OR ti:"primer" OR ti:"gentle introduction" '
        'OR ti:"practical guide" OR ti:"guide to" OR ti:"introduction to" OR ti:"for beginners")'
    )
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({
        "search_query": search,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "max_results": "25",
    })
    try:
        xml_str = http_get(url, timeout=20)
        root = ET.fromstring(xml_str)
    except Exception as e:
        print(f"[WARN] arXiv query failed: {e}")
        return items

    ns = {"a": "http://www.w3.org/2005/Atom"}
    for entry in root.findall("a:entry", ns):
        raw_title = entry.findtext("a:title", "", ns)
        raw_summary = entry.findtext("a:summary", "", ns)
        pub = (entry.findtext("a:published", "", ns) or "")[:10]
        abs_url = upgrade_https((entry.findtext("a:id", "", ns) or "").strip())
        if not abs_url:
            continue
        title = clean_text(raw_title, 160)
        summary = clean_text(raw_summary, 250)
        if not title or is_excluded(title, summary, require_title_match=True):
            continue

        year = int(pub[:4]) if re.match(r"^\d{4}", pub) else CURRENT_YEAR
        if year < CURRENT_YEAR - 3:
            continue

        author_names = [a.findtext("a:name", "", ns).strip() for a in entry.findall("a:author", ns)]
        authors = ", ".join(n for n in author_names[:4] if n)
        if len(author_names) > 4:
            authors += " et al."

        pdf_url = abs_url.replace("/abs/", "/pdf/")
        cat, subtopic, level = classify(title, summary, "econometrics")
        items.append({
            "title": title,
            "authors": authors or "arXiv Author",
            "category": cat,
            "subtopic": subtopic,
            "level": level,
            "source": "arXiv Open PDF",
            "institution": "arXiv.org",
            "year": year,
            "date_added": TODAY,
            "published_date": pub,
            "description": summary,
            "url": pdf_url,
            "page_url": abs_url,
            "is_pdf": True,
        })
    return items


def fetch_crossref_oa_books() -> list[dict]:
    items: list[dict] = []
    from_date = f"{CURRENT_YEAR - 3}-01-01"
    for query, fallback_cat in (
        ("economics", "macroeconomics"),
        ("econometrics", "econometrics"),
        ("monetary economics", "monetary-economics"),
        ("financial economics", "financial-economics"),
    ):
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode({
            "query": query,
            "filter": f"type:book,from-pub-date:{from_date}",
            "rows": "12",
            "sort": "published",
            "order": "desc",
        })
        try:
            data = json.loads(http_get(url, timeout=15))
        except Exception as e:
            print(f"[WARN] Crossref query '{query}' failed: {e}")
            continue

        for it in data.get("message", {}).get("items", []):
            licenses = it.get("license") or []
            oa_lic = [l.get("URL", "") for l in licenses if "creativecommons.org" in (l.get("URL") or "").lower()]
            if not oa_lic:
                continue  # Strictly keep verified Creative Commons OA books

            title = clean_text((it.get("title") or [""])[0], 160)
            if not title or is_excluded(title, query, require_title_match=True):
                continue

            date_parts = (it.get("published") or {}).get("date-parts") or [[None]]
            year = date_parts[0][0] if date_parts and date_parts[0] else None
            authors = ", ".join(
                f"{a.get('given', '')} {a.get('family', '')}".strip()
                for a in (it.get("author") or [])[:4]
            ) or "Edited Volume"
            publisher = clean_text(it.get("publisher") or "Open Access Publisher", 80)
            target_url = (it.get("URL") or "").strip()
            if not target_url:
                continue

            cat, subtopic, level = classify(title, f"{query} {publisher}", fallback_cat)
            items.append({
                "title": title,
                "authors": authors,
                "category": cat,
                "subtopic": subtopic,
                "level": level,
                "source": "Crossref Open Access",
                "institution": publisher,
                "year": int(year) if isinstance(year, int) else None,
                "date_added": TODAY,
                "description": f"Open-access book published by {publisher} (Creative Commons license).",
                "url": target_url,
                "page_url": target_url,
                "is_pdf": False,
            })
    return items


def load_curated_keys() -> tuple[set[str], set[str]]:
    titles: set[str] = set()
    urls: set[str] = set()
    if not CURATED_PATH.exists():
        return titles, urls
    data = yaml.safe_load(CURATED_PATH.read_text(encoding="utf-8")) or {}
    for cat in data.get("categories", []):
        for it in cat.get("items", []):
            titles.add(norm_title(it.get("title", "")))
            for lk in it.get("links", []) or []:
                urls.add((lk.get("url") or "").rstrip("/").lower())
    return titles, urls


def load_existing_new() -> list[dict]:
    if not NEW_DATA_PATH.exists():
        return []
    data = yaml.safe_load(NEW_DATA_PATH.read_text(encoding="utf-8")) or {}
    items = data.get("items") or []
    return [it for it in items if isinstance(it, dict) and it.get("title") and it.get("url")]


def main() -> int:
    curated_titles, curated_urls = load_curated_keys()
    existing_items = load_existing_new()

    kept: list[dict] = []
    seen_titles = set(curated_titles)
    seen_urls = set(curated_urls)

    # Retain existing auto-discovered items (keeping original date_added)
    for it in existing_items:
        nt = norm_title(it["title"])
        nu = it["url"].rstrip("/").lower()
        if nt in seen_titles or nu in seen_urls:
            continue
        seen_titles.add(nt)
        seen_urls.add(nu)
        kept.append(it)

    candidates: list[dict] = []
    candidates.extend(fetch_arxiv_guides())
    candidates.extend(fetch_open_textbook_library())
    candidates.extend(fetch_crossref_oa_books())

    added_count = 0
    for c in candidates:
        nt = norm_title(c["title"])
        nu = c["url"].rstrip("/").lower()
        if not nt or nt in seen_titles or nu in seen_urls:
            continue
        # Only verify URLs for brand-new items to stay fast and polite
        if not url_is_reachable(c["url"]):
            print(f"[SKIP] Unreachable URL: {c['url']} ({c['title']})")
            continue
        seen_titles.add(nt)
        seen_urls.add(nu)
        kept.append(c)
        added_count += 1
        print(f"[NEW] {c['source']} | {c['category']} | {c['title']}")

    # Sort newest first: date_added desc, then year desc, then title asc
    kept.sort(
        key=lambda x: (
            x.get("date_added") or "",
            x.get("published_date") or f"{x.get('year') or 0}-01-01",
            x.get("title") or "",
        ),
        reverse=True,
    )
    kept = kept[:MAX_ITEMS]

    old_items_yaml = yaml.safe_dump(existing_items, sort_keys=True, allow_unicode=True)
    new_items_yaml = yaml.safe_dump(kept, sort_keys=True, allow_unicode=True)

    # Preserve last_updated if nothing changed so we don't make empty daily commits
    prev_updated = TODAY
    if NEW_DATA_PATH.exists():
        prev_data = yaml.safe_load(NEW_DATA_PATH.read_text(encoding="utf-8")) or {}
        if old_items_yaml == new_items_yaml and prev_data.get("last_updated"):
            prev_updated = prev_data["last_updated"]

    payload = {
        "last_updated": TODAY if added_count > 0 or not NEW_DATA_PATH.exists() else prev_updated,
        "new_window_days": 60,
        "sources": [
            "Open Textbook Library (open.umn.edu)",
            "arXiv Economics & Quantitative Finance (econ.*, q-fin.GN)",
            "Crossref Creative Commons Open-Access Books",
        ],
        "items": kept,
    }

    NEW_DATA_PATH.write_text(
        yaml.safe_dump(payload, sort_keys=False, allow_unicode=True, width=120),
        encoding="utf-8",
    )
    print(f"Done. Total tracked new OA items: {len(kept)} (newly added this run: {added_count}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
