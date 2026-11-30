#!/usr/bin/env python3
"""Build a copy-paste playbook for replaying the prior-art search in Scopus and WoS.

Reads the canonical query list from 03_results/prior-art/search_log.csv and
writes:
    05_documents/scopus_wos_query_playbook.md
    03_results/prior-art/scopus_wos_queries.csv

The playbook exists because Scopus and Web of Science require institutional
single sign-on, which was unavailable when the search was first run.

Usage:
    python 02_scripts/18_build_scopus_wos_playbook.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "03_results" / "prior-art" / "search_log.csv"
OUT_MD = ROOT / "05_documents" / "scopus_wos_query_playbook.md"
OUT_CSV = ROOT / "03_results" / "prior-art" / "scopus_wos_queries.csv"

CATEGORY_TITLES = {
    "D2F": "Drought-to-flood transition (14 queries)",
    "COPULA": "Copula dependence and regionalization (8 queries)",
    "PUB": "Prediction in ungauged basins (6 queries)",
    "EWS": "Drought early warning (5 queries)",
    "VALID": "Validation and leakage (6 queries)",
    "DATA": "Data papers (3 queries)",
}

YEAR_FILTER = "PUBYEAR > 1999 AND PUBYEAR < 2027"
DOCTYPE_FILTER = '(LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re"))'
LANGUAGE_FILTER = 'LIMIT-TO(LANGUAGE,"English")'


def scopus(query: str) -> str:
    return (
        f"TITLE-ABS-KEY({query}) AND {YEAR_FILTER} "
        f"AND {DOCTYPE_FILTER} AND {LANGUAGE_FILTER}"
    )


def wos(query: str) -> str:
    return f"TS=({query}) AND PY=(2000-2026)"


def main() -> None:
    log = pd.read_csv(LOG)
    queries = (
        log.drop_duplicates("query")[["category", "query"]]
        .sort_values(["category", "query"], key=lambda s: s.map(
            {k: i for i, k in enumerate(CATEGORY_TITLES)}
        ) if s.name == "category" else s)
        .reset_index(drop=True)
    )

    rows = []
    for i, r in queries.iterrows():
        rows.append(
            {
                "n": i + 1,
                "category": r["category"],
                "query": r["query"],
                "scopus": scopus(r["query"]),
                "wos": wos(r["query"]),
            }
        )
    df = pd.DataFrame(rows)
    df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

    lines = [
        "# Scopus and Web of Science replay playbook",
        "",
        "**Purpose:** reproduce the 42-query prior-art search in the two subscription",
        "databases, so the novelty claim can rest on Scopus and WoS rather than",
        "OpenAlex alone.",
        "",
        "**Status:** Scopus (`id.elsevier.com`) and Web of Science",
        "(`access.clarivate.com`) both require institutional single sign-on. Neither",
        "was reachable without a session, so the counts in the main brief are",
        "OpenAlex counts.",
        "",
        "**Files:** this playbook, `scopus_wos_queries.csv`, and the canonical",
        "`search_log.csv`.",
        "",
        "---",
        "",
        "## 1. Before you start",
        "",
        "1. Sign in through your institute's library proxy.",
        "2. Keep the document-type and language filters identical to the ones",
        "   encoded below. Otherwise the counts are not comparable to the OpenAlex run.",
        "3. Record the date of the search. Counts drift.",
        "4. Export results as CSV with DOI, title, year, source title, and abstract.",
        "",
        "## 2. Scopus",
        "",
        "Paste each string into the **Documents** search box. The strings already",
        "carry the year, document-type, and language filters.",
        "",
        "```text",
        f"TITLE-ABS-KEY(<query>) AND {YEAR_FILTER} AND {DOCTYPE_FILTER} AND {LANGUAGE_FILTER}",
        "```",
        "",
        "Take the **document count** from the results header, then export.",
        "",
        "## 3. Web of Science",
        "",
        "Use **Advanced Search** with field tag `TS` (topic, which covers title,",
        "abstract, author keywords, and keywords plus).",
        "",
        "```text",
        "TS=(<query>) AND PY=(2000-2026)",
        "```",
        "",
        "Apply **Document Types = Article OR Review** and **Language = English**",
        "in the refine panel, then record the count.",
        "",
        "## 4. Chinese-language coverage",
        "",
        "DFAA is a large Chinese-language literature. Neither Scopus nor WoS covers",
        "it well. Add one CNKI search for each of these, and record the counts",
        "separately:",
        "",
        "- `干旱转洪涝` (drought to flood)",
        "- `旱涝急转` (drought-flood abrupt alternation)",
        "- `旱涝急转 预测` (drought-flood abrupt alternation prediction)",
        "",
        "---",
        "",
        "## 5. Query strings",
        "",
        "Every row below is one query. The Scopus and WoS columns are ready to paste.",
        "",
    ]

    for cat, title in CATEGORY_TITLES.items():
        sub = df[df.category == cat]
        if sub.empty:
            continue
        lines += [f"### {title}", "", "| # | Scopus | Web of Science |", "|---:|---|---|"]
        for _, r in sub.iterrows():
            s = r["scopus"].replace("|", "\\|")
            w = r["wos"].replace("|", "\\|")
            lines.append(f"| {r['n']} | `{s}` | `{w}` |")
        lines.append("")

    lines += [
        "---",
        "",
        "## 6. Results log",
        "",
        "Fill this in and send it back, or commit it over this file. The `OpenAlex`",
        "column is the count already recorded and is here only for comparison.",
        "",
        "| # | Query | OpenAlex | Scopus | WoS | Date | Notes |",
        "|---:|---|---:|---:|---:|---|---|",
    ]

    openalex = (
        log.drop_duplicates("query").set_index("query")["total_hits"].to_dict()
    )
    for _, r in df.iterrows():
        oa = openalex.get(r["query"])
        oa = "" if pd.isna(oa) else int(oa)
        q = str(r["query"]).replace("|", "\\|")
        lines.append(f"| {r['n']} | `{q}` | {oa} |  |  |  |  |")
    lines.append("")

    lines += [
        "---",
        "",
        "## 7. What to do with the output",
        "",
        "1. Export Scopus and WoS results as CSV.",
        "2. Put them in `03_results/prior-art/scopus/` and `03_results/prior-art/wos/`.",
        "3. Fill in section 6.",
        "4. Re-run `python 02_scripts/19_merge_scopus_wos.py` to reconcile with the",
        "   OpenAlex set and update the counts in",
        "   `05_documents/prior_art_search.md` §2.",
        "",
        "Three OpenAlex queries failed on rate limits and are worth checking first in",
        "the subscription databases: `\"HYSETS\"`, and both rankings of",
        "`\"CAMELS\" AND \"catchment attributes\"`.",
        "",
    ]

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT_MD} ({len(df)} queries)")
    print(f"Wrote {OUT_CSV}")


if __name__ == "__main__":
    main()
