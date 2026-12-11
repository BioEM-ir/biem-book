# BioEM Academy contributor instructions

- Keep course prose in MyST Markdown or approved notebooks. Use the existing hierarchical TOC in `myst.yml`.
- Promote a lesson from `planned` to `published` after the course owner reviews the actual content, references and asset rights.
- Write math in LaTeX markup. Prefer MyST citations and labeled cross-references. Give figures an informative caption, alt text and source credit. Include scale bars and specimen context for experimental microscopy.
- Follow the [lecture style guide](docs/lecture-style.md) for worked examples, cautions, key equations, plots and original diagrams.
- Use explicit units, assumptions, and limitations in any simulation. Keep calculations testable without a browser. Use native input and disclosure elements for keyboard operation.
- Retain the source originals outside this repository. Add approved assets and their rights record to `assets/image-provenance.csv`. Third-party material keeps its original terms.
- Run the strict static build, output checks, widget tests and browser smoke suite before shipping routes or theme updates. See the README for commands.
