# Content and image migration

Phase 1 includes an empty [migration manifest](content-manifest.yml) with a [JSON Schema](content-manifest.schema.json). The supplied workspace has 12 HTML lesson exports and two QA Markdown files covering chapters 1 and 2, including two Lesson 1.9 exports. They remain outside the publishing repository. Identify the approved versions and record content and asset hashes when migration begins.

For each approved lesson, preserve the original source externally, add an audit record, port the material, and verify Markdown, figures, equations, references and interactive behavior before switching the lesson status. Reading progress will count that lesson once it is tagged `published`.

## Homepage and atlas images

The handoff contained the original search descriptions. The later screenshot gives a visual reference for the requested 3D cell banner. The clipboard image has no embedded source metadata, and the original source and reuse terms are still unverified. Keep the screenshot external to the public site. The remaining preview image slots also await their exact sources.

Use [the provenance register](../assets/image-provenance.csv) to record the original URL, author, license, attribution, status and alt text. To publish an approved asset, put the original file under `assets/`, complete its row, and set its status to `licensed`. The build validates the record, copies the asset and displays the credit. Confirm permission for public hosting and redistribution in a public GitHub repository. Record any crop or modification in the attribution field.

A visually different alternative is available for approval if the exact image cannot be found. [Blausen Medical’s three-dimensional cell diagram, CC BY 3.0](https://commons.wikimedia.org/wiki/File:Blausen_0208_CellAnatomy.png).
