# Lecture colors and figures

The palette pairs navy text and links with blue example rules, orange cautions and gold key results. Use the book's justified paragraph style in both languages. English lesson prose and headings use KaTeX Main for the LaTeX-style Roman face, with Source Serif 4 as fallback. Persian prose uses Vazirmatn and headings use Playpen Sans Arabic. [Superconducting Quantum Circuits chapter](https://asipahigil.github.io/superconducting-quantum-circuits/notes/ch01-transmission-lines/) · [Metasurfaces book](https://metasurface-ir.github.io/metasurfaces-book/fa/)

| Lecture element | Light accent | Light fill | MyST class or directive |
| --- | --- | --- | --- |
| Worked example with assumptions and calculations | Blue `#3b7ea1` | Pale blue `#f4f7fb` | `lecture-example` on an admonition |
| Caution about an assumption, interpretation or exception | Orange `#d9661f` | Warm white `#fff5ec` | `{caution}` or `{warning}` |
| Equation that the reader should be able to find again | Gold `#fdb515` | Pale gold `#fff5e0` | `lecture-equation` on an admonition |

Use the shared styles in [site.css](../theme/static/site.css). The theme supplies the dark values automatically. Keep callout titles short, use the logical start edge for the colored rule, and allow labels and math to wrap or scroll at phone widths. Leave routine display equations in the main reading flow.

Use MyST's labeled math to cross-reference key equations. Example syntax follows.

~~~md
````{admonition} Key equation · Electric field from potential
:class: lecture-equation

```{math}
:label: electric-field-potential
\mathbf{E} = -\nabla\phi
```
````

In the electrostatic model, use {eq}`electric-field-potential`.
~~~

For new comparative plots use `--plot-blue`, `--plot-brick`, `--plot-ochre` and `--plot-ink` for the data series. Use `--plot-axis` for labels and `--plot-grid` for secondary guides. Reuse the same color across panels for the same quantity and identify series with labels, markers or line patterns. Label axes with quantities and units. For cross-sections, use light fills for context, stronger fills for the features under comparison, and scale bars when physical dimensions are shown. Preserve meaningful color encodings in existing scientific figures.
