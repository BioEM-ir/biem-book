# Lesson 2.2 import

The bilingual editions follow the supplied Molecular and Submolecular Foundations export through its 16 numbered sections, laboratory roadmap, assessment, homework and study checklist. The six display equations are numbered (2.90) through (2.95), continuing Chapter 2. The 13 inline equations retain their source notation. The pH equation uses standard LaTeX subscripts in place of escaped underscores from the export.

The 18 learning activities and the 20-question practice assessment run in the book reader. The molecular atlas uses the five sets of deposited coordinates included in the export. The laboratory notebook and study progress are saved in the reader, and the original water-dynamics video also plays from the offline edition.

The media inventory identifies 33 distinct images and the video. Embedded media retain their exact bytes. The complete liposome micrograph and size-distribution figure is shared under the publisher's CC BY-NC-ND 4.0 terms for noncommercial education. The inventory also lists the original image references. [Media inventory](../imports/lesson-2-2/image-inventory.csv) · [Liposome figure and license](https://www.nature.com/articles/s41598-025-03947-z)

The Persian edition uses a local machine-assisted draft with reviewed section headings, laboratory terminology and controls. [QuickMT English–Persian model](https://huggingface.co/quickmt/quickmt-en-fa)

Run `python scripts/import_molecular_lesson.py SOURCE_HTML` to regenerate the reader fragments from the checksum-verified export. The checked-in translation and media records supply the two editions and attribution. After building, run `python tests/molecular_lesson.py --source SOURCE_HTML` to check the source, browser interactions and offline reader.
