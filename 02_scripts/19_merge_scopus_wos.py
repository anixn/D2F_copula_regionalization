#!/usr/bin/env python3
"""Reconcile Scopus/WoS exports with the OpenAlex record set.

Drop exported CSVs into:
    03_results/prior-art/scopus/
    03_results/prior-art/wos/

The script tolerates the usual export dialects (Scopus "Cited by", WoS "UT"/"DI",
RIS-to-CSV conversions) by matching column names case-insensitively against a
list of aliases. It then reports:

    - records per source, before and after de-duplication;
    - overlap with the OpenAlex set, by DOI and by normalised title;
    - records found only in Scopus/WoS (the ones that could change the verdict).

Outputs:
    03_results/prior-art/scopus_wos_reconciliation.csv
    03_results/prior-art/scopus_wos_new_records.csv

Usage:
    python 02_scripts/19_merge_scopus_wos.py
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "03_results" / "prior-art"
SOURCES = {"scopus": BASE / "scopus", "wos": BASE / "wos"}
OPENALEX = BASE / "prior_art_records.csv"

DOI_ALIASES = ["doi", "di", "digital object identifier", "doi link"]
TITLE_ALIASES = ["title", "document title", "article title", "ti"]
YEAR_ALIASES = ["year", "publication year", "py", "published year"]
VENUE_ALIASES = ["source title", "journal", "publication name", "so", "venue"]
AUTHORS_ALIASES = ["authors", "author full names", "au", "author"]


def pick(frame: pd.DataFrame, aliases: list[str]) -> str | None:
    lookup = {str(c).strip().casefold(): c for c in frame.columns}
    for alias in aliases:
        if alias in lookup:
            return lookup[alias]
    return None


def normalise_title(value: object) -> str:
    text = str(value or "").casefold()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def normalise_doi(value: object) -> str:
    text = str(value or "").strip().casefold()
    text = re.sub(r"^https?://(dx\.)?doi\.org/", "", text)
    text = text.removeprefix("doi:")
    return text.strip(" .;")


def read_exports(folder: Path) -> pd.DataFrame:
    if not folder.exists():
        return pd.DataFrame()
    frames = []
    for path in sorted(folder.glob("*.csv")):
        try:
            raw = pd.read_csv(path, dtype=str, encoding="utf-8-sig")
        except UnicodeDecodeError:
            raw = pd.read_csv(path, dtype=str, encoding="latin-1")
        if raw.empty:
            continue
        out = pd.DataFrame(
            {
                "title": raw[pick(raw, TITLE_ALIASES)] if pick(raw, TITLE_ALIASES) else "",
                "doi": raw[pick(raw, DOI_ALIASES)] if pick(raw, DOI_ALIASES) else "",
                "year": raw[pick(raw, YEAR_ALIASES)] if pick(raw, YEAR_ALIASES) else "",
                "venue": raw[pick(raw, VENUE_ALIASES)] if pick(raw, VENUE_ALIASES) else "",
                "authors": raw[pick(raw, AUTHORS_ALIASES)] if pick(raw, AUTHORS_ALIASES) else "",
            }
        )
        out["source_file"] = path.name
        frames.append(out)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def main() -> None:
    openalex = pd.read_csv(OPENALEX, dtype=str) if OPENALEX.exists() else pd.DataFrame()
    oa_dois = {
        normalise_doi(d) for d in openalex.get("doi", pd.Series(dtype=str)).dropna()
    } - {""}
    oa_titles = {
        normalise_title(t)
        for t in openalex.get("title", pd.Series(dtype=str)).dropna()
    } - {""}

    collected = []
    for name, folder in SOURCES.items():
        frame = read_exports(folder)
        if frame.empty:
            print(f"{name}: no exports found in {folder.relative_to(ROOT)}")
            continue
        frame["database"] = name
        collected.append(frame)
        print(f"{name}: {len(frame)} exported records")

    if not collected:
        raise SystemExit(
            "Nothing to reconcile. Export Scopus/WoS results as CSV into "
            "03_results/prior-art/scopus/ and .../wos/ first."
        )

    all_records = pd.concat(collected, ignore_index=True)
    all_records["doi_norm"] = all_records["doi"].map(normalise_doi)
    all_records["title_norm"] = all_records["title"].map(normalise_title)

    before = len(all_records)
    all_records["key"] = all_records.apply(
        lambda r: f"doi:{r['doi_norm']}" if r["doi_norm"] else f"title:{r['title_norm']}",
        axis=1,
    )
    all_records = all_records.drop_duplicates("key").reset_index(drop=True)

    all_records["in_openalex"] = all_records.apply(
        lambda r: (r["doi_norm"] in oa_dois) if r["doi_norm"] else (r["title_norm"] in oa_titles),
        axis=1,
    )

    new = all_records[~all_records["in_openalex"]].copy()
    new.to_csv(BASE / "scopus_wos_new_records.csv", index=False, encoding="utf-8-sig")
    all_records.to_csv(
        BASE / "scopus_wos_reconciliation.csv", index=False, encoding="utf-8-sig"
    )

    print(f"\ncollected {before}, unique {len(all_records)}")
    print(f"already in OpenAlex: {int(all_records['in_openalex'].sum())}")
    print(f"new to review: {len(new)}")
    if not new.empty:
        print("\nNew records (first 20):")
        print(new[["year", "title"]].head(20).to_string(index=False))


if __name__ == "__main__":
    main()
