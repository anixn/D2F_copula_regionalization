# Web of Science prior-art exports

Institutional IP access was used on 2026-11-30 (Pandit Deendayal Petroleum
University). Eighteen broad queries and five surgical novelty queries were run
in Web of Science Core Collection advanced search.

Raw XLS full-record exports contain third-party abstracts and are intentionally
**not** committed. Audit-safe outputs are stored one level up:

- `subscription_search_log.csv` — broad query strings, counts, and result URLs
- `subscription_surgical_queries.csv` — exact novelty-boundary tests
- `subscription_records.csv` — de-duplicated bibliographic metadata
- `subscription_core_records.csv` — broad relevance screen
- `subscription_new_vs_openalex.csv` — records absent from the earlier OpenAlex set
- `subscription_key_references.csv` and `subscription_additional_references.csv`

Re-run `02_scripts/20_analyze_subscription_prior_art.py` only with a local raw
export directory. Do not commit raw abstracts or licensed full-text content.
