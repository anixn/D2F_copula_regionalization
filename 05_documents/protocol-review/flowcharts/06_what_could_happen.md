# 6. What could happen

**What it shows:** Every outcome has a defensible paper. None depends on forcing a positive result.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+TD%0A++R%5B%22Final+result%22%5D+--%3E+A%7BDoes+the+link+help%3F%7D%0A++A+--%3E%7CYes%2C+everywhere+tested%7C+O1%5B%22Paper+A%3Cbr%3EThe+link+has+real+value%22%5D%0A++A+--%3E%7CYes%2C+but+only+at+home%7C+O2%5B%22Paper+B%3Cbr%3EValue+has+limits%22%5D%0A++A+--%3E%7CNo%2C+but+old+results+looked+good%7C+O3%5B%22Paper+C%3Cbr%3EMost+gain+was+leakage%22%5D%0A++A+--%3E%7CNo+model+works+well%7C+O4%5B%22Paper+D%3Cbr%3EHonest+negative+benchmark%22%5D%0A++A+--%3E%7CAnswer+flips+with+definitions%7C+O5%5B%22Paper+E%3Cbr%3EDefinitions+decide+the+answer%22%5D%0A)

## Diagram

```text
flowchart TD
  R["Final result"] --> A{Does the link help?}
  A -->|Yes, everywhere tested| O1["Paper A<br>The link has real value"]
  A -->|Yes, but only at home| O2["Paper B<br>Value has limits"]
  A -->|No, but old results looked good| O3["Paper C<br>Most gain was leakage"]
  A -->|No model works well| O4["Paper D<br>Honest negative benchmark"]
  A -->|Answer flips with definitions| O5["Paper E<br>Definitions decide the answer"]
```

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
