#!/usr/bin/env python3
"""
Prior-art search for the drought-to-flood (D2F) regionalization project.

Scopus and Web of Science are subscription products and were login-gated from
this environment. This script therefore uses OpenAlex, an open scholarly index,
with a documented query log so the same strings can be replayed in Scopus/WoS.
Crossref is used only to verify DOI metadata for the curated shortlist.

Outputs
-------
03_results/prior-art/search_log.csv
03_results/prior-art/prior_art_records.csv
03_results/prior-art/prior_art_core.csv
03_results/prior-art/prior_art_by_year.csv

Usage
-----
python 02_scripts/14_prior_art_search.py
"""

from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "03_results" / "prior-art"
RAW = OUT / "raw"
OUT.mkdir(parents=True, exist_ok=True)
RAW.mkdir(parents=True, exist_ok=True)

MAILTO = "research@example.org"
BASE = "https://api.openalex.org/works"
HEADERS = {"User-Agent": f"prior-art-search/1.0 (mailto:{MAILTO})"}

# Query set. Each query is replayed as a title+abstract phrase/boolean search.
QUERIES = [
    # --- D2F phenomenon and event definition -------------------------------
    ("D2F", '"drought to flood"'),
    ("D2F", '"drought-to-flood"'),
    ("D2F", '"drought flood transition"'),
    ("D2F", '"drought-flood transition"'),
    ("D2F", '"drought-flood abrupt alternation"'),
    ("D2F", '"drought flood abrupt alternation"'),
    ("D2F", '"dry-wet transition"'),
    ("D2F", '"dry-wet abrupt alternation"'),
    ("D2F", '"flood after drought"'),
    ("D2F", '"drought to flood transition"'),
    ("D2F", '"successive drought" AND "flood"'),
    ("D2F", '"consecutive drought" AND "flood"'),
    ("D2F", '"compound drought" AND "flood"'),
    ("D2F", '"drought" AND "flood" AND "transition probability"'),
    # --- Copula dependence and regionalization -----------------------------
    ("COPULA", '"copula" AND "drought" AND "flood"'),
    ("COPULA", '"copula" AND "streamflow" AND "drought"'),
    ("COPULA", '"copula" AND "ungauged"'),
    ("COPULA", '"copula" AND "regionalization"'),
    ("COPULA", '"copula-based" AND "regionalization"'),
    ("COPULA", '"copula" AND "parameter regionalization"'),
    ("COPULA", '"copula" AND "joint probability" AND "drought"'),
    ("COPULA", '"copula" AND "bivariate" AND "flood"'),
    # --- PUB, ungauged prediction, and machine learning --------------------
    ("PUB", '"prediction in ungauged basins"'),
    ("PUB", '"ungauged" AND "machine learning" AND "streamflow"'),
    ("PUB", '"ungauged" AND "probabilistic" AND "flood"'),
    ("PUB", '"regionalization" AND "catchment attributes"'),
    ("PUB", '"hydrological similarity" AND "ungauged"'),
    ("PUB", '"donor basin" AND "ungauged"'),
    # --- Drought early warning and operational proxies ---------------------
    ("EWS", '"drought early warning"'),
    ("EWS", '"drought forecasting" AND "machine learning"'),
    ("EWS", '"drought indicator" AND "streamflow"'),
    ("EWS", '"SPI" AND "SPEI" AND "streamflow drought"'),
    ("EWS", '"soil moisture" AND "drought" AND "early warning"'),
    # --- Validation, transferability, and leakage --------------------------
    ("VALID", '"spatial cross-validation" AND "hydrology"'),
    ("VALID", '"leave-one-out" AND "ungauged" AND "catchment"'),
    ("VALID", '"model transferability" AND "catchment"'),
    ("VALID", '"data leakage" AND "hydrology"'),
    ("VALID", '"proper scoring rule" AND "hydrology"'),
    ("VALID", '"CRPS" AND "hydrological ensemble"'),
    # --- Datasets used by the project --------------------------------------
    ("DATA", '"Caravan" AND "catchment" AND "streamflow"'),
    ("DATA", '"HYSETS"'),
    ("DATA", '"CAMELS" AND "catchment attributes"'),
]


