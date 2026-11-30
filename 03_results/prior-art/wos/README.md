# Web of Science exports

Put Web of Science CSV exports here, one file per query, named
`<n>_<category>.csv` where `<n>` is the query number in
`05_documents/scopus_wos_playbook.md`.

The exports are read by `02_scripts/19_merge_scopus_wos.py`.

Use "Export → Tab-delimited file" or "CSV", with author, title, source, DOI,
and abstract included. The merge script tolerates the usual column aliases
(`DI`, `TI`, `PY`, `SO`, `AU`).
