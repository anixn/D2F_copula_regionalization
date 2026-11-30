#!/usr/bin/env python3
"""Build Pele (pele.run) flowchart review pages.

Each diagram is written twice:
1. as a plain code block the user can copy into pele.run/playground;
2. as a direct "Open in Playground" link with the source URL-encoded.

The diagrams use simple language on purpose: this package is for review,
not for the manuscript.
"""

from pathlib import Path
from urllib.parse import quote_plus

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "05_documents" / "protocol-review" / "flowcharts"

DIAGRAMS = [
    {
        "file": "01_big_picture",
        "title": "1. The whole study in one picture",
        "purpose": "Why the paper changed, and what it now asks.",
        "source": """flowchart TD
  P["Old question:<br>can we regionalize a copula?"]
  P --> N{Already done by others?}
  N -->|Yes| R["So the copula is not the novelty"]
  R --> Q["New question:<br>does the drought-flood link help<br>predict a flood in an ungauged place?"]
  Q --> O1["Objective 1<br>Build an honest test"]
  O1 --> O2["Objective 2<br>Does the link add value?"]
  O2 --> O3["Objective 3<br>Where does the value travel?"]
  O3 --> C{What did we find?}
  C -->|It helps| Y["Say where, how much,<br>and how sure we are"]
  C -->|It does not help| Z["Say that clearly<br>and show why old results looked better"]
""",
    },
    {
        "file": "02_three_objectives",
        "title": "2. Three objectives",
        "purpose": "Each objective has one job and one clear finish line.",
        "source": """flowchart LR
  subgraph O1[Objective 1 honest setup]
    A1["Pick catchments<br>without looking at floods"]
    A2["One forecast date<br>per drought"]
    A3["Use only information<br>known on that date"]
    A1 --> A2 --> A3
  end
  subgraph O2[Objective 2 link value]
    B1["Direct model:<br>attributes + past weather"]
    B2["Same model<br>plus the drought-flood link"]
    B3["Compare on exactly<br>the same test cases"]
    B1 --> B3
    B2 --> B3
  end
  subgraph O3[Objective 3 transfer]
    C1["New places"]
    C2["New years"]
    C3["New datasets"]
    C4["Report the safe domain<br>and the failures"]
    C1 --> C4
    C2 --> C4
    C3 --> C4
  end
  O1 --> O2 --> O3
""",
    },
    {
        "file": "03_data_funnel",
        "title": "3. From 12,162 files to usable forecast rows",
        "purpose": "The cohort is chosen by data quality, never by whether a flood happened.",
        "source": """flowchart TD
  S["12,162 HYSETS files"] --> I{IDs match attributes and maps?}
  I -->|No| X1["Drop"]
  I -->|Yes| L{At least 10 years of flow?}
  L -->|No| X2["Drop"]
  L -->|Yes| C{At least 90 percent flow coverage?}
  C -->|No| X3["Drop"]
  C -->|Yes| F{Forcing complete?}
  F -->|No| X4["Drop"]
  F -->|Yes| A{Attributes clean?}
  A -->|No| X5["Drop or fix"]
  A -->|Yes| E["Eligible cohort"]
  E --> D["Drought episodes"]
  D --> R["One forecast row<br>per episode"]
  R --> T["Label:<br>flood in 14, 30, 60 or 90 days,<br>or no flood"]
""",
    },
    {
        "file": "04_model_ladder",
        "title": "4. Models we compare",
        "purpose": "The main test is one model against the same model plus the link.",
        "source": """flowchart LR
  subgraph MAIN[Main comparison]
    M0["M0<br>Climatology"] --> M1["M1<br>Recent state"]
    M1 --> M2["M2<br>Attributes only"]
    M2 --> M3["M3<br>Attributes + past weather<br>MAIN BASELINE"]
    M3 --> M4["M4<br>Similar catchments"]
    M4 --> M5["M5<br>Predicted link"]
    M5 --> M6["M6<br>M3 + drought-flood link<br>MAIN TEST"]
    M3 --> M6
  end
  subgraph DIAG[Diagnostics only]
    M7["M7<br>Uses the answer"]
    M8["M8<br>Uses the future"]
  end
""",
    },
    {
        "file": "05_validation",
        "title": "5. How we test without fooling ourselves",
        "purpose": "Hold out places and dates, and let training use only the past.",
        "source": """flowchart TD
  A["Pick a forecast date"] --> B["Hold out a whole region"]
  B --> C["Remove nearby catchments"]
  C --> D["Remove donors whose outcome ends after the date"]
  D --> E["Remove overlapping drought episodes"]
  E --> F["Choose features, tune the model,<br>and calibrate probabilities<br>using training data only"]
  F --> G["Predict the held-out catchments"]
  G --> H["Score and store the result"]
  H --> I{More dates or regions?}
  I -->|Yes| A
  I -->|No| J["Final honest score"]
""",
    },
    {
        "file": "06_what_could_happen",
        "title": "6. What could happen",
        "purpose": "Every outcome has a defensible paper. None depends on forcing a positive result.",
        "source": """flowchart TD
  R["Final result"] --> A{Does the link help?}
  A -->|Yes, everywhere tested| O1["Paper A<br>The link has real value"]
  A -->|Yes, but only at home| O2["Paper B<br>Value has limits"]
  A -->|No, but old results looked good| O3["Paper C<br>Most gain was leakage"]
  A -->|No model works well| O4["Paper D<br>Honest negative benchmark"]
  A -->|Answer flips with definitions| O5["Paper E<br>Definitions decide the answer"]
""",
    },
    {
        "file": "07_one_page_summary",
        "title": "7. One-page explanation",
        "purpose": "The simplest possible statement of the study.",
        "source": """flowchart LR
  A["Past"] --> B["Two extremes"]
  B --> C["Drought"]
  B --> D["Flood"]
  C --> E["Old study:<br>measured the link<br>after both had happened"]
  D --> E
  E --> F["Problem:<br>too late to help"]
  F --> G["New study:<br>stand at the decision date<br>use only what is known then"]
  G --> H["Ask:<br>does the link still help?"]
  H --> I["Test in places and years<br>the model has never seen"]
  I --> J["Report value, limits,<br>and failures"]
""",
    },
]


