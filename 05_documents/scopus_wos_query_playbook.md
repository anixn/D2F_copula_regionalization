# Scopus and Web of Science replay playbook

**Purpose:** reproduce the 42-query prior-art search in the two subscription
databases, so the novelty claim can rest on Scopus and WoS rather than
OpenAlex alone.

**Status:** Completed on 2026-11-30 through institutional IP access. Scopus and
Web of Science Core Collection were searched directly. The 18-query broad set
and five surgical novelty tests are recorded in
`03_results/prior-art/subscription_search_log.csv` and
`subscription_surgical_queries.csv`; the synthesis is in
`05_documents/prior_art_scopus_wos_validation.md`. The 42-query OpenAlex replay
strings below remain useful for future updates but are no longer the primary
evidence.

**Files:** this playbook, `scopus_wos_queries.csv`, and the canonical
`search_log.csv`.

---

## 1. Before you start

1. Sign in through your institute's library proxy.
2. Keep the document-type and language filters identical to the ones
   encoded below. Otherwise the counts are not comparable to the OpenAlex run.
3. Record the date of the search. Counts drift.
4. Export results as CSV with DOI, title, year, source title, and abstract.

## 2. Scopus

Paste each string into the **Documents** search box. The strings already
carry the year, document-type, and language filters.

```text
TITLE-ABS-KEY(<query>) AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")
```

Take the **document count** from the results header, then export.

## 3. Web of Science

Use **Advanced Search** with field tag `TS` (topic, which covers title,
abstract, author keywords, and keywords plus).

```text
TS=(<query>) AND PY=(2000-2026)
```

Apply **Document Types = Article OR Review** and **Language = English**
in the refine panel, then record the count.

## 4. Chinese-language coverage

DFAA is a large Chinese-language literature. Neither Scopus nor WoS covers
it well. Add one CNKI search for each of these, and record the counts
separately:

- `干旱转洪涝` (drought to flood)
- `旱涝急转` (drought-flood abrupt alternation)
- `旱涝急转 预测` (drought-flood abrupt alternation prediction)

---

## 5. Query strings

Every row below is one query. The Scopus and WoS columns are ready to paste.

### Drought-to-flood transition (14 queries)

| # | Scopus | Web of Science |
|---:|---|---|
| 1 | `TITLE-ABS-KEY("compound drought" AND "flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("compound drought" AND "flood") AND PY=(2000-2026)` |
| 2 | `TITLE-ABS-KEY("consecutive drought" AND "flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("consecutive drought" AND "flood") AND PY=(2000-2026)` |
| 3 | `TITLE-ABS-KEY("drought flood abrupt alternation") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought flood abrupt alternation") AND PY=(2000-2026)` |
| 4 | `TITLE-ABS-KEY("drought flood transition") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought flood transition") AND PY=(2000-2026)` |
| 5 | `TITLE-ABS-KEY("drought to flood transition") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought to flood transition") AND PY=(2000-2026)` |
| 6 | `TITLE-ABS-KEY("drought to flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought to flood") AND PY=(2000-2026)` |
| 7 | `TITLE-ABS-KEY("drought" AND "flood" AND "transition probability") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought" AND "flood" AND "transition probability") AND PY=(2000-2026)` |
| 8 | `TITLE-ABS-KEY("drought-flood abrupt alternation") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought-flood abrupt alternation") AND PY=(2000-2026)` |
| 9 | `TITLE-ABS-KEY("drought-flood transition") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought-flood transition") AND PY=(2000-2026)` |
| 10 | `TITLE-ABS-KEY("drought-to-flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought-to-flood") AND PY=(2000-2026)` |
| 11 | `TITLE-ABS-KEY("dry-wet abrupt alternation") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("dry-wet abrupt alternation") AND PY=(2000-2026)` |
| 12 | `TITLE-ABS-KEY("dry-wet transition") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("dry-wet transition") AND PY=(2000-2026)` |
| 13 | `TITLE-ABS-KEY("flood after drought") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("flood after drought") AND PY=(2000-2026)` |
| 14 | `TITLE-ABS-KEY("successive drought" AND "flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("successive drought" AND "flood") AND PY=(2000-2026)` |

### Copula dependence and regionalization (8 queries)

