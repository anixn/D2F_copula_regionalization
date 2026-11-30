# Plain-Language Summary

**Status:** For review. Nothing here is a result yet.

## The problem in one paragraph

Droughts and floods often follow one another. The earlier study measured how strongly they are linked, but it measured the link **after** both events had happened. That is too late to help anyone make a decision. The new study asks a narrower and more useful question: **at the moment a drought is underway, does knowing the historical drought–flood link help us predict whether a flood will follow?**

## Why the paper had to change

Three problems with the old design:

1. **It used the answer.** The method needed the target catchment's observed link strength. An ungauged catchment does not have one.
2. **It picked easy catchments.** Catchments were kept only if they already had enough drought–flood pairs and a strong link. That makes the method look better than it is.
3. **It measured the wrong thing.** Predicting a copula parameter is not the same as predicting a flood.

The prior-art search also showed that copulas, D2F probability, and ungauged prediction are already published. So the copula cannot be the novelty.

## The new claim

> We test whether the historical drought–flood link adds real, honest, decision-time information for predicting a flood in a place treated as ungauged—and we say where that information works and where it does not.

The paper is allowed to conclude that the link adds nothing. That would still be a useful result.

## The three objectives in plain words

1. **Build an honest test.** Choose catchments without looking at floods. Pick one forecast date per drought. Use only what is known on that date.
2. **See if the link helps.** Compare two models on exactly the same cases:
   - a direct model using catchment attributes and past weather;
   - the same model plus the drought–flood link.
3. **Find where it travels.** Test in new places, new years, and a separate dataset. Report where it works and where it fails.

## What the data look like

- 12,162 HYSETS daily files.
- Each file has streamflow and weather: rain, temperature, evaporation, snow, radiation, wind, pressure, and soil moisture.
- 1,757 catchments have complete streamflow and weather for 1981–2016.
- 2,430 have at least 90% streamflow coverage.
- 3,188 have no streamflow in that period.
- 216 catchment attributes are available.
- All 12,162 basins have a boundary polygon, but the map has no coordinate-system file.
- CAMELS overlaps HYSETS heavily: after removing shared catchments, only 30 CAMELS catchments remain.

## How we avoid fooling ourselves

- Hold out whole regions, not random points.
- Hold out future years.
- At each forecast date, use only donor catchments whose outcome was already known.
- Remove nearby catchments that could leak information.
- Tune and calibrate inside the training data only.
- Use separate diagnostics to show how much the old approach was inflated by using the answer, the future, random splitting, and easy catchment selection.

## How we score it

- **Main score 1:** how well we predict a flood within 30 days.
- **Main score 2:** how well we predict the whole 90-day path.
- Also: calibration, sharpness, uncertainty, and decision-relevant error rates.

A model that is accurate but overconfident is not good enough.

## What could happen

| Result | What we would say |
|---|---|
| The link helps everywhere tested | The link has real value; report where and how much |
| It helps only at home | The value has limits; report the safe domain |
| It does not help, but old results looked good | Most of the old gain was leakage |
| No model works well | Honest negative benchmark |
| The answer flips with definitions | Definitions decide the answer |

## What we need from you before starting

1. Approve the three objectives.
2. Choose the main drought trigger, flood threshold, and forecast horizon.
3. Confirm how to handle regulation and the missing map projection.
4. Approve the validation and scoring rules.

The full detail is in `wrr_study_protocol_v1.md`. The checklists are in `review_checklist.md`.
