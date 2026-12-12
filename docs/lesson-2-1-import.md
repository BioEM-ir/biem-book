# Lesson 2.1 import

The bilingual editions follow the supplied Cell Biology and Organization export through its 13 numbered sections, laboratory roadmap, examination, homework, and study checklist. The 89 displayed equations are numbered (2.1) through (2.89). Both editions also preserve the 94 inline LaTeX expressions and both supplied Python programs, including the continuations identified in the export.

The lesson includes the source's rotatable teaching atlas, animated biological sequences, numerical labs, experimental worksheet, quiz, and progress export. External microscopy databases and data-based 3D viewers remain linked. The downloadable HTML bundles the book typography, figures, equations, and local interactions.

The image inventory records 20 media placements. Ten distinct images are kept from the export, including the author-identified teaching substitutes. The edition uses a credited CDC scanning electron micrograph and a new schematic of positive and negative dielectrophoresis for two placements. Eleven source schematics also remain in the lesson. Existing scale bars are preserved in the files. [Image inventory](../imports/lesson-2-1/image-inventory.csv)

The Persian edition uses an offline machine-assisted draft with reviewed headings, atlas terms and laboratory controls. [QuickMT English–Persian model](https://huggingface.co/quickmt/quickmt-en-fa)

Run `python scripts/import_cell_lesson.py SOURCE_HTML` to regenerate the reader fragments from the checksum-verified export. The checked-in translation and media records supply the bilingual copy and image provenance. After building, run `python tests/cell_lesson.py --source SOURCE_HTML` for source parity and browser checks.
