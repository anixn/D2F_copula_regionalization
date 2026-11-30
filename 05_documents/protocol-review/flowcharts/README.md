# Flowcharts for Review

These charts explain the study in simple language. They are review aids, not
manuscript figures.

All diagrams use Pele syntax (<https://pele.run>). Each page has a direct
playground link and copyable source text.

| Diagram | File | Link |
|---|---|---|
| 1. The whole study in one picture | `01_big_picture.md` | [Open](https://pele.run/playground#source=flowchart+TD%0A++P%5B%22Old+question%3A%3Cbr%3Ecan+we+regionalize+a+copula%3F%22%5D%0A++P+--%3E+N%7BAlready+done+by+others%3F%7D%0A++N+--%3E%7CYes%7C+R%5B%22So+the+copula+is+not+the+novelty%22%5D%0A++R+--%3E+Q%5B%22New+question%3A%3Cbr%3Edoes+the+drought-flood+link+help%3Cbr%3Epredict+a+flood+in+an+ungauged+place%3F%22%5D%0A++Q+--%3E+O1%5B%22Objective+1%3Cbr%3EBuild+an+honest+test%22%5D%0A++O1+--%3E+O2%5B%22Objective+2%3Cbr%3EDoes+the+link+add+value%3F%22%5D%0A++O2+--%3E+O3%5B%22Objective+3%3Cbr%3EWhere+does+the+value+travel%3F%22%5D%0A++O3+--%3E+C%7BWhat+did+we+find%3F%7D%0A++C+--%3E%7CIt+helps%7C+Y%5B%22Say+where%2C+how+much%2C%3Cbr%3Eand+how+sure+we+are%22%5D%0A++C+--%3E%7CIt+does+not+help%7C+Z%5B%22Say+that+clearly%3Cbr%3Eand+show+why+old+results+looked+better%22%5D%0A) |
| 2. Three objectives | `02_three_objectives.md` | [Open](https://pele.run/playground#source=flowchart+LR%0A++subgraph+O1%5BObjective+1+honest+setup%5D%0A++++A1%5B%22Pick+catchments%3Cbr%3Ewithout+looking+at+floods%22%5D%0A++++A2%5B%22One+forecast+date%3Cbr%3Eper+drought%22%5D%0A++++A3%5B%22Use+only+information%3Cbr%3Eknown+on+that+date%22%5D%0A++++A1+--%3E+A2+--%3E+A3%0A++end%0A++subgraph+O2%5BObjective+2+link+value%5D%0A++++B1%5B%22Direct+model%3A%3Cbr%3Eattributes+%2B+past+weather%22%5D%0A++++B2%5B%22Same+model%3Cbr%3Eplus+the+drought-flood+link%22%5D%0A++++B3%5B%22Compare+on+exactly%3Cbr%3Ethe+same+test+cases%22%5D%0A++++B1+--%3E+B3%0A++++B2+--%3E+B3%0A++end%0A++subgraph+O3%5BObjective+3+transfer%5D%0A++++C1%5B%22New+places%22%5D%0A++++C2%5B%22New+years%22%5D%0A++++C3%5B%22New+datasets%22%5D%0A++++C4%5B%22Report+the+safe+domain%3Cbr%3Eand+the+failures%22%5D%0A++++C1+--%3E+C4%0A++++C2+--%3E+C4%0A++++C3+--%3E+C4%0A++end%0A++O1+--%3E+O2+--%3E+O3%0A) |
| 3. From 12,162 files to usable forecast rows | `03_data_funnel.md` | [Open](https://pele.run/playground#source=flowchart+TD%0A++S%5B%2212%2C162+HYSETS+files%22%5D+--%3E+I%7BIDs+match+attributes+and+maps%3F%7D%0A++I+--%3E%7CNo%7C+X1%5B%22Drop%22%5D%0A++I+--%3E%7CYes%7C+L%7BAt+least+10+years+of+flow%3F%7D%0A++L+--%3E%7CNo%7C+X2%5B%22Drop%22%5D%0A++L+--%3E%7CYes%7C+C%7BAt+least+90+percent+flow+coverage%3F%7D%0A++C+--%3E%7CNo%7C+X3%5B%22Drop%22%5D%0A++C+--%3E%7CYes%7C+F%7BForcing+complete%3F%7D%0A++F+--%3E%7CNo%7C+X4%5B%22Drop%22%5D%0A++F+--%3E%7CYes%7C+A%7BAttributes+clean%3F%7D%0A++A+--%3E%7CNo%7C+X5%5B%22Drop+or+fix%22%5D%0A++A+--%3E%7CYes%7C+E%5B%22Eligible+cohort%22%5D%0A++E+--%3E+D%5B%22Drought+episodes%22%5D%0A++D+--%3E+R%5B%22One+forecast+row%3Cbr%3Eper+episode%22%5D%0A++R+--%3E+T%5B%22Label%3A%3Cbr%3Eflood+in+14%2C+30%2C+60+or+90+days%2C%3Cbr%3Eor+no+flood%22%5D%0A) |
| 4. Models we compare | `04_model_ladder.md` | [Open](https://pele.run/playground#source=flowchart+LR%0A++subgraph+MAIN%5BMain+comparison%5D%0A++++M0%5B%22M0%3Cbr%3EClimatology%22%5D+--%3E+M1%5B%22M1%3Cbr%3ERecent+state%22%5D%0A++++M1+--%3E+M2%5B%22M2%3Cbr%3EAttributes+only%22%5D%0A++++M2+--%3E+M3%5B%22M3%3Cbr%3EAttributes+%2B+past+weather%3Cbr%3EMAIN+BASELINE%22%5D%0A++++M3+--%3E+M4%5B%22M4%3Cbr%3ESimilar+catchments%22%5D%0A++++M4+--%3E+M5%5B%22M5%3Cbr%3EPredicted+link%22%5D%0A++++M5+--%3E+M6%5B%22M6%3Cbr%3EM3+%2B+drought-flood+link%3Cbr%3EMAIN+TEST%22%5D%0A++++M3+--%3E+M6%0A++end%0A++subgraph+DIAG%5BDiagnostics+only%5D%0A++++M7%5B%22M7%3Cbr%3EUses+the+answer%22%5D%0A++++M8%5B%22M8%3Cbr%3EUses+the+future%22%5D%0A++end%0A) |
| 5. How we test without fooling ourselves | `05_validation.md` | [Open](https://pele.run/playground#source=flowchart+TD%0A++A%5B%22Pick+a+forecast+date%22%5D+--%3E+B%5B%22Hold+out+a+whole+region%22%5D%0A++B+--%3E+C%5B%22Remove+nearby+catchments%22%5D%0A++C+--%3E+D%5B%22Remove+donors+whose+outcome+ends+after+the+date%22%5D%0A++D+--%3E+E%5B%22Remove+overlapping+drought+episodes%22%5D%0A++E+--%3E+F%5B%22Choose+features%2C+tune+the+model%2C%3Cbr%3Eand+calibrate+probabilities%3Cbr%3Eusing+training+data+only%22%5D%0A++F+--%3E+G%5B%22Predict+the+held-out+catchments%22%5D%0A++G+--%3E+H%5B%22Score+and+store+the+result%22%5D%0A++H+--%3E+I%7BMore+dates+or+regions%3F%7D%0A++I+--%3E%7CYes%7C+A%0A++I+--%3E%7CNo%7C+J%5B%22Final+honest+score%22%5D%0A) |
| 6. What could happen | `06_what_could_happen.md` | [Open](https://pele.run/playground#source=flowchart+TD%0A++R%5B%22Final+result%22%5D+--%3E+A%7BDoes+the+link+help%3F%7D%0A++A+--%3E%7CYes%2C+everywhere+tested%7C+O1%5B%22Paper+A%3Cbr%3EThe+link+has+real+value%22%5D%0A++A+--%3E%7CYes%2C+but+only+at+home%7C+O2%5B%22Paper+B%3Cbr%3EValue+has+limits%22%5D%0A++A+--%3E%7CNo%2C+but+old+results+looked+good%7C+O3%5B%22Paper+C%3Cbr%3EMost+gain+was+leakage%22%5D%0A++A+--%3E%7CNo+model+works+well%7C+O4%5B%22Paper+D%3Cbr%3EHonest+negative+benchmark%22%5D%0A++A+--%3E%7CAnswer+flips+with+definitions%7C+O5%5B%22Paper+E%3Cbr%3EDefinitions+decide+the+answer%22%5D%0A) |
| 7. One-page explanation | `07_one_page_summary.md` | [Open](https://pele.run/playground#source=flowchart+LR%0A++A%5B%22Past%22%5D+--%3E+B%5B%22Two+extremes%22%5D%0A++B+--%3E+C%5B%22Drought%22%5D%0A++B+--%3E+D%5B%22Flood%22%5D%0A++C+--%3E+E%5B%22Old+study%3A%3Cbr%3Emeasured+the+link%3Cbr%3Eafter+both+had+happened%22%5D%0A++D+--%3E+E%0A++E+--%3E+F%5B%22Problem%3A%3Cbr%3Etoo+late+to+help%22%5D%0A++F+--%3E+G%5B%22New+study%3A%3Cbr%3Estand+at+the+decision+date%3Cbr%3Euse+only+what+is+known+then%22%5D%0A++G+--%3E+H%5B%22Ask%3A%3Cbr%3Edoes+the+link+still+help%3F%22%5D%0A++H+--%3E+I%5B%22Test+in+places+and+years%3Cbr%3Ethe+model+has+never+seen%22%5D%0A++I+--%3E+J%5B%22Report+value%2C+limits%2C%3Cbr%3Eand+failures%22%5D%0A) |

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
- All seven diagrams were rendered in Pele on 2026-11-30 and checked for
  expected labels; no console errors were reported.
