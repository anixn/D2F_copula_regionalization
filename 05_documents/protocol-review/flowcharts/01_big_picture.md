# 1. The whole study in one picture

**What it shows:** Why the paper changed, and what it now asks.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+TD%0A++P%5B%22Old+question%3A%3Cbr%3Ecan+we+regionalize+a+copula%3F%22%5D%0A++P+--%3E+N%7BAlready+done+by+others%3F%7D%0A++N+--%3E%7CYes%7C+R%5B%22So+the+copula+is+not+the+novelty%22%5D%0A++R+--%3E+Q%5B%22New+question%3A%3Cbr%3Edoes+the+drought-flood+link+help%3Cbr%3Epredict+a+flood+in+an+ungauged+place%3F%22%5D%0A++Q+--%3E+O1%5B%22Objective+1%3Cbr%3EBuild+an+honest+test%22%5D%0A++O1+--%3E+O2%5B%22Objective+2%3Cbr%3EDoes+the+link+add+value%3F%22%5D%0A++O2+--%3E+O3%5B%22Objective+3%3Cbr%3EWhere+does+the+value+travel%3F%22%5D%0A++O3+--%3E+C%7BWhat+did+we+find%3F%7D%0A++C+--%3E%7CIt+helps%7C+Y%5B%22Say+where%2C+how+much%2C%3Cbr%3Eand+how+sure+we+are%22%5D%0A++C+--%3E%7CIt+does+not+help%7C+Z%5B%22Say+that+clearly%3Cbr%3Eand+show+why+old+results+looked+better%22%5D%0A)

## Diagram

```text
flowchart TD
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
```

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
