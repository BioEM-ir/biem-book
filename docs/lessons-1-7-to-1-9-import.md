# Lessons 1.7–1.9 imports

The expanded exports complete Chapter 1. The English editions retain the teaching sections, worked derivations, equations, numerical models, Python experiments, assessments, homework solutions, and reference links. The original conversation-export controls remain outside the teaching pages. The book provides its own offline downloads and code controls.

| Lesson | Numbered sections | TeX expressions | Numbered equations | Labs and extensions | Quiz | Homework |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| 1.7 | 29 | 232 | (1.359)–(1.522) | 11 | 20 | 8 |
| 1.8 | 34 | 255 | (1.523)–(1.697) | 11 | 20 | 8 |
| 1.9 | 41 | 416 | (1.698)–(1.999) | 14 | 25 | 10 |

The two Lesson 1.9 exports use the same heading order and all 416 of the same TeX expressions. The Standalone edition provides the media inventory and supplies the source for publication.

Each lesson page links to an image inventory. Local copies include approved original animations, figures, computed plots, and photographs. Unresolved figure slots retain links to the source where the export supplies one. The local copies retain their attribution and reuse terms. The book’s Persian editions use an offline machine-assisted draft with reviewed headings and terminology, a shared set of equation anchors, and the original numerical values in the source models. [QuickMT English–Persian model](https://huggingface.co/quickmt/quickmt-en-fa)

To regenerate a lesson, run `python scripts/import_extended_lessons.py NUMBER SOURCE_DIRECTORY --browser PATH_TO_CHROMIUM --refresh`, with NUMBER set to 7, 8, or 9. The importer validates the archived HTML checksum and captures the source in a browser with network requests blocked. The checked-in translation and media manifests feed the build. Use `python tests/extended_lessons.py --snapshots _build/extended` for the additional source-parity checks.
