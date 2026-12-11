# Lessons 1.3 and 1.4 imports

The source exports stay in the course archive. The English book editions retain the source prose, reading links, TeX, numerical models, questions, solutions, and Python examples. The Persian editions translate the prose, exercises, controls, quiz, and checklist. The equations retain common anchors across languages.

| Lesson | TeX expressions | Numbered displays | Interactive labs | Quiz questions | Homework solutions |
| --- | ---: | --- | ---: | ---: | ---: |
| 1.3 | 122 | (1.197)–(1.238) | 8 | 12 | 5 |
| 1.4 | 86 | (1.239)–(1.277) | 6 | 12 | 5 |

Each lesson links to its image inventory. The original SVG diagrams render from the supplied model code. BioEM Academy generated the Gaussian bandwidth, acoustic reflectance, and attenuation plots from the equations in the lessons. Lesson 1.4 also uses the credited [ultrasound image by Biagio Azzarelli](https://commons.wikimedia.org/wiki/File:Ultrasound_image_of_a_fetus.jpg), unchanged under CC BY-SA 2.0.

Regenerate the snapshots with `python scripts/import_compact_lessons.py 3 PATH_TO_LESSON_1_3_HTML` and `python scripts/import_compact_lessons.py 4 PATH_TO_LESSON_1_4_HTML`. The importer checks the source hashes. Regenerate the original teaching figures with `python scripts/illustrate_compact_lessons.py` in an environment with Matplotlib, NumPy, and Pillow. The Pages build uses the checked-in snapshots and figures. The stand-alone HTML downloads embed the adapted lessons, fonts, figures, models, and Python downloads.
