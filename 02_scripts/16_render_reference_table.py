#!/usr/bin/env python3
"""Render the curated prior-art reference table into the prior-art brief.

Reads 03_results/prior-art/key_references.csv, groups records by theme, and
replaces the <!-- REFERENCE_TABLE --> marker in 05_documents/prior_art_search.md.

Usage:
    python 02_scripts/16_render_reference_table.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "03_results" / "prior-art" / "key_references.csv"
DOC = ROOT / "05_documents" / "prior_art_search.md"
OUT = ROOT / "03_results" / "prior-art" / "reference_table.md"

THEMES = {
    "D2F definition, occurrence, and drivers": [
        "10.1029/2023WR036504",
        "10.5194/hess-29-6069-2025",
        "10.1088/1748-9326/ae6d19",
        "10.1002/wat2.1726",
        "10.1088/1748-9326/ad4b46",
        "10.5194/hess-30-825-2026",
        "10.5194/hess-27-2479-2023",
        "10.1016/j.jhydrol.2022.128115",
    ],
    "D2F / DFAA prediction and projection": [
        "10.3390/w18050635",
        "10.1016/j.ejrh.2026.103881",
        "10.1016/j.scitotenv.2023.161707",
        "10.1007/s00382-025-07885-4",
        "10.59717/j.xinn-geo.2024.100113",
        "10.1016/j.jhydrol.2025.133806",
        "10.3389/feart.2023.1203603",
    ],
    "Copula dependence and regionalization": [
        "10.1029/2008WR007695",
        "10.1016/j.jhydrol.2015.12.029",
        "10.1016/j.jhydrol.2018.10.011",
        "10.1016/j.jhydrol.2024.132364",
        "10.5194/hess-28-5069-2024",
        "10.1029/2021WR029562",
    ],
    "PUB, similarity, and machine learning": [
        "10.1029/2019WR026065",
        "10.5194/hess-27-139-2023",
        "10.1029/2021WR030437",
        "10.1111/j.1749-8198.2007.00039.x",
        "10.5194/hess-17-1783-2013",
        "10.5194/hess-17-2637-2013",
        "10.1038/s41586-024-07145-1",
        "10.1080/02626667.2013.803183",
    ],
    "Validation, leakage, and probabilistic scores": [
        "10.1111/ecog.02881",
        "10.1111/2041-210X.13650",
        "10.3389/frsen.2025.1531097",
        "10.1038/s41559-023-02162-1",
        "10.1198/016214506000001437",
        "10.5194/hess-11-1267-2007",
        "10.1038/s41467-020-18321-y",
        "10.1002/hyp.6825",
        "10.1016/j.jhydrol.2009.08.003",
        "10.1002/wat2.1520",
    ],
    "Data": [
        "10.1038/s41597-020-00583-2",
        "10.1038/s41597-023-01975-w",
        "10.5194/hess-21-5293-2017",
    ],
}

FALLBACK = {
    "10.5194/hess-30-825-2026": {
        "title": "How well do hydrological models simulate streamflow extremes and drought-to-flood transitions?",
        "year": 2026,
        "venue": "Hydrology and Earth System Sciences",
        "authors": "Muñoz Castro, E.; Anderson, B. J.; Astagneau, P. C.; Swain, D. L.; et al.",
    },
    "10.1038/s41597-020-00583-2": {
        "title": "A comprehensive, multisource database for hydrometeorological modeling of 14,425 North American watersheds",
        "year": 2020,
        "venue": "Scientific Data",
        "authors": "Arsenault, R.; Brissette, F.; Martel, J.-L.; Troin, M.; et al.",
    },
    "10.1038/s41559-023-02162-1": {
        "title": "Data leakage jeopardizes ecological applications of machine learning",
        "year": 2023,
        "venue": "Nature Ecology & Evolution",
        "authors": "Stock, A.; Gregr, E. J.; Chan, K. M. A.",
    },
}


def short_authors(authors: str) -> str:
    if not authors or not isinstance(authors, str):
        return ""
    parts = [a.strip() for a in authors.split(";") if a.strip()]
    if len(parts) > 3:
        return "; ".join(parts[:3]) + "; et al."
    return "; ".join(parts)


def clean(text: object) -> str:
    if text is None or (isinstance(text, float) and pd.isna(text)):
        return ""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def main() -> None:
    df = pd.read_csv(CSV)
    df["doi"] = df["doi"].astype(str).str.lower()
    by_doi = {r["doi"]: r for _, r in df.iterrows()}

    lines: list[str] = []
    n = 0
    for theme, dois in THEMES.items():
        lines.append(f"### {theme}\n")
        lines.append("| # | Authors | Year | Title | Venue | DOI |")
        lines.append("|---:|---|---:|---|---|---|")
        for doi in dois:
            row = by_doi.get(doi.lower())
            data = {}
            if row is not None:
                data = row.to_dict()
            if doi.lower() in FALLBACK:
                data.update(FALLBACK[doi.lower()])
            title = clean(data.get("title"))
            year = data.get("year")
            try:
                year = int(float(year))
            except (TypeError, ValueError):
                year = ""
            venue = clean(data.get("venue"))
            authors = short_authors(clean(data.get("authors")))
            n += 1
            lines.append(
                f"| {n} | {authors} | {year} | {title} | {venue} | "
                f"[{doi}](https://doi.org/{doi}) |"
            )
        lines.append("")

    table = "\n".join(lines)
    OUT.write_text(table, encoding="utf-8")

    doc = DOC.read_text(encoding="utf-8")
    marker = "<!-- REFERENCE_TABLE -->"
    heading = "## Appendix A — Curated references"
    next_section = "## Appendix B — Search log"

    if marker in doc:
        doc = doc.replace(marker, table)
    elif heading in doc and next_section in doc:
        start = doc.index(heading) + len(heading)
        end = doc.index(next_section)
        # Keep the trailing separator that precedes Appendix B.
        tail = doc[end:]
        doc = doc[:start] + "\n\n" + table + "\n---\n\n" + tail
    else:
        raise SystemExit(f"Neither the marker nor Appendix A/B headings were found in {DOC}")
    DOC.write_text(doc, encoding="utf-8")
    print(f"Rendered {n} references into {DOC}")


if __name__ == "__main__":
    main()
