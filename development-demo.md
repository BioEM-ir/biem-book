---
title: Harmonic wave explorer
---

This development demo previews the lesson layout and controls. It is separate from the course syllabus.

## What you can try

- Compare the displayed wavelength and period as you change the frequency.
- Check the equation link, figure caption, and assessment feedback.

## Model

```{math}
:label: harmonic-wave
E(z,t) = E_0 \cos(2\pi f z/v - 2\pi f t + \phi).
```

See {eq}`harmonic-wave` and {ref}`wave-figure`. The conventions follow {cite:p}`openstax-waves`.

```{figure} assets/wave-snapshot.svg
:label: wave-figure
:alt: One spatial cycle of a cosine wave from positive amplitude through a trough and back.
:width: 560px

Original schematic of one spatial cycle, shown at a fixed time.
```

## Model parameters

| Quantity | Symbol | Unit |
| --- | --- | --- |
| Frequency | $f$ | Hz |
| Phase velocity | $v$ | m/s |
| Spatial position | $z$ | m |

```{note}
The demo uses a fixed phase velocity of 1 m/s.
```

## Try the model

The plot shows the field over a 2 m interval at a fixed time. The values under the plot follow from the selected parameters.

## Check your understanding

```{bibliography}
```
