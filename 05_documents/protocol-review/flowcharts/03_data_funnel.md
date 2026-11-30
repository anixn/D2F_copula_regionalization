# 3. From 12,162 files to usable forecast rows

**What it shows:** The cohort is chosen by data quality, never by whether a flood happened.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+TD%0A++S%5B%2212%2C162+HYSETS+files%22%5D+--%3E+I%7BIDs+match+attributes+and+maps%3F%7D%0A++I+--%3E%7CNo%7C+X1%5B%22Drop%22%5D%0A++I+--%3E%7CYes%7C+L%7BAt+least+10+years+of+flow%3F%7D%0A++L+--%3E%7CNo%7C+X2%5B%22Drop%22%5D%0A++L+--%3E%7CYes%7C+C%7BAt+least+90+percent+flow+coverage%3F%7D%0A++C+--%3E%7CNo%7C+X3%5B%22Drop%22%5D%0A++C+--%3E%7CYes%7C+F%7BForcing+complete%3F%7D%0A++F+--%3E%7CNo%7C+X4%5B%22Drop%22%5D%0A++F+--%3E%7CYes%7C+A%7BAttributes+clean%3F%7D%0A++A+--%3E%7CNo%7C+X5%5B%22Drop+or+fix%22%5D%0A++A+--%3E%7CYes%7C+E%5B%22Eligible+cohort%22%5D%0A++E+--%3E+D%5B%22Drought+episodes%22%5D%0A++D+--%3E+R%5B%22One+forecast+row%3Cbr%3Eper+episode%22%5D%0A++R+--%3E+T%5B%22Label%3A%3Cbr%3Eflood+in+14%2C+30%2C+60+or+90+days%2C%3Cbr%3Eor+no+flood%22%5D%0A)

## Diagram

```text
flowchart TD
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
```

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
