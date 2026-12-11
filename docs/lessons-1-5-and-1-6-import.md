# Lessons 1.5 and 1.6 imports

Both editions use the course owner’s HTML exports. They retain the source sequence, TeX, numerical models, questions, homework, links, and Python examples. Both languages use the same equation anchors.

| Lesson | TeX expressions | Numbered displays | Interactive labs | Quiz questions | Homework solutions |
| --- | ---: | --- | ---: | ---: | ---: |
| 1.5 | 89 | (1.278)–(1.308) | 7 | 12 | 5 |
| 1.6 | 89 | (1.309)–(1.358) | 8 | 12 | 5 |

The local hemoglobin graph is a new plot of [Scott Prahl’s OMLC tabulation](https://omlc.org/spectra/hemoglobin/summary.html). The local dipole image is an original teaching schematic. The local MRI photo is [Jan Ainali’s photograph of the Philips scanner at Sahlgrenska University Hospital](https://commons.wikimedia.org/wiki/File:MRI-Philips.JPG), unchanged under CC BY 3.0. The source graphics from OMLC, Georgia Tech’s Physics Book, and Stockholm University Brain Imaging Centre remain linked. The original source captions are available below each replacement figure.

Regenerate the snapshots with `python scripts/import_compact_lessons.py 5 PATH_TO_LESSON_1_5_HTML` and `python scripts/import_compact_lessons.py 6 PATH_TO_LESSON_1_6_REVISED_HTML`. The importer checks the source hashes. To regenerate the graphs, save the OMLC tabulation locally and run `python scripts/illustrate_compact_lessons.py --hemoglobin-table PATH_TO_OMLC_SUMMARY_HTML` with NumPy, Matplotlib, and Pillow installed.
