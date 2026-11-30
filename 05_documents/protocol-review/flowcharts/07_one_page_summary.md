# 7. One-page explanation

**What it shows:** The simplest possible statement of the study.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+LR%0A++A%5B%22Past%22%5D+--%3E+B%5B%22Two+extremes%22%5D%0A++B+--%3E+C%5B%22Drought%22%5D%0A++B+--%3E+D%5B%22Flood%22%5D%0A++C+--%3E+E%5B%22Old+study%3A%3Cbr%3Emeasured+the+link%3Cbr%3Eafter+both+had+happened%22%5D%0A++D+--%3E+E%0A++E+--%3E+F%5B%22Problem%3A%3Cbr%3Etoo+late+to+help%22%5D%0A++F+--%3E+G%5B%22New+study%3A%3Cbr%3Estand+at+the+decision+date%3Cbr%3Euse+only+what+is+known+then%22%5D%0A++G+--%3E+H%5B%22Ask%3A%3Cbr%3Edoes+the+link+still+help%3F%22%5D%0A++H+--%3E+I%5B%22Test+in+places+and+years%3Cbr%3Ethe+model+has+never+seen%22%5D%0A++I+--%3E+J%5B%22Report+value%2C+limits%2C%3Cbr%3Eand+failures%22%5D%0A)

## Diagram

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

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
