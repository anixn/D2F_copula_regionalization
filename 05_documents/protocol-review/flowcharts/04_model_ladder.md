# 4. Models we compare

**What it shows:** The main test is one model against the same model plus the link.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+LR%0A++subgraph+MAIN%5BMain+comparison%5D%0A++++M0%5B%22M0%3Cbr%3EClimatology%22%5D+--%3E+M1%5B%22M1%3Cbr%3ERecent+state%22%5D%0A++++M1+--%3E+M2%5B%22M2%3Cbr%3EAttributes+only%22%5D%0A++++M2+--%3E+M3%5B%22M3%3Cbr%3EAttributes+%2B+past+weather%3Cbr%3EMAIN+BASELINE%22%5D%0A++++M3+--%3E+M4%5B%22M4%3Cbr%3ESimilar+catchments%22%5D%0A++++M4+--%3E+M5%5B%22M5%3Cbr%3EPredicted+link%22%5D%0A++++M5+--%3E+M6%5B%22M6%3Cbr%3EM3+%2B+drought-flood+link%3Cbr%3EMAIN+TEST%22%5D%0A++++M3+--%3E+M6%0A++end%0A++subgraph+DIAG%5BDiagnostics+only%5D%0A++++M7%5B%22M7%3Cbr%3EUses+the+answer%22%5D%0A++++M8%5B%22M8%3Cbr%3EUses+the+future%22%5D%0A++end%0A)

## Diagram

```text
flowchart LR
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
```

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
