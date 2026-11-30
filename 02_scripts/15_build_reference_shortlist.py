#!/usr/bin/env python3
"""Verify the curated prior-art shortlist with Crossref metadata.

The DOI list is the hand-screened set used in 05_documents/prior_art_search.md.
Output: 03_results/prior-art/key_references.csv
"""

from __future__ import annotations

import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "03_results" / "prior-art"
OUT.mkdir(parents=True, exist_ok=True)

DOIS = [
    # D2F phenomenon, definition, characterisation
    "10.1029/2023WR036504",          # Götte & Brunner 2024
    "10.5194/hess-29-6069-2025",     # Anderson et al. 2025 definition pitfalls
    "10.1088/1748-9326/ae6d19",      # Anderson et al. 2026 conditional probability
    "10.1002/wat2.1726",             # Barendrecht et al. 2024 global case review
    "10.1088/1748-9326/ad4b46",      # Matanó et al. 2024 global compound/consecutive
    "10.5194/hess-30-825-2026",      # Muñoz-Castro et al. 2026 model simulation
    "10.5194/hess-27-2479-2023",     # multivariate floods/droughts perspective
    "10.1016/j.jhydrol.2022.128115", # Liu et al. 2022 sequential drought-fluvial
    "10.3390/w18050635",             # Wang et al. 2026 subseasonal ADFT
    "10.1016/j.ejrh.2026.103881",    # Wang et al. 2026 cascaded DL DFAA
    "10.1016/j.scitotenv.2023.161707", # Ren et al. 2023 DFAA prediction
    "10.1007/s00382-025-07885-4",    # Tong et al. 2025 daily DFAI
    "10.59717/j.xinn-geo.2024.100113", # Chen et al. 2025 global DFAA
    "10.1016/j.jhydrol.2025.133806", # 2025 DFAA review
    "10.3389/feart.2023.1203603",    # 2023 DFAA review
    # Copula dependence and regionalisation
    "10.1029/2008WR007695",          # Samaniego et al. 2010 copula dissimilarity
    "10.1016/j.jhydrol.2015.12.029", # spatial copula extreme flood quantiles
    "10.1016/j.jhydrol.2018.10.011", # ROI/GLS copulas super regions
    "10.1016/j.jhydrol.2024.132364", # FDC regionalisation + copula
    "10.5194/hess-28-5069-2024",     # Fisher copula spatial dependence
    "10.1029/2021WR029562",          # vine copula agricultural drought
    # PUB, similarity, machine learning
    "10.1029/2019WR026065",          # Kratzert et al. 2019
    "10.5194/hess-27-139-2023",      # LSTM vs traditional PUB
    "10.1029/2021WR030437",          # comparative large-sample regionalisation
    "10.1111/j.1749-8198.2007.00039.x", # catchment classification/similarity
    "10.5194/hess-17-1783-2013",     # PUB comparative assessment part 1
    "10.5194/hess-17-2637-2013",     # PUB comparative assessment part 2
    "10.1038/s41586-024-07145-1",    # Nearing et al. 2024 global flood prediction
    # Validation and leakage
    "10.1111/ecog.02881",            # Roberts et al. 2017 spatial CV
    "10.1111/2041-210X.13650",       # Meyer & Pebesma 2021 area of applicability
    "10.3389/frsen.2025.1531097",    # Stock 2025 block size for spatial CV
    "10.1038/s41559-023-02162-1",    # Stock et al. 2023 data leakage
    "10.1198/016214506000001437",    # Gneiting & Raftery 2007 proper scoring
    "10.5194/hess-11-1267-2007",     # Laio & Tamea 2007 verification tools
    "10.1038/s41467-020-18321-y",    # Ploton et al. 2020 spatial validation
    "10.1002/hyp.6825",              # Schaefli & Gupta 2007
    "10.1016/j.jhydrol.2009.08.003", # Gupta et al. 2009 KGE decomposition
    "10.1080/02626667.2013.803183",  # Hrachowitz et al. 2013 PUB review
    "10.1002/wat2.1520",             # challenges in modelling/predicting floods/droughts
    # Data
    "10.1038/s41597-020-00583-2",    # HYSETS
    "10.1038/s41597-023-01975-w",    # Caravan
    "10.5194/hess-21-5293-2017",     # CAMELS
]


def load_cache() -> dict[str, dict]:
    """Re-use rows that already resolved, so re-runs converge instead of resetting."""
    path = OUT / "key_references.csv"
    if not path.exists():
        return {}
    try:
        old = pd.read_csv(path)
    except Exception:
        return {}
    if "status" not in old.columns or "doi" not in old.columns:
        return {}
    return {
        str(r["doi"]).lower(): r.to_dict()
        for _, r in old.iterrows()
        if r.get("status") == "ok"
    }


def main() -> None:
    cache = load_cache()
    rows = []
    for doi in DOIS:
        if doi.lower() in cache:
            rows.append(cache[doi.lower()])
            continue
        try:
            r = None
            for attempt in range(4):
                r = requests.get(
                    f"https://api.crossref.org/works/{doi}",
                    params={"mailto": "research@example.org"},
                    timeout=45,
                )
                if r.status_code == 200:
                    break
                if r.status_code == 429:
                    time.sleep(5 * (attempt + 1))
                    continue
                break
            if r is None or r.status_code != 200:
                rows.append({"doi": doi, "status": f"HTTP {r.status_code if r else 'none'}"})
                continue
            m = r.json()["message"]
            authors = []
            for a in m.get("author", [])[:5]:
                nm = " ".join(x for x in [a.get("given"), a.get("family")] if x)
                if nm:
                    authors.append(nm)
            if len(m.get("author", [])) > 5:
                authors.append("et al.")
            rows.append(
                {
                    "doi": doi,
                    "status": "ok",
                    "title": (m.get("title") or [""])[0],
                    "year": (m.get("issued", {}).get("date-parts") or [[None]])[0][0],
                    "venue": (m.get("container-title") or [""])[0],
                    "authors": "; ".join(authors),
                    "type": m.get("type"),
                    "crossref_cited_by": m.get("is-referenced-by-count"),
                    "url": m.get("URL"),
                }
            )
        except Exception as exc:
            rows.append({"doi": doi, "status": f"error: {exc}"})
        time.sleep(1.0)

    df = pd.DataFrame(rows)
    df = df.reindex(columns=["doi", "status", "title", "year", "venue", "authors", "type", "crossref_cited_by", "url"])
    df.to_csv(OUT / "key_references.csv", index=False, encoding="utf-8-sig")
    print(df[["doi", "status", "year", "title"]].to_string(index=False))
    print(f"\n{int((df.status == 'ok').sum())}/{len(df)} resolved")


if __name__ == "__main__":
    main()
