# 5. How we test without fooling ourselves

**What it shows:** Hold out places and dates, and let training use only the past.

[Open this diagram in the Pele playground](https://pele.run/playground#source=flowchart+TD%0A++A%5B%22Pick+a+forecast+date%22%5D+--%3E+B%5B%22Hold+out+a+whole+region%22%5D%0A++B+--%3E+C%5B%22Remove+nearby+catchments%22%5D%0A++C+--%3E+D%5B%22Remove+donors+whose+outcome+ends+after+the+date%22%5D%0A++D+--%3E+E%5B%22Remove+overlapping+drought+episodes%22%5D%0A++E+--%3E+F%5B%22Choose+features%2C+tune+the+model%2C%3Cbr%3Eand+calibrate+probabilities%3Cbr%3Eusing+training+data+only%22%5D%0A++F+--%3E+G%5B%22Predict+the+held-out+catchments%22%5D%0A++G+--%3E+H%5B%22Score+and+store+the+result%22%5D%0A++H+--%3E+I%7BMore+dates+or+regions%3F%7D%0A++I+--%3E%7CYes%7C+A%0A++I+--%3E%7CNo%7C+J%5B%22Final+honest+score%22%5D%0A)

## Diagram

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

## How to use

1. Click the playground link above, or open <https://pele.run/playground>.
2. Paste the diagram text if the link does not prefill it.
3. Export as SVG or PNG for slides, or keep the text as the reproducible source.