def openalex_search(query: str, per_page: int, sort: str | None = None) -> dict:
    params = {
        "filter": f'title_and_abstract.search:{query},from_publication_date:2000-01-01',
        "per-page": per_page,
        "mailto": MAILTO,
        "select": ",".join(
            [
                "id",
                "doi",
                "title",
                "publication_year",
                "publication_date",
                "primary_location",
                "authorships",
                "cited_by_count",
                "type",
                "abstract_inverted_index",
                "concepts",
                "keywords",
                "open_access",
                "referenced_works_count",
            ]
        ),
    }
    if sort:
        params["sort"] = sort
    for attempt in range(6):
        try:
            r = requests.get(BASE, params=params, headers=HEADERS, timeout=60)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(min(30, 5 * (2 ** attempt)))
                continue
            r.raise_for_status()
        except requests.RequestException:
            if attempt == 5:
                raise
            time.sleep(min(30, 5 * (2 ** attempt)))
    raise RuntimeError(f"OpenAlex failed for query: {query}")


def reconstruct_abstract(inv: dict | None) -> str:
    if not inv:
        return ""
    positions: list[tuple[int, str]] = []
    for word, idxs in inv.items():
        for i in idxs:
            positions.append((i, word))
    positions.sort()
    return " ".join(w for _, w in positions)


def first_authors(authorships: list | None, n: int = 4) -> str:
    if not authorships:
        return ""
    names = []
    for a in authorships[:n]:
        name = (a.get("author") or {}).get("display_name")
        if name:
            names.append(name)
    if len(authorships) > n:
        names.append("et al.")
    return "; ".join(names)


def flatten(record: dict, query: str, category: str) -> dict:
    loc = record.get("primary_location") or {}
    source = loc.get("source") or {}
    oa = record.get("open_access") or {}
    concepts = record.get("concepts") or []
    keywords = record.get("keywords") or []
    return {
        "openalex_id": record.get("id", "").rsplit("/", 1)[-1],
        "doi": (record.get("doi") or "").replace("https://doi.org/", ""),
        "title": re.sub(r"\s+", " ", record.get("title") or "").strip(),
        "year": record.get("publication_year"),
        "date": record.get("publication_date"),
        "venue": source.get("display_name") or "",
        "publisher": source.get("host_organization_name") or "",
        "type": record.get("type") or "",
        "cited_by_count": record.get("cited_by_count") or 0,
        "authors": first_authors(record.get("authorships")),
        "abstract": reconstruct_abstract(record.get("abstract_inverted_index")),
        "concepts": "; ".join(c.get("display_name", "") for c in concepts[:6]),
        "keywords": "; ".join(k.get("display_name", "") for k in keywords[:8]),
        "is_oa": oa.get("is_oa"),
        "oa_url": oa.get("oa_url") or "",
        "landing_url": loc.get("landing_page_url") or "",
        "referenced_works_count": record.get("referenced_works_count") or 0,
        "query": query,
        "category": category,
    }


