---
title: "From cells to organs: brain, heart and kidney"
tags: [published]
---

*از سلول‌ها تا اندام‌ها: مغز، قلب و کلیه*

| Organ | Bioelectric mechanism | Illustration |
| --- | --- | --- |
| **Brain** | Neural electrical activity | [Coronal section of the brain ↗](https://images.openai.com/static-rsc-4/8ddLdj_7iWUODSx7WA-8WoKj1BBy5JeqkQSLD1e3QcFr5U1uFJP13ws2FF9DbH8INMJj0UJwQutdRgrgGM99QZmwIHVj4nUdr4C55ucbnB6mbFavo4MXYDzhFZ7t7nUTcZPs_hQUwjxJJEynWHj9iYmWseOKMk258VqPREXNqQwOiClawaVyx8fZY4zw2azD?purpose=inline) |
| **Heart** | Coordinated electrical excitation | [Cardiac conduction system ↗](https://images.openai.com/static-rsc-4/IjDmAZ3OhzKcGHuMY-6cpqR5UVWWNh-dM-ezEhUj2L3bX7wKaN4h--j_tWQG8wNKbOICeSi0rajzioPFx0JnJT11U9oa4kybO5JR5Z26BmnrKAU-Y-bgH2yH9XoJ786jgI0NbGf4dH7Vt3-oOCJ_WRzofln4RZnBVJRi-PGn8A0?purpose=inline) |
| **Kidney** | Directional ionic transport | [Kidney and nephron anatomy ↗](https://images.openai.com/static-rsc-4/8h3Ya7XZZKvqgSZLJ2FpXX98GLkvP7RfiVzMGxIRfXyHFhM--VniLIQwdPu_g0MmGNTmLWHhSPBeyeFY6WiW-ptvj0Y9O8Gvp2ZPTRg6tZNWb-0nccLpX38Eh51GnbiFsyrIJE6OF250x8GZ-l0-dMu0iYDcS3cCH7JLqQ4jspQ?purpose=inline) |

**Academic level** · Foundational physiology to tissue biophysics

**BioEM relevance** · High–Very high

**Estimated core study time** · 10–13 hours

**Prerequisites** · Chapter 1 and Lessons 2.1–2.4

**Principal disciplines** · Histology, electrophysiology and organ biophysics

```{admonition} Central scientific question
:class: lecture-example

How does biological organization generate macroscopic electromagnetic behavior?
```

bioem25-tools

(introduction)=
## Introduction — From microscopic mechanisms to macroscopic phenomena

In the previous four lessons, we established the biological foundations of living matter.

| Previous lesson | Knowledge we will now utilize |
| --- | --- |
| 2.1 — Cell biology | Cellular structure and organization |
| 2.2 — Molecular foundations | Molecular composition, water, ions and proteins |
| 2.3 — Mitochondria | Metabolically maintained electrochemical gradients |
| 2.4 — Membranes, pumps and channels | Membrane potential, ionic currents and electrical excitability |

Until now, our principal object of study has been the individual cell.

However, when an electrocardiogram records the heart's activity, it does not measure one cardiac cell. When a magnetoencephalography system measures brain activity, it does not ordinarily measure an individual ion channel.

These instruments detect the collective consequences of enormous numbers of biological electrical processes.

The transition from the cell to the tissue and organ is therefore one of the most important conceptual transitions in Bioelectromagnetics.

bioem25-fig1

(h72)=
## Scope and relevance filter

We will concentrate on the following material.

| Section | Subject | BioEM relevance |
| --- | --- | --- |
| [2.5.1](#s1) | Tissue organization and electrical compartments | Very high |
| [2.5.2](#s2) | Tissue heterogeneity and anisotropy | Very high |
| [2.5.3](#s3) | The nervous system and neuronal architecture | Very high |
| [2.5.4](#s4) | Axonal propagation and myelination | Very high |
| [2.5.5](#s5) | Neural populations and biological field generation | Very high |
| [2.5.6](#s6) | Biological origins of EEG and MEG | Very high |
| [2.5.7](#s7) | Cardiac tissue and electrical coupling | Very high |
| [2.5.8](#s8) | The heart's intrinsic conduction system | Very high |
| [2.5.9](#s9) | Cardiac excitation and calcium regulation | Very high |
| [2.5.10](#s10) | Biological origins of ECG and MCG | Very high |
| [2.5.11](#s11) | Kidney architecture and epithelial polarity | High |
| [2.5.12](#s12) | Renal ion transport and transepithelial potentials | Very high |
| [2.5.13](#s13) | Bioelectric sources, volume conductors and scale selection | Very high |
| [2.5.14](#s14) | Experimental and computational laboratories | Very high |
| [2.5.15](#s15) | Assessment and research preparation | Very high |

We will deliberately exclude detailed cognitive neuroscience, brain-region memorization, heart valve anatomy, general circulatory physiology, hormone-regulation pathways and detailed renal biochemistry.

Our subject remains **biology for Bioelectromagnetics**, not general human anatomy or medicine.

(s1)=
## 2.5.1 From individual cells to biological tissues

از سلول منفرد تا بافت زیستی

(h102)=
### A. What is a tissue?

A tissue is an organized assembly of cells and their surrounding extracellular components that collectively performs particular biological functions.

The important word here is *organized*.

A million randomly distributed neurons do not necessarily produce the same electrical behavior as a million neurons arranged into organized cortical layers.

Similarly, cardiac muscle cells cannot produce normal coordinated cardiac activity unless their spatial organization and electrical connections are appropriate.

Biological organization determines electromagnetic behavior.

**Image previews** · [Nervous tissue ↗](https://images.openai.com/static-rsc-4/flIEkAU0LTM1a3LC1_CicGbw6cGQkkhvjSoFcGUtM84M1A1XzfyPnbaiGR2d2DrJ8TexJPm29cBjdwajuxDv5MBMZrnYFGaIorm39Am4Xy-Yzv7flQhexEZovqlQ0zbwHCQWKT8nkugpuLrupHS7-bRhZd2kaJl5XgrPx80Y7Rw?purpose=inline) · [Cardiac muscle fibers ↗](https://images.openai.com/static-rsc-4/AmY3mb2gQH6IbQghSDr5sm5HRCBdqWvWRkILYQs0Z3fJSSksk50_nwIYLjzYfJFxF5DgF1eog-MGeQ5m1TSNJZ5YvRKrFN_bncU7vOeqS3PaGcf7xIJtgyRiY_p0aNTs4UXRnO48fcg6ml2Fc-fcmGJ288cX075SE2H22EP_OKY?purpose=inline) · [Kidney tubules and glomerulus ↗](https://images.openai.com/static-rsc-4/5nibzb6RAzcJeNJii4ooh0i7kmruHE7rXfDKO4PpuhgCd2xORoiKY34kQT3vxRzn8XvPtRE_PqQS70ynoto0kSUP1y8IC0_uqwVR6I47W_4RUxClUzgNp9dfxKavqsk-VO1MqIDfUJoDaW4xZseWNFhIm4AjH3C5q37nfH_uwIA?purpose=inline)

bioem25-fig2

(h124)=
### B. Three electrically important forms of tissue organization

There are four conventional primary tissue categories: epithelial, connective, muscular and nervous tissue. We will examine their electrically relevant features rather than study their general classification in depth.

[Pyramidal cells in the cerebral cortex ↗](https://images.openai.com/static-rsc-4/Afc2w_jU2F-psf1CC2246soi-HczB5u_ZKViNZFIVwyIjZErALgUBsM3zK7D1tnX1LadstAPiq2XDWKUmM8rBz7w7wZOwoeuCWrRyu6nGSvwS4b4SaHtxEPIOm3pdepcVs-STL1t_KlIIRdtLgDtu1I75KyL7ANOFds3disNeVkbIgQ5mWhXuet5S5Tgp6pZ?purpose=inline)

**Nervous tissue**

Contains specialized cells capable of receiving, processing and transmitting electrical and chemical signals.

Its spatial organization is particularly important for EEG, MEG and neural stimulation.

[Muscular tissue ↗](https://images.openai.com/static-rsc-4/G-274cOejBczxnJvzKovXRiKkwcnZhWKaEtXlUE8xE27NDcaDU3y8GgKxoSatqLOIdESFHLe8E0kY0Ihc_h-_JUNQuPq8tqZCEVjjB2nwVlTSWYOL4ISpFWO-80QDF72P5Ol4d84p42YD_ifxKoiv8gZ8LVfZYsyA_UjA2HWL6E?purpose=inline)

**Muscular tissue**

Converts electrical excitation into mechanical contraction.

Coordinated activation produces important bioelectric and biomagnetic sources.

[Kidney tubules ↗](https://images.openai.com/static-rsc-4/Jryx4rfO14mttPExXfdGEhij-Bd5Zv3bNgeUJK0RivJSyYNUL0je9R-QpuzM0kbx8KcHxpyVLzRrZAOWjzGVMLAP2Djep2J2I5Wpsr0dt5rmKhB3zdhAmIIQyiRJ0bW4cCymRUbi4O_waBCISVeAYm4olNwjxmiH1KIjBjXOZ6RWeTEOYWIyQVndJfSBp-b7?purpose=inline)

**Epithelial tissue**

Forms selective barriers between biological compartments.

Its cells can establish directional ion transport and measurable electrical potential differences.

[Elastic and collagen fibers ↗](https://images.openai.com/static-rsc-4/pIrLfc0UnNMDq0XtUqhUpGbxeuYs51M1iVJ1OvrbJDe-cL6aD74V9_s_IWdL-Wk46hpylmFvqR0wzE491oYAn0c-FmrDOJvgfEnaifaNiqo40NFUxiHznXdWeL80-VmZ2p1oVAU2bOIgfay6hWftHyQvBvgLwD3HOCACIN1tE74GEpY8YmfXDWtv12_aqZ-Z?purpose=inline)

**Connective tissue and extracellular matrix**

Important for determining the geometry, hydration and electrical pathways surrounding biological cells.

We will study only their effects on transport and electromagnetic material properties.

(h160)=
### C. Intracellular and extracellular compartments

In Lesson 2.4, we considered one cell in an aqueous environment.

In a tissue, that surrounding environment is itself spatially organized.

The following structures become important:

- Intracellular space: the fluid and molecular structures inside cells.
- Extracellular space: the environment outside cells, including interstitial fluid and extracellular matrix.
- Cell membranes: selective electrical boundaries separating these compartments.
- Intercellular connections: pathways that may permit direct electrical or molecular coupling.

bioem25-fig3

From an electromagnetic perspective, these compartments form an interconnected heterogeneous material system.

An applied current does not necessarily distribute equally through all regions.

Nor does a biological current generated by one cell remain confined to that cell.

(lab1)=
### D. Virtual laboratory 1 — Tissue architecture explorer

(h183)=
#### How tissue organization determines electrical pathways

bioem25-activity1

This is an architectural schematic, not a computed electric-field distribution.

The critical lesson is that the same constituent molecules can produce different effective electrical behavior when arranged differently.

(s2)=
## 2.5.2 Tissue heterogeneity and electrical anisotropy

ناهمگنی و ناهمسانگردی الکتریکی بافت‌ها

In Chapter 1, you learned about homogeneous and heterogeneous electromagnetic materials, as well as isotropic and anisotropic constitutive relations.

Biological tissues provide a particularly important physical realization of these concepts.

Our objective here is to understand **which biological structures are responsible for these material properties.**

(h203)=
### A. Why is biological tissue heterogeneous?

[Muscle cross section ↗](https://images.openai.com/static-rsc-4/7N0kwZwS0VbUJawb547xT6NG5k5cf0nhJhzKF-bxEv3ne2xDIbbqzyZph8QlzLo7b0mhAt7x4J679d--1lSIjSKmHeF5HqQBxJsa7HsUZ8lmw5JlSs-KBcd8StxR4-V3JaVqTJNrtdOXHqC9jf7vTD6xZohaGvY9PFl3jxh2_60?purpose=inline)

**Muscle tissue**

Contains elongated cells, blood vessels, extracellular fluid and connective tissue.

[Gray and white matter ↗](https://images.openai.com/static-rsc-4/3oPH79oW3OYshBz0ffdW5S_fex11bsgQOOTpAR7aq4AgTQJvSiKC6-OdniqLKSJYc_PlqdIZpmiN8NLt-3QTnbtWIPYePXHajx7POkEIRq6KhoXigD1bytZqot6h0Fwu-PHZSswC1T6HHkAb162AqVsAu38pC6nhIP4mFJ2maDM?purpose=inline)

**Brain tissue**

Contains neuronal structures, glial cells, myelin, extracellular spaces and vascular networks.

These regions differ in their:

- Water and electrolyte concentrations.
- Lipid content and membrane organization.
- Cellular dimensions and orientations.
- Extracellular volume fraction.
- Protein composition and molecular organization.

As a result, their electrical conductivity, dielectric permittivity and optical properties differ.

Even within a single organ, it is generally insufficient to assume that every region possesses identical electromagnetic properties.

(h229)=
### B. Why are some biological tissues anisotropic?

Consider an elongated muscle fiber.

Current traveling along its longitudinal direction encounters a different anatomical arrangement from current traveling perpendicular to it.

bioem25-fig4

The transverse direction may require current to travel around cell boundaries, cross membranes capacitively or follow relatively restricted extracellular pathways.

The longitudinal direction may provide more continuous conducting pathways.

This biological structure can produce direction-dependent effective conductivity.

The same principle is important in organized nerve-fiber bundles and myocardial tissue.

(lab2)=
### C. Virtual laboratory 2 — Interactive electrical anisotropy

Recall the constitutive relation from electromagnetics:

```{math}
:label: organs-equation-96
\mathbf J=\boldsymbol{\sigma}\mathbf E.
```

For a simplified two-dimensional tissue with fiber-aligned principal axes,

```{math}
:label: organs-equation-97
\boldsymbol{\sigma}= \begin{pmatrix} \sigma_\parallel&0\\ 0&\sigma_\perp \end{pmatrix}.
```

The component of conductivity along the applied field is

```{math}
:label: organs-equation-98
\sigma_{\mathrm{dir}} =\sigma_\parallel\cos^2\theta+ \sigma_\perp\sin^2\theta.
```

We are using familiar electromagnetic mathematics rather than deriving tensor theory again.

(h261)=
#### Directional electrical behavior of organized tissue

bioem25-activity2

```{caution} Model assumptions
Homogeneous effective tensor model with illustrative conductivity parameters and a unit-magnitude applied field. Values are not attributed to a specific measured tissue or frequency.
```

(h295)=
#### Scientific interpretation

Set both conductivities equal.

The current density becomes parallel to the electric field, regardless of its direction.

Next, increase longitudinal conductivity relative to transverse conductivity.

For an oblique electric field, the direction of current density moves toward the preferred tissue direction.

This illustrates an important physical consequence of biological organization: in anisotropic tissue, **the direction of electrical current need not coincide with the direction of the electric field.**

(h307)=
### D. Where do actual tissue parameters come from?

**Image previews** · [Anatomical tissue model ↗](https://images.openai.com/static-rsc-4/NhBD0eRdAz-fw2n5c16LtLtwFBtz-l-LXXbhY-XX80Ft0NHPhrskL1fuYPIlgVaxACpsmZTNbFO6vKnlwamp4Rc3GRGLZ-vnLHb6E7oUZLzhlx06TOWIrwbjZ5VWmvZecNMv4Ae8MtulBKzfaUMoLvIH9JPiZfjAeuky16p5r6c?purpose=inline)

**IT'IS Foundation — Tissue Properties Database**

A scientific resource for tissue-specific electromagnetic and thermal parameters.

[Explore the tissue database](https://itis.swiss/virtual-population/tissue-properties/database?utm_source=chatgpt.com) · [Low-frequency conductivity data](https://itis.swiss/virtual-population/tissue-properties/database/low-frequency-conductivity?utm_source=chatgpt.com)

The database provides parameterized dielectric-property data and separate low-frequency conductivity information.

We will use these resources extensively in our later electromagnetic material modeling chapters.

For now, remember that biological conductivity and permittivity are not universal constants independent of tissue structure, frequency and measurement conditions.

(h329)=
## Part I — The brain and nervous system

مغز و دستگاه عصبی

(s3)=
## 2.5.3 The nervous system and neuronal architecture

(h335)=
### A. What is the nervous system?

The nervous system is a biological information-processing and communication system.

It utilizes both electrical and chemical mechanisms to receive signals, coordinate physiological functions and produce responses.

It consists of two broad divisions.

[Central nervous system ↗](https://images.openai.com/static-rsc-4/LznmON8F1NakD4NDT9xdmYijDmjMzH_nWFGNkihOiAcokEQR_NlEXibVUk-OQZN1d7FJ2ecyalv5FYzIkeR20i4M9HF-39zx8bRbX4xqmbFJY1z50WPyjLBNs6_d66nXlWOkIexxtnHHFdMyqGdJBUTgew8VVCcI34ei1MlJYlc?purpose=inline)

**Central nervous system (CNS)**

The brain and spinal cord.

[Peripheral and central nerves ↗](https://images.openai.com/static-rsc-4/01hxZNxOSrO5oE6uHhqsTzMUIAG3r4qibdakb1_UpMUKZiq20y-m4Aj-jIQGuHzuc3TqzYMuIPnrRwwj1Z7488-UHmkGXgV5zYu7dLijzyri7sqX9JHX6IUzug8EsUMiCKUaKfv8tt8nbP48N_Pa85M4LLgjBaQCNCz2DWAIXIY?purpose=inline)

**Peripheral nervous system (PNS)**

Nerves and associated structures outside the brain and spinal cord.

Both are important to BioEM.

The central nervous system provides major biological sources for EEG and MEG. Peripheral nerves are particularly important in electrophysiological measurements, electrical stimulation and neuromuscular interfaces.

(h359)=
### B. Neurons and glial cells

Nervous tissue contains two principal classes of cells: neurons and glial cells.

A neuron is specialized for receiving, integrating and transmitting signals. Glial cells contribute to the extracellular environment, metabolic support, insulation and many regulatory functions.

**Image previews** · [Branching neuron ↗](https://images.openai.com/static-rsc-4/ZYSaeX044XL6fMwws9pksn5fwIODwSigC07L5mLoMAM2Ufo_y2qauNa0_m-HyEsKz83-ko6kEvu2FmKEsJdSganInKXJXXkTl-t1TizatptsK9yPZZKDFkhpKa4nF7F-KkyLdmGbMh3jSGtrIY5MDqPirilf4EB2TyHMvQNutT0?purpose=inline) · [Neural tissue with fluorescent labels ↗](https://images.openai.com/static-rsc-4/jMLb-Yis992CxYwF-LEjwE6oP9mEqtiU5l5e5u8FBEfXhu6Qnh5qspenPbiy93nDn2cmtq0G3qM3_od7F8TFe2qp1gIaF6C6cnXNkYtiMXgpugUxGfefByUVU7BdhPtViqBZsGFZ3jc2BtdkyOIPMQpkg6OLw5Dbe2OGoI10caE?purpose=inline) · [Neural cells and processes ↗](https://images.openai.com/static-rsc-4/t11W8GQTtOoChhdhkSzmzW4DtTY7bpaOnD2zsnjKa465hRjmDRH26It5lehXpqdAYZPpB7mtyE9pD-smxaCuR_Odezwufsgs76ZWcKKTTR6Mlvk_sIYKupPxl9j2kjVXZiFlro1TKMp4YrE5vwIIGsUIMfk4yI-61PWIhJ-aK0A?purpose=inline)

The glial cells we particularly need for BioEM are:

| Cell type | Relevant biological function |
| --- | --- |
| Astrocytes | Regulation of the extracellular ionic environment, including potassium homeostasis |
| Oligodendrocytes | Formation of myelin around CNS axons |
| Schwann cells | Formation of myelin around peripheral axons |

We will not study the complete cellular classification of glial cells. Our concern is how their activity and organization affect electrical communication.

Foundational reference: [OpenStax — Nervous Tissue](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-2-nervous-tissue?utm_source=chatgpt.com).

(h385)=
### C. The electrical architecture of a neuron

The typical neuron has several spatially distinct regions.

**Image previews** · [Anatomy of a neuron ↗](https://images.openai.com/static-rsc-4/_Ar2aDd8BRZqzU2QOQ-2icbOE_qbwhbmVA5MIEoY7crEH9Sls2Fk37yap3boQDEn6ufmuIhu0Y1GmmCmehXEG8M-_Z-2pz9ihboHbEaAfEQ6TXMJjIHcrfHkmNmNs2IlTGJ_colAOfnTki2DXDz0M3PHSnuTbzwtLGe21XI-4k4?purpose=inline)

[med.libretexts.org](https://med.libretexts.org/Sandboxes/Team_Sandbox%3A_Anatomy_and_Physiology_%28OERI%29/11%3A_Nervous_Tissue_and_Organization_of_the_Nervous_System/11.03%3A_Anatomy_of_Nervous_Tissue?utm_source=chatgpt.com)

Unlike the approximately spherical cell used in Lesson 2.4, a neuron may possess extended branching structures and an extremely elongated axon.

This geometry changes how currents distribute, how voltage varies spatially and how signals propagate.

(lab3)=
### D. Virtual laboratory 3 — Interactive neuronal anatomy atlas

(h399)=
#### Explore the electrically functional regions of a neuron

bioem25-activity3

```{caution} Model assumptions
Conceptual anatomy; structures are not drawn to scale.
```

(h413)=
### E. Authentic three-dimensional neuronal structures

Real neurons are considerably more complex than standard textbook diagrams.

**Image previews** · [Neuronal reconstructions ↗](https://images.openai.com/static-rsc-4/KS5BGT0YEXyVeemqdXpR-8ggF3A_CxVhG65uGJ8iLz-oFqXyR_x_LSEktswSZ2H7clRaklP71VLrLnv5pBs_8hsAo8ahEXO-DpF_cmmewYiACupRdhWlqhrdjtPqblNKH7yuPL5wPAi9IjPbGljCDsxHnM00WL4AlUqgLNYzxek?purpose=inline)

**Allen Brain Atlas — Cell Types Database**

Experimentally reconstructed neuronal morphologies and electrophysiological measurements.

[Explore real neurons](https://celltypes.brain-map.org/?utm_source=chatgpt.com) · [Computational data-access documentation](https://alleninstitute.github.io/AllenSDK/cell_types.html?utm_source=chatgpt.com)

The database provides experimentally measured electrical responses, three-dimensional neuronal reconstructions and computational models for selected cells.

(h433)=
#### Required activity

Choose one pyramidal neuron and one neuron with a substantially different branching morphology.

Examine their reconstructions and electrical response recordings.

Compare the number and orientation of their dendrites, the distribution of axonal branches and their responses to injected current.

Ask yourself:

Would a spherical equivalent-circuit model be equally appropriate for both of these neurons?

The answer depends on what you are trying to predict. It may adequately describe some whole-cell measurements while failing to describe the spatial origin of extracellular electrical fields.

(s4)=
## 2.5.4 Axonal propagation and myelination

انتشار پیام عصبی و میلین

In Lesson 2.4, we studied how an action potential is generated at one membrane region.

Now we need to understand how the electrical excitation travels along an extended biological structure.

(h455)=
### A. An action potential is a regenerative biological process

**Image previews** · [Axonal current pathways ↗](https://images.openai.com/static-rsc-4/qNfoSZS2Ac43G_Wtms_TsG0RsA-VMI-MIxZcT0CLD0aMsaCpM7iwLIgyEnELSm77YktXr0i5NBmvuSzkJSPFfugCBPrtUX5N_vVfTO99_LZWN-iUu4O62t0T_T8AcwQuxgjHkWSpE4kqa_KaeUmxw0obcdB_QQrjxSf6s_bA3uA?purpose=inline)

[quizlet.com](https://quizlet.com/gb/852158607/factors-that-affect-the-speed-of-conduction-flash-cards/?utm_source=chatgpt.com)

Consider one region of an axon becoming depolarized.

The resulting voltage differences drive local intracellular and extracellular currents. These currents influence adjacent membrane regions, potentially activating their voltage-gated channels.

New action potentials are generated successively along the axon.

The electrical excitation is therefore regenerated using the electrochemical free energy already maintained in each membrane region.

This differs fundamentally from a passive electromagnetic wave traveling through a conventional dielectric waveguide.

Although Maxwell's equations remain valid, the observed millisecond-scale neural impulse is principally governed by active membrane kinetics and distributed electrical transport.

It is not a light-speed electromagnetic pulse, nor does a single sodium ion travel from one end of the axon to the other at the action-potential propagation velocity.

(lab4)=
### B. Virtual laboratory 4 — Regenerative electrical propagation

(h477)=
#### Follow electrical excitation along an axon

bioem25-activity4

```{caution} Model assumptions
Step-through biological mechanism, not a numerically solved action potential. Internodal currents and refractory states are simplified.
```

(h497)=
### C. What is myelin?

Myelin is a multilayered lipid-rich membrane structure formed around certain axons by specialized glial cells.

In the central nervous system, oligodendrocytes produce myelin. In peripheral nerves, Schwann cells produce it.

**Cross-sectional ultrastructure**

Examine the layered myelin surrounding an axon.

**Image previews** · [Myelin and nodes of Ranvier ↗](https://images.openai.com/static-rsc-4/j29eC0FoSXykzPlfWlL1m2n8jDj983d734FfUvvNHMeVUzn0cYC2-AtPI2x-plrMd5szZaaqicKmc10uBemRlIh--jZdl_sofuZCQFvJ4UNQIX2Nl3skuNs_GbEhgrOgE6sFA96WOO2HtSpC_1h9Uqq5F269AEYdKxGVGZwX6bE?purpose=inline)

**Longitudinal organization**

Myelin-covered internodes are interrupted by short exposed nodes.

Myelin produces two electrically important effects:

| Electrical quantity | General effect of myelination |
| --- | --- |
| Effective transverse membrane resistance | Increases |
| Effective membrane capacitance | Decreases |
| Internodal current leakage | Decreases |
| Distance over which depolarization spreads effectively | Increases |
| Propagation velocity | Generally increases for comparable fibers |

The active regeneration of a signal at successive nodes is called **saltatory conduction**.

The current between nodes remains continuous. The apparent jumping refers to the locations of active action-potential regeneration.

(lab5)=
### D. Virtual laboratory 5 — Physical intuition for myelin

We will employ a reduced passive cable model.

Let $r_m$ denote membrane resistance per unit length in Ω·m, and $r_i$ axial resistance per unit length in Ω/m.

For a uniform passive cable, its characteristic spatial length is

```{math}
:label: organs-equation-99
\lambda=\sqrt{\frac{r_m}{r_i}}.
```

Under an idealized steady-state semi-infinite cable approximation,

```{math}
:label: organs-equation-100
\Delta V(x)=\Delta V(0)e^{-x/\lambda}.
```

We will derive the full time-dependent cable equation in the later electrophysiology chapters.

(h549)=
#### Passive spread of voltage along a biological fiber

bioem25-activity5

```{caution} Model assumptions
Illustrative passive steady-state model with reference λ = 0.5 mm. It isolates the effect of resistive properties; it does not calculate myelinated action-potential velocity or account for nodal regeneration and capacitance dynamics.
```

Increasing membrane resistance permits passive voltage disturbances to extend farther along the fiber.

Increasing axial resistance has the opposite effect.

This gives us a physical explanation for why myelin and axonal diameter can influence electrical propagation.

(h583)=
### E. Representative conduction velocities

Approximate educational comparison of different peripheral nerve fibers. Actual velocities depend on diameter, temperature, myelination and physiological conditions.

- **Unmyelinated C fibers** · 0.5–2 m/s
- **Thinly myelinated Aδ fibers** · 5–30 m/s
- **Large myelinated Aα fibers** · 80–120 m/s

Notice the enormous difference in propagation velocity between biological fiber types.

The relevant variables are not simply the speed of electromagnetic waves in water or the dielectric permittivity of the axon.

They include membrane capacitance, channel kinetics, axial resistance and myelin organization.

(s5)=
## 2.5.5 How neural populations generate electromagnetic fields

This is arguably the most important neuroscience section for our BioEM course.

Understanding an individual action potential is necessary, but it does not explain how electrodes positioned outside the brain can detect neural activity.

For that, we must understand the spatial organization of biological current sources.

(h613)=
### A. Synaptic activity and transmembrane currents

**Image previews** · [Synaptic transmission ↗](https://images.openai.com/static-rsc-4/Q51ARmxFgZcgdsPKa3E_NpURTjNN1oUS7UMkuGIoVeF-X8I5z88L2lJpoPPjCq1TY5efcG9T8E3HHhRrOyfy2CMOXnwSneKa090XVLna0LyoRrgM78ljCGM73rUEmWxwWM1hNFgDouwST6XW-BfMYvvFvVNbOYJ5-p_sjGaw_f8?purpose=inline)

[neurophys.org](https://www.neurophys.org/wiki/Basic_Neurophysiology?utm_source=chatgpt.com)

When an action potential arrives at a typical chemical synapse, calcium channels in the presynaptic terminal open. Calcium entry can initiate neurotransmitter release.

The released molecules bind to receptors on the receiving neuron.

Some of these receptors directly regulate ion-conducting pathways. The resulting ionic current produces a local change in the postsynaptic membrane voltage.

This is called a postsynaptic potential.

Two functional categories are particularly relevant.

| Type | Biological effect |
| --- | --- |
| Excitatory postsynaptic potential (EPSP) | Generally increases the likelihood of neuronal excitation |
| Inhibitory postsynaptic potential (IPSP) | Generally decreases the likelihood of neuronal excitation |

An inhibitory response does not necessarily require membrane hyperpolarization. Increased membrane conductance can also reduce the effectiveness of simultaneous excitatory inputs, a mechanism called shunting inhibition.

The important point for BioEM is that synaptic activity creates spatially distributed membrane currents.

(h638)=
### B. Current sources and current sinks

Consider an excitatory synapse on the dendrite of a neuron.

If positive ions enter the dendrite, this membrane region acts as a **current sink from the perspective of the extracellular space**.

Elsewhere, return currents cross the neuronal membrane, producing extracellular current sources.

bioem25-fig5

The neuron and surrounding electrolyte form a closed electrical-current system under the relevant quasistatic approximation.

A current sink is not a location where electric charge simply disappears.

It represents current leaving the extracellular compartment and entering another compartment.

Likewise, a current source represents current entering the extracellular compartment.

(h656)=
### C. Why are pyramidal neurons so important?

**Image previews** · [Pyramidal cells and current flow ↗](https://images.openai.com/static-rsc-4/Pvp-J6jDLwNiW_l1tlbHSsP2WR6TzhQdHmE4KHUhAI8DR-gff62-nmkLcraFFZxRoD5YwmNWzCU84QclICHipvBMeXTIBS83H-IJAoyLqJq93FulGt7qZw9DWhTSkXghxqql-4eqzexmUvFGldMpdAlHlgDQ6ozHT7eOVmrdMnc?purpose=inline) · [Cortical layers ↗](https://images.openai.com/static-rsc-4/hdXRkrUSntYu7tlbOhWRywkd4qf98qwQbpMfiSWHtm_SNGlVRKsRCB26r_GhNzfGWO5SvEFLMt0R8Vs_4p14uF30wmCZQxVPZn1B1eMa7hTWo1PrUl2G8jGGcxDJd02Xh4AsK3zTbpHBSPDAWCfnS5Bq1U32jZEXLw7sf4833WY?purpose=inline) · [Layers and current pathways in the head ↗](https://images.openai.com/static-rsc-4/FC4LpvmpNwEsLPmGTmx-r3YrePUNjW5A_ADauTaaxOl96lKfE7fHPP_toAcubTd5ppOl8ribarcpVvT-iYOZOE6Fx458KH_VbwQDv0Ku2_3ULlGF0xD6zK1XMEJVZ294BnqD-FyHHIfo7XgJXD_dp-8Fl5JyGuCtSwikLkpGADM?purpose=inline)

Pyramidal neurons are important projection neurons found in regions such as the cerebral cortex.

They generally possess elongated apical dendrites and a characteristic spatial orientation relative to the cortical surface.

Their organized geometry allows the electrical effects of different membrane regions to be spatially separated.

When many neighboring neurons receive appropriately synchronized synaptic inputs, their extracellular field contributions can reinforce one another.

This is a principal biological mechanism underlying EEG and MEG. Synaptic transmembrane currents are major contributors, although action potentials and other membrane currents can also contribute to extracellular signals.

(h682)=
### D. Open-field and closed-field arrangements

Imagine two different neuronal populations.

**Aligned, open-field arrangement**

The elementary current-dipole contributions can add constructively.

**Cancelling arrangement**

Differently oriented contributions can produce a smaller net far-field source.

These simplified arrangements explain why the number of active neurons alone does not determine the amplitude of an extracellular signal.

A highly organized population may generate a stronger measurable signal than a larger but less coherently organized population.

(h698)=
### E. Current-dipole moment

For two idealized current elements, one source and one sink, separated by a displacement vector $\mathbf d$ pointing from sink to source, the current-dipole moment is

```{math}
:label: organs-equation-101
\boxed{\mathbf p=I\mathbf d.}
```

Its SI unit is A·m.

Do not confuse it with the electrostatic charge-dipole moment from Chapter 1, whose unit is C·m.

For a population of neurons represented by elementary current dipoles,

```{math}
:label: organs-equation-102
\mathbf p_{\mathrm{total}} =\sum_{n=1}^{N}\mathbf p_n.
```

Their orientations and instantaneous activities determine the total.

(lab6)=
### F. Virtual laboratory 6 — Collective neural source formation

(h716)=
#### Why neuronal alignment and synchrony matter

bioem25-activity6

```{caution} Model assumptions
Analytical teaching approximation: equal elementary moments of 2 pA·m, a Gaussian angular spread and a synchronously contributing fraction. The remaining activity is assumed to cancel on average. This does not predict actual EEG or MEG amplitude and omits finite-population fluctuations and tissue geometry.
```

(h740)=
#### Suggested experiment

Keep the number of neurons fixed and reduce their synchrony.

The estimated coherent moment decreases.

Next, keep synchrony fixed and increase the orientation spread.

Again, the coherent moment decreases.

Finally, increase the number of elementary sources without changing their organization.

This demonstrates the distinction between neuronal activity, coherent population activity and measurable field strength.

(s6)=
## 2.5.6 Biological origins of EEG and MEG

منشأ زیستی سیگنال‌های EEG و MEG

(h758)=
### A. Understanding the anatomy of the brain as an electromagnetic medium

**Image previews** · [Layers and current pathways in the head ↗](https://images.openai.com/static-rsc-4/FC4LpvmpNwEsLPmGTmx-r3YrePUNjW5A_ADauTaaxOl96lKfE7fHPP_toAcubTd5ppOl8ribarcpVvT-iYOZOE6Fx458KH_VbwQDv0Ku2_3ULlGF0xD6zK1XMEJVZ294BnqD-FyHHIfo7XgJXD_dp-8Fl5JyGuCtSwikLkpGADM?purpose=inline)

[pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC9540452/?utm_source=chatgpt.com)

For our course, five anatomical regions deserve particular attention.

| Region | Bioelectromagnetic importance |
| --- | --- |
| Cerebral gray matter | Contains neuronal cell bodies, dendrites, synapses and other structures contributing to bioelectric sources |
| White matter | Rich in myelinated axons; often exhibits direction-dependent electrical properties |
| Cerebrospinal fluid (CSF) | Relatively conductive ionic fluid that influences current redistribution |
| Skull | Relatively resistive, heterogeneous bony structure affecting scalp potential distributions |
| Scalp | Conducting biological tissue through which electrical measurements are made |

The cortex is folded into raised regions called gyri and recessed regions called sulci.

This folding changes the orientations of neuronal populations relative to the head surface.

Consequently, anatomy affects both EEG and MEG measurements.

(h780)=
### B. What does EEG measure?

**Image previews** · [Electrode cap ↗](https://images.openai.com/static-rsc-4/uoykmh0JOqc8L4ALllZ66Nf1iEj6Uh6QCMxrwmt7SV-DSF93srb79Z_kjCgO-yyaWj9QuxNG9oY0KyFZaedhIlBAucoNmbba3CDf7oaTpvKY1umUOLSk1ra4AMfKaSibRCrfQYD3ei6eYRVQpl6WFVZRTKZ4VW0cmrURu1DbJDI?purpose=inline) · [EEG traces ↗](https://images.openai.com/static-rsc-4/vY1FgOn8E2WCY4XI4hJkQnW2fTI4t_qmqVNRMpa4faBVpk8NNGPxZGze9-z9Vt6FM8hDMP9vC9F0A15JSSAgjL3ukaP-pwF6bA_CQJqxj-y6XINtFCXjyUg2kvBaKuagLkQ6FlcGQrgYZrFcYp-MDiw-FXD2xX_Hx_MqUus5quA?purpose=inline) · [EEG recording setup ↗](https://images.openai.com/static-rsc-4/0YR5bFpqr0S54897NaILJzMiG9P5INRtGdSACl6hJsQDZBwAuXJXwuk6XccClUH_V8WWMEWBc61V2gi9yk1aoEmmUow4B8SNORcwwgIQ-wKI8YRXEaXcKvI-i0H8scse4jjquNvDpXiFLXYoIOmhESOmlPalumsdDXHtf9u2dww?purpose=inline)

Electroencephalography, abbreviated EEG, measures electrical potential differences using electrodes, commonly placed on the scalp.

It does not directly measure the transmembrane potential of individual neurons.

A single neuronal action potential may involve a voltage change of approximately 100 mV, while scalp EEG signals commonly lie in the microvolt range.

The difference in scale arises because EEG is a remote measurement of distributed sources through a complex biological conductor.

Source orientation, cancellation, depth and the electrical properties of the head all influence the recording.

(h800)=
### C. What does MEG measure?

**Image previews** · [MEG scanner ↗](https://images.openai.com/static-rsc-4/gIkwCx3HRURY77l37S0b1YKq8VYYS1LuSHGKrJndDHLwt_eeFe9KL7CAZktx1gFsSDUc13lrDehPQXHP5yz4abGcHB7fgo12yJPIUQZAcodomqyR00X7htOE7drkGUl8SEw4gNECf8coGSrZ0wWwilXPnbU6x8bWwjUMPgOZnp0?purpose=inline) · [Wearable MEG ↗](https://images.openai.com/static-rsc-4/W1IhnKTxxbo43x5eVZnypfOQG3zcBaR-flIVFAJkBYtOwtLHQmjCTlEqqYX6vb2cHHqc_Cyt2HhuJ7-CBnF6iKAPYZ2WaQmTSvdkDLaZh8ZKf88egdTgaFx3DiRIpS7lMzOBeyRZQGCjnmzJ32HQ_lUlr8yYuemLln1ilZkyDt0?purpose=inline) · [Magnetic sensor comparison ↗](https://images.openai.com/static-rsc-4/OkjrlQuMyyvupiDNbHdwbB2eFp5b93FIuVUcs8SuZy7sXR1WJxT7kpBPLl2dpUW_BxtJeM__vVc5olAYHMam4BdVXFORl5NH_eS4cPZRni3SrElLr7aChrC3scFNb6ZkwyL0Lj6kRBV0cudZ6q0ThyhvJRBn3w4zcPda4SNCeJg?purpose=inline)

Magnetoencephalography, abbreviated MEG, measures magnetic fields associated with neural electrical activity.

These fields are extremely weak, often on the femtotesla-to-subpicotesla scale for measured brain signals.

Specialized magnetic measurement systems are therefore necessary.

The biological origin remains related to the spatial and temporal organization of neural currents. We will study the detailed magnetometer physics and biomagnetic forward problem in subsequent chapters.

(h818)=
### D. Source orientation

In an ideal spherical head model, a radially oriented current dipole produces no external MEG signal, whereas a tangential source can produce one.

The real human head is not a perfectly symmetric sphere. Approximately radial sources are therefore not necessarily completely invisible to MEG.

EEG can detect contributions from both radial and tangential sources, subject to its own geometry-dependent sensitivities.

**Image previews** · [Dipole orientation and scalp maps ↗](https://images.openai.com/static-rsc-4/V-Nbbwh7Cl3wpsEP167TXeU0kKB7e_1wdUG0kAlU7CqO0F_Mv7g-EggTre2i0zJK6g-LcqGbGYgFitLmJmKwRcFZVg053-ILK7ExlYX2KZ-0eYsjYQfSbX0WmHkChb7irc8EuND40SxM7EMGRWPHR5HD1yiFKii65WgyTxnUxwU?purpose=inline)

[frontiersin.org](https://www.frontiersin.org/articles/10.3389/fneur.2019.00855/full?utm_source=chatgpt.com)

(lab7)=
### E. Virtual laboratory 7 — Source-orientation sensitivity

(h838)=
#### Radial and tangential neural source orientations

bioem25-activity7

```{caution} Model assumptions
Displays the geometrical projection sin(θ), illustrating the radial-null property of an ideal spherical MEG model. It does not calculate an actual sensor reading or EEG sensitivity.
```

This is an important lesson for an electromagnetic engineer: biological source orientation is not a minor anatomical detail. It is an essential part of the measurement problem.

(h854)=
### F. Comparison of neural electrical measurements

| Technique | Measured quantity | Measurement region |
| --- | --- | --- |
| Intracellular recording | Membrane potential relative to extracellular reference | One cell or cellular region |
| Extracellular spike recording | Local extracellular voltage | Near active neurons |
| Local field potential (LFP) | Extracellular voltage reflecting local and distributed contributions | Within neural tissue |
| Electrocorticography (ECoG) | Electrical potential differences | Cortical surface |
| Electroencephalography (EEG) | Electrical potential differences | Commonly scalp surface |
| Magnetoencephalography (MEG) | Magnetic field or field gradient | Outside the head |

These are related observations of biological electrical activity, but they are not interchangeable.

A measurement closer to the source generally provides different spatial information from a measurement through the entire head volume conductor.

(h869)=
### G. Neural oscillations

Neuronal populations can exhibit rhythmic activity arising from interactions between excitation, inhibition and other network mechanisms.

Commonly used EEG frequency-band labels include the following.

- **Delta** · 0.5–4 Hz
- **Theta** · 4–8 Hz
- **Alpha** · 8–13 Hz
- **Beta** · 13–30 Hz
- **Gamma** · Above 30 Hz

bioem25-fig6

We will study the signal processing of these measurements in the appropriate future chapter.

For now, the essential biological understanding is that neural oscillations reflect collective physiological processes, not the resonant frequency of an isolated electromagnetic antenna.

A measured 10 Hz EEG rhythm does not imply that individual neurons necessarily fire exactly ten action potentials per second.

(h903)=
## Part II — The heart and cardiac bioelectricity

قلب و زیست‌الکتریسیتهٔ قلبی

(s7)=
## 2.5.7 Cardiac muscle tissue and electrical coupling

(h909)=
### A. What makes cardiac tissue electrically special?

The heart is a muscular organ whose mechanical pumping depends on highly coordinated electrical activation.

Unlike an ordinary passive mechanical pump, the heart contains its own biological mechanisms for generating and distributing excitation.

**Image previews** · [Cardiac muscle tissue ↗](https://images.openai.com/static-rsc-4/mxpp5i8z64lq1QZ7-95akU9LJq84a0PT4WYRooWoGH7ecTUYQPYcdNfN2mYGVZvBV6ysYG8e_JZqtJm-HedJw1mvCcVQo08wbvtkadmFU6VLG7hpvBoMeDJ9f9i2MCmKBkNvDRnMwppQKgT0dsAApValprfJTczAuD3T8mQ8ijI?purpose=inline) · [Intercalated disc ↗](https://images.openai.com/static-rsc-4/dDIa1z4o8tBu2CKrhO5Vm6s5P0R_kQVkl7fPG8mD2ZivzQjNU23c6unK1izSulwmVJmQktJPR0_T1DdUZpaHUBfubXryyqs3yL8Z0vy2bmvsmcfmwwumR45yMm0aZHYojuWmAr39R4wUBaGei0Mzf-C4Ati4offMTBK82TCVTPg?purpose=inline) · [Intercellular junctions ↗](https://images.openai.com/static-rsc-4/Gpn7Spc5K4vs3vXvwNNPac_jjQRCqjDdSUILDf-KMkPFYMdmFGITxmMmV_t5yIawucR4gX5nE4hG0MP8v_NGNQ1ZbotwiaC86bzFQf8cg3lcX0tC-wtXrp3t7bRJC5Ok1wDM-n0nxgMw_VMTlffHdK5ETeHOX5OFL30jNPveNmM?purpose=inline)

bioem25-fig7

For our BioEM objectives, we need to distinguish two functional groups of cardiac cells.

| Cellular group | Principal function |
| --- | --- |
| Contractile cardiomyocytes | Produce mechanical contraction following electrical excitation |
| Specialized conducting and pacemaker cells | Generate or distribute electrical excitation through the heart |

A cardiomyocyte is a muscle cell belonging to the heart.

These cells are individual biological cells, each with its own plasma membrane. Yet their electrical coupling allows groups of them to function in a coordinated manner.

(h936)=
### B. Intercalated discs

An intercalated disc is a specialized region connecting neighboring cardiac muscle cells.

**Image previews** · [Intercalated disc components ↗](https://images.openai.com/static-rsc-4/QeTH5l2xJNou_HyBJZ2pVG-9S1CGr4Lnuh3fqqwnDA0aI21kpiPT78exM3AjYJ5zP3yfxxrgJifM09-l1Rcl14x4WSXsoGc117uP_ij1nxPoxWi0dhYjLUR7oJHlXbXU0CHs7Q6d0_LYzleO9A9P4jP1j57iJ1AXNXUdbFMYyHc?purpose=inline)

[biorender.com](https://www.biorender.com/template/cardiac-intercalated-disk?utm_source=chatgpt.com)

The two functions particularly relevant to this course are:

- Mechanical attachment, allowing neighboring cells to transmit contractile forces.
- Electrical coupling through gap junctions, permitting current to pass between neighboring cells.

Recall our discussion of gap junctions in Lesson 2.4.

In cardiac tissue, we encounter the same molecular mechanism at a much larger organizational scale.

Electrical excitation can spread from one cardiomyocyte to the next because of the combined effects of intercellular conductance and active membrane regeneration.

The resulting coordinated behavior is sometimes described as a **functional syncytium**.

This does not mean that all cardiac cells literally fuse into one giant cell. Their individual membranes remain, but electrical coupling allows coordinated activity.

(h965)=
### C. Fiber orientation

**Image previews** · [Cardiac tractography ↗](https://images.openai.com/static-rsc-4/PpQ0xgLNcI9jbv-TkbaiYtY5mSnlbtc0BGubN5qKMi1vPN4TUTdCNvi31A-g9uNVcfi6ri1OWH7IQW56csLMAhyBh_yi6mqURAr8qtWBzHdGcLZ7EhwekvQ3RCTrz0xYVEENzfuq1rrLU2J19SlHcUCecEugoydrUcQskzbedZA?purpose=inline) · [Myocardial fiber geometry ↗](https://images.openai.com/static-rsc-4/LCGVyy3KfQIFfA61BlBFQh8xP2hMgzhra9T_ZJFPn2BB5sfPnpecY0g-eIJl2PDj1kKNvQ_s893yNKN9zs0viokhxCdU8PpT_2inJERKwf-iZUVTuylrlo-YsRamvj1HdL795H915KpL4sRs_rCrkhMf66rOxUT5PvMMrNYyAdY?purpose=inline) · [Ventricular fiber orientation ↗](https://images.openai.com/static-rsc-4/YQaYQobxfaoWK8MevpNqtDG09TDgu3K75zcg1oWbdoDCt74nmaAefxnIA4LBlGY_uklOQUB1L5nSQ1i0hLR1xOulfNoHM42I1yuJqNn-zsM98uBEXRvOLVWaAQ8rNwQHWE7g2DlLaCY-H8nLEvdN0aTYhVwGKJPmd2qnNta-F4M?purpose=inline)

Myocardial cells and fiber-like cellular assemblies have organized orientations that vary across the heart wall.

As a result, electrical propagation is not necessarily identical in all directions.

Longitudinal and transverse conduction depend on factors such as cellular geometry, gap-junction distribution and membrane excitability.

This is why realistic cardiac simulations often require anisotropic tissue models.

We will not yet derive the cardiac bidomain equations. The biological reason for their use is the existence of interacting intracellular and extracellular conducting environments with organized directional properties.

(lab8)=
### D. Virtual laboratory 8 — From cellular coupling to a cardiac tissue pathway

Consider a chain of seven passive cells coupled by identical junctional conductances. The first cell is held at −20 mV, while the other six cells have resting potentials of −85 mV.

This extends the two-cell model from Lesson 2.4 without repeating its derivation.

(h991)=
#### Electrical spread through coupled cardiac cells

bioem25-activity8

```{caution} Model assumptions
Numerical steady-state resistor-network model with identical passive membrane conductances and a fixed first-cell voltage. It illustrates the effect of electrical coupling, but does not simulate active cardiac action potentials or predict clinical conduction block.
```

(h1013)=
#### Investigations

Increase the intercellular conductance and observe how the voltage perturbation extends farther along the chain.

Then introduce a weakly coupled junction.

The ability of the perturbation to spread across that location decreases.

In living myocardium, active membrane excitation adds substantial complexity. Conduction also depends on channel availability, refractory states, tissue geometry and the relationship between the current generated by an excited region and the electrical load presented by neighboring tissue.

(s8)=
## 2.5.8 The intrinsic electrical conduction system of the heart

دستگاه هدایت الکتریکی قلب

(h1027)=
### A. Why does the heart beat without a separate nerve impulse for every contraction?

Certain cardiac cells exhibit automaticity.

Automaticity means that they are capable of generating repetitive electrical excitation without requiring an external electrical trigger for each action potential.

The nervous system can regulate the heart's rate and electrical behavior, but the normal heartbeat originates within the heart itself.

(h1035)=
### B. The major conduction structures

**Image previews** · [Cardiac conduction pathways ↗](https://images.openai.com/static-rsc-4/pedQUNXD_WrczX-mKBoc0UYQwgrXSCDg4D8oAHSWAIXRRg5OOhg5Sxt45idmTDn_hOhkRcUXTjbc9GuEOdPWHJFxEE7iCZzi6miDtCShiSK7JYErXiqt65wOpwApuobRIpySDdBstgZql_1YtO18lPywD-fWnxOhQmVFzQOEoWg?purpose=inline)

[med.libretexts.org](https://med.libretexts.org/Courses/Las_Positas_College/BIO_50%3A_Anatomy_and_Physiology_%28Zingg%29/10%3A_Cardiovascular_System/10.05%3A_Generation_and_Transmission_of_Cardiac_Impulses?utm_source=chatgpt.com)

The principal electrical pathway consists of the following structures.

| Structure | Biological electrical function |
| --- | --- |
| Sinoatrial node (SA node) | Normally initiates the heartbeat |
| Atrial myocardium | Distributes excitation through the atria |
| Atrioventricular node (AV node) | Provides an important delay between atrial and ventricular activation |
| Bundle of His | Conducts excitation through the electrically insulating atrioventricular region |
| Right and left bundle branches | Distribute excitation toward the ventricles |
| Purkinje fibers | Rapidly distribute excitation to ventricular myocardial regions |

The delay associated with the AV conduction region is biologically important because it helps coordinate atrial and ventricular pumping.

The entire sequence depends on the specialized electrical properties of different cardiac tissues.

(lab9)=
### C. Virtual laboratory 9 — Follow a normal cardiac activation sequence

(h1058)=
#### Cardiac electrical conduction atlas

bioem25-activity9

```{caution} Model assumptions
Simplified anatomical sequence; RA/LA = right/left atrium and RV/LV = right/left ventricle. The display is not a realistic activation-time map or computed field solution.
```

(h1074)=
### D. How does a pacemaker cell generate repetitive excitation?

Recall that a resting neuron often maintains a relatively stable membrane potential until an input changes its electrical state.

Pacemaker cells behave differently.

After repolarization, their membrane voltage gradually becomes less negative. Eventually, this spontaneous depolarization leads to another action potential.

An important contributor is the hyperpolarization-activated current $I_f$, often called the funny current, conducted by HCN channels.

These channels are unusual because they activate in response to relatively negative voltages.

Other ionic currents and intracellular calcium cycling also contribute to spontaneous pacemaker activity.

Modern cardiac physiology therefore considers interacting membrane and calcium-based mechanisms rather than attributing the heartbeat to only one ion-channel type.

This is an example of a biological oscillator arising from coupled nonlinear molecular processes.

(s9)=
## 2.5.9 Cardiac excitation and calcium regulation

(h1100)=
### A. Neuronal versus cardiac action potentials

The same basic cellular electrical principles from Lesson 2.4 produce different voltage waveforms in different biological tissues.

**Typical neuronal action potential**

Brief, commonly on the millisecond scale.

**Ventricular cardiomyocyte action potential**

Prolonged waveform with a prominent plateau.

bioem25-fig8

A ventricular cardiac action potential can last hundreds of milliseconds.

A major reason is the presence of prolonged inward calcium current together with outward currents, producing a characteristic plateau.

(h1118)=
### B. The principal phases of a ventricular action potential

(lab10)=
#### Virtual laboratory 10 — Biological events of a ventricular action potential

bioem25-activity10

Qualitative ventricular action-potential illustration, not a numerically integrated ionic model. Current balance and duration vary among ventricular regions and species.

The prolonged action potential creates a prolonged refractory period.

This is physiologically significant because cardiac muscle must repeatedly contract and relax rather than sustain an indefinitely fused contraction.

(h1132)=
### C. Pacemaker versus ventricular cells

**Image previews** · [Ventricular and pacemaker action potentials ↗](https://images.openai.com/static-rsc-4/yvuqZdV9htNUK_kYDBkHntYpuKfrWmpHPxZQOkUKdpnYJ2MVjP4wXOYatuHDNyfjMQ1TXXkhS0wF0SXwdE5fOdjbA3TQ_cEjeSL064hpLkQuVwJn8U-wgxFO7pOl5s-UAPM5qAiZlBx8kKjknj3bh0mXaj6R2vWJht_Os-Edm2w?purpose=inline)

[threadreaderapp.com](https://threadreaderapp.com/thread/1241118321702916096.html?utm_source=chatgpt.com)

| Property | Typical ventricular myocyte | SA nodal pacemaker cell |
| --- | --- | --- |
| Stable resting voltage | Usually present | No stable resting voltage during spontaneous repetitive activity |
| Main upstroke mechanism | Fast sodium current | Predominantly calcium current in central SA nodal cells |
| Prominent plateau | Usually present | Generally absent |
| Spontaneous depolarization | Not a normal defining property of working ventricular cells | Characteristic |
| Principal biological function | Contraction | Initiation of rhythm |

These differences illustrate why the same conductance-based equations cannot simply be assigned identical biological parameters for every cell type.

(h1148)=
### D. Excitation–contraction coupling

Electrical excitation is not itself mechanical contraction.

The connection between them is established through calcium signaling and specialized intracellular structures.

**Image previews** · [Calcium transport during contraction ↗](https://images.openai.com/static-rsc-4/Jx0K8P5aASIHxPB6TqHACHq2DQHaBNSlXZT90ZyYuFWiy0nY3NXJc6423whAfEnUJSN4vwmNYMfB5TqhoY6G5y4KtQw2954sCcdubbw_PuT0pC0a4rLFwquQ0ZH3jLTXYO2z4E4FOj04Ut0Vd2DpOlPc8TRpRvpbut31JrXn2j4?purpose=inline)

[cvphysiology.com](https://cvphysiology.com/cardiac-function/cf022?utm_source=chatgpt.com)

The essential biological sequence is:

1. **Electrical depolarization** — Cardiomyocyte membrane voltage changes.
2. **Opening of L-type calcium channels** — Calcium enters from the extracellular environment.
3. **Calcium-induced calcium release** — Intracellular calcium stores release additional calcium through ryanodine receptors.
4. **Contractile activation** — Calcium binding to regulatory proteins permits force-generating actin–myosin interactions.
5. **Calcium removal** — SERCA pumps and other transport pathways reduce cytosolic calcium, enabling relaxation.

This mechanism is exceptionally relevant to BioEM because an electrical perturbation can produce a mechanical response through a biological molecular pathway.

We are dealing with electromechanical coupling mediated by living cellular processes, not ordinary piezoelectric transduction.

(lab11)=
### E. Virtual laboratory 11 — Electrical, calcium and mechanical timing

(h1196)=
#### Illustrative excitation–contraction timing

bioem25-activity11

```{caution} Model assumptions
Phenomenological timing illustration using independently prescribed excitation, calcium and mechanical curves. These are dimensionless teaching signals rather than calibrated physiological quantities. The model omits feedback and does not predict drug effects or actual cardiac force.
```

The laboratory emphasizes that electrical activation, calcium elevation and mechanical response have different time courses.

A recording of the heart's electrical activity is not a direct measurement of its mechanical contraction.

(s10)=
## 2.5.10 Biological origins of ECG and MCG

منشأ زیستی الکتروکاردیوگرافی و مگنتوکاردیوگرافی

(h1224)=
### A. What is an electrocardiogram?

An electrocardiogram, or ECG, records potential differences associated with distributed cardiac electrical activity.

Electrodes placed on the body surface detect the effects of cardiac currents through the conducting tissues of the body.

**Image previews** · [ECG components ↗](https://images.openai.com/static-rsc-4/KG4ZSkHGzRNuanzwCPc5iPxhyMEyjYL56ePeR4h6Ub-Zp9qa-nFQfOz7fxNGoUtenwV3lEUe1PT-uSFj4I0sK0LCUu2V1FqogV4dgBlpikatutQXfiZpgXmgWyKBs7KY1eImPP5DkndqRAwyNiZcZYCz20RVZglumWtOgbdWjBw?purpose=inline)

[slideserve.com](https://www.slideserve.com/misae/cardiac-muscle-contraction?utm_source=chatgpt.com)

Three principal waveform features are particularly important.

| ECG feature | Principal biological origin |
| --- | --- |
| P wave | Atrial depolarization |
| QRS complex | Ventricular depolarization |
| T wave | Ventricular repolarization |

Atrial repolarization is ordinarily not clearly distinguishable on a standard ECG because much of it coincides with the more prominent ventricular signal.

An ECG is not a ventricular action potential enlarged or transmitted directly to the body surface.

It is a spatially integrated measurement of a distributed, time-varying electrical source.

(lab12)=
### B. Virtual laboratory 12 — Connect ECG features with biological activity

(h1256)=
#### ECG biological mechanism explorer

bioem25-activity12

Synthetic ECG-like waveform constructed from elementary Gaussian functions. It is not a recording, cardiac electrophysiology simulation or diagnostic reference.

(h1264)=
### C. Why can ECG voltage become small while cardiac cells remain depolarized?

This is a particularly important question.

A ventricular cell may remain substantially depolarized throughout its plateau phase.

However, if neighboring tissue regions are similarly depolarized, the spatial differences responsible for the net external electrical signal can become smaller.

Consequently, the surface ECG can return approximately toward its baseline during the ST segment.

This demonstrates again the distinction between a local transmembrane voltage and a remotely measured extracellular voltage.

(lab13)=
### D. Virtual laboratory 13 — Orientation and an idealized ECG lead

In a simplified equivalent cardiac vector model, suppose the lead sensitivity is represented by a fixed vector $\mathbf l$, and the cardiac source by $\mathbf p$.

The recorded contribution is proportional to their projection:

```{math}
:label: organs-equation-103
V_{\mathrm{lead}}\propto\mathbf l\cdot\mathbf p.
```

This is an introductory geometrical approximation, not the complete lead-field theory.

(h1286)=
#### Why different ECG leads produce different waveforms

bioem25-activity13

```{caution} Model assumptions
Single fixed-orientation source and uniform idealized lead sensitivity. The entire synthetic waveform is scaled by cos(θ). Real cardiac source vectors evolve during the heartbeat, and real lead waveforms cannot generally be obtained by uniform scaling.
```

(h1306)=
#### Investigation

Rotate the source until it is aligned with the positive lead direction.

The projected signal is positive.

At 90° relative orientation, the simplified projection is zero.

At 180°, its polarity reverses.

The same biological activity can therefore produce different recorded voltages depending on the measurement configuration.

(h1318)=
### E. Magnetocardiography

**Image previews** · [Magnetocardiography maps ↗](https://images.openai.com/static-rsc-4/lY8V1FUv3qKKa9EB0dTg5v8nuQdC8jV3qyzeR_pv05zco9Q9aW7mZNbUtOG1y8bHBM4Q0MGu9EXUg2FMyDMfqPcdIBP3ff7nRGJFe5Kff1DK6Xu3oBq0ktvNCc-Inp21k8JU2QsukhXKsKji4Bsj4wR20mAAKn_EJ4ELVKtLlfs?purpose=inline)

[frontiersin.org](https://www.frontiersin.org/journals/medical-technology/articles/10.3389/fmedt.2025.1611046/full?utm_source=chatgpt.com)

Magnetocardiography, or MCG, detects magnetic fields associated with cardiac electrical currents.

The cardiac magnetic field outside the body is extremely weak, but under suitable measurement conditions it is detectable.

The biological origin of the signal is the same general electrodynamic system responsible for the cardiac electrical field, although electrical and magnetic measurements have different sensitivities to source geometry and conducting tissues.

The exact electromagnetic relationship between cardiac currents, body-surface potentials and magnetic fields will be developed in the biomagnetism chapters.

(h1332)=
## Part III — The kidney as an electrochemical transport system

کلیه به‌عنوان یک سامانهٔ انتقال الکتروشیمیایی

The kidney may initially appear less relevant to Bioelectromagnetics than the brain or heart.

However, it provides a particularly important biological example of a different form of electrical organization: **directional transport across epithelial tissue.**

While neurons and cardiomyocytes are especially important for regenerative electrical excitation, renal epithelial cells are specialized for sustained transport between biological compartments.

We will study this property rather than undertake a complete course in renal physiology.

(s11)=
## 2.5.11 Kidney architecture and epithelial polarity

(h1346)=
### A. The nephron — The functional unit of the kidney

A nephron is a specialized microscopic biological structure that participates in filtering blood and modifying the composition of the resulting tubular fluid.

Each nephron has several regions with different transport properties.

For BioEM, we need to distinguish three fundamental processes.

| Process | Direction of transport |
| --- | --- |
| Filtration | Blood → initial tubular fluid |
| Reabsorption | Tubular fluid → interstitial fluid and ultimately blood |
| Secretion | Blood/interstitial environment → tubular fluid |

These processes are not all fundamentally electrical.

Glomerular filtration, for example, is principally driven by pressure differences through a biological filtration barrier.

However, subsequent ionic reabsorption and secretion depend strongly on electrochemical mechanisms.

(h1366)=
### B. Authentic histological investigation

[Renal cortex ↗](https://images.openai.com/static-rsc-4/-RHG_3kfIYxhh28-v6ogNCHzwsVnGBHm7zptwxqyALzheAZmDSY-nZLZrg8UU7zaegGGVI8zPn-64xEdr1dWrNzirN4nW4a-5V_l2TJ57S8ADEEZfRBY6pwcFwC7ieEv0-Y1peo7mf-YIwusO4quRuD1HoSIV5zBgcZ-dE4KXXg?purpose=inline)

**Renal cortex**

Observe the rounded glomerular structures surrounded by numerous tubular cross-sections.

[Renal medulla ↗](https://images.openai.com/static-rsc-4/C-vu_ax1P3ZsbbCsaxCPfmDP3qkYXKB7bZHniRtZKIueGTG--6GnzwjAGFDh7gYlpCJHrWtpgY0jgWDMhratuqh8u0OZrVunqRkmgmZE0i5n_dHO2CMbX9jvUgCULDuLq7jtiiyRZ7e5ehmzqhO6M1DB90lbBcSZA-rBSov-Hp4?purpose=inline)

**Renal medulla**

Observe the more organized arrangement of elongated tubular structures.

bioem25-fig9

[Study the original university-level histology figures in OpenStax](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-4-microscopic-anatomy-of-the-kidney?utm_source=chatgpt.com).

The tubular structure is especially important because each tubule separates two aqueous environments: the tubular lumen and the surrounding interstitial fluid.

The boundary between them is an organized sheet of epithelial cells.

(h1388)=
### C. What is epithelial polarity?

Most renal epithelial cells possess two functionally different membrane regions.

- **Apical membrane:** faces the tubular lumen.
- **Basolateral membrane:** faces the interstitial compartment and neighboring cells.

These membrane regions have different populations of channels, pumps and transporters.

Consequently, the direction of transport depends on the orientation of the entire cell.

bioem25-fig10

This form of biological polarity must not be confused with dielectric polarization.

Epithelial polarity refers to asymmetric cellular organization and function.

Nevertheless, this structural asymmetry is important for generating macroscopic electrochemical gradients.

(h1407)=
### D. Transcellular and paracellular transport

**Transcellular transport**

A substance passes through a cell, crossing its apical and basolateral membranes.

**Paracellular transport**

A substance passes between adjacent cells through regulated intercellular pathways.

Tight junctions, containing proteins such as claudins, help regulate which substances can cross between epithelial cells.

The name *tight junction* does not mean that the junction is always completely impermeable.

Different claudins can contribute to sealing properties or form selectively permeable pathways.

Different nephron regions consequently possess different electrical resistances and ionic selectivities.

(s12)=
## 2.5.12 Renal ion transport and transepithelial electrical potentials

(h1433)=
### A. An electrically important example — Collecting duct principal cells

We will concentrate on one representative renal cell type.

The principal cell of the collecting duct provides a particularly clear example of how the same ion channels and pumps introduced in Lesson 2.4 become organized into a tissue-level electrochemical system.

Three molecular components are particularly important.

| Molecular component | Location | Function |
| --- | --- | --- |
| Epithelial sodium channel (ENaC) | Apical membrane | Permits sodium entry from the tubular lumen |
| Na⁺/K⁺-ATPase | Basolateral membrane | Exports sodium from the cell and imports potassium |
| ROMK potassium channel | Apical membrane | Provides a pathway for potassium secretion under appropriate driving conditions |

**Image previews** · [Collecting duct transport ↗](https://images.openai.com/static-rsc-4/MqVIb5r6qeQKY0upe4AtVWt7FtRzwVZlvaaW0MINERxNPbO6TC_bpotqSpmR7EgT8Fo5O44jWOcjOSXoJShhRmX322ps6o47GQfTNLxqN8i8XxEXOkQxvpMrpz_N_Z1zRYZT5fDxc9g-NpRZexapgSowufW4WFLLGZpiZD4IEd4?purpose=inline)

[lecturio.com](https://www.lecturio.com/concepts/the-tubular-system/?utm_source=chatgpt.com)

The basolateral sodium–potassium pump maintains low intracellular sodium activity.

This helps establish the driving force for sodium entry through the apical ENaC pathway.

Together, the two membrane regions support directional sodium transport from the lumen toward the interstitium.

Under appropriate conditions, electrogenic sodium absorption helps establish a lumen-negative transepithelial voltage, which can facilitate potassium secretion and chloride absorption through available pathways.

(lab14)=
### B. Virtual laboratory 14 — Directional epithelial ion transport

(h1467)=
#### Interactive collecting duct principal-cell atlas

bioem25-activity14

Functional transport schematic. Arrows indicate the conventional physiological pathway under suitable gradients; they do not represent calculated fluxes. Other transport proteins and paracellular pathways are omitted.

The molecular structures are not individually new to us.

What is new is their asymmetric biological organization into an epithelial transport system.

(h1485)=
### C. Membrane potential versus transepithelial potential

A single epithelial cell has an apical membrane potential and a basolateral membrane potential.

Let

```{math}
:label: organs-equation-104
V_a=\phi_{\mathrm{cell}}-\phi_{\mathrm{lumen}}
```

and

```{math}
:label: organs-equation-105
V_b=\phi_{\mathrm{cell}}-\phi_{\mathrm{interstitium}}.
```

We define the transepithelial potential as

```{math}
:label: organs-equation-106
V_{\mathrm{te}}= \phi_{\mathrm{lumen}} -\phi_{\mathrm{interstitium}}.
```

Combining these definitions,

```{math}
:label: organs-equation-107
\boxed{V_{\mathrm{te}}=V_b-V_a.}
```

(h1505)=
#### Worked example

Suppose an illustrative epithelial cell has:

- Basolateral membrane potential: −75 mV.
- Apical membrane potential: −50 mV.

Then

```{math}
:label: organs-equation-108
V_{\mathrm{te}}=-75-(-50)
```

```{math}
:label: organs-equation-109
\boxed{V_{\mathrm{te}}=-25\ \mathrm{mV}.}
```

The tubular lumen is 25 mV negative relative to the interstitial compartment.

The transepithelial potential is not the same quantity as either individual transmembrane voltage.

(h1522)=
### D. Different nephron regions can have different electrical polarities

**Image previews** · [Membrane transport pathways ↗](https://images.openai.com/static-rsc-4/XVeh8F5RX-jBr4gniYrnBuXyj9gj1sv-V2k_7gN1xGEJMvf8BW_BB81JcA6wuM3UDQQy7-scfwGgp7KJvBhsamZaHPWbk1qIiqf4-nXSwfE4FiOU_iMJmwvUD7BeZYDM70RL2vVDT9CrcoJdoF9pHTFhXoxBY2mQOlthllIykug?purpose=inline)

[themedico.app](https://themedico.app/preview/lectures?id=787&utm_source=chatgpt.com)

In the thick ascending limb of the loop of Henle, transport involving NKCC2 and potassium recycling through apical channels can help establish a lumen-positive voltage.

This contributes to the electrochemical driving force for paracellular reabsorption of certain cations.

In parts of the collecting duct, ENaC-associated sodium transport can instead generate a lumen-negative voltage.

Thus, different regions of the same organ can generate opposite transepithelial electrical polarities.

| Biological region | Representative electrical characteristic |
| --- | --- |
| Proximal tubule | Relatively leaky epithelial transport barrier; voltage varies along the segment |
| Thick ascending limb | Often lumen-positive potential |
| Cortical collecting duct | Often lumen-negative during electrogenic sodium absorption |

The actual potentials depend on ion composition, transport activity and physiological regulation.

(h1550)=
### E. Transepithelial electrical resistance

A particularly important experimental quantity is transepithelial electrical resistance, abbreviated TEER.

Under a small-signal approximation, the differential resistance can be inferred from a perturbation in voltage and measured current.

```{math}
:label: organs-equation-110
R_{\mathrm{te}}\approx\frac{\Delta V}{\Delta I}.
```

Because total resistance depends on tissue area, researchers frequently report an area-normalized quantity:

```{math}
:label: organs-equation-111
\boxed{\mathrm{TEER}=R_{\mathrm{te}}A}
```

with units commonly given in Ω·cm².

A high TEER can indicate a relatively restrictive ionic barrier, whereas a low TEER can indicate more conductive epithelial pathways.

However, TEER alone cannot establish the molecular composition of a tight junction, nor identify which ions cross.

(lab15)=
### F. Virtual laboratory 15 — Active epithelial transport and passive electrical leakage

Consider a reduced circuit representation of an epithelial layer.

It contains an active current-generating mechanism in parallel with a passive shunt conductance.

Define positive active current as positive charge transported from the lumen toward the interstitium.

At open circuit, passive current balances active current, giving

```{math}
:label: organs-equation-112
V_{\mathrm{te}}=-J_{\mathrm{active}}\rho_{\mathrm{te}},
```

where $\rho_{\mathrm{te}}$ is the area-normalized resistance of the model.

(h1582)=
#### Transepithelial voltage and barrier resistance

bioem25-activity15

```{caution} Model assumptions
Idealized current-source and ohmic-shunt model. Parameters are illustrative, not assigned to a specific renal specimen. Diffusion potentials, distinct apical/basolateral membranes, nonlinear transport and concentration changes are omitted.
```

(h1614)=
#### Required investigations

Maintain the active current density while increasing the epithelial resistance.

The magnitude of the predicted open-circuit voltage increases.

Now decrease the active current density.

The predicted voltage decreases.

Finally, reverse the direction of active current.

The voltage polarity reverses.

This simple model establishes how biological active transport and tissue electrical resistance jointly determine a measurable potential difference.

(h1630)=
### G. Why the kidney is important to the rest of BioEM

The kidney regulates the composition of extracellular fluids, including their sodium and potassium concentrations.

These concentrations directly affect cellular equilibrium potentials, electrical driving forces and excitability.

Thus, the kidney contributes to the maintenance of the chemical environment in which neural, muscular and cardiac electrical activity occurs.

We have now encountered three very different types of biological electromagnetic organization.

| Organ | Principal BioEM-related biological mechanism |
| --- | --- |
| Brain | Organized neuronal current sources and electrical information processing |
| Heart | Regenerative, coordinated electrical activation and electromechanical coupling |
| Kidney | Polarized epithelial ion transport and sustained electrochemical potential differences |

All three depend on the fundamental membrane mechanisms studied in Lesson 2.4.

Their differing behavior arises largely from differences in their biological organization and molecular specializations.

(s13)=
## 2.5.13 Bioelectric sources, volume conductors and biological scales

منابع زیست‌الکتریکی و رساناهای حجمی

We have now accumulated enough biological knowledge to distinguish three essential elements of a BioEM problem.

(h1656)=
### A. The source, the medium and the measurement

bioem25-fig11

**The biological source** generates current through active or passive transmembrane transport and other physiological electrical processes.

**The volume conductor** is the surrounding biological medium through which current distributes.

**The measurement system** detects a particular consequence of that electrical activity at one or more locations.

Different measurement systems may detect different aspects of the same biological source.

This framework will be central to our later discussions of bioelectric fields, biomagnetic fields and computational models.

(h1670)=
### B. Why biological anatomy affects electromagnetic modeling

Consider a neural source located within the cerebral cortex.

To predict its scalp electrical contribution, a model may need to represent:

| Biological feature | Corresponding model information |
| --- | --- |
| Neuronal population | Spatial source distribution and temporal activity |
| Cortical folding | Current-source orientation |
| Gray and white matter | Region-specific electrical properties |
| White-matter fibers | Direction-dependent conductivity when relevant |
| CSF | Conductive fluid compartments |
| Skull | Resistive and geometrically complex boundary regions |
| Scalp | External conducting tissue |
| Electrode placement | Measurement position and sensitivity |

Even with an excellent numerical Maxwell solver, incorrect biological geometry or unrealistic source distributions can produce misleading results.

The same issue appears in cardiac modeling. An anatomically realistic heart without appropriate excitation sources is not a complete electrophysiological model.

(h1691)=
### C. A first quantitative tissue-source experiment

We will reuse a standard electroquasistatic result rather than repeat the theory of fields from Chapter 1.

For an ideal point current dipole $\mathbf p$ in an infinite homogeneous isotropic conductor,

```{math}
:label: organs-equation-113
\phi(\mathbf r)= \frac{\mathbf p\cdot\mathbf r} {4\pi\sigma r^3}.
```

Here $\mathbf r$ is the displacement from the dipole location to the observation point.

Equivalently,

```{math}
:label: organs-equation-114
\phi(r,\theta)= \frac{p\cos\theta} {4\pi\sigma r^2}.
```

This is a useful first approximation to understanding how an organized biological current source creates a spatial voltage distribution.

The full biological problem generally requires considerably more realistic source distributions and boundary conditions.

(lab16)=
### D. Virtual laboratory 16 — Biological source and extracellular voltage

(h1717)=
#### Extracellular potential generated by a current dipole

bioem25-activity16

```{caution} Model assumptions
The numerical result uses the point-dipole formula. The color pattern shows qualitative signed angular and spatial dependence, with a compressed intensity scale; it is not a quantitatively calibrated field map. No anatomical boundaries, conductivity contrasts or additional sources are included.
```

(h1745)=
#### Scientific observations

Using the default dipole moment of 20 nA·m, conductivity of 0.3 S/m, observation distance of 30 mm and angle of 30°, the predicted extracellular potential is approximately 5.1 µV.

Doubling the observation distance reduces the ideal dipole potential by a factor of four.

Rotating the observation position to 90° relative to the dipole produces a zero potential in this simplified model.

But this does not establish that a real electrode located at a corresponding anatomical position would necessarily record zero voltage.

A real electrode configuration measures differences between locations, and the head or body has nonuniform geometry and electrical properties.

(h1757)=
### E. Which mathematical model belongs to which biological question?

| Biological question | Appropriate starting model |
| --- | --- |
| What voltage occurs in one approximately isopotential cell? | Lumped membrane circuit |
| How does excitation propagate along a nerve? | Active cable model |
| How do neighboring cardiac cells influence one another? | Coupled-cell network |
| How does cardiac excitation propagate through myocardium? | Spatial electrophysiological tissue model |
| How does a renal epithelium generate voltage? | Polarized transport or epithelial circuit model |
| What voltage is detected at a distant electrode? | Volume-conductor forward model |
| What magnetic field is detected outside the body? | Biomagnetic field model with appropriate current distributions |
| How do tissues respond to an externally applied field? | Electromagnetic field model with mechanism-specific biological coupling |

This distinction will become increasingly valuable as we progress through the computational parts of our course.

(s14)=
## 2.5.14 Experimental and computational laboratories

We will now consolidate the lesson using authentic scientific resources, measured electrophysiological datasets and one computational source-model experiment.

The focus is not advanced clinical diagnosis or signal processing yet.

It is understanding the biological origin of the experimental data.

(lab17)=
### Laboratory 17 — Virtual histology of the brain, heart and kidney

**Image previews** · [Cardiac muscle slide ↗](https://images.openai.com/static-rsc-4/e2No7uY8VodAJma1Ov5vdB13MJyMGBqnye7Dps1T6bliKI83j403zowpt4od9yVnUZwPk_Z7fjp1NmoCmET7Bhms0v4bUEvZHQgg40Etsp2AKXjjD6RtzEI2czA6cSzGIUTE1z-l3R3BFBeuc8UVKUYa7UQEOHAuW9Xf0qOWaG4?purpose=inline)

**Histology Guide — Virtual microscopy laboratory**

Examine scanned biological tissue specimens at different magnifications.

[Open virtual slide box](https://www.histologyguide.com/slidebox/slidebox.html?utm_source=chatgpt.com)

**Image previews** · [Histology viewer ↗](https://images.openai.com/static-rsc-4/yP_g_T4BJXAUQnI9V8PDD_ndJ7Y_6aY47ZY94Ox0sBegqDPbFUE-qaZLTrquDd2akU78ECPjB1b6Uj50KuBtSx_a1kMHsTyzYeY3E9vNWe840QJ0iibdw6npu8qAP1VzwzTbzMHAEDZWNBx78aYt3ozl_NER_rIqpnm1qWwcFsc?purpose=inline)

**Shaw's Virtual Histology**

Additional interactive tissue microscopy resources from the Icahn School of Medicine at Mount Sinai.

[Open virtual histology laboratory](https://webcommons.mssm.edu/microscopy/histology/?utm_source=chatgpt.com)

(h1798)=
#### Experimental assignment

Examine neural tissue, cardiac muscle and renal tissue.

Do not simply memorize which specimen belongs to which organ. Instead, investigate how its physical organization influences electrical behavior.

| Tissue | Structures to identify | BioEM interpretation |
| --- | --- | --- |
| Nervous tissue | Neuronal cell bodies and organized fiber regions | Source geometry and electrical pathways |
| Cardiac muscle | Elongated cells, branching organization and intercalated discs where visible | Coordinated excitation and anisotropic transport |
| Renal tissue | Tubular lumina and epithelial boundaries | Polarized transport and separate ionic compartments |

(h1810)=
#### Virtual microscopy laboratory notebook

bioem25-activity17

An important research limitation: a conventional stained histology image does not directly reveal local electrical conductivity, channel activity or membrane voltage.

Additional experimental information is necessary to assign electrical model parameters.

(lab18)=
### Laboratory 18 — Real human ECG recordings

**Image previews** · [ECG illustration ↗](https://images.openai.com/static-rsc-4/G62PbSHJQPgSISuCNvkoBmOjyHG6TF7IJXr7zaocFLRwi-vM0mBQrZ_bPdmDAX-yphqgzB777RbUeTm46AKcK8iIGcE62GHHci8TwAvnophOYN1gtSmoCRNNa0b1UpGAe2jXm6pjlas3M7RPqapejGUoOAu4Ukbjx6jxhnVpdXo?purpose=inline)

**PhysioNet — MIT-BIH Normal Sinus Rhythm Database**

Authentic long-term human ECG recordings.

[Open the experimental dataset](https://physionet.org/content/nsrdb/1.0.0/?utm_source=chatgpt.com)

(h1840)=
#### Objective

Connect real electrical recordings with the cardiac biological mechanisms studied in this lesson.

The following Python code uses the WFDB library to retrieve a short segment of an authentic ECG recording.

Install the necessary packages in your research Python environment:

```sh
pip install wfdb numpy matplotlib
```

bioem25-activity18

G. Moody, [MIT-BIH Normal Sinus Rhythm Database](https://physionet.org/content/nsrdb/1.0.0/), v1.0.0 (1999). ECG1, record 16265, first 10 seconds, digital counts at 128 Hz. The header does not specify a calibrated gain. Data from [PhysioNet](https://www.research-collection.ethz.ch/entities/publication/1e35dfeb-62e4-4c0a-8010-36ea7651f762) under the [Open Data Commons Attribution License 1.0](https://opendatacommons.org/licenses/by/1-0/).

bioem25-code18

(h1856)=
#### Tasks

Identify successive prominent QRS complexes. Measure the approximate interval between two consecutive R peaks.

For an R–R interval $T_{RR}$ expressed in seconds, the corresponding instantaneous interval-based heart-rate estimate is

```{math}
:label: organs-equation-115
\mathrm{HR}=\frac{60}{T_{RR}}\quad\mathrm{beats/min}.
```

Compare several intervals rather than relying on only one.

Examine whether the P and T waves have consistent shapes and amplitudes within the selected recording.

Real biological recordings differ from our idealized Gaussian teaching waveform. That difference is not necessarily an experimental defect: physiology, measurement configuration and noise can all contribute.

This is an educational investigation, not a clinical interpretation of the record.

(lab19)=
### Laboratory 19 — Authentic brain electrical recordings

**Image previews** · [PhysioNet EEG dataset ↗](https://images.openai.com/static-rsc-4/g4MSSlgfGDNY-Xq8_agjJQjEQi3fC3FBABocNLfPZtC8l_ZZuRMpJwO1u84fGX0uLkq2-L9YC2gMx5yOqEOB9yOtVXGXZ7I4PXNIktvdqy3FVmjcCugCC13zaG7icJqcOcYsU8nAybcT168MkfrJ_T6vHV0dbwVrUXmM_binuCo?purpose=inline)

**PhysioNet — EEG Motor Movement/Imagery Dataset**

A research dataset containing 64-channel EEG recordings obtained during baseline and movement-related experimental tasks.

[Open the original scientific dataset](https://physionet.org/content/eegmmidb/1.0.0/?utm_source=chatgpt.com)

For this laboratory, compare baseline recordings obtained with eyes open and eyes closed.

These conditions can exhibit differences in rhythmic neural activity. In many subjects, closing the eyes is associated with more prominent posterior alpha-band activity, although the response is not identical for every participant.

The first two runs in the dataset provide suitable baseline conditions.

Install the MNE-Python library if needed:

```sh
pip install mne matplotlib numpy
```

bioem25-activity19

G. Schalk, [EEG Motor Movement/Imagery Dataset](https://physionet.org/content/eegmmidb/1.0.0/), v1.0.0 (2009). See also [Schalk et al., BCI2000 (2004)](https://pubmed.ncbi.nlm.nih.gov/15188875/). Oz, runs 1 and 2, 160 Hz. Welch spectra use non-overlapping 512-sample Hamming windows with the mean removed, without artifact rejection. Band power sums the 8–13 Hz bins times the bin width. Data from [PhysioNet](https://www.research-collection.ethz.ch/entities/publication/1e35dfeb-62e4-4c0a-8010-36ea7651f762) under the [Open Data Commons Attribution License 1.0](https://opendatacommons.org/licenses/by/1-0/).

bioem25-code19

(h1898)=
#### What you should investigate

Examine the relative spectral power in the 8–13 Hz region under both conditions.

Repeat the investigation for three different subjects.

If the expected alpha-band difference is not observed in a subject, do not modify the data to force agreement. Consider genuine biological variability, electrode location, recording quality and the limitations of the preliminary spectral analysis.

The code does not perform comprehensive artifact removal or statistical validation. Detailed EEG signal processing remains reserved for later lessons.

(lab20)=
### Laboratory 20 — Computational modeling of organized biological current sources

(h1910)=
#### Objective

Investigate how the spatial orientations of two neighboring neuronal populations influence extracellular potential.

We will compare two simplified cases:

- Two aligned dipoles.
- Two oppositely oriented dipoles.

This experiment connects the biological organization from Section 2.5.5 with electromagnetic superposition.

bioem25-code20

(h1925)=
#### Interactive interpretation of the same physical principle

(h1927)=
#### Two biological current dipoles — spatial potential map

bioem25-activity20

```{caution} Model assumptions
Calculated grid samples of two ideal current dipoles, each of magnitude 20 nA·m, in a homogeneous conductor of 0.3 S/m. Color opacity saturates at 80 µV. Points within 5 mm of either source are omitted. This is a two-dimensional view of a three-dimensional point-source solution.
```

In the opposed configuration, the net dipole moment is zero.

However, the entire potential distribution is not identically zero because the two sources occupy different spatial locations.

Their leading dipolar contributions cancel in the far field, leaving higher-order spatial contributions.

This is a direct connection between the electromagnetic multipole concepts from Chapter 1 and the biological organization of neuronal populations.

(s15)=
## 2.5.15 Examination, homework and learning assessment

The examination will assess your understanding of biological organization as the origin of tissue- and organ-level electromagnetic phenomena.

There are no questions about unrelated anatomical terminology, general metabolic pathways or detailed medical physiology.

(exam)=
### Part A — Interactive conceptual examination

20 questions · Recommended duration: 30 minutes · Target score: 18/20

Question 1 comes from the source. Questions 2–20 and the answer explanations were written for this edition. Submit to review your results.

bioem25-quiz

(written)=
### Part B — University-level written examination

**Duration:** 90 minutes

**Total:** 100 marks

Your solutions should connect biological mechanisms to their physical consequences.

The following marking guides were developed for this edition.

#### Question 1 — Tissue electrical organization

*15 marks*

Explain why tissue conductivity can be heterogeneous and anisotropic. For a tissue with σ∥=0.6 S/m and σ⊥=0.2 S/m, calculate the directional conductivity and current-density direction for an electric field oriented at 45° to the fibers.

bioem25-answer-1

#### Question 2 — Neural propagation

*15 marks*

Draw a myelinated neuron and explain the biological and physical mechanisms responsible for saltatory conduction. Explain why an action potential is not simply an electromagnetic wave propagating in a passive dielectric.

bioem25-answer-2

#### Question 3 — Collective neural current sources

*20 marks*

Explain how a dendritic synaptic current generates extracellular sources and sinks. Explain the importance of neuronal geometry, orientation and temporal coherence for EEG and MEG. Calculate the net moment of 2000 identical, perfectly synchronized and aligned elementary dipoles of 2 pA·m each.

bioem25-answer-3

#### Question 4 — Cardiac electrophysiology

*20 marks*

Explain the electrical conduction sequence of the heart. Compare a ventricular action potential with an SA nodal pacemaker action potential, then connect cardiac excitation to contraction and the P, QRS and T components of ECG.

bioem25-answer-4

#### Question 5 — Epithelial electrochemical organization

*15 marks*

Draw a collecting duct principal cell with ENaC, ROMK and basolateral Na⁺/K⁺-ATPase. Explain directional transport and calculate the transepithelial voltage if the apical and basolateral membrane potentials are −45 and −80 mV respectively.

bioem25-answer-5

#### Question 6 — Volume-conductor model

*15 marks*

A current dipole of magnitude 30 nA·m lies in an ideal infinite isotropic conductor of conductivity 0.3 S/m. Calculate the potential at 40 mm along its positive axis, at 80 mm along the same axis, and at 40 mm perpendicular to the axis. Explain why a realistic head requires a more complex model.

bioem25-answer-6

(homework)=
### Part C — Research-oriented homework

bioem25-homecount

#### 1. Biological electrical pathways

*Tissue biology*

Draw three tissue models: an aligned nerve-fiber bundle, a coupled cardiomyocyte network, and a polarized epithelial sheet. Identify the major sources and barriers to ionic current in each.

bioem25-answer-7

#### 2. Tissue anisotropy

*Quantitative biophysics*

For illustrative conductivities of 0.5 S/m longitudinally and 0.1 S/m transversely, calculate directional conductivity at 0°, 30°, 60° and 90° to the fiber axis.

bioem25-answer-8

#### 3. Neural cable properties

*Biological electrical transport*

Suppose membrane resistance-length product increases ninefold while axial resistance per unit length remains fixed. How does the passive length constant change? Compare voltage remaining after one initial reference length constant.

bioem25-answer-9

#### 4. Neuronal morphology

*Authentic three-dimensional data*

Use the Allen Cell Types Database to investigate two neurons with different morphologies. Document their spatial architecture, biological identity and measured electrical responses. Explain what information a spherical model would lose.

bioem25-answer-10

#### 5. Population source cancellation

*Bioelectricity*

A population contains 600 synchronized elementary dipoles of 5 pA·m each. Of these, 400 point in one direction and 200 point in exactly the opposite direction. Calculate the net dipole moment.

bioem25-answer-11

#### 6. Cardiac physiology and ECG

*Experimental electrophysiology*

Complete Laboratory 18. Identify five successive R peaks in an authentic recording and calculate four R–R intervals. Explain the biological meaning of the prominent electrical features without attempting a medical diagnosis.

bioem25-answer-12

#### 7. Epithelial electrical resistance

*Electrochemical transport*

An illustrative epithelial layer has area 0.25 cm², measured resistance 1200 Ω and active current density 40 µA/cm² from lumen to interstitium. Calculate TEER and predicted open-circuit voltage using the simplified circuit.

bioem25-answer-13

#### 8. Neural population measurements

*Authentic EEG data*

Complete Laboratory 19 for three subjects. Compare the posterior alpha-band spectra for eyes-open and eyes-closed baseline conditions, documenting variability and potential confounds.

bioem25-answer-14

#### 9. Bioelectric forward-model experiment

*Computational*

Complete Laboratory 20. Compare aligned and opposed dipoles at source separations of 10, 20 and 40 mm. Examine the relationship between observation distance and the spatial potential distribution.

bioem25-answer-15

#### 10. Integrated research report

*Scientific reasoning*

Write a three-page report entitled 'Biological organization as the origin of macroscopic electromagnetic phenomena'. Compare the brain, heart and kidney, explaining their principal electrical mechanisms, appropriate modeling scales and experimental approaches.

bioem25-answer-16

(terms)=
## Essential biological glossary

bioem25-item-53



bioem25-definitions

(math)=
## Essential mathematical relationships

We have deliberately limited the mathematical content to relationships that illuminate the biological material.

| Concept | Relationship |
| --- | --- |
| Anisotropic tissue conduction | $\mathbf J=\boldsymbol{\sigma}\mathbf E$ |
| Projected conductivity | $\sigma_{\mathrm{dir}}=\sigma_\parallel\cos^2\theta+\sigma_\perp\sin^2\theta$ |
| Passive cable length constant | $\lambda=\sqrt{r_m/r_i}$ |
| Passive steady voltage spread | $\Delta V(x)=\Delta V(0)e^{-x/\lambda}$ |
| Current-dipole moment | $\mathbf p=I\mathbf d$ |
| Collective dipole moment | $\mathbf p_{\mathrm{total}}=\sum_i\mathbf p_i$ |
| Lead projection approximation | $V_{\mathrm{lead}}\propto\mathbf l\cdot\mathbf p$ |
| Transepithelial potential | $V_{\mathrm{te}}=V_b-V_a$ |
| Area-normalized epithelial resistance | $\mathrm{TEER}=R_{\mathrm{te}}A$ |
| Simplified epithelial open-circuit voltage | $V_{\mathrm{te}}=-J_{\mathrm{active}}\rho_{\mathrm{te}}$ |
| Infinite-medium current-dipole potential | $\phi=\frac{p\cos\theta}{4\pi\sigma r^2}$ |

**Notation clarification:** In the cable model, $r_m$, with units Ω·m, is the membrane resistance-length product, equivalently the inverse of membrane conductance per unit length. The axial resistance per unit length $r_i$ has units Ω/m. We will treat these distributed quantities rigorously in our future cable-theory derivation.

(lesson-25-references)=
## Academic references and further learning resources

(h2289)=
### 1. Principal textbooks

**Image previews** · [Anatomy and physiology ↗](https://images.openai.com/static-rsc-4/QK4B0EBpVIDKnRsDuU_l-JiAt8ScAkJKRGRftugVzTySo3TVQCxf8XOx-yCYPBVqscLgTfc3kKqecY_DTRkCzHUjo55h7hb7y1Xj9ryprRlwEZvj7Elbj96KfIqosjev8rQEQcRm3YPuuPR_yHaWVEZrsaZWicaAkv93BETSVpU?purpose=inline)

**Anatomy and Physiology 2e — OpenStax**

Your principal introductory reference for the nervous system, cardiac electrical activity and renal epithelial organization.

Biological foundation level

**Image previews** · [Neuroscience ↗](https://images.openai.com/static-rsc-4/h8MtLh1QEq619VZrDp4IKjuYdY4cNNd-envfaY-P9cOLAy284gfAfYuVH2GbjL6hpAC4GCqOHHvvfaXGU-BP5vKEJqAyy04PV58efR_CVSvG5JBY-g2i6qkLxc84vdZWkI-bRME9VrHgItswHKr0nhc6SRIqx1aZcIDR4ZhSpNw?purpose=inline)

**Neuroscience — Purves et al.**

Particularly useful for neuronal structure, axonal conduction and synaptic electrical mechanisms.

[Read the open-access second edition](https://www.ncbi.nlm.nih.gov/books/NBK10799/?utm_source=chatgpt.com)

**Image previews** · [Medical physiology ↗](https://images.openai.com/static-rsc-4/D96IEXotfsMlAAFjKlCrjbSKIJJnIU0b3PlGW4MH-NHmo4aNwmpj-596FL_tIeuaI1KmE3rvs-SaQdjrhlEVj8MgjeMSO-1V2qKMDgcgLdcMvVsp1-Pf2ejprFhZHFWWLbRGDMzQQa9X3vCjJ-mOqSu6MrIwOP0tctDn4ioEw5k?purpose=inline)

**Guyton and Hall Textbook of Medical Physiology**

Use the selected chapters dealing with neural membranes, cardiac excitation, calcium coupling and renal tubular transport.

Read selectively; most medical physiology is outside our current scope.

**Image previews** · [Bioelectromagnetism ↗](https://images.openai.com/static-rsc-4/gwyP5kJAzeWvo9mO7OV7JOPSxNmXRx57ItqIQP8XpGqNp8ynCcdxd3BUoCv8HifrXqz-FXh_RM52d0p9aS9ZbjDlNf_B28uc306ZGUT0GSFL2H3JYf-eRCiQ4fCzuxzZF6HKGZuUqWgSyiiX0w5S4PYrySGhKXxJcILZwecUp4g?purpose=inline)

**Bioelectromagnetism: Principles and Applications of Bioelectric and Biomagnetic Fields — Malmivuo and Plonsey**

Our central reference for the transition from biological mechanisms to quantitative electric and magnetic field theory.

[Open the online textbook](https://www.bem.fi/book/?utm_source=chatgpt.com)

(h2323)=
### 2. Required open-access textbook readings

These readings are selected according to your high- and very-high-relevance criterion.

| Reference | Required subject |
| --- | --- |
| [OpenStax 12.2](https://openstax.org/books/anatomy-and-physiology-2e/pages/12-2-nervous-tissue?utm_source=chatgpt.com) | Neurons, glia and nervous tissue |
| [Purves — Myelination and conduction velocity](https://www.ncbi.nlm.nih.gov/books/NBK10921/?utm_source=chatgpt.com) | Saltatory conduction |
| [OpenStax 10.7](https://openstax.org/books/anatomy-and-physiology-2e/pages/10-7-cardiac-muscle-tissue?utm_source=chatgpt.com) | Cardiac cellular organization |
| [OpenStax 19.2](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-2-cardiac-muscle-and-electrical-activity?utm_source=chatgpt.com) | Electrical excitation and ECG |
| [OpenStax 25.4](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-4-microscopic-anatomy-of-the-kidney?utm_source=chatgpt.com) | Nephron architecture |
| [OpenStax 25.6](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-6-tubular-reabsorption?utm_source=chatgpt.com) | Electrically relevant tubular transport |
| [Malmivuo and Plonsey — Bioelectromagnetism](https://www.bem.fi/book/?utm_source=chatgpt.com) | Introduction to biological sources and conductors |

Do not read the entire anatomy and physiology textbook. Concentrate on the assigned mechanisms.

(h2339)=
### 3. Selected research papers

**Paper 1 — The biological origin of extracellular neural fields**

Buzsáki, G., Anastassiou, C. A., and Koch, C. (2012). *The origin of extracellular fields and currents — EEG, ECoG, LFP and spikes*. Nature Reviews Neuroscience, 13, 407–420.

[DOI: 10.1038/nrn3241](https://www.nature.com/articles/nrn3241) · [Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4907333/?utm_source=chatgpt.com)

**Image previews** · [Open and closed fields ↗](https://images.openai.com/static-rsc-4/UvFbOsKgomSh-y2J7zJ8ra5Xtq_PrnnWMJoq6t57JzLHtxqdANwxLm62Tm1_f0rnoODery050pjI4Ou5Q_tHH3JP5EH2W3luOIzP3wjgQJDgRAZ7gF99A9IO1Z1wWg5ZafUhvIr0O0onWi99nNB_Z6BCDCM-JySPUy-VwQVmA50?purpose=inline)

[slideshare.net](https://www.slideshare.net/slideshow/biophysical-basis-of-eeg/14659109?utm_source=chatgpt.com)

**What to learn:** How neuronal morphology, synaptic activity and distributed electrical currents contribute to different electrophysiological recordings.

Priority: essential for this course.

**Paper 2 — Orientation dependence of EEG and MEG**

Ahlfors et al. (2010). *Sensitivity of MEG and EEG to source orientation*.

[Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2914866/?utm_source=chatgpt.com)

**What to learn:** Why biological source orientation influences the sensitivity of an electromagnetic measurement.

**Paper 3 — Experimental neuronal morphology and electrophysiology**

Gouwens et al. (2019). *Classification of electrophysiological and morphological neuron types in the mouse visual cortex*. Nature Neuroscience.

[DOI: 10.1038/s41593-019-0417-0](https://www.nature.com/articles/s41593-019-0417-0)

**What to learn:** How experimentally measured electrical properties and three-dimensional cellular architecture can be studied together.

**Paper 4 — Cardiac automaticity**

*Getting to the heart of rhythm: a century of progress* (2022). Physiological Reviews.

[DOI: 10.1152/physrev.00043.2021](https://pure.amsterdamumc.nl/en/publications/getting-to-the-heart-of-rhythm-a-century-of-progress/)

**What to learn:** The interacting molecular electrical mechanisms responsible for cardiac rhythm and excitation.

**Paper 5 — Electrical transport barriers in the kidney**

*Claudins and the Kidney*.

[Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4279745/?utm_source=chatgpt.com)

**What to learn:** How epithelial junctional proteins determine paracellular ionic transport and electrical barrier properties.

**Paper 6 — Directional electrogenic epithelial transport**

*Coordinated Control of ENaC and Na⁺,K⁺-ATPase in Renal Collecting Duct* (2016).

[Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5004664/?utm_source=chatgpt.com)

**What to learn:** How coordinated transport proteins on different membrane surfaces generate directional ionic transport.

**Paper 7 — A foundational tissue electromagnetic-property study**

Gabriel, S., Lau, R. W., and Gabriel, C. (1996). *The dielectric properties of biological tissues: II. Measurements in the frequency range 10 Hz to 20 GHz*. Physics in Medicine & Biology, 41, 2251–2269.

[DOI: 10.1088/0031-9155/41/11/002](https://iopscience.iop.org/article/10.1088/0031-9155/41/11/002)

**What to learn:** The relationship between experimentally measured tissue composition and effective electromagnetic parameters. Full treatment is reserved for our later dielectric-properties chapter.

(h2403)=
### 4. Scientific resource library

| Resource | Research capability |
| --- | --- |
| [Allen Brain Atlas — Cell Types](https://celltypes.brain-map.org/?utm_source=chatgpt.com) | Authentic neuronal morphology and electrophysiology |
| [Histology Guide](https://www.histologyguide.com/slidebox/slidebox.html?utm_source=chatgpt.com) | High-resolution interactive virtual microscopy |
| [Shaw's Virtual Histology](https://webcommons.mssm.edu/microscopy/histology/?utm_source=chatgpt.com) | Biological tissue investigation |
| [PhysioNet](https://physionet.org/?utm_source=chatgpt.com) | Authentic biological signal datasets |
| [IT'IS Tissue Properties Database](https://itis.swiss/virtual-population/tissue-properties/database/?utm_source=chatgpt.com) | Tissue electromagnetic and thermal parameters |
| [University of Jyväskylä — MEG principles](https://www.jyu.fi/en/cibr/meg-support-pages/meg-skills/introduction/meg-principles?utm_source=chatgpt.com) | Biological origins and measurement principles of MEG |
| [MNE-Python](https://mne.tools/?utm_source=chatgpt.com) | EEG and MEG computational analysis |
| [Bioelectromagnetism — Online textbook](https://www.bem.fi/book/?utm_source=chatgpt.com) | Theoretical and applied bioelectricity and biomagnetism |

(schedule)=
## Recommended learning schedule

1. Session 1 · Tissue organization, heterogeneity and anisotropy · 75 min
2. Session 2 · Neuronal architecture and myelination · 90 min
3. Session 3 · Collective neural sources, EEG and MEG · 120 min
4. Session 4 · Cardiac tissue and conduction organization · 90 min
5. Session 5 · Cardiac excitation, calcium and ECG · 105 min
6. Session 6 · Renal epithelial electrical transport · 90 min
7. Session 7 · Volume conductors and authentic experimental laboratories · 120 min
8. Session 8 · Computational investigation and revision · 90 min

Total recommended core study time: 13 hours. Extended scientific readings, examinations and homework require additional time.

(checklist)=
## Lesson 2.5 — Learning progress checklist

(h2470)=
### From cells to organs

Lesson 2.5 — Personal learning record

bioem25-milestones

bioem25-progressBar

bioem25-milestones-57

bioem25-milestones-58

bioem25-milestones-59

bioem25-milestones-60

bioem25-milestones-61

bioem25-milestones-62

bioem25-item-63

Your answers, notebook, exam and checklist are stored in this browser when local storage is available. Export a copy before moving the file or clearing browser data.

(final)=
## Final perspective — What have we actually learned?

[Extracellular current flow ↗](https://images.openai.com/static-rsc-4/swU6VqW8JoNwEqiTDL73OrD24rqyBbFSSalCuWOTmNeHyAAbR0xmaZuo5iDo3F-Lme_qaysjJ3QtxXaKN2AuSrbGp6NshsJ5AMwVbuqOA6n6y5gkpSaeWPrOF-YAhI9okuRswoERgSSPQzcBKRIULuVv609U5lcv2H2QxvXu3MI?purpose=inline)

**Brain — Collective bioelectric sources**

Neuronal morphology, membrane currents, source orientation and synchronization combine to generate measurable electrical and magnetic fields.

[Cardiac activation maps ↗](https://images.openai.com/static-rsc-4/sndNBEVRjAEn_yfzxHqYbrxxzxJCXLPqQ8LepNSOyEb7lMM4Uwo-31zmnzatz85O5zqmzTcuovvmEcqxUbshtZgfcCGiLs6T_VKuqSRxBNc5Wd4R4qMXr5uSDtpWAgS8OYZmWeB-xiXECFmzx5aRELUefiVBFPRSGClotzVHvOA?purpose=inline)

**Heart — Coordinated bioelectric excitation**

Specialized pacemaker cells, conductive pathways, intercellular coupling and calcium-dependent mechanisms generate organized electrical and mechanical activity.

[Renal transport ↗](https://images.openai.com/static-rsc-4/qvtbQExJz1kRw0fNyJrgIx6tM2paAeG7NOBEs-LW--M3xT_8j7DKcMxfdTktmT4yMaK3b8dwm0G2Rty220c6LeKYSZvZSQLVv_6uy5jEi_5eWzQgYHYqhJl8iG3etP1KcRJDUNeLhGKhCggfKPohD16UyeP09QfvFG1wVrsE7cI?purpose=inline)

**Kidney — Directional bioelectrochemical transport**

Polarized membrane architecture and selective junctional pathways produce directed ionic transport and sustained electrical potential differences.

These are three distinct biological realizations of the same fundamental electromagnetic principles.

The most important scientific achievement of this lesson is understanding that we cannot predict the electromagnetic behavior of an organ simply by knowing the electromagnetic properties of its constituent molecules.

We also need to know their spatial organization, physiological activity, electrical coupling and relevant biological boundaries.

**Biological structure and function determine the electromagnetic problem that we must solve.**

(h2612)=
### Teaching edition summary

- **Teaching sections** · 15
- **Numbered laboratories** · 20
- **Computational Python investigations** · 3
- **Conceptual examination questions** · 20
- **Homework assignments** · 10
- **Learning milestones** · 41

bioem25-item-64

(next)=
## Next lesson — 2.6

(h2646)=
### Biological interactions with magnetic fields

برهم‌کنش‌های زیستی با میدان‌های مغناطیسی

**Image previews** · [Magnetic structures ↗](https://images.openai.com/static-rsc-4/2Mi-nJXZZQsxeNkfZPYoRFdNt7bAOF6EBlcdLLIX9zsbE9hL8IeFVedNhAaqXeXuJbzTMFhXVwfTiR9ZYgexD8TA-I8qtJdREt6ivoz86ce0aaejK1VQwDECCjG_ApAueUdvElLxUJvCRMhuWru1uwp7VdK4RcXs3NJCA9BvH-0?purpose=inline) · [Hemoglobin states ↗](https://images.openai.com/static-rsc-4/rdGSh7wBBknfYypK0Ay0123Yeysge7gCAi6Il_uF336BfecSFVovOp0_oIQDC8DZhhnKQfgRQ1EkaHS28Y0gVCh_FC2FfA7F966bES0VCriA4V2vf_PZbI7uj0y17oLsZaexWSf9vtVz2zKKtrrOrkGH2x-dODwXzvTU_l8jvgs?purpose=inline) · [Radical pairs ↗](https://images.openai.com/static-rsc-4/CVGmw-YieQJgjRUoIsNT8po0ZLj2CVcD0p1Dlx1xXnxk4x7OaDhRLMucqOiAryQHXv9elDJuvNo8DphyWQ72qY6AGhx8a9Eac2SpgMhKudIYvxemPZPUa-zRN6HAMH2dIMU6HApoK2vUG2FA8T-Xr5vhXRBJZs_9Bu83mATY9y0?purpose=inline)

In the next lesson, we will investigate the biological structures and molecular mechanisms responsible for magnetic properties and magnetic interactions in living matter.

We will concentrate on biological magnetic susceptibility, oxygenated and deoxygenated hemoglobin, magnetic biological materials, magnetotactic microorganisms, endogenous biomagnetic sources and the biological foundations of proposed magnetoreception mechanisms.

We will carefully distinguish experimentally established phenomena from hypotheses and mechanisms whose physiological significance remains uncertain.

This will complete our introductory biological foundation while preparing us for the more rigorous electromagnetic treatment that follows.
