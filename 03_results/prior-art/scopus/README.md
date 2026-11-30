# Scopus exports

Put Scopus CSV exports here, one file per query, named `<n>_<category>.csv`
where `<n>` is the query number in `05_documents/scopus_wos_playbook.md`.

The exports are read by `02_scripts/19_merge_scopus_wos.py`.

Do not edit files after export. The merge script normalises DOIs and titles
itself, so raw exports are easier to audit.

These files are tracked so the search can be audited. If an export contains
licence-restricted full text or abstracts, do not commit it.
