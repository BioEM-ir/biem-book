# BioEM Academy

A bilingual Jupyter Book 2 companion to BioEM.ir. The book provides four chapter overviews, all nine lessons of Chapter 1 and Lessons 2.1–2.2 in Persian and English, Lesson 2.5 in English with Persian headings, 15 planned lessons, and scaffolds for the atlas, laboratories, notebooks, assessments, glossary, and references.

The intended public site is [BioEM Academy](https://bioem-ir.github.io/biem-book/). The future link from BioEM.ir points to this project site.

## Local preview

Use Python 3.12 and Node.js 24 with npm on PATH. Create and activate a virtual environment with your shell's usual commands.

```sh
python -m pip install -r requirements.txt
python scripts/build.py --base-url /biem-book
python scripts/serve.py --base-url /biem-book
```

Open [the Persian homepage](http://127.0.0.1:8000/biem-book/), [the English homepage](http://127.0.0.1:8000/biem-book/en/), or [the development demo](http://127.0.0.1:8000/biem-book/development-demo/). New readers start in light mode. The same build and server commands with no base option serve the book at the root.

The demo exercises LaTeX equations, cross-references, BibTeX, a numbered figure, a responsive table, a harmonic-wave explorer and an assessment with feedback. It is an unlisted test page and contributes zero course progress.

## Verification

```sh
python -m pip install -r requirements-test.txt
python -m playwright install chromium
python tests/check_site.py --base-url /biem-book
node --test widgets/wave-model.test.mjs widgets/organs-model.test.mjs
python tests/organs_lesson.py --base-url /biem-book
python tests/browser_smoke.py --base-url /biem-book --screenshots _build/screenshots
```

On Linux the Playwright browser may also need system libraries. Use `python -m playwright install --with-deps chromium` on a CI runner. For an installed Chromium-based browser pass `--browser <absolute-executable-path>`.

The browser suite checks the home, chapter, lesson, atlas, and demo routes, independent sidebars, drawer keyboard focus, reading modes, color themes, search, widget outputs, and WCAG A/AA rules with axe. The build validates the book in strict mode and the output checker exercises internal links, fragments and stylesheets.

## Contributing

- [Architecture and maintenance](docs/architecture.md)
- [Content and image migration](docs/content-migration.md)
- [Lesson 1.1 import and equation conventions](docs/lesson-1-1-import.md)
- [Lesson 1.2 source and visual provenance](docs/lesson-1-2-import.md)
- [Lessons 1.3 and 1.4 source and visual provenance](docs/lessons-1-3-and-1-4-import.md)
- [Lessons 1.5 and 1.6 source and visual provenance](docs/lessons-1-5-and-1-6-import.md)
- [Lessons 1.7–1.9 source and visual provenance](docs/lessons-1-7-to-1-9-import.md)
- [Lecture colors and diagrams](docs/lecture-style.md)
- [Lesson 2.5 activities, source and media](docs/lesson-2-5-import.md)
- [Pages deployment and recovery](docs/deployment.md)
- [Third-party type and math assets](theme/static/THIRD_PARTY.md)

The course and project code are awaiting owner-selected licenses. Third-party components and images have their own terms.
