# All flowcharts

## 1. The whole study in one picture

Why the paper changed, and what it now asks.

[Open in playground](https://pele.run/playground#source=flowchart+TD%0A++P%5B%22Old+question%3A%3Cbr%3Ecan+we+regionalize+a+copula%3F%22%5D%0A++P+--%3E+N%7BAlready+done+by+others%3F%7D%0A++N+--%3E%7CYes%7C+R%5B%22So+the+copula+is+not+the+novelty%22%5D%0A++R+--%3E+Q%5B%22New+question%3A%3Cbr%3Edoes+the+drought-flood+link+help%3Cbr%3Epredict+a+flood+in+an+ungauged+place%3F%22%5D%0A++Q+--%3E+O1%5B%22Objective+1%3Cbr%3EBuild+an+honest+test%22%5D%0A++O1+--%3E+O2%5B%22Objective+2%3Cbr%3EDoes+the+link+add+value%3F%22%5D%0A++O2+--%3E+O3%5B%22Objective+3%3Cbr%3EWhere+does+the+value+travel%3F%22%5D%0A++O3+--%3E+C%7BWhat+did+we+find%3F%7D%0A++C+--%3E%7CIt+helps%7C+Y%5B%22Say+where%2C+how+much%2C%3Cbr%3Eand+how+sure+we+are%22%5D%0A++C+--%3E%7CIt+does+not+help%7C+Z%5B%22Say+that+clearly%3Cbr%3Eand+show+why+old+results+looked+better%22%5D%0A)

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

## 2. Three objectives

Each objective has one job and one clear finish line.

[Open in playground](https://pele.run/playground#source=flowchart+LR%0A++subgraph+O1%5BObjective+1+honest+setup%5D%0A++++A1%5B%22Pick+catchments%3Cbr%3Ewithout+looking+at+floods%22%5D%0A++++A2%5B%22One+forecast+date%3Cbr%3Eper+drought%22%5D%0A++++A3%5B%22Use+only+information%3Cbr%3Eknown+on+that+date%22%5D%0A++++A1+--%3E+A2+--%3E+A3%0A++end%0A++subgraph+O2%5BObjective+2+link+value%5D%0A++++B1%5B%22Direct+model%3A%3Cbr%3Eattributes+%2B+past+weather%22%5D%0A++++B2%5B%22Same+model%3Cbr%3Eplus+the+drought-flood+link%22%5D%0A++++B3%5B%22Compare+on+exactly%3Cbr%3Ethe+same+test+cases%22%5D%0A++++B1+--%3E+B3%0A++++B2+--%3E+B3%0A++end%0A++subgraph+O3%5BObjective+3+transfer%5D%0A++++C1%5B%22New+places%22%5D%0A++++C2%5B%22New+years%22%5D%0A++++C3%5B%22New+datasets%22%5D%0A++++C4%5B%22Report+the+safe+domain%3Cbr%3Eand+the+failures%22%5D%0A++++C1+--%3E+C4%0A++++C2+--%3E+C4%0A++++C3+--%3E+C4%0A++end%0A++O1+--%3E+O2+--%3E+O3%0A)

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

## 3. From 12,162 files to usable forecast rows

The cohort is chosen by data quality, never by whether a flood happened.

[Open in playground](https://pele.run/playground#source=flowchart+TD%0A++S%5B%2212%2C162+HYSETS+files%22%5D+--%3E+I%7BIDs+match+attributes+and+maps%3F%7D%0A++I+--%3E%7CNo%7C+X1%5B%22Drop%22%5D%0A++I+--%3E%7CYes%7C+L%7BAt+least+10+years+of+flow%3F%7D%0A++L+--%3E%7CNo%7C+X2%5B%22Drop%22%5D%0A++L+--%3E%7CYes%7C+C%7BAt+least+90+percent+flow+coverage%3F%7D%0A++C+--%3E%7CNo%7C+X3%5B%22Drop%22%5D%0A++C+--%3E%7CYes%7C+F%7BForcing+complete%3F%7D%0A++F+--%3E%7CNo%7C+X4%5B%22Drop%22%5D%0A++F+--%3E%7CYes%7C+A%7BAttributes+clean%3F%7D%0A++A+--%3E%7CNo%7C+X5%5B%22Drop+or+fix%22%5D%0A++A+--%3E%7CYes%7C+E%5B%22Eligible+cohort%22%5D%0A++E+--%3E+D%5B%22Drought+episodes%22%5D%0A++D+--%3E+R%5B%22One+forecast+row%3Cbr%3Eper+episode%22%5D%0A++R+--%3E+T%5B%22Label%3A%3Cbr%3Eflood+in+14%2C+30%2C+60+or+90+days%2C%3Cbr%3Eor+no+flood%22%5D%0A)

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

## 4. Models we compare

The main test is one model against the same model plus the link.

[Open in playground](https://pele.run/playground#source=flowchart+LR%0A++subgraph+MAIN%5BMain+comparison%5D%0A++++M0%5B%22M0%3Cbr%3EClimatology%22%5D+--%3E+M1%5B%22M1%3Cbr%3ERecent+state%22%5D%0A++++M1+--%3E+M2%5B%22M2%3Cbr%3EAttributes+only%22%5D%0A++++M2+--%3E+M3%5B%22M3%3Cbr%3EAttributes+%2B+past+weather%3Cbr%3EMAIN+BASELINE%22%5D%0A++++M3+--%3E+M4%5B%22M4%3Cbr%3ESimilar+catchments%22%5D%0A++++M4+--%3E+M5%5B%22M5%3Cbr%3EPredicted+link%22%5D%0A++++M5+--%3E+M6%5B%22M6%3Cbr%3EM3+%2B+drought-flood+link%3Cbr%3EMAIN+TEST%22%5D%0A++++M3+--%3E+M6%0A++end%0A++subgraph+DIAG%5BDiagnostics+only%5D%0A++++M7%5B%22M7%3Cbr%3EUses+the+answer%22%5D%0A++++M8%5B%22M8%3Cbr%3EUses+the+future%22%5D%0A++end%0A)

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

## 5. How we test without fooling ourselves

Hold out places and dates, and let training use only the past.

[Open in playground](https://pele.run/playground#source=flowchart+TD%0A++A%5B%22Pick+a+forecast+date%22%5D+--%3E+B%5B%22Hold+out+a+whole+region%22%5D%0A++B+--%3E+C%5B%22Remove+nearby+catchments%22%5D%0A++C+--%3E+D%5B%22Remove+donors+whose+outcome+ends+after+the+date%22%5D%0A++D+--%3E+E%5B%22Remove+overlapping+drought+episodes%22%5D%0A++E+--%3E+F%5B%22Choose+features%2C+tune+the+model%2C%3Cbr%3Eand+calibrate+probabilities%3Cbr%3Eusing+training+data+only%22%5D%0A++F+--%3E+G%5B%22Predict+the+held-out+catchments%22%5D%0A++G+--%3E+H%5B%22Score+and+store+the+result%22%5D%0A++H+--%3E+I%7BMore+dates+or+regions%3F%7D%0A++I+--%3E%7CYes%7C+A%0A++I+--%3E%7CNo%7C+J%5B%22Final+honest+score%22%5D%0A)

```text
flowchart TD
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
```

## 6. What could happen

Every outcome has a defensible paper. None depends on forcing a positive result.

[Open in playground](https://pele.run/playground#source=flowchart+TD%0A++R%5B%22Final+result%22%5D+--%3E+A%7BDoes+the+link+help%3F%7D%0A++A+--%3E%7CYes%2C+everywhere+tested%7C+O1%5B%22Paper+A%3Cbr%3EThe+link+has+real+value%22%5D%0A++A+--%3E%7CYes%2C+but+only+at+home%7C+O2%5B%22Paper+B%3Cbr%3EValue+has+limits%22%5D%0A++A+--%3E%7CNo%2C+but+old+results+looked+good%7C+O3%5B%22Paper+C%3Cbr%3EMost+gain+was+leakage%22%5D%0A++A+--%3E%7CNo+model+works+well%7C+O4%5B%22Paper+D%3Cbr%3EHonest+negative+benchmark%22%5D%0A++A+--%3E%7CAnswer+flips+with+definitions%7C+O5%5B%22Paper+E%3Cbr%3EDefinitions+decide+the+answer%22%5D%0A)

```text
flowchart TD
  R["Final result"] --> A{Does the link help?}
  A -->|Yes, everywhere tested| O1["Paper A<br>The link has real value"]
  A -->|Yes, but only at home| O2["Paper B<br>Value has limits"]
  A -->|No, but old results looked good| O3["Paper C<br>Most gain was leakage"]
  A -->|No model works well| O4["Paper D<br>Honest negative benchmark"]
  A -->|Answer flips with definitions| O5["Paper E<br>Definitions decide the answer"]
```

## 7. One-page explanation

The simplest possible statement of the study.

[Open in playground](https://pele.run/playground#source=flowchart+LR%0A++A%5B%22Past%22%5D+--%3E+B%5B%22Two+extremes%22%5D%0A++B+--%3E+C%5B%22Drought%22%5D%0A++B+--%3E+D%5B%22Flood%22%5D%0A++C+--%3E+E%5B%22Old+study%3A%3Cbr%3Emeasured+the+link%3Cbr%3Eafter+both+had+happened%22%5D%0A++D+--%3E+E%0A++E+--%3E+F%5B%22Problem%3A%3Cbr%3Etoo+late+to+help%22%5D%0A++F+--%3E+G%5B%22New+study%3A%3Cbr%3Estand+at+the+decision+date%3Cbr%3Euse+only+what+is+known+then%22%5D%0A++G+--%3E+H%5B%22Ask%3A%3Cbr%3Edoes+the+link+still+help%3F%22%5D%0A++H+--%3E+I%5B%22Test+in+places+and+years%3Cbr%3Ethe+model+has+never+seen%22%5D%0A++I+--%3E+J%5B%22Report+value%2C+limits%2C%3Cbr%3Eand+failures%22%5D%0A)

```text
flowchart LR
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
```