| # | Scopus | Web of Science |
|---:|---|---|
| 15 | `TITLE-ABS-KEY("copula" AND "bivariate" AND "flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "bivariate" AND "flood") AND PY=(2000-2026)` |
| 16 | `TITLE-ABS-KEY("copula" AND "drought" AND "flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "drought" AND "flood") AND PY=(2000-2026)` |
| 17 | `TITLE-ABS-KEY("copula" AND "joint probability" AND "drought") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "joint probability" AND "drought") AND PY=(2000-2026)` |
| 18 | `TITLE-ABS-KEY("copula" AND "parameter regionalization") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "parameter regionalization") AND PY=(2000-2026)` |
| 19 | `TITLE-ABS-KEY("copula" AND "regionalization") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "regionalization") AND PY=(2000-2026)` |
| 20 | `TITLE-ABS-KEY("copula" AND "streamflow" AND "drought") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "streamflow" AND "drought") AND PY=(2000-2026)` |
| 21 | `TITLE-ABS-KEY("copula" AND "ungauged") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula" AND "ungauged") AND PY=(2000-2026)` |
| 22 | `TITLE-ABS-KEY("copula-based" AND "regionalization") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("copula-based" AND "regionalization") AND PY=(2000-2026)` |

### Prediction in ungauged basins (6 queries)

| # | Scopus | Web of Science |
|---:|---|---|
| 23 | `TITLE-ABS-KEY("donor basin" AND "ungauged") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("donor basin" AND "ungauged") AND PY=(2000-2026)` |
| 24 | `TITLE-ABS-KEY("hydrological similarity" AND "ungauged") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("hydrological similarity" AND "ungauged") AND PY=(2000-2026)` |
| 25 | `TITLE-ABS-KEY("prediction in ungauged basins") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("prediction in ungauged basins") AND PY=(2000-2026)` |
| 26 | `TITLE-ABS-KEY("regionalization" AND "catchment attributes") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("regionalization" AND "catchment attributes") AND PY=(2000-2026)` |
| 27 | `TITLE-ABS-KEY("ungauged" AND "machine learning" AND "streamflow") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("ungauged" AND "machine learning" AND "streamflow") AND PY=(2000-2026)` |
| 28 | `TITLE-ABS-KEY("ungauged" AND "probabilistic" AND "flood") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("ungauged" AND "probabilistic" AND "flood") AND PY=(2000-2026)` |

### Drought early warning (5 queries)

| # | Scopus | Web of Science |
|---:|---|---|
| 29 | `TITLE-ABS-KEY("SPI" AND "SPEI" AND "streamflow drought") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("SPI" AND "SPEI" AND "streamflow drought") AND PY=(2000-2026)` |
| 30 | `TITLE-ABS-KEY("drought early warning") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought early warning") AND PY=(2000-2026)` |
| 31 | `TITLE-ABS-KEY("drought forecasting" AND "machine learning") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought forecasting" AND "machine learning") AND PY=(2000-2026)` |
| 32 | `TITLE-ABS-KEY("drought indicator" AND "streamflow") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("drought indicator" AND "streamflow") AND PY=(2000-2026)` |
| 33 | `TITLE-ABS-KEY("soil moisture" AND "drought" AND "early warning") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("soil moisture" AND "drought" AND "early warning") AND PY=(2000-2026)` |

### Validation and leakage (6 queries)

| # | Scopus | Web of Science |
|---:|---|---|
| 34 | `TITLE-ABS-KEY("CRPS" AND "hydrological ensemble") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("CRPS" AND "hydrological ensemble") AND PY=(2000-2026)` |
| 35 | `TITLE-ABS-KEY("data leakage" AND "hydrology") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("data leakage" AND "hydrology") AND PY=(2000-2026)` |
| 36 | `TITLE-ABS-KEY("leave-one-out" AND "ungauged" AND "catchment") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("leave-one-out" AND "ungauged" AND "catchment") AND PY=(2000-2026)` |
| 37 | `TITLE-ABS-KEY("model transferability" AND "catchment") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("model transferability" AND "catchment") AND PY=(2000-2026)` |
| 38 | `TITLE-ABS-KEY("proper scoring rule" AND "hydrology") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("proper scoring rule" AND "hydrology") AND PY=(2000-2026)` |
| 39 | `TITLE-ABS-KEY("spatial cross-validation" AND "hydrology") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("spatial cross-validation" AND "hydrology") AND PY=(2000-2026)` |

### Data papers (3 queries)

| # | Scopus | Web of Science |
|---:|---|---|
| 40 | `TITLE-ABS-KEY("CAMELS" AND "catchment attributes") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("CAMELS" AND "catchment attributes") AND PY=(2000-2026)` |
| 41 | `TITLE-ABS-KEY("Caravan" AND "catchment" AND "streamflow") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("Caravan" AND "catchment" AND "streamflow") AND PY=(2000-2026)` |
| 42 | `TITLE-ABS-KEY("HYSETS") AND PUBYEAR > 1999 AND PUBYEAR < 2027 AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"re")) AND LIMIT-TO(LANGUAGE,"English")` | `TS=("HYSETS") AND PY=(2000-2026)` |

