---
title: "Biological interactions with magnetic fields"
tags: [published]
---

bioem26-reader

*برهم‌کنش‌های زیستی با میدان‌های مغناطیسی*

bioem26-preview-9

**Molecular magnetism**

Magnetic properties of biological molecules.

bioem26-preview-15

**Biological magnetic materials**

Experimentally observed magnetic organelles.

bioem26-preview-21

**Magnetoreception**

Biological mechanisms of magnetic-field detection.

Academic level

#### Foundational biology to magnetic biophysics

Relevance to BioEM

#### High–Very high

Estimated core study time

10–12 hours

Prerequisites

Chapter 1 and Lessons 2.1–2.5

Principal disciplines

Molecular biology, spin chemistry and magnetic biophysics

Teaching approach

Biological mechanisms, physical intuition and experimental evidence

### Introduction — Is living matter magnetic?

In Lesson 2.5, we studied how the brain and heart generate magnetic fields through their endogenous electrical activity.

But this raises several more fundamental questions.

Does biological matter itself possess magnetic properties? Can a magnetic field influence a living cell without directly stimulating its membrane electrically? Can organisms detect the Earth's magnetic field? Why does blood oxygenation change its magnetic properties? Why are hydrogen nuclei particularly useful in magnetic resonance imaging?

The answers require us to understand biology at several different organizational scales.


bioem26-figure-1

Figure 2.6.1 — The biological hierarchy of magnetic phenomena.

### Our scope and relevance filter

As you requested, every substantive biological topic in this lesson will have high or very high relevance to Bioelectromagnetics.

| Section | Subject                                                       | BioEM relevance |
| ------- | ------------------------------------------------------------- | --------------- |
| 2.6.1   | Biological origins of magnetic properties                     | Very high       |
| 2.6.2   | Water, hydrogen nuclei and biological nuclear magnetism       | Very high       |
| 2.6.3   | Hemoglobin and oxygen-dependent magnetism                     | Very high       |
| 2.6.4   | Biological iron storage and magnetic minerals                 | High            |
| 2.6.5   | Magnetosomes and magnetotactic microorganisms                 | Very high       |
| 2.6.6   | Biological responses to magnetic forces and torques           | Very high       |
| 2.6.7   | Magnetoreception in animals                                   | High            |
| 2.6.8   | Cryptochrome and spin-dependent biochemical reactions         | Very high       |
| 2.6.9   | Magnetic-field interactions with physiological ionic currents | Very high       |
| 2.6.10  | Static versus time-varying magnetic-field effects             | Very high       |
| 2.6.11  | Endogenous biomagnetism versus material magnetism             | Very high       |
| 2.6.12  | Experimental evidence and research methodology                | Very high       |
| 2.6.13  | Authentic scientific and computational laboratories           | Very high       |
| 2.6.14  | Examination, homework and assessment                          | Very high       |

We will not repeat the magnetic-field theory, Maxwell equations, general quantum mechanics or constitutive relations already studied in Chapter 1. We will also avoid detailed zoology, general animal migration biology, unrelated iron metabolism and speculative magnetic therapies.

Full NMR and MRI theory, electromagnetic induction, magnetic stimulation, magnetic nanoparticle heating, exposure dosimetry and biomagnetic inverse problems will receive their own rigorous treatment in the relevant later chapters.

Our present objective is to understand **the biological systems upon which those electromagnetic mechanisms act.**

(magnetic-section-1)=
## 2.6.1 Biological origins of magnetic properties

*منشأ خواص مغناطیسی مواد زیستی*

### A. Why does most biological matter not behave like a permanent magnet?

Your body contains enormous numbers of electrons and atomic nuclei.

Many of these particles possess intrinsic magnetic moments. Nevertheless, under ordinary conditions, the human body does not behave like a bar magnet.

To understand why, we must distinguish the magnetic properties of individual particles from the collective magnetic organization of a biological material.

Recall from Lesson 2.2 that molecules are formed through electronic interactions. Electrons occupy quantum states, and their spins and orbital magnetic contributions can combine or compensate.

In many stable biological molecules, electrons are paired, producing little or no permanent net electronic magnetic moment.

In other biological molecules, particularly certain metal-containing proteins and reactive molecular intermediates, unpaired electrons can contribute significantly to their magnetic behavior.


bioem26-figure-2

Figure 2.6.2 — Simplified electronic-spin representation. The arrows symbolize spin states, not literal rotation of electrons around their axes. Actual molecular magnetism also depends on orbital contributions and interactions between electrons.

This distinction becomes exceptionally important in hemoglobin, iron-containing proteins, free radicals and biological magnetic minerals.

### B. Three principal forms of magnetism in biological systems

**Diamagnetism — دیامغناطیس**

An applied magnetic field induces a magnetization opposing the field.

Biological examples include water and many organic molecular structures.

The response is generally weak.

**Paramagnetism — پارامغناطیس**

Magnetic moments tend to align statistically with an applied field.

A particularly important biological example is deoxygenated hemoglobin.

Thermal motion competes with magnetic alignment.

**Ferrimagnetism — فری‌مغناطیس**

Magnetic moments possess ordered, opposing contributions of unequal magnitude, producing a net magnetic moment.

Magnetite is a particularly important biological example when synthesized by magnetotactic bacteria.

At sufficiently small particle dimensions, some magnetic particles can exhibit **superparamagnetism**, in which thermal fluctuations cause their collective moment to reverse on the relevant observation timescale.

We will return to its biological significance when studying iron-storage proteins.

### C. Magnetic susceptibility of biological materials

We only need a brief reminder of the familiar linear constitutive relationship:


```{math}
:label: magnetic-equation-1

\mathbf M=\chi_m\mathbf H.
```


Here, $\chi_m$ is the dimensionless SI volume magnetic susceptibility.

| Biological material     | Principal magnetic behavior                                           |
| ----------------------- | --------------------------------------------------------------------- |
| Pure water              | Diamagnetic                                                           |
| Many organic molecules  | Diamagnetic                                                           |
| Oxygenated hemoglobin   | Diamagnetic                                                           |
| Deoxygenated hemoglobin | Paramagnetic molecular contribution                                   |
| Molecular oxygen        | Paramagnetic                                                          |
| Magnetite crystals      | Ferrimagnetic; particle behavior also depends on size and temperature |

Most ordinary biological tissues are weakly magnetic, with susceptibilities close to that of water.

However, small susceptibility differences can still be experimentally important, especially in magnetic resonance measurements.

**A weak magnetic susceptibility does not mean that a material is electromagnetically irrelevant.**

(magnetic-lab-1)=
### D. Virtual laboratory 1 — Magnetic behavior of biological matter

#### Magnetic susceptibility and induced magnetization


bioem26-widget-1


#### Scientific observations

Select water and apply a nonzero magnetic field.

Its induced magnetization points opposite to the applied field.

Then select the illustrative paramagnetic solution.

The magnetization reverses direction.

Notice that a negative susceptibility does not imply a negative absolute permeability. For ordinary biological matter, the relative permeability remains very close to unity.

(magnetic-section-2)=
## 2.6.2 Water, hydrogen nuclei and biological nuclear magnetism

*آب، هسته‌های هیدروژن و مغناطیس هسته‌ای زیستی*

We have studied the importance of water for cellular organization, molecular interactions and ionic transport in our previous lessons.

Water has another exceptionally important physical property: it contains hydrogen nuclei that possess magnetic moments.

### A. Why is hydrogen important in BioEM?

bioem26-preview-205

**Water**

Contains two hydrogen atoms per molecule and is abundant in biological tissues.

bioem26-preview-211

**Lipids**

Also contain abundant hydrogen nuclei, particularly within hydrocarbon chains.

A hydrogen-1 nucleus consists of a single proton.

The proton possesses intrinsic angular momentum, called nuclear spin, and an associated magnetic moment.

The fact that the electrons in a water molecule are paired does not eliminate the nuclear magnetic moments of its hydrogen nuclei.

Water can therefore simultaneously exhibit:

- A weak electronic diamagnetic response.
- Nuclear magnetic behavior associated with its hydrogen nuclei.

These are two different physical phenomena occurring in the same biological material.

### B. Why is biological water particularly useful for magnetic resonance?

Different biological tissues contain water in different molecular environments.

bioem26-preview-234

**Relatively mobile water**

Water molecules undergo translational and rotational motion in biological fluids and intracellular environments.

bioem26-preview-240

**Water associated with macromolecules**

Interactions with protein surfaces, membranes and other molecular structures influence water mobility.

bioem26-preview-246

**Compartmentalized tissue water**

Biological boundaries and microscopic tissue organization create different local molecular environments.

These are not necessarily permanently separated water populations. Water molecules can exchange between different environments.

The extent of water mobility and molecular interaction influences nuclear magnetic relaxation and other measurable magnetic resonance properties.

This is why magnetic resonance imaging can distinguish tissues even when the principal measured nuclei are chemically identical hydrogen nuclei.

The biological environment is different.

### C. Nuclear spin populations

A magnetic field creates an energy difference between the two allowed proton spin projections along that field.

At physiological temperature, the thermal population difference is small, but a macroscopic tissue specimen contains an enormous number of hydrogen nuclei.

For an ideal spin-½ proton ensemble at thermal equilibrium,


```{math}
:label: magnetic-equation-2

P=\tanh\left(\frac{\mu_pB}{k_BT}\right),
```


where $\mu_p\approx1.4106\times10^{-26}\ \mathrm{J/T}$ is the proton magnetic moment magnitude.

We use this result only to establish a biological scale. Its rigorous quantum-mechanical derivation and the dynamics of nuclear magnetic resonance belong to the subsequent magnetic resonance material.

(magnetic-lab-2)=
### D. Virtual laboratory 2 — From biological water to nuclear magnetization

#### Nuclear magnetism of hydrogen in biological water


bioem26-widget-2


#### Worked example

At a temperature of 310 K and a field of 3 T,


```{math}
:label: magnetic-equation-3

P\approx9.89\times10^{-6}.
```


This corresponds to approximately 9.89 excess aligned spin-state populations per million hydrogen nuclei.

For a specimen containing 750 mL of water, however, there are approximately


```{math}
:label: magnetic-equation-4

N_H\approx5.01\times10^{25}
```


hydrogen nuclei.

Consequently, the equilibrium population difference is approximately


```{math}
:label: magnetic-equation-5

\Delta N\approx4.95\times10^{20}.
```


A very small relative magnetic polarization can therefore produce an experimentally useful macroscopic magnetic signal.

#### Connection to our future chapters

We now understand the three biological prerequisites for proton magnetic resonance:

1. Biological tissues contain abundant hydrogen nuclei.
2. Those nuclei possess intrinsic magnetic moments.
3. Their local biological molecular environments influence their magnetic resonance behavior.

We are not yet studying RF excitation, Bloch equations, relaxation-time modeling or magnetic resonance image formation.

(magnetic-section-3)=
## 2.6.3 Hemoglobin and oxygen-dependent magnetism

