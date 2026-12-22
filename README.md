# Synthetic research-data catalogue practice

These are fictional text files, not real microscopy images or EPFL data.
Use Python 3.9+ with the standard library sqlite3 module.

1. Extract the ZIP into a new directory.
2. Open a terminal in that directory.
3. Run `python build_catalogue.py`.
4. Run `python query_catalogue.py`.

Expected: control=2, treated=1, and three OK checksum messages.
Edit raw/a.txt and rerun the query; it should report CHANGED.
The importer refuses to overwrite catalogue.sqlite. To repeat the whole exercise, extract a fresh copy into a new directory.

The exercise illustrates relationships, metadata validation, parameterised SQL and integrity checks. It does not implement user authentication, multi-user access, production backups or real microscope formats.