---

## 6. Results log

Fill this in and send it back, or commit it over this file. The `OpenAlex`
column is the count already recorded and is here only for comparison.

| # | Query | OpenAlex | Scopus | WoS | Date | Notes |
|---:|---|---:|---:|---:|---|---|
| 1 | `"compound drought" AND "flood"` | 64 |  |  |  |  |
| 2 | `"consecutive drought" AND "flood"` | 47 |  |  |  |  |
| 3 | `"drought flood abrupt alternation"` | 193 |  |  |  |  |
| 4 | `"drought flood transition"` | 22 |  |  |  |  |
| 5 | `"drought to flood transition"` | 15 |  |  |  |  |
| 6 | `"drought to flood"` | 223 |  |  |  |  |
| 7 | `"drought" AND "flood" AND "transition probability"` | 24 |  |  |  |  |
| 8 | `"drought-flood abrupt alternation"` | 193 |  |  |  |  |
| 9 | `"drought-flood transition"` | 22 |  |  |  |  |
| 10 | `"drought-to-flood"` | 223 |  |  |  |  |
| 11 | `"dry-wet abrupt alternation"` | 37 |  |  |  |  |
| 12 | `"dry-wet transition"` | 145 |  |  |  |  |
| 13 | `"flood after drought"` | 8 |  |  |  |  |
| 14 | `"successive drought" AND "flood"` | 28 |  |  |  |  |
| 15 | `"copula" AND "bivariate" AND "flood"` | 389 |  |  |  |  |
| 16 | `"copula" AND "drought" AND "flood"` | 181 |  |  |  |  |
| 17 | `"copula" AND "joint probability" AND "drought"` | 223 |  |  |  |  |
| 18 | `"copula" AND "parameter regionalization"` | 3 |  |  |  |  |
| 19 | `"copula" AND "regionalization"` | 1034 |  |  |  |  |
| 20 | `"copula" AND "streamflow" AND "drought"` | 144 |  |  |  |  |
| 21 | `"copula" AND "ungauged"` | 59 |  |  |  |  |
| 22 | `"copula-based" AND "regionalization"` | 256 |  |  |  |  |
| 23 | `"donor basin" AND "ungauged"` | 41 |  |  |  |  |
| 24 | `"hydrological similarity" AND "ungauged"` | 90 |  |  |  |  |
| 25 | `"prediction in ungauged basins"` | 329 |  |  |  |  |
| 26 | `"regionalization" AND "catchment attributes"` | 235 |  |  |  |  |
| 27 | `"ungauged" AND "machine learning" AND "streamflow"` | 148 |  |  |  |  |
| 28 | `"ungauged" AND "probabilistic" AND "flood"` | 114 |  |  |  |  |
| 29 | `"SPI" AND "SPEI" AND "streamflow drought"` | 55 |  |  |  |  |
| 30 | `"drought early warning"` | 880 |  |  |  |  |
| 31 | `"drought forecasting" AND "machine learning"` | 287 |  |  |  |  |
| 32 | `"drought indicator" AND "streamflow"` | 113 |  |  |  |  |
| 33 | `"soil moisture" AND "drought" AND "early warning"` | 792 |  |  |  |  |
| 34 | `"CRPS" AND "hydrological ensemble"` | 10 |  |  |  |  |
| 35 | `"data leakage" AND "hydrology"` | 3 |  |  |  |  |
| 36 | `"leave-one-out" AND "ungauged" AND "catchment"` | 77 |  |  |  |  |
| 37 | `"model transferability" AND "catchment"` | 91 |  |  |  |  |
| 38 | `"proper scoring rule" AND "hydrology"` | 5 |  |  |  |  |
| 39 | `"spatial cross-validation" AND "hydrology"` | 20 |  |  |  |  |
| 40 | `"CAMELS" AND "catchment attributes"` |  |  |  |  |  |
| 41 | `"Caravan" AND "catchment" AND "streamflow"` | 56 |  |  |  |  |
| 42 | `"HYSETS"` | 22 |  |  |  |  |

---

## 7. What to do with the output

1. Export Scopus and WoS results as CSV.
2. Put them in `03_results/prior-art/scopus/` and `03_results/prior-art/wos/`.
3. Fill in section 6.
4. Re-run `python 02_scripts/19_merge_scopus_wos.py` to reconcile with the
   OpenAlex set and update the counts in
   `05_documents/prior_art_search.md` §2.

Three OpenAlex queries failed on rate limits and are worth checking first in
the subscription databases: `"HYSETS"`, and both rankings of
`"CAMELS" AND "catchment attributes"`.
