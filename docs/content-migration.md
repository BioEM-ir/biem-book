# Content and image migration

Phase 1 includes an empty [migration manifest](content-manifest.yml) with a [JSON Schema](content-manifest.schema.json). The supplied workspace has 12 HTML lesson exports and two QA Markdown files covering chapters 1 and 2, including two Lesson 1.9 exports. They remain outside the publishing repository. Identify the approved versions and record content and asset hashes when migration begins.

For each approved lesson, preserve the original source externally, add an audit record, port the material, and verify Markdown, figures, equations, references and interactive behavior before switching the lesson status. Reading progress will count that lesson once it is tagged `published`.

## Homepage and atlas images

The handoff contained the original search descriptions. The later screenshot gives a visual reference for the requested 3D cell banner. The clipboard image has no embedded source metadata, and the original source and reuse terms are still unverified. Keep the screenshot external to the public site. The remaining preview image slots also await their exact sources.

Use [the provenance register](../assets/image-provenance.csv) to record the original URL, author, license, attribution, status and alt text. To publish an approved asset, put the original file under `assets/`, complete its row, and set its status to `licensed`. The build validates the record, copies the asset and displays the credit. Confirm permission for public hosting and redistribution in a public GitHub repository. Record any crop or modification in the attribution field.

The course owner approved a new original illustration for the banner. The built-in OpenAI ImageGen tool generated the cell cutaway. The WebP file preserves the generated composition and dimensions. The live caption identifies it as illustrative and links to the provenance credit. The separate diagram shows the direction and units of an applied electric field. [Banner asset](../assets/illustrations/eukaryotic-cell-banner.webp).

### Banner generation prompt

> Create one original, extremely detailed 3D medical-editorial illustration of a generalized animal eukaryotic cell for a university bioelectromagnetics website. Use a horizontal 3:2 canvas and direct the composition around one whole round cell, slightly irregular and optically translucent. The cell sits a little left of center, its entire silhouette visible with space all around. Show a carefully selected shallow cutaway from an elevated three-quarter viewpoint; preserve the full spheroidal form and the delicate transparent plasma membrane around it. The external environment is a clean off-white to icy-blue studio backdrop, with diffuse neutral lighting and a gentle contact shadow.
>
> Make the cell scientifically legible and densely detailed. Show one substantial lavender-purple nucleus offset slightly left with a double envelope, discrete nuclear pore complexes and a small visible nucleolus through a cut face. Closely wrap part of the nucleus in continuous blue cisternae of rough endoplasmic reticulum with tiny ribosomes on the cytoplasmic faces. Include an offset compact salmon-coral Golgi stack with separate flattened, gently curved cisternae, several small burnt-orange mitochondria with a double boundary and densely folded cristae, small transport vesicles, and a fine subtle network of cytoskeletal strands suspended in the watery cytoplasm. Give materials a finely granular, glassy and semitranslucent quality with biologically plausible proportions and visually distinct organelles. Aim for polished depth, lifelike microstructure and scientific clarity, with restrained color accents. The shape should feel like a whole cell rather than a bowl or a collection of oversized toy parts.
>
> Keep clear visual space in the upper-right corner for a separately rendered electric-field annotation. The artwork contains no lettering, arrows, scale marks, labels, fields, branding, watermark, interface, or surrounding objects. This is a deliberately illustrative scientific rendering.