def playground_url(source: str) -> str:
    return "https://pele.run/playground#source=" + quote_plus(source)


def page(diagram: dict) -> str:
    return f"""# {diagram['title']}

**What it shows:** {diagram['purpose']}

[Open this diagram in the Pele playground]({playground_url(diagram['source'])})

## Diagram

```text
{diagram['source']}```

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    rows = []
    for diagram in DIAGRAMS:
        path = OUT / f"{diagram['file']}.md"
        path.write_text(page(diagram), encoding="utf-8", newline="\n")
        rows.append(
            f"| {diagram['title']} | `{diagram['file']}.md` | "
            f"[Open]({playground_url(diagram['source'])}) |"
        )

    combined = ["# All flowcharts\n"]
    for diagram in DIAGRAMS:
        combined.append(f"## {diagram['title']}\n")
        combined.append(f"{diagram['purpose']}\n")
        combined.append(f"[Open in playground]({playground_url(diagram['source'])})\n")
        combined.append(f"```text\n{diagram['source']}```\n")
    (OUT / "all_flowcharts.md").write_text("\n".join(combined), encoding="utf-8", newline="\n")

    readme = f"""# Flowcharts for Review

These charts explain the study in simple language. They are review aids, not
manuscript figures.

All diagrams use Pele syntax (<https://pele.run>). Each page has a direct
playground link and copyable source text.

| Diagram | File | Link |
|---|---|---|
{chr(10).join(rows)}

## Suggested reading order

1. `07_one_page_summary.md` - the simplest version.
2. `01_big_picture.md` - why the study changed.
3. `02_three_objectives.md` - the three jobs.
4. `03_data_funnel.md` - how catchments are chosen.
5. `04_model_ladder.md` - what is compared.
6. `05_validation.md` - how we avoid fooling ourselves.
7. `06_what_could_happen.md` - every outcome has a paper.

## Notes

- The charts are generated by `02_scripts/23_build_pele_flowcharts.py`.
- Edit the script, not the generated pages, when a diagram changes.
- Pele accepts Mermaid-style flowchart syntax with an explicit direction.
- Export SVG or PNG from the playground for slides; keep the text as the
  reproducible source.
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8", newline="\n")

    print(f"Wrote {len(DIAGRAMS)} flowchart pages to {OUT}")


if __name__ == "__main__":
    main()
