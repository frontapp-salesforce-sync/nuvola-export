# Instructions for Copilot

This repository is a fictional demo: the contact export service of Nuvola, a B2B customer data platform.

- Customer files contain names in many languages (Italian, French, Spanish, German). Never lose or change accented characters.
- Customers upload UTF-8 files, and some older Windows tools still save files as Windows-1252. Both must keep working.
- Every bug fix comes with a regression test in `test_contacts_export.py` that fails before the fix.
- Run `pytest -q` before opening a pull request.
- In the pull request description, explain the cause in one short paragraph and link the issue with "Fixes #<number>".
- Keep changes small: don't reformat code you don't need to change.