def main() -> None:
    rows: list[dict] = []
    log: list[dict] = []
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")

    for category, query in QUERIES:
        # Relevance-ranked top 200 plus citation-ranked top 100. The second
        # pass protects against missing seminal papers that relevance ranking
        # pushes below the cut.
        for sort, per_page, label in [
            (None, 200, "relevance"),
            ("cited_by_count:desc", 100, "citations"),
        ]:
            fname = re.sub(r"[^A-Za-z0-9]+", "_", query).strip("_")[:80]
            cache = RAW / f"{category}_{fname}_{label}.json"
            try:
                if cache.exists():
                    payload = json.loads(cache.read_text(encoding="utf-8"))
                else:
                    payload = openalex_search(query, per_page=per_page, sort=sort)
                    cache.write_text(
                        json.dumps(payload, ensure_ascii=False), encoding="utf-8"
                    )
                for rec in payload.get("results", []):
                    rows.append(flatten(rec, query, category))
                log.append(
                    {
                        "timestamp_utc": stamp,
                        "database": "OpenAlex",
                        "category": category,
                        "query": query,
                        "sort": label,
                        "total_hits": (payload.get("meta") or {}).get("count"),
                        "retrieved": len(payload.get("results", [])),
                        "status": "ok",
                    }
                )
            except Exception as exc:  # keep the rest of the search running
                log.append(
                    {
                        "timestamp_utc": stamp,
                        "database": "OpenAlex",
                        "category": category,
                        "query": query,
                        "sort": label,
                        "total_hits": None,
                        "retrieved": 0,
                        "status": f"error: {exc}",
                    }
                )
                print(f"WARNING: {query} ({label}) failed: {exc}")
            time.sleep(0.4)

    raw = pd.DataFrame(rows)
    log_df = pd.DataFrame(log)

    # Deduplicate, keeping the union of query tags.
    agg = (
        raw.groupby("openalex_id", dropna=False)
        .agg(
            {
                "doi": "first",
                "title": "first",
                "year": "first",
                "date": "first",
                "venue": "first",
                "publisher": "first",
                "type": "first",
                "cited_by_count": "max",
                "authors": "first",
                "abstract": "first",
                "concepts": "first",
                "keywords": "first",
                "is_oa": "first",
                "oa_url": "first",
                "landing_url": "first",
                "referenced_works_count": "max",
                "query": lambda s: " | ".join(sorted(set(s))),
                "category": lambda s: ";".join(sorted(set(s))),
            }
        )
        .reset_index()
    )

    # Core relevance screen: the record must be about at least one of the
    # three literatures that define the project.
    def is_core(row: pd.Series) -> bool:
        text = f"{row['title']} {row['abstract']}".lower()
        d2f = (
            ("drought" in text)
            and ("flood" in text)
            and any(
                k in text
                for k in [
                    "transition",
                    "alternation",
                    "compound",
                    "successive",
                    "consecutive",
                    "after drought",
                    "dry-wet",
                ]
            )
        )
        copula_pub = ("copula" in text) and any(
            k in text for k in ["ungauged", "regionalization", "regionalisation"]
        )
        pub = ("ungauged" in text) and any(
            k in text for k in ["prediction", "streamflow", "flood", "regionalization"]
        )
        ews = ("drought" in text) and any(
            k in text for k in ["early warning", "forecast", "prediction"]
        )
        return bool(d2f or copula_pub or pub or ews)

    agg["core"] = agg.apply(is_core, axis=1)
    core = agg[agg["core"]].copy()
    core = core.sort_values(["year", "cited_by_count"], ascending=[False, False])

    log_df.to_csv(OUT / "search_log.csv", index=False, encoding="utf-8-sig")
    agg.to_csv(OUT / "prior_art_records.csv", index=False, encoding="utf-8-sig")
    core.to_csv(OUT / "prior_art_core.csv", index=False, encoding="utf-8-sig")

    by_year = (
        core.groupby("year")
        .size()
        .reset_index(name="records")
        .sort_values("year")
    )
    by_year.to_csv(OUT / "prior_art_by_year.csv", index=False, encoding="utf-8-sig")

    print(f"Queries: {len(QUERIES)}; retrievals: {len(log_df)}")
    print(f"Records before dedupe: {len(raw)}; unique: {len(agg)}; core: {len(core)}")
    print(f"Year range in core: {core['year'].min()}-{core['year'].max()}")
    print("\nCore records by category:")
    print(core["category"].str.split(";").explode().value_counts().to_string())
    print("\nTop 25 core records by citations:")
    cols = ["year", "cited_by_count", "title", "venue", "doi"]
    print(core.sort_values("cited_by_count", ascending=False)[cols].head(25).to_string(index=False))


if __name__ == "__main__":
    main()
