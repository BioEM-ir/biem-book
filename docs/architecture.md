# Architecture and maintenance

## Publishing

Jupyter Book 2.1.7 provides MyST 1.11.0. The official book theme archive is pinned to 1.4.1 in `myst.yml`. Python requirements are locked for Python 3.12. Use `requirements.in` to identify the top-level dependencies when updating the lock.

`scripts/build.py` invokes the official strict static build. A small post-processing layer reads the MyST page manifest, takes the static article markup from each upstream page, and renders the academy shell with Jinja templates. Math, references, figure numbering, and table markup come from MyST. A failed marker or missing asset blocks assembly. Keep generated files in `_build`; the Pages artifact is `_build/academy`.

The shell uses static pages and native browser navigation. It publishes only assets referenced by the retained articles and the academy's own assets. This version ships locally tested JavaScript widgets in place of the upstream hydration runtime. Future MyST features that depend on hydration, such as AnyWidget, Thebe, or dynamic notebook execution, need a tested integration before their controls appear in the academy. Static Markdown and notebooks can use native MyST authoring features for references, code, figures, tables and equations.

- [Jupyter Book releases](https://jupyterbook.org/releases/jupyter-book/)
- [MyST web themes](https://mystmd.org/guide/website-templates)
- [MyST plugins and extensions](https://mystmd.org/guide/plugins)
- [MyST static hosting and base paths](https://mystmd.org/guide/deployment)

## Curriculum

Add chapters and lessons to the hierarchical TOC in `myst.yml`. Each lesson has a single `planned` or `published` tag. The chapter lists, sidebar, sequence links, search index and progress denominators derive from that TOC. Use headings for prerequisites and learning objectives inside the lesson until approved per-lesson metadata is available.

The demo route carries `noindex`, sits outside the public links and search index, and has no progress controls. Its model uses a fixed phase velocity of 1 m/s and shows a harmonic field on a 2 m interval at a fixed time. It illustrates the behavior of the publishing and assessment components.

## Accessibility and state

The site uses locally hosted Source Serif 4, Inter, JetBrains Mono and Vazirmatn. Set `lang="fa"` and `dir="rtl"` for approved Persian passages. The interface follows the device theme until overridden. At smaller widths, each sidebar is a dismissible keyboard-accessible drawer. Desktop sidebar preferences are remembered per reading mode. Theme and progress data use versioned browser storage and remain local to the device.
