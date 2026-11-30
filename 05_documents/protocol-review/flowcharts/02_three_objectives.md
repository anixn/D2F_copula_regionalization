# 2. Three objectives

**What it shows:** Each objective has one job and one clear finish line.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+LR%0A++subgraph+O1%5BObjective+1+honest+setup%5D%0A++++A1%5B%22Pick+catchments%3Cbr%3Ewithout+looking+at+floods%22%5D%0A++++A2%5B%22One+forecast+date%3Cbr%3Eper+drought%22%5D%0A++++A3%5B%22Use+only+information%3Cbr%3Eknown+on+that+date%22%5D%0A++++A1+--%3E+A2+--%3E+A3%0A++end%0A++subgraph+O2%5BObjective+2+link+value%5D%0A++++B1%5B%22Direct+model%3A%3Cbr%3Eattributes+%2B+past+weather%22%5D%0A++++B2%5B%22Same+model%3Cbr%3Eplus+the+drought-flood+link%22%5D%0A++++B3%5B%22Compare+on+exactly%3Cbr%3Ethe+same+test+cases%22%5D%0A++++B1+--%3E+B3%0A++++B2+--%3E+B3%0A++end%0A++subgraph+O3%5BObjective+3+transfer%5D%0A++++C1%5B%22New+places%22%5D%0A++++C2%5B%22New+years%22%5D%0A++++C3%5B%22New+datasets%22%5D%0A++++C4%5B%22Report+the+safe+domain%3Cbr%3Eand+the+failures%22%5D%0A++++C1+--%3E+C4%0A++++C2+--%3E+C4%0A++++C3+--%3E+C4%0A++end%0A++O1+--%3E+O2+--%3E+O3%0A)

## Diagram

```text
flowchart LR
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
```

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
