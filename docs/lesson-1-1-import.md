# Lesson 1.1 import

The original interactive HTML export remains in the source archive. The lesson route and its publication status are managed by MyST. The preserved scientific prose and interactive definitions live in the approved import under `imports/lesson-1-1/`. The static snapshot and the runtime are generated from the same source, and the course template supplies the navigation, outline, and reading modes.

The 75 authored content blocks retain the nine-chapter roadmap, labs, quizzes, homework, solutions, progress checklist, and next-lesson prompt. KaTeX 0.16.11 renders the original LaTeX with MathML for assistive technology. Display equations use the reference tutorial’s 19.36 px display size in Standard mode. Static display equations have chapter-sequential numbers, fragment links and an equation index. Widget readouts retain their existing positions and update with the controls. [Open-Photonics design reference](https://www.kithminrw.com/silicon-photonics-lasers-tutorial/part-1/ch2/) · [KaTeX release](https://github.com/KaTeX/KaTeX/releases/tag/v0.16.11).

The Persian snapshot and English snapshot use the same authored calculations, figure files and equation anchors. Update Persian lesson strings in [the translation catalog](../preview/lesson-1-1/fa.json) before regenerating both snapshots. The catalog also covers controls, quiz feedback and the expanded roadmap. Formula layout and graph coordinates use left-to-right direction in both editions.

The [image inventory](../imports/lesson-1-1/image-inventory.csv) preserves the image topics and original source URLs. Inline external previews are linked to their original files. The hosted figures carry individual citations and reuse terms, including the transmission electron micrograph of cell membranes from the Wellcome Collection and the published oxygen-gradient model. The same image may support more than one topic.

## Rebuild and compare

Use the original reviewed HTML export as the input. Playwright is used only when regenerating or reviewing the import. The ordinary Jupyter Book build consumes the reviewed import directly.

```sh
python scripts/preview_lesson.py "PATH/TO/Bioelectromagnetics_Lesson_1.1_Revised.html" --prepare-publication
python scripts/build.py --base-url /biem-book
python tests/check_site.py --base-url /biem-book
python tests/lesson_1_1_preview.py "PATH/TO/Bioelectromagnetics_Lesson_1.1_Revised.html" --published --base-url /biem-book
```

The test compares wording, equations, links, figure topics, and available control labels against the original. It also checks the equation layout, the roadmap, three interactive models, quiz feedback, the checklist, and the desktop and mobile layouts.
