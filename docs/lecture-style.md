# Lecture colors and figures

The lecture palette adapts the amber, brick and navy accents from the Open-Photonics tutorial to BioEM's existing reader and dark theme. Use labeled callouts at points where readers need to recognize the role of the content at a glance. [Open-Photonics materials chapter](https://www.kithminrw.com/silicon-photonics-lasers-tutorial/part-1/ch4/)

| Lecture element | Light accent | Light fill | MyST class or directive |
| --- | --- | --- | --- |
| Worked example with assumptions and calculations | Amber `#8d550a` | Cream `#faf1df` | `lecture-example` on an admonition |
| Caution about an assumption, interpretation or exception | Brick `#a4352e` | Rose `#fae9e7` | `{caution}` or `{warning}` |
| Equation that the reader should be able to find again | Navy `#17273a` | Pale cyan `#e3f3f5` | `lecture-equation` on an admonition |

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
