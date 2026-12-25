# Lesson 2.5 · From cells to organs

The [MyST article](../chapters/02-biology/cells-to-organs.md) contains the supplied English text and Persian headings. Both language routes use this article in their respective book readers. The Persian page identifies the language of instruction. Lesson 2.5 remains separate from the planned Lessons 2.3 and 2.4.

The source export and original standalone HTML stay outside the repository. The [manifest](content-manifest.yml) records the source checksum. The [inventory](../imports/lesson-2-5/image-inventory.csv) preserves all 65 original external preview links. These files are not hosted in this repository. A preview may expire or require access through the original provider.

The article includes 15 numbered sections, 20 activities, the conceptual exam, written questions, assignments, glossary and progress tools. The book embeds native KaTeX equations and continues the displayed numbering at (2.96). Each bioem25- paragraph identifies one component in [components.html](../imports/lesson-2-5/components.html). The publisher inserts each component at its position, builds a searchable outline and creates the downloadable reader. The download includes the locally drawn figures, controls and experimental samples. The reading links, microscopy viewers and Python dataset downloads require a connection.

The source paste preserved the initial states of the controls and one exam question. The standalone edition reconstructed the interactive diagrams, completed the truncated Python examples and supplied the remaining practice questions and answer guidance. These distinctions appear in the reader.

## Data

Lab 18 uses ECG1 from the first ten seconds of record 16265, sampled at 128 Hz. The header reports zero gain, so the activity retains digital counts. The data come from G. Moody, [MIT-BIH Normal Sinus Rhythm Database, version 1.0.0](https://doi.org/10.13026/C2NK5R).

Lab 19 compares baseline spectra for participants S001 through S003, channel Oz, runs 1 and 2. Each 160 Hz series was split into nonoverlapping 512-sample frames. After subtracting the frame mean, a periodic Hamming window was applied. One-sided power densities were averaged over frames. The alpha-band estimate sums 8–13 Hz bins times the 0.3125 Hz bin width. The data come from G. Schalk, [EEG Motor Movement/Imagery Dataset, version 1.0.0](https://doi.org/10.13026/C28G6P) and [Schalk et al., BCI2000 (2004)](https://pubmed.ncbi.nlm.nih.gov/15188875/).

Both datasets are from [PhysioNet](https://doi.org/10.1038/s44360-026-00096-z) and carry the [Open Data Commons Attribution License 1.0](https://opendatacommons.org/licenses/by/1-0/). The data and citations are also included in the interactive reader.
