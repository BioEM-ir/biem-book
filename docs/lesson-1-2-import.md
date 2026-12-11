# Lesson 1.2 import

The original source HTML stays in the source archive. The two editions retain the original lesson sequence, all 250 TeX expressions, nine interactive labs, twelve exam questions, five homework problems with solutions, the completion checklist, and the downloadable finite-difference experiment. The 142 display equations continue chapter numbering at (1.55) and end at (1.196). Both editions share the same anchors.

The public image inventory records all original image slots and preview links. Public artwork uses credited source figures and original plots or schematics. The original source includes visible notes on how the offline export reconstructed its lab interfaces and homework solutions. The new stand-alone HTML downloads embed the adapted article, its artwork, local fonts, and its executable models. Linked external reading still requires internet access.

Regenerate the two checked-in lesson snapshots with `python scripts/import_wave_lesson.py PATH_TO_SOURCE_HTML`. Use `python tests/wave_lesson.py --source PATH_TO_SOURCE_HTML` to compare source TeX and exercise the built reader. The normal Pages build reads the snapshots directly.

The original teaching plots can be reproduced with `python scripts/illustrate_waves.py preview/lesson-1-2/media` in an environment with Matplotlib, NumPy, and Pillow.
