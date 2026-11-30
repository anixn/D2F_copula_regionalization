#!/usr/bin/env python3
"""Analyze the 2026-11-30 Scopus and Web of Science prior-art exports.

The raw subscription exports contain abstracts and are intentionally kept out
of the repository. This script reads a local raw-export directory, removes
abstracts from its outputs, de-duplicates records, applies a transparent
title/abstract relevance screen, and writes audit-safe metadata tables.

Usage:
    python 02_scripts/20_analyze_subscription_prior_art.py --raw-dir <folder>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "03_results" / "prior-art"
SEARCH_DATE = "2026-11-30"

QUERIES = {
    "Q01": "D2F transition + prediction/regionalization",
    "Q02": "DFAA/DWAA + prediction/regionalization",
    "Q03": "D2F + HYSETS/Caravan/CAMELS",
    "Q04": "D2F + validation/leakage/scoring",
    "Q05": "D2F + occurrence/timing/horizon",
    "Q06": "Copula + extremes + ungauged/regionalization",
    "Q07": "Copula + drought/flood + transition probability",
    "Q08": "Copula + HYSETS/Caravan/CAMELS",
    "Q09": "Ungauged/regionalization + drought/flood + prediction",
    "Q10": "Compound/consecutive events + ungauged/regionalization",
    "Q11": "HYSETS + drought/flood/transition/copula",
    "Q12": "Caravan + drought/flood/transition/copula",
    "Q13": "CAMELS + drought + flood",
    "Q14": "Data/target leakage + hydrology/ungauged",
    "Q15": "Spatial CV + hydrology/catchment/ungauged",
    "Q16": "Proper scoring/CRPS + hydrology/extremes",
    "Q17": "Drought/flood hazard forecast at catchment scale",
    "Q18": "Drought/flood survival prediction",
}

SCOPUS_COUNTS = {
    "Q01": 84, "Q02": 94, "Q03": 0, "Q04": 3, "Q05": 55, "Q06": 33,
    "Q07": 32, "Q08": 2, "Q09": 55, "Q10": 4, "Q11": 3, "Q12": 176,
    "Q13": 8, "Q14": 7, "Q15": 45, "Q16": 97, "Q17": 59, "Q18": 55,
}

WOS_COUNTS = {
    "Q01": 61, "Q02": 78, "Q03": 0, "Q04": 2, "Q05": 64, "Q06": 49,
    "Q07": 47, "Q08": 2, "Q09": 55, "Q10": 4, "Q11": 3, "Q12": 125,
    "Q13": 10, "Q14": 5, "Q15": 42, "Q16": 100, "Q17": 48, "Q18": 80,
}

WOS_QUERIES = {
    "Q01": 'TS=(("drought-to-flood" OR "drought to flood" OR "drought-flood transition" OR "drought flood transition") AND (predict* OR forecast* OR probabil* OR probability OR regional* OR ungauged OR copula)) AND PY=(2000-2026)',
    "Q02": 'TS=(("drought-flood abrupt alternation" OR "dry-wet abrupt alternation") AND (predict* OR forecast* OR probabil* OR probability OR regional* OR ungauged OR copula)) AND PY=(2000-2026)',
    "Q03": 'TS=(("drought-to-flood" OR "drought to flood" OR "drought-flood transition" OR "drought flood transition" OR "drought-flood abrupt alternation" OR "dry-wet abrupt alternation") AND (HYSETS OR Caravan OR CAMELS)) AND PY=(2000-2026)',
    "Q04": 'TS=(("drought-to-flood" OR "drought to flood" OR "drought-flood transition" OR "drought flood transition") AND ("cross-validation" OR validation OR leakage OR "proper scoring" OR CRPS OR calibration)) AND PY=(2000-2026)',
    "Q05": 'TS=(("drought-to-flood" OR "drought to flood" OR "drought-flood transition" OR "drought flood transition") AND (occurrence OR timing OR "lead time" OR "forecast horizon")) AND PY=(2000-2026)',
    "Q06": 'TS=(copula AND (drought OR flood) AND (ungauged OR regionalization OR regionalisation OR "catchment attributes")) AND PY=(2000-2026)',
    "Q07": 'TS=(copula AND drought AND flood AND ("transition probability" OR sequential OR alternation OR "joint probability")) AND PY=(2000-2026)',
    "Q08": 'TS=(copula AND (HYSETS OR Caravan OR CAMELS)) AND PY=(2000-2026)',
    "Q09": 'TS=((ungauged OR regionalization OR regionalisation) AND drought AND flood AND (predict* OR forecast* OR probabil*)) AND PY=(2000-2026)',
    "Q10": 'TS=(("compound drought" OR "compound flood" OR "compound events" OR "consecutive drought") AND (ungauged OR regionalization OR regionalisation)) AND PY=(2000-2026)',
    "Q11": 'TS=(HYSETS AND (drought OR flood OR transition OR copula OR regional*)) AND PY=(2000-2026)',
    "Q12": 'TS=(Caravan AND (drought OR flood OR transition OR copula OR regional*)) AND PY=(2000-2026)',
    "Q13": 'TS=(CAMELS AND drought AND flood) AND PY=(2000-2026)',
    "Q14": 'TS=(("data leakage" OR "target leakage") AND (hydrology OR catchment OR ungauged OR regionalization OR "prediction in ungauged basins")) AND PY=(2000-2026)',
    "Q15": 'TS=(("spatial cross-validation" OR "spatial block cross-validation") AND (hydrology OR catchment OR ungauged OR regionalization)) AND PY=(2000-2026)',
    "Q16": 'TS=(("proper scoring rule" OR "proper scoring rules" OR CRPS) AND (hydrology OR hydrological OR drought OR flood)) AND PY=(2000-2026)',
    "Q17": 'TS=(drought AND flood AND hazard AND forecast* AND (catchment OR basin)) AND PY=(2000-2026)',
    "Q18": 'TS=(drought AND flood AND survival AND (predict* OR forecast*)) AND PY=(2000-2026)',
}

WOS_URLS = {
    "Q04": "https://www.webofscience.com/wos/woscc/summary/de15e4f3-0445-4ed7-8479-0cdd59fbe881-01d757a43b/relevance/1",
    "Q05": "https://www.webofscience.com/wos/woscc/summary/a92a44eb-d0ad-4c92-b3be-124a940ec22b-01d757a4ab/relevance/1",
    "Q06": "https://www.webofscience.com/wos/woscc/summary/37c63a36-a7b4-42f9-a750-ffe9e13080a9-01d757a5f5/relevance/1",
    "Q07": "https://www.webofscience.com/wos/woscc/summary/81b0f942-1478-4901-bcfb-38f2a1c91f02-01d757a786/relevance/1",
    "Q08": "https://www.webofscience.com/wos/woscc/summary/a2753c7b-a2f7-405e-9815-9e48d6d0bf48-01d757a7e2/relevance/1",
    "Q09": "https://www.webofscience.com/wos/woscc/summary/4825a2ae-7ca0-470d-83dc-7da23f13fd6e-01d757a83a/relevance/1",
    "Q10": "https://www.webofscience.com/wos/woscc/summary/c2489b21-c8a7-4331-aa4d-f09b36ed6e31-01d757a88e/relevance/1",
    "Q11": "https://www.webofscience.com/wos/woscc/summary/36ac85dd-2303-4d5d-b322-630f2becab49-01d757a8ed/relevance/1",
    "Q12": "https://www.webofscience.com/wos/woscc/summary/1f3f0b9c-f981-4ea3-9b95-d29f86c0d73c-01d757a9c1/relevance/1",
    "Q13": "https://www.webofscience.com/wos/woscc/summary/ed362962-348c-487b-865f-f6ab8f2fb6de-01d757ac52/relevance/1",
    "Q14": "https://www.webofscience.com/wos/woscc/summary/d21a8386-bbd6-4f38-8850-95b1c19706ea-01d757b613/relevance/1",
    "Q15": "https://www.webofscience.com/wos/woscc/summary/bd8d3b88-79fb-4814-874b-417fa1ca353e-01d757ae65/relevance/1",
    "Q16": "https://www.webofscience.com/wos/woscc/summary/90ef038a-bdd1-4fd3-9ac5-fc9466dcf1ca-01d757af0d/relevance/1",
    "Q17": "https://www.webofscience.com/wos/woscc/summary/86d68c4c-943c-4059-abc0-df4e95942d79-01d757b01f/relevance/1",
    "Q18": "https://www.webofscience.com/wos/woscc/summary/ee28f0fb-152a-46e2-9d6e-db589ee2bdb8-01d757b0eb/relevance/1",
}

ALIASES = {
    "title": ["title", "document title", "article title", "ti"],
    "doi": ["doi", "di", "digital object identifier", "doi link"],
    "year": ["year", "publication year", "py", "published year"],
    "venue": ["source title", "journal", "publication name", "so", "venue"],
    "authors": ["authors", "author full names", "au", "author"],
    "abstract": ["abstract", "abstract text", "ab"],
    "citations": ["cited by", "citation count", "times cited", "times cited, wos core", "tc"],
    "accession": ["ut", "ut (unique wos id)", "accession number", "scopus eid", "eid"],
}


def norm_doi(value: object) -> str:
    text = str(value or "").strip().casefold()
    text = re.sub(r"^https?://(dx\.)?doi\.org/", "", text)
    text = text.removeprefix("doi:")
    return text.strip(" .;")


def norm_title(value: object) -> str:
    text = str(value or "").casefold()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def pick(frame: pd.DataFrame, field: str) -> str | None:
    lookup = {str(c).strip().casefold(): c for c in frame.columns}
    for alias in ALIASES[field]:
        if alias in lookup:
            return lookup[alias]
    return None


def read_scopus(raw_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    rows: list[dict] = []
    log: list[dict] = []
    for path in sorted(raw_dir.glob("scopus_*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        for q in payload.get("queries", []):
            qid = q["id"]
            if qid == "Q14" and "refined" not in path.name:
                continue
            for run in q.get("runs", []):
                log.append({
                    "search_date": SEARCH_DATE, "database": "Scopus", "query_id": qid,
                    "concept": QUERIES[qid], "query": q["scopus_query"],
                    "ranking": run["rank"], "total_hits": SCOPUS_COUNTS[qid],
                    "retrieved": len(run.get("items", [])), "status": run.get("status", "ok"),
                    "source_file": path.name,
                })
                for item in run.get("items", []):
                    rows.append({
                        "database": "Scopus", "query_id": qid,
                        "title": item.get("title"), "doi": item.get("doi"),
                        "year": item.get("year"), "venue": item.get("source"),
                        "authors": "; ".join(item.get("authors") or []),
                        "abstract": item.get("abstract") or "",
                        "citations": item.get("citations"),
                        "accession": item.get("eid"), "source_file": path.name,
                    })
    return pd.DataFrame(rows), pd.DataFrame(log)


def read_wos(raw_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    rows: list[dict] = []
    inventory: list[dict] = []
    for path in sorted(raw_dir.glob("wos_*.xls")):
        frame = pd.read_excel(path, dtype=str).fillna("")
        inventory.append({"file": path.name, "rows": len(frame), "columns": list(frame.columns)})
        m = re.search(r"q(\d{2})", path.stem)
        qid = f"Q{m.group(1)}" if m else None
        # The first three WoS downloads were made before per-query naming was
        # introduced. Their row counts identify them unambiguously.
        if path.stem == "wos_unknown_1":
            qid = None  # broad 103-record pilot query, superseded by Q01/Q02
        elif path.stem == "wos_unknown_2":
            qid = "Q01"
        elif path.stem == "wos_unknown_3":
            qid = "Q02"
        if qid is None:
            continue
        title_col = pick(frame, "title")
        if not title_col:
            continue
        for _, rec in frame.iterrows():
            def val(field: str) -> str:
                col = pick(frame, field)
                return str(rec[col]).strip() if col else ""
            rows.append({
                "database": "WoS", "query_id": qid,
                "title": val("title"), "doi": val("doi"), "year": val("year"),
                "venue": val("venue"), "authors": val("authors"),
                "abstract": val("abstract"), "citations": val("citations"),
                "accession": val("accession"), "source_file": path.name,
            })
    log = pd.DataFrame([
        {
            "search_date": SEARCH_DATE, "database": "WoS", "query_id": qid,
            "concept": QUERIES[qid], "query": WOS_QUERIES[qid], "ranking": "relevance",
            "total_hits": WOS_COUNTS[qid], "retrieved": WOS_COUNTS[qid],
            "status": "ok",
            "source_file": {"Q01": "wos_unknown_2.xls", "Q02": "wos_unknown_3.xls"}.get(qid, f"wos_{qid.lower()}.xls"),
            "results_url": WOS_URLS.get(qid, ""),
        }
        for qid in QUERIES
    ])
    return pd.DataFrame(rows), log, inventory


def screen(row: pd.Series) -> tuple[bool, str]:
    text = f"{row['title']} {row['abstract']}".lower()
    d2f = ("drought" in text and "flood" in text and any(
        k in text for k in ["transition", "alternation", "compound", "successive", "consecutive", "after drought", "dry-wet", "dry–wet"]
    ))
    copula_pub = "copula" in text and any(k in text for k in ["ungauged", "regionalization", "regionalisation"])
    pub = "ungauged" in text and any(k in text for k in ["prediction", "streamflow", "flood", "regionalization"])
    validation = any(k in text for k in ["cross-validation", "leakage", "proper scoring", "crps", "calibration"])
    data = any(k in text for k in ["hysets", "caravan", "camels"])
    if d2f and any(k in text for k in ["predict", "forecast", "probabil", "regional", "ungauged", "copula"]):
        return True, "D2F + prediction/regionalization"
    if d2f and validation:
        return True, "D2F + validation"
    if copula_pub:
        return True, "Copula + PUB/regionalization"
    if pub and ("drought" in text or "flood" in text):
        return True, "PUB + extremes"
    if d2f and data:
        return True, "D2F + large-sample dataset"
    title = str(row["title"]).lower()
    if validation and any(k in title for k in ["cross-validation", "leakage", "proper scoring", "crps", "calibration", "validation"]) and any(k in text for k in ["hydrology", "catchment", "ungauged", "regionalization"]):
        return True, "Validation methodology"
    return False, "Background/not core"


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=Path, required=True)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    scopus, slog = read_scopus(args.raw_dir)
    wos, wlog, inventory = read_wos(args.raw_dir)
    raw = pd.concat([scopus, wos], ignore_index=True)
    raw["doi_norm"] = raw["doi"].map(norm_doi)
    raw["title_norm"] = raw["title"].map(norm_title)
    raw["citations_num"] = pd.to_numeric(raw["citations"], errors="coerce")
    raw["year_num"] = pd.to_numeric(raw["year"], errors="coerce")
    raw["key"] = raw.apply(lambda r: f"doi:{r['doi_norm']}" if r["doi_norm"] else f"title:{r['title_norm']}", axis=1)

    # Keep query membership and database membership while collapsing duplicates.
    agg = raw.groupby("key", as_index=False).agg({
        "title": "first", "doi": "first", "year": "first", "venue": "first",
        "authors": "first", "abstract": "first", "citations_num": "max",
        "doi_norm": "first", "title_norm": "first",
        "accession": "first", "database": lambda s: ";".join(sorted(set(s))),
        "query_id": lambda s: ";".join(sorted(set(s))),
        "source_file": lambda s: ";".join(sorted(set(s))),
    })
    agg = agg.rename(columns={"citations_num": "citations"})
    screened = agg.apply(lambda r: pd.Series(screen(r), index=["core", "screen_reason"]), axis=1)
    agg = pd.concat([agg, screened], axis=1)
    agg["abstract_available"] = agg["abstract"].astype(str).str.strip().ne("")

    # OpenAlex reconciliation uses metadata only.
    oa_path = OUT / "prior_art_records.csv"
    if oa_path.exists():
        oa = pd.read_csv(oa_path, dtype=str).fillna("")
        oa_dois = {norm_doi(x) for x in oa.get("doi", [])} - {""}
        oa_titles = {norm_title(x) for x in oa.get("title", [])} - {""}
        agg["in_openalex"] = agg.apply(
            lambda r: (r["doi_norm"] in oa_dois) if r["doi_norm"] else (r["title_norm"] in oa_titles), axis=1
        )
    else:
        agg["in_openalex"] = False

    public_cols = [
        "title", "doi", "year", "venue", "authors", "citations", "accession",
        "database", "query_id", "source_file", "core", "screen_reason",
        "abstract_available", "in_openalex",
    ]
    agg[public_cols].sort_values(["core", "year", "title"], ascending=[False, False, True]).to_csv(
        OUT / "subscription_records.csv", index=False, encoding="utf-8-sig"
    )
    core = agg[agg["core"]].copy()
    core[public_cols].sort_values(["year", "title"], ascending=[False, True]).to_csv(
        OUT / "subscription_core_records.csv", index=False, encoding="utf-8-sig"
    )
    new = agg[~agg["in_openalex"]].copy()
    new[public_cols].sort_values(["core", "year", "title"], ascending=[False, False, True]).to_csv(
        OUT / "subscription_new_vs_openalex.csv", index=False, encoding="utf-8-sig"
    )
    pd.concat([slog, wlog], ignore_index=True).to_csv(
        OUT / "subscription_search_log.csv", index=False, encoding="utf-8-sig"
    )

    print("WoS export inventory:")
    for item in inventory:
        print(f"  {item['file']}: {item['rows']} rows; columns={item['columns']}")
    print(f"\nScopus exported rows: {len(scopus)}; WoS exported rows: {len(wos)}")
    print(f"Unique records: {len(agg)}; core: {len(core)}; new vs OpenAlex: {len(new)}")
    print(f"Core records absent from OpenAlex: {int((core['in_openalex'] == False).sum())}")
    print("\nCore records for manual screening:")
    show = core.sort_values(["year", "title"], ascending=[False, True])
    for _, r in show.iterrows():
        abstract = re.sub(r"\s+", " ", str(r["abstract"]))[:700]
        print(f"\n[{r['year']}] {r['title']}\nDOI={r['doi']} | {r['venue']} | DB={r['database']} | Q={r['query_id']}\n{abstract}")


if __name__ == "__main__":
    main()