*هموگلوبین و خواص مغناطیسی وابسته به اکسیژن*

This is one of the most important biological examples of the relationship between molecular structure, physiological function and magnetic properties.

### A. What is hemoglobin?

bioem26-preview-348

**Red blood cells — Erythrocytes**

Specialized blood cells transporting oxygen between the lungs and tissues.

bioem26-preview-354

**Hemoglobin**

The principal oxygen-transporting protein inside red blood cells.

The predominant adult human hemoglobin, HbA, contains four protein subunits: two alpha and two beta chains.

Each subunit contains a nonprotein molecular component called a **heme group**.

Each heme group contains an iron atom capable of participating in reversible oxygen binding.

One functional hemoglobin molecule can consequently bind up to four oxygen molecules.

### B. Interactive hemoglobin anatomy

(magnetic-lab-3)=
#### Virtual laboratory 3 — Molecular organization of hemoglobin


bioem26-widget-3


### C. The heme group — Where biology meets quantum physics

bioem26-preview-386

[chem.libretexts.org](https://chem.libretexts.org/Courses/Saint_Marys_College_Notre_Dame_IN/CHEM_342%3A_Bio-inorganic_Chemistry/Readings/Metals_in_Biological_Systems_%28Saint_Mary%27s_College%29/Oxygen_transport_and_Storage/Red_Blood_%28Mammals%29/Hemoglobin%3A_Oxygen_transport_in_mammals?utm_source=chatgpt.com)


bioem26-figure-3

Figure 2.6.3 — Molecular hemoglobin and its oxygen-binding heme environment. Source: Chemistry LibreTexts. Compare the iron position and molecular coordination in the oxygenated and deoxygenated states.

The heme group contains a ring-like molecular structure called a porphyrin.

The iron atom occupies the central coordination region.

The neighboring atoms and bound oxygen influence the electronic energy levels and spin configuration of the iron-containing complex.

You do not need to study the entire theory of coordination chemistry here. What matters for our course is that molecular binding can change electronic magnetic behavior.

### D. Why does oxygen binding change hemoglobin magnetism?

| Property                              | Deoxygenated hemoglobin                                           | Oxygenated hemoglobin                              |
| ------------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------- |
| Oxygen occupancy                      | Unbound heme site                                                 | Oxygen bound to the heme                           |
| Electronic spin behavior              | High-spin iron center, approximately $S=2$ per unligated heme | Coupled electronic ground state with net spin zero |
| Principal molecular magnetic behavior | Paramagnetic                                                      | Diamagnetic                                        |
| Physiological role                    | Can bind oxygen                                                   | Carries bound oxygen                               |

In deoxygenated hemoglobin, the iron center has unpaired electrons.

In oxyhemoglobin, interactions between iron and oxygen produce a net spin-singlet ground state. Its detailed electronic structure involves iron–oxygen coupling and should not be reduced to the claim that oxygen merely removes every unpaired electron.

The magnetic distinction between these states was demonstrated experimentally by Linus Pauling and Charles Coryell in 1936.




This discovery is especially relevant to BioEM because it demonstrates that an ordinary physiological biochemical process can change the magnetic properties of living tissue.

### E. Authentic interactive three-dimensional molecular investigation

bioem26-preview-425

**Human deoxyhemoglobin**

PDB ID: 2HHB

X-ray structure at 1.74 Å resolution.

[Open interactive 3D structure](https://www.rcsb.org/3d-view/2HHB?utm_source=chatgpt.com)

[Original structure record](https://www.rcsb.org/structure/2HHB?utm_source=chatgpt.com)

bioem26-preview-437

**Human oxyhemoglobin**

PDB ID: 1HHO

X-ray structure at 2.1 Å resolution.

[Open interactive 3D structure](https://www.rcsb.org/3d-view/1HHO?utm_source=chatgpt.com)

[Original structure record](https://www.rcsb.org/structure/1HHO?utm_source=chatgpt.com)

In the molecular viewers, select the biological assembly, identify the heme groups and compare the environments around their iron centers.

Notice that the experimentally determined molecular coordinates provide structural information.

A structural rendering alone does not directly measure magnetic susceptibility or determine the entire electronic spin state.

For those quantities, we require magnetic measurements and appropriate electronic-structure evidence.

### F. Hematocrit and blood oxygen saturation

Before investigating blood magnetism quantitatively, we need two physiological definitions.

**Hematocrit (Hct)** is the fraction of blood volume occupied by red blood cells.

**Hemoglobin oxygen saturation (**$Y$**)** is the fraction of available hemoglobin oxygen-binding sites occupied by oxygen.

These are different variables.

A blood sample can contain a large number of red blood cells but have relatively low oxygen saturation, or contain fewer red blood cells with highly oxygenated hemoglobin.

Both variables influence the blood's magnetic susceptibility.

(magnetic-lab-4)=
### G. Virtual laboratory 4 — Magnetic susceptibility of blood

A useful approximation for the susceptibility change of blood relative to the fully oxygenated state at the same hematocrit is


```{math}
:label: magnetic-equation-6

\boxed{ \Delta\chi_{\mathrm{blood}} \approx \mathrm{Hct}(1-Y)\Delta\chi_{\mathrm{do}}. }
```


Experimental research has reported a susceptibility difference $\Delta\chi_{\mathrm{do}}$ of approximately 0.273 ppm in CGS units, corresponding to approximately 3.43 ppm in SI volume susceptibility units.




We will use the rounded representative value of 3.4 ppm in the following laboratory.

#### Biological oxygenation and magnetic susceptibility


bioem26-widget-4


#### Worked example

For hematocrit of 45% and oxygen saturation of 70%,


```{math}
:label: magnetic-equation-7

\Delta\chi \approx0.45(1-0.70)(3.4)
```



```{math}
:label: magnetic-equation-8

\boxed{\Delta\chi\approx0.459\ \mathrm{ppm}.}
```


Although this difference is extremely small, it can alter the local magnetic environment sufficiently to influence sensitive magnetic resonance measurements.

Notice that blood containing deoxyhemoglobin does not necessarily become a strongly paramagnetic bulk material. The positive oxygenation-dependent contribution exists alongside the diamagnetic contributions of water and other constituents.

### H. The biological foundation of BOLD functional MRI

In Lesson 2.5, we examined how neuronal currents produce EEG and MEG signals.

Functional MRI based on blood oxygenation measures something different.


bioem26-figure-4

Figure 2.6.4 — The biological chain connecting neural activity to BOLD magnetic resonance contrast. The physiological and magnetic responses are more complex than this linear schematic.

BOLD stands for **blood oxygenation level-dependent** contrast.

The magnetic effect of deoxyhemoglobin influences the local field experienced by surrounding water nuclei and can modify the measured magnetic resonance signal.

This contrast mechanism was demonstrated by Ogawa and colleagues in 1990.




Importantly, BOLD is influenced by blood flow, blood volume, oxygen consumption and vascular organization.




It is not a direct measurement of neuronal action potentials.

| EEG / MEG                                                           | BOLD fMRI                                                                            |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| Observes electromagnetic consequences of neural electrical currents | Observes a magnetic resonance signal influenced by physiological oxygenation changes |
| Can reflect millisecond-scale neural events                         | Typically reflects a slower vascular and metabolic response                          |
| Depends on electrical source organization                           | Depends on susceptibility, vascular and physiological organization                   |

This is a particularly valuable integration of Lessons 2.3, 2.5 and 2.6.

(magnetic-section-4)=
## 2.6.4 Biological iron storage and magnetic minerals

*ذخیرهٔ زیستی آهن و مواد معدنی مغناطیسی*

Iron is particularly important in biological magnetism, but the statement that a biological molecule contains iron tells us very little about its actual magnetic behavior.

The chemical environment and collective organization of iron atoms are essential.

### A. The different biological forms of iron

| Biological structure | Organization of iron                          | Principal function                          |
| -------------------- | --------------------------------------------- | ------------------------------------------- |
| Hemoglobin           | Individual iron centers in heme groups        | Oxygen transport                            |
| Cytochromes          | Iron-containing molecular cofactors           | Electron transfer                           |
| Iron–sulfur proteins | Molecular clusters containing iron and sulfur | Electron transfer and biochemical reactions |
| Ferritin             | Mineralized iron within a protein shell       | Iron storage                                |
| Magnetosomes         | Organized magnetic mineral nanocrystals       | Magnetic orientation in microorganisms      |

Recall the cytochromes and iron–sulfur proteins from our mitochondrial bioenergetics lesson.

Those structures participate in biological electron transfer, but their presence does not automatically make mitochondria strongly magnetic.

### B. Ferritin — A naturally occurring biological nanostructure

Ferritin is an iron-storage protein that forms a hollow molecular cage.

Typical mammalian ferritin contains 24 protein subunits organized around an internal cavity, where iron can be stored in a mineralized form.

bioem26-preview-585

**Experimentally determined protein structure**

Human ferritin light-chain assembly, PDB 2FFX.

bioem26-preview-591

**Mineral-core organization**

Proposed mineralization stages and a corresponding electron microscopy image.


bioem26-figure-5

Figure 2.6.5 — Protein architecture and internal mineralization of ferritin. The right-hand figure originates from the experimental study of human hepatic ferritin mineral cores.

[Explore ferritin in 3D — RCSB PDB 2FFX](https://www.rcsb.org/3d-view/2FFX?utm_source=chatgpt.com) · [Read the original mineral-core microscopy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2832756/?utm_source=chatgpt.com)

Ferritin typically has an external diameter of approximately 12 nm and an internal cavity of approximately 8 nm.

Its biological function is to store iron in a controlled molecular environment, limiting the availability of potentially reactive free iron.

Its mineral core is usually ferrihydrite-like, although biological iron-storage minerals can be structurally and chemically complex.

### C. Ferritin is not a miniature permanent magnet

**Ferritin mineral core**

**Ferrimagnetic mineral crystal**


bioem26-figure-6

Figure 2.6.6 — Conceptual comparison of magnetic compensation in an iron-storage core and ferrimagnetic ordering. This is not an atomistic model of either mineral.

The moments in ferritin's predominantly antiferromagnetically coupled mineral core largely compensate one another, although uncompensated spins and other contributions produce measurable magnetic behavior.

Its response depends on core composition, iron loading, temperature and observation timescale.

We must therefore distinguish:

- The number of iron atoms.
- The arrangement of the iron atoms.
- The magnetic coupling between their electronic moments.
- The resulting net magnetic moment of the complete structure.

This is why counting iron atoms is not sufficient to predict the magnetic force on a biological protein.

### D. Biological magnetism and superparamagnetism

For a sufficiently small magnetic particle, thermal fluctuations may repeatedly reverse its collective magnetic moment.

If these reversals occur much faster than the experimental observation time, the particle can exhibit superparamagnetic behavior.

The particle may respond appreciably to an applied magnetic field but show negligible time-averaged remanent magnetization after the field is removed.

This is an important distinction for naturally occurring and engineered biological magnetic nanoparticles.

It is not a universal characteristic of every iron-containing protein.

### E. Magnetic materials in human tissues

Ferritin and other iron-containing deposits contribute to magnetic susceptibility variations in human organs.

Magnetite particles have also been detected in human brain specimens.

However, such particles can have different origins, including environmental exposure. A 2016 study identified brain magnetite nanoparticles with morphological characteristics consistent with externally generated particles.




Finding magnetic particles in tissue does not establish that the tissue contains a functional magnetic sensory system.

To demonstrate such a system, researchers must identify the relevant biological structures, their physical coupling mechanisms, their physiological outputs and reproducible responses.

We will return to this distinction throughout the lesson.

(magnetic-section-5)=
## 2.6.5 Magnetosomes and magnetotactic microorganisms

*مگنتوزوم‌ها و میکروارگانیسم‌های مغناطیس‌گرا*

This is probably the clearest naturally occurring example of a biological structure specifically organized to interact mechanically with a weak environmental magnetic field.

### A. What are magnetotactic bacteria?

Magnetotactic bacteria are diverse microorganisms whose magnetic structures help orient their movement relative to magnetic field lines.

Many inhabit aquatic environments and sediments, where oxygen and chemical conditions vary with depth.

Unlike most animal cells, these microorganisms synthesize specialized intracellular magnetic mineral structures.

bioem26-preview-674

[planet-vie.ens.fr](https://planet-vie.ens.fr/thematiques/cellules-et-molecules/molecules/des-structures-cristallines-dans-les-organismes?utm_source=chatgpt.com)


bioem26-figure-7

Figure 2.6.7 — Authentic transmission electron micrographs of a magnetotactic bacterium and its intracellular mineral crystals. The visible scale bars are 0.5 µm and 0.2 µm. Source: Planet-Vie, École normale supérieure.

Notice the dark, approximately regularly spaced particles within the cell.

These particles are not randomly distributed iron deposits. They form organized structures called magnetosomes.

### B. What is a magnetosome?

A magnetosome is a specialized intracellular compartment containing a biologically formed magnetic mineral crystal.

In many well-studied magnetotactic bacteria, the mineral is magnetite, $\mathrm{Fe_3O_4}$. Some species instead produce greigite, $\mathrm{Fe_3S_4}$.

bioem26-preview-690

[pubs.rsc.org](https://pubs.rsc.org/en/content/articlehtml/2021/na/d0na01086c?utm_source=chatgpt.com)


bioem26-figure-8

Figure 2.6.8 — Experimental microscopy of bacterial magnetosomes and a schematic of their mineral core and surrounding membrane. Source: Nanoscale Advances (2021), DOI: 10.1039/D0NA01086C.

A magnetosome contains three important components.

| Component                | Biological and physical significance                                  |
| ------------------------ | --------------------------------------------------------------------- |
| Magnetic mineral crystal | Provides a substantial magnetic moment                                |
| Membrane envelope        | Creates a controlled environment for mineral formation                |
| Associated proteins      | Participate in crystal formation, mineral regulation and organization |

The magnetosome is therefore not simply a magnetic nanoparticle accidentally trapped inside a cell.

It is a biologically produced and organized structure.

### C. Biomineralization

Biomineralization is the biological production of inorganic mineral structures.

In the magnetosome system, the cell regulates iron transport, local chemical conditions, mineral formation and crystal organization.

This permits the formation of magnetic nanocrystals with controlled dimensions and morphology.

bioem26-preview-716

[frontiersin.org](https://www.frontiersin.org/journals/chemistry/articles/10.3389/fchem.2020.00745/full?utm_source=chatgpt.com)

Magnetosome-associated proteins also help organize the particles into intracellular chains. This organization can involve filament-forming proteins, such as MamK, in well-studied magnetospirilla.




We do not need to memorize the individual magnetosome genes.

The biologically important conclusion is that a living cell can control the formation and spatial arrangement of magnetic materials.

### D. Why are magnetosomes arranged in chains?

Consider a cell containing ten similar magnetic particles.

If their magnetic moments point in unrelated directions, the vector sum may be relatively small.

If their moments are organized in a common direction, the total magnetic moment can be much larger.

**Disordered magnetic particles**

Partial cancellation can reduce the cellular net moment.

**Ordered magnetosome chain**

Approximately aligned magnetic moments reinforce one another.

The principle is related to our previous study of biological source organization in the brain.

In Lesson 2.5, organized neuronal current dipoles could reinforce one another.

Here, organized **magnetic dipoles** can reinforce one another.

Remember that these are different physical quantities:


```{math}
:label: magnetic-equation-9

[p_{\mathrm{current}}]=\mathrm{A\cdot m}, \qquad [m_{\mathrm{magnetic}}]=\mathrm{A\cdot m^2}.
```


(magnetic-lab-5)=
### E. Virtual laboratory 5 — Construct a biological magnetic chain

#### Magnetosome-chain magnetic moment explorer


bioem26-widget-5


#### Scientific observations

Increase the number of magnetosomes while keeping the crystal diameter fixed.

The ideal net moment increases linearly.

Now increase the diameter.

For a fixed crystal magnetization, magnetic moment increases with the crystal volume and therefore with the cube of its diameter.

The biological regulation of crystal dimensions is consequently important to magnetic performance.

However, making the particles larger indefinitely would not necessarily improve the system. Magnetic domain formation, biological dimensions and molecular constraints eventually become important.

### F. How do these bacteria actually move?

Magnetotactic bacteria possess biological motility mechanisms, frequently including rotating flagella.

The magnetosome chain primarily helps orient their motion relative to the magnetic field.

The magnetic field does not supply all the energy required for swimming.


bioem26-figure-9

Figure 2.6.9 — Magnetic alignment combined with biologically powered locomotion. The exact swimming direction and flagellar configuration vary between species and physiological conditions.

For many magnetotactic bacteria, magnetic orientation works together with chemical sensing, such as aerotaxis — directed movement associated with oxygen conditions.

The organism can therefore use magnetic organization to simplify its search for a suitable biological environment.

This is an example of a magnetic interaction integrated with metabolism, molecular organization and biological motility.

(magnetic-section-6)=
## 2.6.6 Biological responses to magnetic forces and torques

*پاسخ‌های زیستی به نیروها و گشتاورهای مغناطیسی*

We now need a small amount of familiar electromagnetic physics to understand why the magnetosome chain is functional.

### A. Magnetic torque is different from magnetic attraction

For an object possessing an approximately fixed magnetic moment $\mathbf m$, the magnetic torque is


```{math}
:label: magnetic-equation-10

\boldsymbol{\tau}=\mathbf m\times\mathbf B.
```


Its orientational magnetic energy is


```{math}
:label: magnetic-equation-11

U=-\mathbf m\cdot\mathbf B.
```


A spatially uniform static magnetic field can exert a torque on a misaligned permanent magnetic dipole.

It need not produce a net translational magnetic force.

In contrast, an approximately fixed dipole in a spatially nonuniform magnetic field can experience a force described by


```{math}
:label: magnetic-equation-12

\mathbf F=\nabla(\mathbf m\cdot\mathbf B).
```


These are familiar physical relationships from Chapter 1.

The new biological element is the origin and magnitude of $\mathbf m$.

(magnetic-lab-6)=
### B. Virtual laboratory 6 — Rotation of a magnetotactic bacterium

#### Magnetic alignment in a biological microorganism


bioem26-widget-6


The torque vanishes at both 0° and 180°.

But these orientations are not equally stable.

At 0°, the magnetic energy is minimized. At 180°, it is maximized, making exact antiparallel alignment unstable to a small angular perturbation in this ideal model.

### C. Why can a microorganism respond to the Earth's magnetic field?

The Earth's field is typically about 25–65 µT, depending on geographical location.




This is extraordinarily weak compared with the static fields used in MRI.

Yet the magnetic moment of a magnetosome chain can be sufficiently large for appreciable alignment.

Consider a representative bacterium with


```{math}
:label: magnetic-equation-13

m=4\times10^{-16}\ \mathrm{A\cdot m^2}
```


in a field of


```{math}
:label: magnetic-equation-14

B=50\ \mu\mathrm T.
```


Its characteristic magnetic energy is


```{math}
:label: magnetic-equation-15

mB=2.0\times10^{-20}\ \mathrm J.
```


At 298 K,


```{math}
:label: magnetic-equation-16

k_BT\approx4.11\times10^{-21}\ \mathrm J.
```


Therefore,


```{math}
:label: magnetic-equation-17

\boxed{\frac{mB}{k_BT}\approx4.86.}
```


The magnetic orientational energy is several times the thermal energy scale.

The resulting alignment can be biologically meaningful even in an Earth-strength field.

Magnetic moments of this order have been reported experimentally for certain magnetotactic bacteria, although actual values vary among species and individual cells.




### D. Comparing single molecules and organized magnetic structures

(magnetic-lab-7)=
#### Virtual laboratory 7 — Magnetic energy versus thermal energy


bioem26-widget-7


#### Interpretation

At 50 µT and approximately room temperature, the characteristic energy associated with a single Bohr magneton is only about $10^{-7}k_BT$.

For a sufficiently large magnetosome chain, however, the magnetic energy may be comparable to or larger than $k_BT$.

This demonstrates the importance of collective magnetic organization.

But an important caution is necessary:

**A small **$mB/k_BT$** ratio does not prove that every possible magnetic interaction is biologically impossible.**

Nonequilibrium spin-dependent chemical reactions, collective processes, amplification and sufficiently sensitive measurements can follow mechanisms that are not governed simply by equilibrium orientational alignment.

We will examine one such mechanism in Section 2.6.8.

(magnetic-section-7)=
## 2.6.7 Magnetoreception in animals

*حس مغناطیسی در جانوران*

Magnetoreception is the biological ability to detect magnetic-field information.

It is a particularly interesting topic for Bioelectromagnetics because the relevant environmental fields can be extremely weak.

### A. Is magnetoreception an established biological phenomenon?

Yes. Controlled behavioral experiments provide evidence that several animal species use geomagnetic information for orientation or navigation.

However, the exact molecular and cellular mechanisms remain incompletely understood in many species.

bioem26-preview-984

**Migratory birds**

Magnetic compass orientation.

bioem26-preview-990

**Sea turtles**

Geomagnetic orientation and navigational information.

bioem26-preview-996

**Certain fish**

Magnetic information associated with movement and navigation.

Our objective is not to study animal migration.

We are interested in the physical and biological transduction mechanisms through which magnetic information could influence an organism.

### B. What is a sensory transduction mechanism?

Sensory transduction is the conversion of a physical or chemical stimulus into a biological signal.

Consider familiar examples.

| Environmental stimulus | Biological transduction                                                   |
| ---------------------- | ------------------------------------------------------------------------- |
| Light                  | Photochemical changes in photosensitive molecules                         |
| Mechanical force       | Activation of mechanically sensitive molecular structures                 |
| Temperature            | Changes in temperature-sensitive molecular processes                      |
| Electric field         | Changes in electrically sensitive biological systems                      |
| Magnetic field         | Requires a mechanism coupling magnetic information to biological activity |

The general architecture of a magnetoreceptor would therefore need to contain the following stages.


bioem26-figure-10

Figure 2.6.10 — General architecture of biological magnetic sensory transduction. This framework does not imply that every stage has been identified experimentally in any particular animal.

### C. Principal proposed mechanisms

Three broad physical mechanisms deserve our attention.

| Mechanism                  | Proposed biological coupling                                                                              | Evidence status                                                                               |
| -------------------------- | --------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Magnetic mineral mechanism | Mechanical effects of magnetic particles influence sensory structures                                     | Established for bacterial alignment; many proposed animal receptors remain unconfirmed        |
| Radical-pair mechanism     | Magnetic fields influence spin-dependent chemical reactions                                               | Experimentally supported at the molecular level; a leading animal magnetoreception hypothesis |
| Electromagnetic induction  | Movement relative to a magnetic field produces electrical signals detected by electroreceptive structures | Physically plausible and relevant to some aquatic animals; biological implementation varies   |

These mechanisms are not mutually exclusive across all species.

Different organisms may use different physical principles.

### D. Inclination compass versus polarity compass

Many experiments on migratory birds indicate that their magnetic compass behaves as an inclination compass.

Unlike an ordinary technical compass, an ideal inclination compass does not distinguish a magnetic-field vector from its complete reversal. Instead, it uses the orientation of the field axis and its inclination relative to the environment.




This provides an important experimental clue regarding the symmetry of the underlying biological mechanism.

(magnetic-lab-8)=
### E. Virtual laboratory 8 — Magnetic sensory symmetry

#### Comparing polarity-sensitive and axis-sensitive responses


bioem26-widget-8


Reverse the magnetic vector.

The polarity-sensitive output reverses sign, whereas the axis-sensitive output remains unchanged.

Researchers can use similar symmetry-based experimental reasoning to distinguish between competing biological mechanisms.

It is not necessary to know the complete receptor structure before establishing which physical properties its response must possess.

### F. Why the magnetite hypothesis requires careful evaluation

A particularly instructive scientific case concerns proposed magnetic receptors in the upper beak of pigeons.

Earlier research described iron-rich structures that were interpreted as potential magnetic sensory neurons.

Subsequent anatomical and immunohistochemical investigations identified those particular iron-rich cells as macrophages — immune-system cells — rather than the proposed sensory neurons.




This does not eliminate every possible mineral-based magnetoreception mechanism.

It does demonstrate that magnetic material detection alone is insufficient to identify a magnetic receptor.

We must establish its biological identity and functional role.

### G. Do humans possess a magnetic sense?

Human responses to geomagnetic-field changes have been investigated experimentally.

For example, a 2019 study reported changes in EEG alpha-band activity following particular rotations of Earth-strength magnetic fields.




However, a reliable human navigational magnetic sense and its receptor mechanism have not been established.

We will not treat such findings as proof that humans can consciously detect magnetic fields or that ordinary environmental magnetic exposure produces a particular neurological effect.

(magnetic-section-8)=
## 2.6.8 Cryptochrome and spin-dependent biochemical reactions

*کریپتوکروم و واکنش‌های بیوشیمیایی وابسته به اسپین*

This section introduces a fundamentally different magnetic interaction from the mechanical rotation of a magnetosome chain.

Here, magnetic information may influence the outcome of a chemical reaction.

### A. What is a free radical?

A radical is a chemical species possessing at least one unpaired electron.

Many radicals are highly reactive, although their stability and chemical behavior depend strongly on their molecular environment.

Recall from Lesson 2.3 that electron transfer is an essential biochemical process.

When an electron is transferred between molecules, suitable molecular systems can form radical intermediates.


bioem26-figure-11

Figure 2.6.11 — Conceptual formation of a radical pair through electron transfer. The exact charge states and electronic configurations depend on the molecular reaction. Not every electron-transfer event produces a magnetically relevant radical pair.

A radical pair contains two radicals whose electron spins can possess correlated quantum states.

Those spin states can influence subsequent chemical reaction pathways.

### B. Singlet and triplet states

For two electron spins, there are two broad spin configurations relevant to our discussion.

| Spin state | Total electronic spin |
| ---------- | --------------------- |
| Singlet    | $S=0$             |
| Triplet    | $S=1$             |

The singlet state and the three triplet substates are quantum states, not simply classical arrangements of two rotating magnetic arrows.

The essential biological and chemical point is that different spin states can favor different reaction outcomes.

For example, a singlet radical pair may be able to recombine into a particular molecular product, whereas a triplet pair may follow another pathway or require a change of spin state first.

The precise outcome depends on the chemical system.

### C. How can a weak magnetic field change chemical behavior?

A radical pair can undergo transitions between singlet and triplet character.

These dynamics are influenced by several magnetic interactions, including:

- Electron spin interaction with the external magnetic field.
- Hyperfine interactions between electron spins and nearby nuclear spins.
- Interactions between the two radicals.
- Molecular motion, recombination and spin decoherence.

The external magnetic field can change the evolution of the spin state and consequently the fraction of reaction events that follow particular chemical pathways.

This is fundamentally different from assuming that the magnetic field must mechanically rotate an entire protein against thermal motion.

### D. What is cryptochrome?

bioem26-preview-1174

[mdpi.com](https://www.mdpi.com/2079-7737/13/4/262?utm_source=chatgpt.com)

Cryptochromes are a family of proteins found in various organisms.

Some are involved in light-dependent biological processes, and some have functions associated with biological clocks.

Several cryptochrome proteins contain or can bind a molecular cofactor called flavin adenine dinucleotide (FAD).

Recall from Lesson 2.3 that FAD is also an important molecular participant in biological electron-transfer processes.

In proposed light-dependent magnetoreception mechanisms, illumination can initiate electron transfer involving a flavin cofactor and neighboring amino-acid residues, often tryptophans.

This can generate radical pairs with magnetic-field-dependent spin dynamics.

### E. Authentic molecular investigation — Cryptochrome 4

bioem26-preview-1192

**Pigeon cryptochrome 4**

PDB ID: 6PU0

Experimentally determined protein structure containing FAD.

[Open the interactive 3D molecular model](https://www.rcsb.org/3d-view/6PU0?utm_source=chatgpt.com)

[Original structure record](https://www.rcsb.org/structure/6PU0?utm_source=chatgpt.com)

Examine the position of FAD within the surrounding protein structure.

Identify the difference between the protein's overall three-dimensional arrangement and the much smaller molecular region responsible for initial electron-transfer events.

A protein structure provides essential geometric information, but it does not by itself reveal the complete spin dynamics or establish a sensory function in a living animal.

(magnetic-lab-9)=
### F. Virtual laboratory 9 — Follow a proposed radical-pair transduction mechanism

#### Proposed cryptochrome magnetic transduction


bioem26-widget-9


(magnetic-lab-10)=
### G. Virtual laboratory 10 — Spin evolution and chemical reaction yield

We will introduce a very simple model to establish physical intuition.

Suppose a radical pair is initially in a singlet state and can undergo coherent mixing with a triplet state at an effective frequency $f$.

For an idealized two-state system, let


```{math}
:label: magnetic-equation-18

P_S(t)=\cos^2(\pi ft).
```


Suppose that the radical pair terminates with an exponentially distributed lifetime of mean $\tau$, independent of its spin state.

If termination in the singlet and triplet states produces different products, the illustrative singlet-product yield is


```{math}
:label: magnetic-equation-19

\Phi_S= \int_0^\infty \frac{e^{-t/\tau}}{\tau}P_S(t)\\,dt.
```


For our simplified model,


```{math}
:label: magnetic-equation-20

\boxed{ \Phi_S= \frac12\left[ 1+\frac{1}{1+(2\pi f\tau)^2} \right]. }
```


We use this as a pedagogical example, not a realistic cryptochrome spin Hamiltonian.

#### Simplified radical-pair reaction laboratory


bioem26-widget-10


#### Investigations

Set the mixing frequency to zero.

Every surviving pair remains in the initial singlet state in this model.

Now increase the mixing frequency or the mean lifetime.

The pair has more opportunity to develop triplet character before termination, changing the chemical yields.

This illustrates how a change in spin dynamics can produce a measurable change in chemistry without requiring the magnetic field to supply the chemical energy of the reaction.

The chemical energy can originate from light absorption and the molecular system itself.

### H. What has actually been demonstrated experimentally?

A 2021 study by Xu and colleagues examined cryptochrome 4 from a migratory songbird and demonstrated magnetic sensitivity of its radical-pair photochemistry under controlled experimental conditions.




This provides important molecular evidence supporting the radical-pair hypothesis.

However, several stages remain under investigation.

| Claim                                                                           | Scientific status                   |
| ------------------------------------------------------------------------------- | ----------------------------------- |
| Radical-pair chemical reactions can exhibit magnetic-field effects              | Established                         |
| Selected purified cryptochrome proteins exhibit magnetic sensitivity            | Experimentally demonstrated         |
| Some animals use geomagnetic information                                        | Supported by behavioral experiments |
| A complete cryptochrome-to-neuron magnetic sensory pathway has been established | Not yet established                 |
| Human cryptochromes provide a proven functional geomagnetic sensory system      | Not established                     |

A recent comprehensive review, *Magnetosensation: the unsolved mystery*, discusses both the evidence supporting proposed mechanisms and the important remaining inconsistencies.




#### The conceptual significance for BioEM

This mechanism demonstrates that biological magnetic-field interactions need not always begin with a macroscopic mechanical force.

A field may instead influence microscopic reaction dynamics, which can potentially be converted into a larger biological signal.

The full quantum-mechanical treatment is intentionally deferred.

(magnetic-section-9)=
## 2.6.9 Magnetic-field interactions with physiological ionic currents

*برهم‌کنش میدان مغناطیسی با جریان‌های یونی فیزیولوژیکی*

In Lessons 2.4 and 2.5, we learned that electrical currents in living matter are predominantly carried by ions moving through aqueous environments and biological membranes.

These moving charges can interact with magnetic fields.

This mechanism is independent of whether the biological material contains magnetite or other strongly magnetic particles.

### A. The Lorentz force in a biological environment

From Chapter 1, recall


```{math}
:label: magnetic-equation-21

\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B).
```


The magnetic contribution is


```{math}
:label: magnetic-equation-22

\mathbf F_B=q\mathbf v\times\mathbf B.
```


Because this force is perpendicular to the instantaneous particle velocity,


```{math}
:label: magnetic-equation-23

\mathbf F_B\cdot\mathbf v=0.
```


The magnetic component of the Lorentz force does not directly perform work on an individual point charge.

Nevertheless, magnetic deflection can redistribute charges, create electrical potential differences and transfer mechanical forces within a conducting fluid.

For our course, two established physiological examples are particularly important:

- Blood flowing through a strong static magnetic field.
- Naturally occurring ionic currents in the vestibular system of the inner ear.

### B. Blood as a moving ionic conductor

bioem26-preview-1359

bioem26-preview-1361

bioem26-preview-1363


Blood contains mobile ions in its aqueous plasma and cellular compartments.

When electrically conducting blood flows across a sufficiently strong magnetic field, its moving charge carriers experience magnetic forces.

Positive and negative charge carriers experience opposite magnetic-force directions for the same bulk-fluid velocity.

This can produce charge redistribution and an associated electric field.

The resulting phenomenon is an example of a **magnetohydrodynamic interaction**, abbreviated MHD.

Under simplified open-circuit conditions, the induced electric field can approximately satisfy


```{math}
:label: magnetic-equation-24

\mathbf E\approx-\mathbf v\times\mathbf B.
```


In an ideal conducting channel of transverse width $L$, the corresponding potential-difference magnitude can be approximated as


```{math}
:label: magnetic-equation-25

\boxed{|\Delta V|\approx vBL\sin\theta.}
```


Real blood vessels are surrounded by conducting tissues, possess complex geometry and exhibit spatially and temporally varying flow. Their voltage distributions cannot generally be obtained from this expression alone.

(magnetic-lab-11)=
### C. Virtual laboratory 11 — Moving biological fluid in a static magnetic field

#### Magnetohydrodynamic voltage in an idealized blood vessel


bioem26-widget-11


#### Worked example

Consider an illustrative blood-flow velocity of 0.5 m/s, a magnetic field of 3 T and a transverse distance of 20 mm.

If the field and flow are perpendicular,


```{math}
:label: magnetic-equation-26

|\Delta V|\approx0.5(3)(0.02)
```



```{math}
:label: magnetic-equation-27

\boxed{|\Delta V|\approx30\ \mathrm{mV}.}
```


This is an ideal local voltage scale across the specified channel geometry, not a 30 mV prediction for an ECG electrode on the skin.

### D. Why can ECG recordings change inside an MRI scanner?

In Lesson 2.5, we learned that ECG records potential differences arising from cardiac electrical activity.

Inside a strong magnetic field, flowing blood can generate an additional MHD-related voltage.

Consequently, a recorded ECG may contain contributions from both myocardial electrophysiology and blood-motion-related electromagnetics.

bioem26-preview-1437

[mdpi.com](https://www.mdpi.com/2313-433X/4/7/94?utm_source=chatgpt.com)

MHD-related voltage can substantially distort ECG recordings obtained during MRI, including during periods when imaging gradient and RF sequences are not operating.




This is an important scientific example of the distinction between:

- A change in the biological source itself.
- An additional physical source.
- A change or artifact in the recorded measurement.

A changed ECG waveform inside a magnetic field does not, by itself, establish that the heart's intrinsic electrical activation has changed.

### E. Magnetic vestibular stimulation

Another particularly important example involves the inner ear.

The vestibular system is a specialized sensory system that contributes to balance and perception of head motion.

bioem26-preview-1463

**Vestibular anatomy**

Fluid-filled sensory structures.

bioem26-preview-1469

**Sensory transduction**

Mechanical displacement influences electrically active sensory hair cells.

Three biological structures are important for understanding the magnetic interaction.

| Biological structure | Functional significance                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------------------- |
| Endolymph            | Ionic fluid within parts of the inner ear                                                               |
| Sensory hair cells   | Convert mechanical stimulation into electrical biological signals                                       |
| Cupula               | A flexible gelatinous structure whose displacement influences sensory hair cells in semicircular canals |

Under strong static magnetic fields, naturally occurring ionic currents within the vestibular environment can interact with the field.

A leading explanation for magnetic vestibular stimulation involves the magnetic force density


```{math}
:label: magnetic-equation-28

\mathbf f_B=\mathbf J\times\mathbf B.
```


This force acting on the conducting fluid can influence mechanical sensory structures.

Roberts and colleagues demonstrated sustained involuntary eye movements, known as nystagmus, in healthy participants exposed to strong static MRI magnetic fields. Their analysis supported a Lorentz-force-based explanation involving naturally occurring vestibular ionic currents.




(magnetic-lab-12)=
### F. Virtual laboratory 12 — Follow the biological vestibular mechanism

#### Static magnetic field → biological sensory response


bioem26-widget-12


#### Why is this example scientifically important?

It shows that an externally applied static magnetic field can influence biological sensory activity without requiring:

- A biological permanent magnet.
- A cryptochrome-based compass.
- A rapidly time-varying magnetic field.

Instead, the magnetic field interacts with an existing physiological electrical current, and the resulting mechanical effect is converted into a biological electrical response.

This is a genuine multiscale electromagnetic–mechanical–biological coupling mechanism.

(magnetic-section-10)=
## 2.6.10 Static versus time-varying magnetic-field effects

*تفاوت اثرات زیستی میدان‌های مغناطیسی ایستا و متغیر با زمان*

In Bioelectromagnetics, saying that a biological specimen was exposed to a magnetic field is not a sufficiently precise experimental description.

Different magnetic exposure conditions can produce fundamentally different physical coupling mechanisms.

### A. Static magnetic fields

A static magnetic field is time independent in the laboratory reference frame.

Nevertheless, it may interact with biological matter through:

| Mechanism                            | Required biological or physical feature                            |
| ------------------------------------ | ------------------------------------------------------------------ |
| Magnetic alignment                   | A suitable permanent magnetic moment or anisotropic susceptibility |
| Magnetic gradient force              | Magnetic properties and spatially nonuniform field                 |
| Lorentz forces                       | Moving charges or physiological current                            |
| Nuclear spin polarization            | Nuclei possessing magnetic moments                                 |
| Spin-dependent chemical interactions | Suitable nonequilibrium molecular intermediates                    |

A static field does not necessarily mean that every biological process interacting with it is static.

Blood continues to flow, ions continue to move and molecules continue to undergo chemical reactions.

### B. Time-varying magnetic fields

A changing magnetic field can induce an electric field.

Recall the Faraday law from Chapter 1:


```{math}
:label: magnetic-equation-29

\nabla\times\mathbf E =-\frac{\partial\mathbf B}{\partial t}.
```


The resulting electric field can interact with the electrically active membranes and tissues studied in Lessons 2.4 and 2.5.

This is the fundamental mechanism underlying conventional transcranial magnetic stimulation.

bioem26-preview-1563

[openrobotms.github.io](https://openrobotms.github.io/?utm_source=chatgpt.com)

The applied magnetic field is used to establish an induced electric field in tissue. Under appropriate conditions, that electric field can influence neuronal membrane polarization and excitation.

The neuronal morphology, myelination, orientation and physiological state determine how the neuron responds.




This does not require the neuron itself to contain a permanent magnetic structure.

(magnetic-lab-13)=
### C. Virtual laboratory 13 — Same magnetic amplitude, different electrical consequences

We will briefly use a familiar idealized electromagnetic result.

For a spatially uniform sinusoidal magnetic field perpendicular to a circular region,


```{math}
:label: magnetic-equation-30

B(t)=B_0\sin(2\pi ft),
```


the induced azimuthal electric-field amplitude at radius $r$ is


```{math}
:label: magnetic-equation-31

E_{\mathrm{peak}}=\pi rfB_0.
```


The complete dosimetry of biological exposure is reserved for later chapters.

#### Magnetic-field variation and induced electric field


bioem26-widget-13


#### Important observation

Two magnetic exposures can possess the same peak magnetic flux density but produce very different induced electric fields.

Therefore, the biological effect cannot generally be inferred from magnetic amplitude alone.

Frequency, waveform, spatial distribution, field gradient, tissue properties and the underlying biological mechanism may all matter.

### D. Comparing interaction mechanisms

| Phenomenon                        | Immediate coupling mechanism            | Principal biological target                      |
| --------------------------------- | --------------------------------------- | ------------------------------------------------ |
| Bacterial magnetotaxis            | Magnetic torque                         | Intracellular magnetosome chain                  |
| Magnetic vestibular stimulation   | Lorentz force on ionic current          | Inner-ear sensory system                         |
| Blood MHD voltage                 | Magnetic force on moving ions           | Conducting blood                                 |
| Conventional magnetic stimulation | Induced electric field                  | Electrically excitable membranes                 |
| Nuclear magnetic resonance        | Magnetic interaction with nuclear spins | Hydrogen nuclei and their molecular environments |
| Radical-pair magnetic effects     | Spin-dependent reaction dynamics        | Suitable molecular radical pairs                 |

These distinctions will prevent many common misunderstandings when we study electromagnetic field interactions with biological systems in more detail.

(magnetic-section-11)=
## 2.6.11 Endogenous biomagnetism versus material magnetism

*مغناطیس زیستی درون‌زاد در برابر خواص مغناطیسی مواد زیستی*

We have now encountered two fundamentally different meanings of biological magnetism.

### A. Biological magnetic-field generation

bioem26-preview-1646

**Cardiac biomagnetism**

Magnetic fields associated with distributed cardiac electrical currents.

bioem26-preview-1652

**Neural biomagnetism**

Magnetic fields associated with organized neuronal currents.

These phenomena were introduced in Lesson 2.5.

They originate principally from biological electrical currents, rather than from the presence of strongly magnetized tissue.

The heart can generate a measurable magnetic field even though myocardial tissue has a relative magnetic permeability close to one.

### B. Magnetic properties of biological matter

bioem26-preview-1666

**Susceptibility-based magnetism**

Changes in the local magnetic environment associated with molecular composition.

bioem26-preview-1672

**Magnetic biomineral structures**

Organized magnetic moments associated with mineral nanocrystals.

Here, the relevant magnetic properties arise from atomic, molecular or collective material magnetization.

No macroscopic physiological current is required to explain the principal material magnetic response.

### C. A comparison that you should remember

| Property                      | Endogenous biomagnetic fields                      | Magnetic properties of living matter                  |
| ----------------------------- | -------------------------------------------------- | ----------------------------------------------------- |
| Principal origin              | Physiological electrical currents                  | Atomic, molecular or collective magnetic moments      |
| Representative example        | Magnetic field generated by the heart              | Oxygen-dependent blood susceptibility                 |
| Important biological variable | Current distribution and tissue organization       | Molecular composition and electronic structure        |
| Representative measurement    | MEG or MCG                                         | Magnetometry or susceptibility-sensitive MRI          |
| Principal future theory       | Bioelectric sources and biomagnetic forward models | Magnetic material interactions and magnetic resonance |

A third category is the response of living matter to externally applied magnetic fields, which may involve either class of mechanism or other electromagnetic processes.

**Do not use biomagnetism, magnetic susceptibility and magnetic stimulation as interchangeable terms.**

They describe different physical aspects of biological systems.

(magnetic-section-12)=
## 2.6.12 Experimental evidence and research methodology

*شواهد تجربی و روش‌شناسی پژوهش*

Biological magnetic interactions are particularly susceptible to incorrect scientific interpretations.

The reason is not that magnetic interactions are unimportant. It is that several distinct physical mechanisms, biological responses and measurement artifacts can occur simultaneously.

In this section, we will develop the research reasoning needed to investigate magnetic-field effects responsibly.

### A. What constitutes a demonstrated biological magnetic interaction?

Consider the following progression.


**Detect a magnetic constituent**

Identify an iron-containing molecule, mineral or other magnetically relevant structure.


**Measure its magnetic properties**

Determine susceptibility, magnetic moment or another relevant physical quantity.


**Establish physical coupling**

Determine whether the applied magnetic field can produce a meaningful interaction.


**Observe a biological response**

Measure an electrical, chemical, molecular, mechanical or physiological change.


**Demonstrate the mechanism**

Show that altering the proposed biological or physical coupling predictably changes the response.


**Reproduce the phenomenon**

Verify the results using appropriate controls, independent experiments and statistical analysis.

An experiment demonstrating the first stage does not necessarily demonstrate the sixth.

For example, finding ferritin inside a neuron does not establish that an external magnetic field can directly activate that neuron through ferritin.

### B. How do researchers measure different magnetic biological phenomena?

bioem26-preview-1754

**Transmission electron microscopy (TEM)**

Reveals magnetic mineral morphology and intracellular organization.

It can establish structural dimensions but cannot, by itself, measure the complete magnetic response.

bioem26-preview-1762

**Magnetometry**

Measures magnetic moments, susceptibility and related material properties.

It does not automatically identify the biological role of the measured material.

bioem26-preview-1770

**Electron paramagnetic resonance (EPR)**

Investigates unpaired-electron environments and related spin interactions.

Particularly relevant to paramagnetic molecular systems and radical chemistry.

bioem26-preview-1778

**Time-resolved molecular spectroscopy**

Can investigate the formation, evolution and lifetimes of biochemical intermediates, including suitable radical-pair systems.

bioem26-preview-1784

**Live-cell microscopy and trajectory analysis**

Reveals magnetic-field-associated changes in cellular motion and orientation.

bioem26-preview-1790

**Electrophysiology**

Measures changes in cellular voltage, ionic current or physiological electrical activity.

We will study the underlying instrumentation principles when we reach the appropriate experimental BioEM chapters.

At present, focus on what biological or physical quantity each experimental technique can actually establish.

### C. A particularly important scientific case — Magnetogenetics

Magnetogenetics is a research area investigating whether engineered biological structures can enable magnetic control of cellular processes.

Some approaches have proposed coupling magnetic proteins or nanoparticles to biological ion channels.

The concept is scientifically attractive because, in principle, a magnetic interaction could be converted into a membrane current.

However, whether a specific molecular structure can generate enough force, torque or heating to influence a particular ion channel must be established quantitatively.

In an important 2016 analysis, Markus Meister examined proposed ferritin-based mechanisms and found major discrepancies between their predicted physical interaction strengths and the biological effects attributed to them.




This is an excellent example of why electrical engineers, physicists and biologists must work together.

A molecular structure may appear magnetically responsive, but its physical parameters might be insufficient for the claimed mechanism.

Equally, ruling out one proposed mechanism does not necessarily rule out all alternative mechanisms.

### D. Design a controlled BioEM experiment

Suppose a research group reports that cultured neurons exhibit altered calcium activity after magnetic-field exposure.

What do we need to know before interpreting the result?

| Experimental quantity                                      | Why it matters                                                            |
| ---------------------------------------------------------- | ------------------------------------------------------------------------- |
| Static and time-dependent components of the magnetic field | Distinguishes direct magnetic interactions from induction                 |
| Magnetic field gradients                                   | Determines possible magnetic gradient forces                              |
| Temperature of the culture                                 | Controls for indirect thermal responses                                   |
| Sample composition and geometry                            | Determines possible electromagnetic coupling mechanisms                   |
| Presence of magnetic particles                             | Establishes whether a magnetic-material-mediated interaction is plausible |
| Cell viability and metabolic state                         | Identifies physiological changes unrelated to the proposed mechanism      |
| Electrical and mechanical interference                     | Helps identify recording artifacts                                        |
| Sham exposure                                              | Separates field-related effects from handling and apparatus effects       |
| Blinding and randomization                                 | Reduces experimental and analytical bias                                  |
| Independent replication                                    | Tests whether the observed effect is reproducible                         |

(magnetic-lab-14)=
### E. Virtual laboratory 14 — Scientific mechanism investigator


bioem26-widget-14


### F. Evidence hierarchy

The following table summarizes how we should treat the major scientific topics of this lesson.

| Phenomenon                                                    | Current interpretation                                                                  |
| ------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Water diamagnetism                                            | Established physical property                                                           |
| Proton nuclear magnetism                                      | Established                                                                             |
| Oxygen-dependent hemoglobin magnetism                         | Established                                                                             |
| Magnetosome-mediated bacterial orientation                    | Established biological mechanism                                                        |
| Lorentz-force-associated magnetic vestibular stimulation      | Experimentally demonstrated phenomenon with strong mechanistic support                  |
| Inductive electrical neural stimulation                       | Established mechanism                                                                   |
| Magnetic sensitivity of selected radical-pair reactions       | Established                                                                             |
| Cryptochrome as part of an animal geomagnetic sensory pathway | Leading hypothesis with significant molecular evidence and unresolved biological stages |
| Specific mineral-based receptors in many animals              | Unresolved                                                                              |
| Functional human geomagnetic navigation                       | Not established                                                                         |

Throughout our course, we must preserve this distinction between experimentally established knowledge, scientifically plausible hypotheses and claims lacking sufficient evidence.

(magnetic-section-13)=
## 2.6.13 Authentic scientific and computational laboratories

We will now consolidate the biological and physical foundations of the lesson through experimentally grounded investigations.

These laboratories are intended for academic learning. They do not involve exposing yourself, other people or animals to magnetic fields.

(magnetic-lab-15)=
### Laboratory 15 — Explore authentic molecular structures

Use the following experimentally determined molecular structures.

bioem26-preview-1886

**2HHB — Deoxyhemoglobin**

Investigate heme and iron coordination.

[Interactive 3D viewer](https://www.rcsb.org/3d-view/2HHB?utm_source=chatgpt.com)

bioem26-preview-1894

**1HHO — Oxyhemoglobin**

Compare the oxygenated heme environment.

[Interactive 3D viewer](https://www.rcsb.org/3d-view/1HHO?utm_source=chatgpt.com)

bioem26-preview-1902

**9BPJ — Human light-chain ferritin**

Examine the reconstructed protein cage associated with an iron nanoparticle.

[Interactive 3D viewer](https://www.rcsb.org/3d-view/9BPJ?utm_source=chatgpt.com) · [Structure record](https://www.rcsb.org/structure/9BPJ?utm_source=chatgpt.com)

bioem26-preview-1910

**6PU0 — Cryptochrome 4**

Investigate the location of the flavin cofactor.

[Interactive 3D viewer](https://www.rcsb.org/3d-view/6PU0?utm_source=chatgpt.com)

#### Interactive laboratory notebook

#### Magnetic molecular biology laboratory notebook


bioem26-widget-15


The most important task is to distinguish the biological structure, its function and its magnetic mechanism.

Do not attempt to infer electron-spin populations solely from the color or geometry of atoms in a molecular viewer.

(magnetic-lab-16)=
### Laboratory 16 — Authentic microscopy of magnetotactic microorganisms

bioem26-preview-1944

**Magnetosome organization**

Compare the mineral crystal dimensions and arrangements visible in transmission electron micrographs.

The following research studies provide experimentally measured bacterial magnetic behavior and microscopy resources.

[Measurement of the magnetic moment of single Magnetospirillum gryphiswaldense cells by magnetic tweezers](https://www.nature.com/articles/s41598-017-03756-z?utm_source=chatgpt.com)

[Explicit analysis of magnetotactic bacteria motion reveals the length scaling of magnetic moments — original article and supplementary microscopy videos](https://pmc.ncbi.nlm.nih.gov/articles/PMC12414722/?utm_source=chatgpt.com)

The latter study includes raw microscopy videos of bacterial movement under alternating magnetic-field conditions.





bioem26-widget-16

#### Your investigation

Observe the trajectories of individual bacteria when the magnetic field changes direction.

Distinguish two features:

- The reorientation of the bacterium.
- Its continuing active swimming motion.

Then examine an electron micrograph and estimate the number and characteristic dimensions of the magnetosomes.

Use Virtual Laboratory 5 to construct an approximate magnetic moment from those measurements.

Compare your estimate with values reported in the original magnetic-moment study.

#### Important research limitations

A two-dimensional electron micrograph may not reveal the complete three-dimensional crystal volume.

The assumed magnetization may not equal the actual magnetization.

Additionally, an estimate of magnetic moment from structural dimensions is not the same as a direct magnetic measurement.

(magnetic-lab-17)=
### Laboratory 17 — Statistical orientation of biological magnetic structures

#### Research objective

Investigate the competition between magnetic alignment and thermal fluctuations.

In Section 2.6.6, we established the characteristic ratio


```{math}
:label: magnetic-equation-32

\xi=\frac{mB}{k_BT}.
```


For an ideal magnetic dipole freely rotating in three dimensions at thermal equilibrium, the orientation probability density is proportional to


```{math}
:label: magnetic-equation-33

e^{\xi\cos\theta}\sin\theta.
```


The factor $\sin\theta$ appears because different polar angles correspond to different solid-angle elements.

This is a short statistical-mechanics application of the physical principles already familiar to you, rather than a new theoretical chapter.

#### Python simulation

The following program compares a molecular-scale magnetic moment with a representative bacterial magnetosome-chain moment.


bioem26-widget-17-python


Use NumPy 2.0 or later for `np.trapezoid`; in older NumPy versions, use `np.trapz`.

#### Interactive experiment

#### Equilibrium orientation distribution


bioem26-widget-17


#### Expected results

At zero magnetic field, the average alignment is zero.

Notice that the polar-angle probability density is not constant: it contains the geometrical $\sin\theta$ factor. A truly isotropic ensemble nevertheless has zero preferred magnetic orientation.

For the representative bacterium with $\xi=4.86$, the mean equilibrium alignment is approximately 0.794.

Investigate the differences between fields of 25, 50 and 65 µT, corresponding to representative geomagnetic field magnitudes.

(magnetic-lab-18)=
### Laboratory 18 — Computational magnetic susceptibility of blood

#### Research objective

Investigate how two physiological variables, hematocrit and hemoglobin oxygenation, influence an experimentally measurable material property.


bioem26-widget-18



bioem26-figure-12

Figure 2.6.12 — Calculated susceptibility changes for several illustrative hematocrit values using the approximate linear biological oxygenation model.

#### An inverse problem

Suppose a magnetic measurement estimates that blood susceptibility has increased by 0.51 ppm relative to the fully oxygenated state.

If hematocrit is known to be 0.40, then


```{math}
:label: magnetic-equation-34

Y=1-\frac{\Delta\chi}{\mathrm{Hct}\Delta\chi_{\mathrm{do}}}
```


gives


```{math}
:label: magnetic-equation-35

Y=1-\frac{0.51}{0.40(3.4)} =0.625.
```


The illustrative estimated saturation is therefore 62.5%.

But what if the hematocrit is unknown?

The same susceptibility change could result from different combinations of hematocrit and oxygen saturation.

This is a fundamental inverse-problem concept: a single measured electromagnetic quantity may depend on several biological variables.

The exercise is not a clinical oxygenation measurement method.

#### Required reading

[Jain et al. — Investigating the magnetic susceptibility properties of fresh human blood for noninvasive oxygen saturation quantification](https://pmc.ncbi.nlm.nih.gov/articles/PMC3307833/?utm_source=chatgpt.com)

Compare the assumptions in our simplified computational model with the experimental method and regression analysis in the original paper.

(magnetic-section-14)=
## 2.6.14 Examination, homework and learning assessment

This examination concentrates exclusively on biological magnetic phenomena of high or very high importance to Bioelectromagnetics.

You should be able to explain the biological origin of each magnetic interaction, identify the appropriate physical mechanism and distinguish established evidence from hypotheses.

### Part A — Interactive conceptual examination

20 questions · Recommended duration: 30 minutes · Target score: 18/20


bioem26-widget-exam


### Part B — University-level written examination

**Duration:** 90 minutes

**Total:** 100 marks

#### Question 1 — Molecular and nuclear magnetism

15 marks

Explain the biological origins of diamagnetism, paramagnetism and ferrimagnetism. Give an appropriate biological example of each. Explain why water can be diamagnetic while still possessing nuclear magnetic behavior.

bioem26-answer-1


#### Question 2 — Hemoglobin and physiological magnetic contrast

20 marks

Describe the structure and physiological function of adult human hemoglobin. Explain why oxygen binding changes its magnetic behavior. Calculate the SI susceptibility increase of blood relative to its fully oxygenated state for hematocrit 0.42 and oxygen saturation 65%, using Δχdo = 3.4 ppm. Explain the biological origin of BOLD contrast.

bioem26-answer-2


#### Question 3 — Magnetosome chains

20 marks

Consider a magnetotactic bacterium containing 20 approximately spherical magnetite particles, each 40 nm in diameter. Assume Ms=4.8×10⁵ A/m and perfect moment alignment. Estimate the net moment, its magnetic energy scale at 50 µT, and the ratio mB/kBT at 298 K. Explain the biological role of the chain.

bioem26-answer-3


#### Question 4 — Spin-dependent biochemical mechanisms

20 marks

Explain what a radical pair is and how singlet–triplet dynamics can influence chemical reaction products. Describe the proposed cryptochrome mechanism and explain why a small single-spin magnetic energy relative to kBT does not automatically exclude a nonequilibrium spin-chemical effect.

bioem26-answer-4


#### Question 5 — Magnetic fields and biological currents

15 marks

Compare the mechanisms of blood-flow-induced MHD voltage, magnetic vestibular stimulation and conventional transcranial magnetic stimulation. For an ideal conducting fluid flowing at 0.4 m/s perpendicular to 2 T across a transverse separation of 15 mm, estimate the motional voltage.

bioem26-answer-5


#### Question 6 — Scientific interpretation

10 marks

A research group claims that ferritin molecules directly activate ion channels under static magnetic exposure. Explain what experimental evidence and quantitative physical information would be required to evaluate this mechanism.

bioem26-answer-6


### Part C — Research-oriented homework


bioem26-widget-homework


**1. Biological magnetic materials**

Construct a comparison of water, oxyhemoglobin, deoxyhemoglobin, ferritin and magnetite. Explain the magnetic origin and biological role of each.

bioem26-answer-7


**2. Nuclear magnetism**

Calculate the thermal equilibrium proton polarization at 310 K for static fields of 1.5, 3 and 7 T.

bioem26-answer-8


**3. Blood susceptibility**

At fixed hematocrit 45%, compare blood oxygen saturations of 98%, 75% and 50%. Calculate susceptibility differences relative to complete oxygenation.

bioem26-answer-9


**4. Biological magnetic crystal scaling**

Compare the magnetic moments of ideal spherical 30, 45 and 60 nm magnetite crystals at the same magnetization. Explain the relevance of biological control of particle dimensions.

bioem26-answer-10


**5. Magnetic torque and thermal energy**

A bacterium possesses magnetic moment 5×10⁻¹⁶ A·m² in a 40 µT field. Calculate maximum torque and mB/kBT at 298 K.

bioem26-answer-11


**6. Radical-pair kinetics**

Using the simplified model in Laboratory 10, calculate the singlet-product yield for a mixing frequency of 0.2 MHz and lifetimes of 0.1, 1 and 5 µs.

bioem26-answer-12


**7. Motional electromagnetic voltage**

For an idealized ionic fluid flowing at 0.6 m/s in a magnetic field of 3 T, with transverse separation 25 mm, calculate the voltage magnitude for angles of 0°, 30° and 90°.

bioem26-answer-13


**8. Authentic structural investigation**

Complete Laboratory 15 for all four experimental molecular structures. Identify their biological functions, magnetic mechanisms and the limits of structural interpretation.

bioem26-answer-14


**9. Statistical alignment simulation**

Complete Laboratory 17. Compare the orientation distributions of the representative magnetosome chain at 25, 50 and 65 µT. Explain why equilibrium alignment is not a complete model of bacterial swimming.

bioem26-answer-15


**10. Mechanism-oriented literature review**

Write a three-page scientific review entitled 'Established and proposed magnetic interactions in living matter'. Compare magnetotaxis, hemoglobin magnetism, radical-pair chemistry, magnetic vestibular stimulation and inductive stimulation.

bioem26-answer-16


## Essential biological and biophysical glossary

**Diamagnetism**

An induced magnetic response opposing an applied magnetic field.

**Paramagnetism**

A positive magnetic response associated with microscopic magnetic moments that tend to align with an applied field.

**Ferrimagnetism**

Ordered opposing magnetic moments whose unequal magnitudes produce net magnetization.

**Antiferromagnetism**

Magnetic ordering in which opposing moments largely or completely compensate.

**Superparamagnetism**

Magnetic-particle behavior involving thermally driven collective-moment reversals on the relevant observation timescale.

**Magnetic susceptibility**

A constitutive quantity describing the magnetic response of a material.

**Nuclear spin**

Intrinsic quantum angular momentum of an atomic nucleus.

**Hemoglobin**

An oxygen-transporting protein abundant in erythrocytes.

**Heme**

An iron-containing molecular cofactor.

**Oxyhemoglobin**

Hemoglobin with oxygen bound to its heme sites.

**Deoxyhemoglobin**

Hemoglobin with unoccupied oxygen-binding heme sites.

**Hematocrit**

The volume fraction of blood occupied by red blood cells.

**BOLD**

Blood oxygenation level-dependent magnetic resonance contrast.

**Ferritin**

A protein cage specialized for controlled biological iron storage.

**Ferrihydrite**

An iron oxyhydroxide mineral associated with many ferritin cores.

**Magnetite**

A ferrimagnetic iron oxide with composition Fe₃O₄.

**Greigite**

A magnetic iron sulfide with composition Fe₃S₄.

**Biomineralization**

The production of inorganic mineral structures by living organisms.

**Magnetosome**

A biological compartment containing a magnetic mineral crystal.

**Magnetotaxis**

Magnetic-field-associated orientation and movement of microorganisms.

**Magnetoreception**

The biological ability to detect magnetic-field information.

**Sensory transduction**

Conversion of a physical or chemical stimulus into a biological signal.

**Inclination compass**

A magnetic orientation mechanism sensitive to the field axis and its inclination rather than complete vector polarity.

**Radical**

A chemical species with at least one unpaired electron.

**Radical pair**

Two radical species whose electron spins can possess correlated quantum states.

**Singlet state**

A two-electron spin state with total spin zero.

**Triplet state**

A spin configuration with total spin one.

**Hyperfine interaction**

An interaction involving electronic and nuclear magnetic moments.

**Cryptochrome**

A family of proteins implicated in various light-dependent and regulatory biological processes.

**FAD**

Flavin adenine dinucleotide, a molecular cofactor involved in electron-transfer chemistry.

**Magnetohydrodynamics**

The study of electromagnetic interactions involving conducting fluids.

**Endolymph**

Ionic fluid within membranous structures of the inner ear.

**Cupula**

A flexible sensory-associated structure in a vestibular semicircular canal.

**Magnetic vestibular stimulation**

Vestibular responses associated with magnetic-field exposure, particularly in strong static fields.

**Magnetogenetics**

Research into engineered magnetic control of biological processes.

**Sham exposure**

A control condition designed to reproduce experimental procedures without the active exposure under investigation.

36 of 36 terms

## Essential mathematical relationships

Unlike a dedicated magnetic biophysics chapter, we have introduced mathematics here primarily to illuminate biological mechanisms.

| Concept                            | Mathematical relationship                                   |
| ---------------------------------- | ----------------------------------------------------------- |
| Linear material magnetization      | $\mathbf M=\chi_m\mathbf H$                             |
| Thermal proton polarization        | $P=\tanh(\mu_pB/k_BT)$                                  |
| Blood susceptibility change        | $\Delta\chi=\mathrm{Hct}(1-Y)\Delta\chi_{\mathrm{do}}$ |
| Magnetic crystal moment estimate   | $m\approx M_sV$                                         |
| Collective magnetic moment         | $\mathbf m_{\mathrm{total}}=\sum_i\mathbf m_i$         |
| Permanent dipole torque            | $\boldsymbol\tau=\mathbf m\times\mathbf B$              |
| Permanent dipole energy            | $U=-\mathbf m\cdot\mathbf B$                            |
| Fixed dipole gradient force        | $\mathbf F=\nabla(\mathbf m\cdot\mathbf B)$             |
| Magnetic-to-thermal energy ratio   | $\xi=mB/k_BT$                                           |
| Ideal equilibrium alignment        | $\langle\cos\theta\rangle=\coth\xi-1/\xi$               |
| Magnetic Lorentz force density     | $\mathbf f_B=\mathbf J\times\mathbf B$                  |
| Ideal motional voltage magnitude   | $\Delta V=vBL\sin\theta$                                |
| Faraday induction                  | $\nabla\times\mathbf E=-\partial\mathbf B/\partial t$   |
| Ideal circular induction amplitude | $E_{\mathrm{peak}}=\pi rfB_0$                          |

#### Illustrative spin-chemical relationship


```{math}
:label: magnetic-equation-36

\Phi_S= \frac12\left[ 1+\frac{1}{1+(2\pi f\tau)^2} \right].
```


Remember that this final relationship belongs only to our simplified two-state teaching model. It is not a universal radical-pair reaction formula.

#### Important physical scales

| Quantity                                              | Representative value                                     |
| ----------------------------------------------------- | -------------------------------------------------------- |
| Boltzmann constant                                    | $1.380649\times10^{-23}$ J/K                         |
| Bohr magneton                                         | $9.274\times10^{-24}$ J/T                            |
| Proton magnetic moment                                | $1.4106\times10^{-26}$ J/T                           |
| Thermal energy at 310 K                               | $4.280\times10^{-21}$ J                              |
| Earth's magnetic flux density                         | 25–65 µT                                                 |
| Pure-water SI susceptibility                          | Approximately −9.05 ppm                                  |
| Hemoglobin-related red-cell susceptibility difference | Approximately 3.4 ppm SI                                 |
| Representative bacterial magnetic moment              | Order of $10^{-16}$ A·m², with substantial variation |

(magnetic-references)=
## Academic references and further learning resources

### 1. Principal textbooks

bioem26-preview-2397

**Lehninger Principles of Biochemistry — Nelson and Cox**

Concentrate on hemoglobin, molecular oxygen binding, biological cofactors and electron-transfer mechanisms.

Primary biological foundation

bioem26-preview-2405

**Molecular Biology of the Cell — Alberts et al.**

Use the relevant sections on biological signaling, molecular structure and sensory transduction.

bioem26-preview-2411

**Biological Physics: Energy, Information, Life — Philip Nelson**

Particularly useful for connecting thermal fluctuations, molecular mechanisms and collective biological processes.

bioem26-preview-2417

**Spin Dynamics: Basics of Nuclear Magnetic Resonance — Malcolm H. Levitt**

An advanced reference for future magnetic resonance chapters. Detailed study is not required at this introductory biology stage.

bioem26-preview-2423

**Bioelectromagnetism: Principles and Applications of Bioelectric and Biomagnetic Fields — Malmivuo and Plonsey**

Our reference for the distinction between physiological electrical sources and their associated magnetic fields.

[Online textbook](https://www.bem.fi/book/?utm_source=chatgpt.com)

### 2. Essential research papers

These publications have been selected not merely because they involve magnetic fields, but because they illustrate important biological interaction mechanisms.

**Paper 1 — Discovery of oxygen-dependent hemoglobin magnetism**

Pauling, L., and Coryell, C. D. (1936). *The Magnetic Properties and Structure of Hemoglobin, Oxyhemoglobin and Carbonmonoxyhemoglobin*. Proceedings of the National Academy of Sciences, 22, 210–216.

[DOI: 10.1073/pnas.22.4.210](https://www.pnas.org/doi/10.1073/pnas.22.4.210) · [Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC1076743/?utm_source=chatgpt.com)

**Learning objective:** Understand how magnetic measurements reveal information about biological molecular electronic structure.

**Paper 2 — Quantitative blood magnetic susceptibility**

Jain et al. (2012). *Investigating the magnetic susceptibility properties of fresh human blood for noninvasive oxygen saturation quantification*. Magnetic Resonance in Medicine.

[DOI: 10.1002/mrm.23282](https://onlinelibrary.wiley.com/doi/10.1002/mrm.23282)

**Learning objective:** Connect oxygenation, hematocrit and experimentally measured magnetic properties.

**Paper 3 — Discovery of BOLD contrast**

Ogawa et al. (1990). *Brain magnetic resonance imaging with contrast dependent on blood oxygenation*. Proceedings of the National Academy of Sciences.

[Original scientific record](https://pubmed.ncbi.nlm.nih.gov/2124706/?utm_source=chatgpt.com)

**Learning objective:** Understand how a biological biochemical variable becomes a source of magnetic resonance contrast.

**Paper 4 — Biological magnetic organelles**

*Biosynthesis and function of magnetic organelles in magnetotactic bacteria*. Nature Reviews Microbiology.

[Read the scientific review](https://www.nature.com/articles/s41579-025-01234-2?utm_source=chatgpt.com)

bioem26-preview-2465

[pubs.rsc.org](https://pubs.rsc.org/en/content/articlehtml/2021/na/d0na01086c?utm_source=chatgpt.com)

Related experimental magnetosome microscopy from a separate 2021 Nanoscale Advances publication.

**Learning objective:** Understand biological control of magnetic mineral formation and intracellular organization.

**Paper 5 — Experimental measurement of bacterial magnetic moments**

*Measurement of the magnetic moment of single Magnetospirillum gryphiswaldense cells by magnetic tweezers*. Scientific Reports (2017).

[DOI: 10.1038/s41598-017-03756-z](https://www.nature.com/articles/s41598-017-03756-z)

**Learning objective:** Compare magnetic models with experimentally determined cellular magnetic moments.

**Paper 6 — Radical-pair magnetoreception**

Hore, P. J., and Mouritsen, H. (2016). *The Radical-Pair Mechanism of Magnetoreception*. Annual Review of Biophysics, 45, 299–344.

[DOI: 10.1146/annurev-biophys-032116-094545](https://www.annualreviews.org/content/journals/10.1146/annurev-biophys-032116-094545)

**Learning objective:** Understand the relationship between spin-dependent chemical reactions and proposed biological magnetic sensing.

**Paper 7 — Molecular evidence from cryptochrome**

Xu et al. (2021). *Magnetic sensitivity of cryptochrome 4 from a migratory songbird*. Nature, 594, 535–540.

[DOI: 10.1038/s41586-021-03618-9](https://www.nature.com/articles/s41586-021-03618-9)

**Learning objective:** Distinguish experimentally measured molecular magnetic sensitivity from complete animal sensory transduction.

**Paper 8 — Human magnetic vestibular stimulation**

Roberts et al. (2011). *MRI Magnetic Field Stimulates Rotational Sensors of the Brain*. Current Biology.

[Open-access article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3379966/?utm_source=chatgpt.com)

**Learning objective:** Investigate an established physiological response to a strong static magnetic field and its proposed Lorentz-force mechanism.

**Paper 9 — Physical limitations of magnetic biological control**

Meister, M. (2016). *Physical limits to magnetogenetics*. eLife, 5, e17210.

[DOI: 10.7554/eLife.17210](https://elifesciences.org/articles/17210)

**Learning objective:** Learn how quantitative electromagnetic reasoning can evaluate proposed biological mechanisms.

**Paper 10 — Contemporary research perspective**

*Magnetosensation: the unsolved mystery*. Physiological Reviews.

[DOI: 10.1152/physrev.00032.2025](https://journals.physiology.org/doi/10.1152/physrev.00032.2025)

**Learning objective:** Examine unresolved questions in magnetic sensory biology and distinguish current research hypotheses from established knowledge.

### 3. Scientific resource library

| Resource                                                                                                                            | Purpose                                                        |
| ----------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| [RCSB Protein Data Bank](https://www.rcsb.org/?utm_source=chatgpt.com)                                                              | Authentic experimental molecular structures                    |
| [Electron Microscopy Data Bank](https://www.ebi.ac.uk/emdb/?utm_source=chatgpt.com)                                                 | Experimentally reconstructed molecular and cellular structures |
| [EMPIAR](https://www.ebi.ac.uk/empiar/?utm_source=chatgpt.com)                                                                      | Raw electron microscopy datasets                               |
| [NIST — How does an MRI machine work?](https://www.nist.gov/how-do-you-measure-it/how-does-mri-machine-work?utm_source=chatgpt.com) | Introductory magnetic resonance concepts                       |
| [NOAA Geomagnetism](https://www.ncei.noaa.gov/products/geomagnetism-frequently-asked-questions?utm_source=chatgpt.com)              | Environmental magnetic-field scales                            |
| [ICNIRP](https://www.icnirp.org/?utm_source=chatgpt.com)                                                                            | Scientific resources concerning electromagnetic exposure       |
| [Bioelectromagnetism — Online textbook](https://www.bem.fi/book/?utm_source=chatgpt.com)                                            | Bioelectric and biomagnetic field foundations                  |

## Recommended learning schedule

Session 1

75 min

Biological material magnetism and nuclear magnetic properties

Session 2

105 min

Hemoglobin, oxygenation and magnetic susceptibility

Session 3

90 min

Ferritin, magnetic biominerals and magnetosomes

Session 4

90 min

Magnetic alignment, forces and thermal fluctuations

Session 5

105 min

Magnetoreception and cryptochrome mechanisms

Session 6

90 min

Physiological ionic currents and external magnetic fields

Session 7

90 min

Experimental methods and computational laboratories

Session 8

75 min

Scientific evidence, revision and examination preparation

Total recommended core study time: 12 hours. Extended literature reading, examinations and homework require additional time.

(magnetic-progress)=
## Lesson 2.6 — Learning progress checklist

### Biological magnetic interactions


bioem26-widget-progress


## Final perspective — How biology interacts with magnetism


bioem26-figure-13

Figure 2.6.13 — A conceptual classification of magnetic interactions relevant to BioEM. The branches represent related categories, not obligatory sequential stages.

The most important conclusion of this lesson is that there is no single universal biological response to a magnetic field.

The relevant physical mechanism depends on the biological structure, its magnetic and electrical properties, its physiological state and the characteristics of the applied field.

A proton, a hemoglobin molecule, a magnetosome, a radical pair and a conducting blood vessel are all capable of electromagnetic interaction.

But their interaction mechanisms are fundamentally different.

Understanding those differences is essential for becoming a competent researcher in Bioelectromagnetics.

### Teaching edition summary

## 14

Teaching sections

## 18

Numbered laboratories

## 4

Experimental 3D structures

## 20

Conceptual examination questions

## 10

Homework assignments

## 45

Learning milestones


bioem26-widget-export-note


## Completion of Chapter 2 — Introduction to biology

*پایان فصل دوم: مقدمهٔ بیولوژی*

With Lesson 2.6, we have completed our introductory biological foundation.

bioem26-preview-2765

**2.1 — Cell biology and organization**

Understanding the fundamental structural units of living matter.

bioem26-preview-2771

**2.2 — Molecular and submolecular foundations**

Understanding the biological molecular constituents responsible for material properties.

bioem26-preview-2777

**2.3 — Mitochondria and cellular bioenergetics**

Understanding metabolic energy, electron transfer and electrochemical gradients.

bioem26-preview-2783

**2.4 — Biological membranes, ion pumps and ion channels**

Understanding active electrochemical interfaces and cellular electrical excitability.

bioem26-preview-2789

**2.5 — From cells to organs**

Understanding organized biological electrical sources and tissue-level behavior.

bioem26-preview-2795

**2.6 — Biological interactions with magnetic fields**

Understanding molecular magnetism, biological magnetic materials and magnetic sensory interactions.

At the beginning of this chapter, your principal academic foundation was electrical engineering, electromagnetics and photonics, without formal university-level biology education.

We have now established the essential biological framework necessary to begin treating living matter as an active, heterogeneous, dispersive, electrochemical and electromagnetic system.

From the next chapter onward, we can increasingly integrate your advanced electromagnetic background with these biological foundations, without repeatedly interrupting the physical theory to introduce elementary biological concepts.

**Our ultimate goal is not merely to solve Maxwell's equations in biological materials. It is to understand why living systems exhibit particular electromagnetic properties, generate electromagnetic fields and respond to external electromagnetic interactions.**
