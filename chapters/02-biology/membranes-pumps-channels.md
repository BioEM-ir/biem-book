---
title: "Biological membranes, ion pumps and ion channels"
tags: [published]
---

bioem24-reader

*غشاهای زیستی، پمپ‌های یونی و کانال‌های یونی*

bioem24-preview-9

bioem24-preview-11

bioem24-preview-13


Academic level

#### Introductory biology to advanced biophysics

Relevance to BioEM

#### Very high

Prerequisites

Lessons 2.1–2.3 and Chapter 1

Estimated core study time

12–15 hours

Principal disciplines

Membrane biology, electrochemistry and bioelectricity

Teaching method

Biological mechanisms, physical intuition and interactive experiments

### Our revised teaching philosophy

Following our discussion about the relevance of biological content to Bioelectromagnetics, this lesson will include only high- and very-high-relevance subjects.

We will not study general membrane biochemistry, detailed lipid biosynthesis, intracellular vesicular transport or specialized metabolic pathways as independent topics.

Nevertheless, where an elementary biological definition is necessary to understand a highly relevant mechanism, I will explain it from first principles.

This distinction is important because you have an advanced electromagnetic background but are learning university-level biology for the first time.

### Introduction — Why is a living cell electrically active?

Consider a small human cell suspended in an electrically conducting aqueous solution.

The cell's interior also contains electrically conducting fluid. Between these two conducting regions is a very thin biological membrane.

The membrane possesses three remarkable characteristics:

- It separates electrically conducting environments.
- It selectively permits particular ions to cross.
- It contains molecular machines capable of maintaining nonequilibrium ionic distributions.

Consequently, a living cell can maintain a measurable electrical potential difference even without an external power supply.


bioem24-figure-1

Figure 2.4.1 — A simplified electrically polarized cell. Sodium and potassium symbols indicate their predominant distributions, not the complete ionic composition. Both bulk fluids remain approximately electrically neutral.

From the perspective of electromagnetic engineering, this structure resembles a combination of an insulating dielectric layer, ionic conductors, nonlinear transport elements and internally maintained energy sources.

But unlike a conventional electronic circuit, its components are proteins, lipid molecules, water and ions.

Understanding the biological origin of these components is our objective.

### What will this lesson prepare you for?

| Topic in Lesson 2.4           | Relevance to future BioEM studies                 |
| ----------------------------- | ------------------------------------------------- |
| Membrane structure            | Electrical polarization and dielectric boundaries |
| Selective permeability        | Ionic conductivity and biological transport       |
| Electrochemical gradients     | Biological electrical potentials                  |
| Ion channels                  | Electrical currents and cellular excitability     |
| Active ion pumps              | Endogenous electrical energy maintenance          |
| Membrane capacitance          | Cellular electrical equivalent circuits           |
| Resting membrane potential    | Bioelectric sources                               |
| Voltage-dependent gating      | Electrical stimulation and action potentials      |
| Membrane permeability changes | Electroporation and biological field interactions |
| Patch-clamp experiments       | Experimental electrophysiology                    |

### Lesson roadmap

| Section | Subject                                                 | BioEM relevance |
| ------- | ------------------------------------------------------- | --------------- |
| 2.4.1   | Molecular architecture of biological membranes          | Very high       |
| 2.4.2   | Membrane permeability and ion distributions             | Very high       |
| 2.4.3   | Passive transport and electrochemical driving forces    | Very high       |
| 2.4.4   | Ion channels: structure, selectivity and gating         | Very high       |
| 2.4.5   | Molecular pumps and active transport                    | Very high       |
| 2.4.6   | The biological origin of membrane potential             | Very high       |
| 2.4.7   | Electrochemical equilibrium and the Nernst equation     | Very high       |
| 2.4.8   | Multiple ions and the resting membrane potential        | Very high       |
| 2.4.9   | Electrical capacitance of biological membranes          | Very high       |
| 2.4.10  | Ion-channel currents and equivalent circuits            | Very high       |
| 2.4.11  | Voltage-dependent gating and cellular excitability      | Very high       |
| 2.4.12  | Electrical communication between cells                  | High            |
| 2.4.13  | Experimental electrophysiology and virtual laboratories | Very high       |
| 2.4.14  | Connections to electromagnetic interactions             | Very high       |
| 2.4.15  | Examination, homework and assessment                    | Very high       |

(membrane-s1)=
## 2.4.1 Molecular architecture of biological membranes

### A. What is a biological membrane?

In Lesson 2.1, we identified the plasma membrane as the physical boundary of a cell. In Lesson 2.2, we studied the chemical properties of amphiphilic phospholipids.

Now we will understand why these structures are electrically important.

A biological membrane is a thin, dynamic molecular assembly consisting principally of lipids and proteins.

It is not a rigid solid wall.

bioem24-preview-120

**Molecular representation**

Lipids organize into a bilayer containing functional protein structures.

bioem24-preview-126

**Experimental electron micrograph**

Freeze-fracture microscopy reveals particles and structures associated with biological membrane faces.


bioem24-figure-2

Figure 2.4.2 — Comparison of a molecular illustration with an authentic freeze-fracture electron micrograph. Source of micrograph: JoVE, Fundamental Technical Elements of Freeze-fracture/Freeze-etch in Biological Electron Microscopy. Scale bar: 0.25 µm.

[Original experimental microscopy resource](https://www.jove.com/t/51694/fundamental-technical-elements-freeze-fracturefreeze-etch-biological?utm_source=chatgpt.com)

The electron micrograph and the illustration represent different forms of scientific evidence. The illustration explains a molecular model; the micrograph reveals features of an experimentally prepared biological specimen.

### B. The phospholipid bilayer

Recall that a phospholipid contains a water-compatible head and hydrophobic molecular tails.

When suitable phospholipids assemble in water, they can form two molecular layers, with their hydrophobic tails directed toward the interior.


bioem24-figure-3

Figure 2.4.3 — Idealized phospholipid bilayer. The nonpolar central region creates a substantial energetic barrier for most hydrated ions.

A typical lipid bilayer is only several nanometers thick.

This is exceptionally important. It separates two aqueous ionic environments at a distance thousands of times smaller than the diameter of many cells.

The hydrophobic region is generally much less conductive to ions than the surrounding aqueous fluids.

In physical terms, we therefore have a heterogeneous material system with a relatively insulating molecular boundary between two ionic conductors.

### C. Interactive membrane anatomy atlas

(membrane-lab-1)=
#### Virtual laboratory 1 — Explore the electrical components of a membrane


bioem24-widget-1


### D. Why is the membrane electrically different from water?

| Property                     | Aqueous cellular fluid                             | Lipid-rich membrane interior                  |
| ---------------------------- | -------------------------------------------------- | --------------------------------------------- |
| Water content                | High                                               | Relatively low                                |
| Mobile ionic charge carriers | Abundant                                           | Restricted                                    |
| Ionic conductivity           | Relatively high                                    | Relatively low                                |
| Electrical polarization      | Strongly influenced by water and dissolved species | Influenced by lipids, proteins and interfaces |
| Biological function          | Chemical reaction and transport medium             | Selective molecular and electrical boundary   |

The precise permittivity and conductivity of these regions depend on composition, frequency, hydration and measurement method.

We will study those properties systematically in the later electromagnetic-material chapters, rather than repeat dielectric theory here.

The critical biological concept is that **the membrane's molecular organization creates its electrical behavior.**

(membrane-s2)=
## 2.4.2 Membrane permeability and biological ion distributions

### A. Why do ions need membrane proteins?

From Lesson 2.2, recall that ions in water are surrounded by dynamically organized water molecules. This is called hydration.

A hydrated ion interacts favorably with its aqueous environment. Entering the hydrophobic interior of a lipid membrane is generally energetically unfavorable.

bioem24-preview-194

**Ion in water**

Electrostatic interactions with surrounding water molecules stabilize the ion.

bioem24-preview-200

**Ion approaching a membrane**

Entering the hydrophobic region requires substantial changes in its molecular environment.

This explains why ions generally require specialized transport proteins to cross intact biological membranes at physiologically important rates.

The proteins provide alternative molecular pathways that can reduce the energetic barrier.

The membrane is therefore not simply permeable or impermeable. Its permeability depends on the chemical species, the properties of the bilayer and the availability of appropriate transport proteins.

### B. The most important biological ions

For BioEM, four ions deserve particular attention.

**Na⁺**

**Sodium**

Predominantly extracellular in many animal cells. Important for depolarization, coupled transport and electrical signaling.

**K⁺**

**Potassium**

Predominantly intracellular. Particularly important for resting membrane potential and repolarization.

**Ca²⁺**

**Calcium**

Maintained at extremely low free concentrations in the cytosol. A major regulator of contraction, secretion and cellular signaling.

**Cl⁻**

**Chloride**

An important negative ion influencing membrane potential, cell volume and electrical signaling.

Hydrogen ions are also important, especially for the mitochondrial bioenergetics studied in Lesson 2.3 and for pH-dependent membrane processes.

### C. Intracellular versus extracellular concentrations

Consider the following representative teaching values for a mammalian cell.

| Ion       | Intracellular | Extracellular | Charge number |
| --------- | ------------- | ------------- | ------------- |
| K⁺        | 140 mM        | 5 mM          | +1            |
| Na⁺       | 12 mM         | 145 mM        | +1            |
| Cl⁻       | 10 mM         | 110 mM        | −1            |
| Free Ca²⁺ | 0.0001 mM     | 1.2 mM        | +2            |

These are illustrative concentrations. Actual values depend on cell type, physiological state and experimental conditions. In particular, intracellular chloride concentration varies substantially across biological systems.

#### Compare biological ion concentrations


bioem24-widget-ion-concentrations



bioem24-figure-4

Figure 2.4.4 — The logarithmic scale is necessary because resting free cytosolic calcium concentration is orders of magnitude smaller than many other cellular ion concentrations.

Notice that the intracellular free calcium concentration is approximately 12,000 times smaller than the extracellular value in this example.

Even a very small amount of calcium entering a cell can therefore produce an important biological signal.

### D. Where are the compensating electrical charges?

A beginner might examine the preceding table and conclude that the intracellular and extracellular fluids must possess enormous net electrical charges.

That conclusion would be incorrect.

The table contains only selected ion species. Biological fluids also contain numerous other charged molecular species, including bicarbonate, phosphates, negatively charged proteins and metabolites.

Both bulk environments remain approximately electroneutral.

The membrane potential is associated with a comparatively small separation of charge near the membrane surfaces.

We will quantify this distinction in Section 2.4.9.

(membrane-s3)=
## 2.4.3 Passive transport and electrochemical driving forces

### A. What does passive transport mean?

Passive transport is molecular movement that follows a favorable thermodynamic driving force without requiring a direct energy input from the transport mechanism.

There are two important forms for this lesson.

bioem24-preview-291

**Simple diffusion**

Some molecules can pass through the lipid bilayer itself.

bioem24-preview-297

**Facilitated diffusion**

Transport proteins provide pathways that allow particular molecular species to cross.

Opening a passive ion channel does not, by itself, supply energy to move ions uphill against their electrochemical gradient.

Instead, the channel provides a pathway through which an existing driving force can produce net transport.

[image](https://www.google.com/s2/favicons?domain=https://openstax.org\&sz=32)

OpenStax+1



### B. Diffusion is molecular motion, not directed migration of every particle

Even at equilibrium, ions continue their thermal motion.

When there is a concentration difference, more particles statistically move from the high-concentration region toward the low-concentration region than in the opposite direction.

This produces a net diffusive flux.

Recall the diffusion concept introduced in Lesson 2.1:


```{math}
:label: membrane-equation-1

\mathbf J_{\mathrm{diff}}=-D\nabla c.
```


For an uncharged species under the usual dilute-solution assumptions, this relationship captures the tendency to reduce concentration differences.

For an ion, however, diffusion is only one part of the transport mechanism.

### C. An ion responds to two driving forces

**Chemical driving force**

Net transport tends toward lower chemical activity.

**Electrical driving force**

Positive ions tend toward lower electric potential; negative ions tend toward higher electric potential.

These driving forces may point in the same direction or in opposite directions.

For example, consider potassium in a typical cell:

- Its concentration is higher inside, favoring outward movement.
- The cell interior is electrically negative, favoring inward movement of potassium.

The two tendencies oppose each other.

This competition is fundamental to biological electrical activity.

(membrane-lab-2)=
### D. Virtual laboratory 2 — Electrochemical transport

We will introduce the Nernst equation formally in Section 2.4.7. For now, explore the competition between concentration and voltage.

#### Which direction will an ion move?


bioem24-widget-2


#### Suggested experiments

Select potassium and set the membrane voltage to zero. You should observe an outward driving tendency.

Next, make the voltage increasingly negative. At a sufficiently negative voltage, the electrical tendency will balance the chemical tendency and eventually reverse the net movement.

Finally, close the channel while keeping both driving forces.

The driving force remains, but transport through this pathway stops.

**A voltage difference, a driving force and an electrical current are not the same physical quantity.**

### E. Authentic interactive experiment

bioem24-preview-400

**Membrane Transport — HHMI BioInteractive and PhET**

Investigate simple diffusion, facilitated diffusion and active membrane transport by manipulating molecular concentrations and membrane proteins.

[Open the scientific learning resource](https://www.biointeractive.org/classroom-resources/membrane-transport?utm_source=chatgpt.com)[Launch the interactive simulation](https://media.hhmi.org/biointeractive/simulations/membrane-transport.html?utm_source=chatgpt.com)

Focus on ion movement, channel permeability and the ATP-dependent creation of ionic gradients.

(membrane-s4)=
## 2.4.4 Ion channels — molecular pathways for electrical current

Ion channels are among the most important biological structures in this entire course.

Without understanding them, it is difficult to understand nerve impulses, muscle excitation, biological current sources, electrical stimulation or many cellular responses to changes in electrical potential.

### A. What is an ion channel?

An ion channel is a protein or protein complex embedded in a biological membrane that provides a pathway for selected ions.

It possesses three particularly important properties:

1. **Permeation:** ions can move through its molecular pathway.
2. **Selectivity:** particular ion species are favored over others.
3. **Gating:** the channel's conductive state can change in response to biological or physical conditions.

bioem24-preview-426

bioem24-preview-428


bioem24-figure-5

Figure 2.4.5 — Experimentally informed structural representations of the KcsA potassium channel. The images distinguish its transmembrane regions, molecular pore, central cavity and selectivity filter.

Original scientific sources: [KcsA structure and lipid interactions](https://www.mdpi.com/1422-0067/21/7/2554?utm_source=chatgpt.com) and [Pore size matters for potassium channel conductance](https://pmc.ncbi.nlm.nih.gov/articles/PMC5037345/?utm_source=chatgpt.com).

Ion channels are not ordinary empty holes in a membrane. They are highly organized molecular structures whose spatial arrangement and electrostatic properties influence ionic transport.

### B. Interactive ion-channel anatomy

(membrane-lab-3)=
#### Virtual laboratory 3 — Molecular anatomy of a potassium-channel-like pore


bioem24-widget-3


### C. Why does a potassium channel prefer K⁺ over Na⁺?

This is a particularly interesting question from the perspective of physics.

Both potassium and sodium ions carry the same positive elementary charge. Sodium is even smaller than potassium when considering their bare ionic radii.

Why, then, can a potassium-selective channel conduct K⁺ efficiently while strongly restricting Na⁺?

The answer is not simply the geometric size of a hole.

bioem24-preview-460

bioem24-preview-462

The selectivity filter of many potassium channels contains precisely organized oxygen atoms belonging to the protein backbone.

As a potassium ion enters the filter, it loses much of its hydration environment. The protein provides molecular interactions that can compensate favorably for this change.

Sodium interacts differently with this environment. The energetic balance between hydration, coordination, protein flexibility and the available molecular configurations does not favor sodium permeation in the same manner.

Consequently, a smaller ion does not necessarily pass more easily through a biological channel.

Ion selectivity is a problem of **molecular geometry and free energy**, rather than geometry alone.

[image](https://www.google.com/s2/favicons?domain=https://febs.onlinelibrary.wiley.com\&sz=32)

febs.onlinelibrary.wiley.com+1



This molecular principle explains why biological conductivity cannot always be represented by one universal scalar property.

Different ionic species can experience very different transport conditions within the same biological material.

### D. Classification of ion channels

We can classify channels according to the mechanisms regulating their conductive states.

bioem24-preview-488

**Leak or background channels**

Provide baseline ionic permeability under resting conditions. Many potassium background channels contribute to the resting membrane potential.

bioem24-preview-494

**Voltage-gated channels**

Their conductive states depend on the transmembrane electrical potential.

Essential for biological electrical excitability.

bioem24-preview-502

**Ligand-gated channels**

Binding of particular molecules influences the probability that the channel conducts.

Essential for converting chemical signals into electrical responses.

bioem24-preview-510

**Mechanosensitive channels**

Respond to mechanical conditions such as membrane tension or forces transmitted through cellular structures.

bioem24-preview-516

**Temperature-sensitive channels**

Certain channels exhibit strongly temperature-dependent gating, contributing to thermal sensation and other physiological responses.

The categories are not mutually exclusive. Some channels respond to multiple signals.

This is important for BioEM because an electromagnetic exposure could potentially produce direct electrical changes or indirect thermal or mechanical changes. Distinguishing those mechanisms requires knowledge of the underlying biology.

The existence of a sensitive channel does not, however, establish that any arbitrary external field can activate it.

### E. Authentic interactive 3D molecular atlas

The following structures are recorded in the Protein Data Bank and can be examined through interactive molecular viewers.

bioem24-preview-532

**KcsA — potassium channel**

PDB: 1BL8

Observe the four-subunit architecture and central conductive pore.

[Rotate the 3D molecule](https://www.rcsb.org/3d-view/1BL8?utm_source=chatgpt.com) · [Structure record](https://www.rcsb.org/structure/1BL8?utm_source=chatgpt.com)

bioem24-preview-542

**Voltage-dependent potassium channel**

PDB: 2R9R

Examine the pore-forming region and peripheral voltage-sensing domains. This is an experimentally studied chimeric channel.

[Rotate the 3D molecule](https://www.rcsb.org/3d-view/2R9R?utm_source=chatgpt.com) · [Structure record](https://www.rcsb.org/structure/2R9R?utm_source=chatgpt.com)

bioem24-preview-552

**Human Naᵥ1.4 sodium channel**

PDB: 6AGF

A voltage-gated sodium channel associated with skeletal muscle excitability.

[Rotate the 3D molecule](https://www.rcsb.org/3d-view/6AGF?utm_source=chatgpt.com) · [Structure record](https://www.rcsb.org/structure/6AGF?utm_source=chatgpt.com)

bioem24-preview-562

**Piezo1 — mechanosensitive channel**

PDB: 6B3R

Notice its extensive curved molecular architecture, which is associated with mechanical gating.

[Rotate the 3D molecule](https://www.rcsb.org/3d-view/6B3R?utm_source=chatgpt.com) · [Structure record](https://www.rcsb.org/structure/6B3R?utm_source=chatgpt.com)

For each structure, examine its molecular surface and ribbon representation. Try to identify which regions span the membrane, where the conductive pathway is located and which regions might participate in gating.

Do not infer the complete gating mechanism solely from a static structural model.

### F. What is the magnitude of an individual channel current?

A single open ion channel can conduct a current of only a few picoamperes under common experimental conditions.

Although this current appears extremely small from an electrical-engineering perspective, it can correspond to millions of ions moving per second.

Consider a monovalent ion current of 1 pA:


```{math}
:label: membrane-equation-2

\dot N=\frac{I}{e} =\frac{10^{-12}}{1.602\times10^{-19}} \approx6.24\times10^6\ \text{ions/s}.
```


A single molecular protein can therefore regulate a remarkably large number of discrete charge-transfer events.

We will return to single-channel currents in Section 2.4.10.

(membrane-s5)=
## 2.4.5 Molecular pumps and active transport

### A. Why are ion channels insufficient to sustain electrical activity?

Imagine a cell containing a much greater concentration of potassium than its surroundings.

If potassium channels remain open indefinitely, ions can move according to their electrochemical driving force.

Unless suitable active transport processes compensate for the net movement, the original ionic distributions can gradually change.

Living cells therefore require molecular machinery capable of maintaining chemical gradients.

That is where the ATP production studied in Lesson 2.3 becomes essential.

### B. Channels versus pumps versus transporters

| Property                                      | Ion channel                  | Active pump                                       | Coupled transporter               |
| --------------------------------------------- | ---------------------------- | ------------------------------------------------- | --------------------------------- |
| Principal mechanism                           | Selective conductive pathway | Energy-coupled conformational cycle               | Coupled transport cycle           |
| Direct ATP hydrolysis                         | Generally no                 | In ATP-driven pumps, yes                          | Generally no                      |
| Transport against an electrochemical gradient | Not by passive conduction    | Possible                                          | Possible through coupling         |
| Electrical role                               | Ionic conductance            | Active transport current and gradient maintenance | Couples electrochemical gradients |
| Representative example                        | K⁺ channel                   | Na⁺/K⁺-ATPase                                     | Na⁺/Ca²⁺ exchanger                |

The important distinction is that channels primarily determine which pathways are available for passive currents, whereas active transporters maintain or redistribute the gradients that drive those currents.

### C. The sodium–potassium pump

The sodium–potassium ATPase, abbreviated Na⁺/K⁺-ATPase, is one of the most important molecular machines for understanding bioelectricity.

bioem24-preview-620

bioem24-preview-622

bioem24-preview-624


The pump uses the free energy associated with ATP hydrolysis to transport sodium out of the cell and potassium into it.

In its conventional physiological transport cycle:


```{math}
:label: membrane-equation-3

\boxed{ 3\mathrm{Na^+}_{\mathrm{in}} \rightarrow 3\mathrm{Na^+}_{\mathrm{out}} }
```



```{math}
:label: membrane-equation-4

\boxed{ 2\mathrm{K^+}_{\mathrm{out}} \rightarrow 2\mathrm{K^+}_{\mathrm{in}} }
```


One ATP molecule is hydrolyzed per normal completed transport cycle.

[image](https://www.google.com/s2/favicons?domain=https://openstax.org\&sz=32)

OpenStax



Because three positive charges leave while only two enter, each cycle transfers one net positive elementary charge outward.

The pump is therefore **electrogenic**.

(membrane-lab-4)=
### D. Virtual laboratory 4 — The molecular pump cycle

#### Interactive Na⁺/K⁺-ATPase molecular mechanism


bioem24-widget-4


#### Scientific 3D investigation

Explore the experimentally determined [Na⁺/K⁺-ATPase crystal structure — PDB 3B8E](https://www.rcsb.org/3d-view/3B8E?utm_source=chatgpt.com).

The structure represents an occluded pump state obtained from pig renal tissue, with rubidium ions occupying sites associated with potassium transport.

[image](https://www.google.com/s2/favicons?domain=https://www.rcsb.org\&sz=32)

rcsb.org



Observe how the pump possesses large cytoplasmic molecular regions in addition to its membrane-spanning components.

### E. Does the sodium–potassium pump create the resting membrane potential?

Yes, it contributes, but we must distinguish two different contributions.

**Direct contribution:** Its unequal sodium and potassium transport produces a net outward positive current.

**Indirect contribution:** It maintains the sodium and potassium concentration differences that allow passive ion channels to generate the characteristic membrane potential.

The indirect contribution is often the dominant reason the pump is essential for maintaining cellular bioelectricity.

The resting potential itself is not simply the voltage of a sodium–potassium pump.

(membrane-lab-5)=
### F. Virtual laboratory 5 — From molecular pump cycles to electric current

#### Electrogenic pump current calculator


bioem24-widget-5


Here, the electrical current follows directly from charge conservation:


```{math}
:label: membrane-equation-5

I_{\mathrm{pump}}=N_{\mathrm{pump}}ef,
```


where $f$ represents the average number of completed cycles per second per pump.

Notice that biological molecular kinetics can produce a measurable macroscopic electrical current.

### G. Calcium pumps and exchangers

bioem24-preview-746

**SERCA**

Uses ATP to move calcium into the endoplasmic or sarcoplasmic reticulum, maintaining intracellular calcium stores and regulating cytosolic calcium.

bioem24-preview-752

**PMCA**

Uses ATP to transport calcium out of the cell.

bioem24-preview-758

**Na⁺/Ca²⁺ exchanger**

Couples sodium movement to calcium transport. Its operating direction depends on the relevant electrochemical gradients.

bioem24-preview-764

**Proton pumps**

Maintain specialized pH and electrical environments across particular biological membranes.

These systems are important for understanding electrical excitability, intracellular calcium regulation and energy-dependent biological processes.

We will study their tissue-specific functions when discussing the heart, brain and kidney in Lesson 2.5.

(membrane-s6)=
## 2.4.6 The biological origin of membrane potential

This section is the conceptual center of the lesson.

We have learned that cells possess ionic concentration differences, selective channels and active pumps. We must now understand how these components collectively generate a voltage.

### A. A thought experiment — Two ionic compartments

Imagine two compartments separated by a membrane that is permeable to potassium but impermeable to its accompanying negative ions.

Initially, both compartments are electrically neutral.

The intracellular compartment contains more potassium than the extracellular compartment.

What happens when potassium channels open?

Initially, potassium moves outward because of its concentration gradient. However, the accompanying negative ions cannot follow through these channels.

As positive charge leaves, the intracellular membrane surface becomes relatively negative, while the extracellular surface becomes relatively positive.

This charge separation generates an electric field that increasingly opposes further outward potassium movement.

Eventually, electrical and chemical driving forces can balance.

### B. Interactive visualization — The emergence of a membrane potential

(membrane-lab-6)=
#### Virtual laboratory 6 — How biological voltage emerges


bioem24-widget-6


### C. Why does only a small fraction of ions need to move?

The entire cytoplasm does not become strongly negatively charged.

Most positive ions remain balanced by negative charges in the surrounding fluid.

The charge imbalance necessary to establish the voltage is small relative to the total number of ions present.


bioem24-figure-6

Figure 2.4.6 — Distinction between interfacial charge separation and bulk electrical neutrality. The schematic exaggerates charge separation relative to the total bulk ion population.

This distinction has major implications for computational BioEM.

At larger biological length scales, we can frequently treat the bulk electrolyte as approximately electroneutral. At sufficiently small interfacial scales, we may need to resolve local space charge and electrostatic structure explicitly.

Choosing the appropriate model requires knowledge of the relevant length scale.

### D. Equilibrium versus a biological steady state

These two terms are often confused.

| Electrochemical equilibrium                                             | Biological steady state                                |
| ----------------------------------------------------------------------- | ------------------------------------------------------ |
| No net passive flux for the specified species                           | A variable remains approximately constant over time    |
| No net electrochemical driving force for that species                   | Nonzero driving forces and fluxes can exist            |
| Does not require continuous energy input to maintain a true equilibrium | Often requires continuous metabolic energy             |
| Example: one permeant ion at its Nernst potential                       | Example: resting membrane potential of a living neuron |

A cell at rest is not necessarily at thermodynamic equilibrium.

Different ions may continually enter and leave through channels while active pumps compensate for their movement.

The voltage can remain nearly constant even while substantial molecular activity continues.

This is why the mitochondrial energy production we learned in Lesson 2.3 is directly related to cellular bioelectricity.

(membrane-s7)=
## 2.4.7 Electrochemical equilibrium and the Nernst equation

*معادلهٔ نرنست*

In Chapter 1, you learned the relationship between electric potential and electrical work.

We will now combine that familiar concept with the biological reality of unequal ion concentrations.

### A. Electrochemical potential

For an ionic species with charge number $z$, the molar electrochemical potential can be expressed as


```{math}
:label: membrane-equation-6

\widetilde{\mu} = \mu^\circ+RT\ln a+zF\phi.
```


Here:

| Symbol          | Meaning                     |
| --------------- | --------------------------- |
| $\mu^\circ$ | Standard chemical potential |
| $R$         | Universal gas constant      |
| $T$         | Absolute temperature        |
| $a$         | Chemical activity           |
| $z$         | Signed ionic charge number  |
| $F$         | Faraday constant            |
| $\phi$      | Electric potential          |

The logarithmic term represents the chemical contribution. The final term represents the electrical contribution.

For an ideal dilute solution, activity ratios can be approximated using concentration ratios.

We define the membrane potential consistently throughout the lesson as


```{math}
:label: membrane-equation-7

\boxed{V_m=\phi_{\mathrm{in}}-\phi_{\mathrm{out}}}.
```


### B. Deriving the Nernst potential

At electrochemical equilibrium for one permeant ion species,


```{math}
:label: membrane-equation-8

\widetilde{\mu}_{\mathrm{in}} = \widetilde{\mu}_{\mathrm{out}}.
```


Assuming the same standard-state reference on both sides,


```{math}
:label: membrane-equation-9

RT\ln a_{\mathrm{in}}+zF\phi_{\mathrm{in}} = RT\ln a_{\mathrm{out}}+zF\phi_{\mathrm{out}}.
```


Rearranging gives the equilibrium potential:


```{math}
:label: membrane-equation-10

\boxed{ E_i= \frac{RT}{z_iF} \ln\left( \frac{a_{i,\mathrm{out}}}{a_{i,\mathrm{in}}} \right) }
```


or, using the dilute-solution approximation,


```{math}
:label: membrane-equation-11

\boxed{ E_i\approx \frac{RT}{z_iF} \ln\left( \frac{c_{i,\mathrm{out}}}{c_{i,\mathrm{in}}} \right). }
```


This is the Nernst equation. It predicts the membrane voltage at which the chemical and electrical driving forces balance for a particular ionic species.

[image](https://www.google.com/s2/favicons?domain=https://www.ncbi.nlm.nih.gov\&sz=32)

ncbi.nlm.nih.gov



At 310 K,


```{math}
:label: membrane-equation-12

\boxed{ E_i\approx \frac{61.5\ \mathrm{mV}}{z_i} \log_{10} \left(\frac{c_{i,\mathrm{out}}}{c_{i,\mathrm{in}}}\right). }
```


### C. Worked example — Potassium

Use the representative biological concentrations


```{math}
:label: membrane-equation-13

[K^+]_{\mathrm{in}}=140\ \mathrm{mM}, \qquad [K^+]_{\mathrm{out}}=5\ \mathrm{mM}.
```


For potassium, $z=+1$.

Therefore,


```{math}
:label: membrane-equation-14

E_K=61.5\log_{10}\left(\frac5{140}\right)
```



```{math}
:label: membrane-equation-15

\boxed{E_K\approx-89.0\ \mathrm{mV}.}
```


At this voltage, there is no net passive potassium flux through an ideal selective channel.

At a membrane potential of −70 mV, however, the membrane is less negative than the potassium equilibrium potential. Under these assumptions, potassium has a net outward driving tendency.

### D. Equilibrium potentials of different ions

Using the concentrations from Section 2.4.2:

| Ion          | Equilibrium potential at 310 K |
| ------------ | ------------------------------ |
| Potassium    | −89.0 mV                       |
| Sodium       | +66.6 mV                       |
| Chloride     | −64.1 mV                       |
| Free calcium | +125.5 mV                      |

Notice that the same cell can possess several different ionic equilibrium potentials.

However, at a particular approximately isopotential membrane region, there is only one actual membrane voltage.

The mismatch between that voltage and each ionic equilibrium potential creates the driving force for passive ionic transport.

(membrane-lab-7)=
### E. Virtual laboratory 7 — Interactive Nernst equation

#### Equilibrium potential explorer


bioem24-widget-7


#### Required investigations

Change extracellular potassium from 5 to 10 mM while leaving intracellular potassium at 140 mM.

The potassium equilibrium potential becomes less negative by approximately 18.5 mV.

Next, select chloride and reverse its concentration ratio. Observe how the negative charge number changes the sign of the voltage.

Finally, select calcium. Its charge number is twice that of sodium, but its enormous concentration gradient still produces a strongly positive equilibrium potential.

The Nernst equation is not just a formula for calculating voltage. It expresses how biology converts chemical organization into electrical driving forces.

(membrane-s8)=
## 2.4.8 Multiple ions and the resting membrane potential

The Nernst equation describes electrochemical equilibrium for an individual ion.

A real cell contains many ionic species and many different membrane proteins.

How do we determine its actual resting membrane potential?

### A. The importance of selective permeability

Imagine three otherwise identical cells.

If each membrane permits only one species to cross and the concentrations remain approximately constant, its voltage approaches that ion's equilibrium potential.

In many resting neurons, the membrane is more permeable to potassium than to sodium.

Consequently, their resting potential is often closer to the potassium equilibrium potential than to the sodium equilibrium potential.

[image](https://www.google.com/s2/favicons?domain=https://www.ncbi.nlm.nih.gov\&sz=32)

ncbi.nlm.nih.gov



The membrane's electrical behavior can therefore change substantially simply because a different population of channels opens or closes.

No change in the fundamental laws of electromagnetics is required. The biological boundary conditions have changed.

### B. Goldman–Hodgkin–Katz voltage equation

The Goldman–Hodgkin–Katz equation, commonly abbreviated GHK, provides a useful multi-ion model.

For potassium, sodium and chloride, its familiar concentration-based form is


```{math}
:label: membrane-equation-16

\boxed{ V_m=\frac{RT}{F} \ln\left( \frac{ P_K[K^+]_o+ P_{Na}[Na^+]_o+ P_{Cl}[Cl^-]_i }{ P_K[K^+]_i+ P_{Na}[Na^+]_i+ P_{Cl}[Cl^-]_o } \right) }
```


where:

- $P_i$ is the effective membrane permeability to ion species $i$.
- Subscripts $i$ and $o$ indicate intracellular and extracellular concentrations.

Notice the reversed positions of intracellular and extracellular chloride concentrations. This is because chloride is negatively charged.

The equation follows from a constant-field transport approximation and the condition of zero total passive ionic current.

It does not explicitly include electrogenic pump current, nor can this particular monovalent form simply be extended to calcium by inserting another concentration term.

[image](https://www.google.com/s2/favicons?domain=https://rupress.org\&sz=32)

rupress.org+1



We will leave the full derivation from electrodiffusion theory for the relevant later material.

(membrane-lab-8)=
### C. Virtual laboratory 8 — Construct a resting membrane potential

#### Multi-ion membrane potential laboratory

Vary the relative permeability of each ion species.


bioem24-widget-8


#### Investigations

In the default configuration, the calculated voltage is approximately −67 mV.

Increasing sodium permeability shifts the voltage toward the positive sodium equilibrium potential. Increasing extracellular potassium makes the potassium equilibrium potential less negative and generally shifts the predicted membrane voltage.

If only one ion species is permeant, GHK reduces to the corresponding Nernst equation.

This is an essential consistency check.

### D. Resting membrane potential is not universal

Different biological cells have different combinations of channels, pumps and ionic environments.

| Cell or cell type               | Approximate representative voltage |
| ------------------------------- | ---------------------------------- |
| Skeletal muscle fiber           | −90 mV                             |
| Ventricular cardiac muscle cell | −85 to −90 mV                      |
| Many neurons                    | −60 to −75 mV                      |
| Many smooth muscle cells        | −40 to −60 mV                      |
| Mature human erythrocyte        | Often around −10 mV                |

These values are orienting examples rather than fixed constants. Membrane potential can vary considerably, including among cells within a single tissue.

We will examine the physiological causes and consequences of these differences in the following lesson.

### E. Essential terminology

| Term                  | Biological and electrical meaning                                                                                     |
| --------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Polarization          | Existence of a transmembrane potential difference                                                                     |
| Depolarization        | Membrane potential becomes less negative relative to its reference resting state, or shifts in the positive direction |
| Hyperpolarization     | Membrane potential becomes more negative                                                                              |
| Repolarization        | Return toward the preceding or resting polarized state                                                                |
| Equilibrium potential | Voltage at which net passive flux of a specified ion is zero                                                          |
| Reversal potential    | Voltage at which the measured current through a specified pathway reverses direction                                  |

For an ideal channel selective to only one ionic species, its reversal potential equals that ion's Nernst potential.

For a channel conducting several ion species, the reversal potential generally depends on their combined contributions.

(membrane-s9)=
## 2.4.9 Electrical capacitance of biological membranes

This is where your existing understanding of electromagnetic boundary conditions and capacitance becomes particularly valuable.

We are not introducing a new electromagnetic law. We are applying familiar physics to a biologically meaningful molecular structure.

### A. Why does the membrane behave like a capacitor?


bioem24-figure-7

Figure 2.4.7 — Idealized capacitive organization of a biological membrane with an inside-negative potential. The principal electric-field arrow points toward the negative side.

The conducting aqueous environments on either side of the membrane can accumulate a small amount of excess charge near their interfaces.

The thin, relatively insulating lipid-rich region separates these charges.

This arrangement permits the membrane to store electrostatic energy.

The equivalent parallel-plate expression for a locally planar membrane is


```{math}
:label: membrane-equation-17

C_m\approx\frac{\varepsilon_m A}{d}.
```


Biophysicists frequently use the capacitance per unit membrane area:


```{math}
:label: membrane-equation-18

\boxed{c_m=\frac{C_m}{A}\approx\frac{\varepsilon_0\varepsilon_{r,m}}{d}.}
```


For many cells, a useful representative value is


```{math}
:label: membrane-equation-19

\boxed{ c_m\approx1\ \mu\mathrm F/\mathrm{cm}^2 =0.01\ \mathrm F/\mathrm m^2. }
```


Actual specific capacitance is not identical for every membrane. Experimental estimates can depend on cellular geometry, membrane organization and measurement method.

[image](https://www.google.com/s2/favicons?domain=https://pmc.ncbi.nlm.nih.gov\&sz=32)

pmc.ncbi.nlm.nih.gov



### B. Worked example — Membrane capacitance of a spherical cell

Consider a smooth spherical cell with a radius of 10 µm.

Its membrane surface area is


```{math}
:label: membrane-equation-20

A=4\pi r^2\approx1.257\times10^{-9}\ \mathrm m^2.
```


Using $c_m=0.01\ \mathrm F/\mathrm m^2$,


```{math}
:label: membrane-equation-21

C_m=c_mA
```



```{math}
:label: membrane-equation-22

\boxed{C_m\approx12.57\ \mathrm{pF}.}
```


Suppose the membrane is polarized to −70 mV.

The magnitude of the excess capacitive charge on either side is approximately


```{math}
:label: membrane-equation-23

|Q|=C_m|V_m|
```



```{math}
:label: membrane-equation-24

\boxed{|Q|\approx8.80\times10^{-13}\ \mathrm C.}
```


This corresponds to approximately


```{math}
:label: membrane-equation-25

N_Q=\frac{|Q|}{e}\approx5.49\times10^6
```


elementary-charge equivalents.

Although this might seem like an enormous number, the cell contains approximately $3.53\times10^{11}$ potassium ions alone if its entire volume is uniformly filled with an aqueous solution containing 140 mM K⁺.

The ratio between the excess charge-equivalent count and that illustrative potassium-ion inventory is only about


```{math}
:label: membrane-equation-26

\boxed{0.00155\%.}
```


The excess charge need not be carried exclusively by potassium. This comparison is intended to establish the relevant numerical scale.

(membrane-lab-9)=
### C. Virtual laboratory 9 — How much charge creates cellular voltage?

#### Membrane capacitance and charge-separation explorer


bioem24-widget-9


#### Physical interpretation

The cell's capacitance scales with its surface area, approximately as $r^2$.

Its total intracellular ion inventory scales with its volume, approximately as $r^3$.

Consequently, for the same membrane voltage and specific capacitance, the fraction of the ionic inventory represented by the capacitive charge decreases as cell size increases.

This illustrates how biological geometry and electrical behavior are related.

### D. Capacitive current is not the same as ionic current

For a fixed effective membrane capacitance,


```{math}
:label: membrane-equation-27

\boxed{I_C=C_m\frac{dV_m}{dt}.}
```


An intact lipid membrane can exhibit a capacitive electrical response without requiring ions to travel through its hydrophobic interior.

By contrast, ionic conduction through a channel involves actual charge-carrier transport across the membrane.

| Capacitive response                                           | Ionic conduction                                         |
| ------------------------------------------------------------- | -------------------------------------------------------- |
| Associated with changing charge separation and electric field | Associated with ion transfer                             |
| Depends on the rate of voltage change                         | Depends on conductance and electrochemical driving force |
| Can occur without an open ion-conducting pathway              | Requires an available conductive pathway                 |
| Vanishes for an ideal capacitor at constant voltage           | Can persist at constant voltage                          |

This distinction will become especially important when we study electromagnetic fields interacting with cells over different frequency ranges.

(membrane-s10)=
## 2.4.10 Ion-channel currents and equivalent electrical circuits

### A. Electrical driving voltage of an ion

For a selective ionic channel, a widely used approximate model is


```{math}
:label: membrane-equation-28

\boxed{I_i=g_i(V_m-E_i).}
```


We adopt the electrophysiological convention that outward positive-charge current is positive.

Here, $g_i$ is the conductance of the available ionic pathway, and $E_i$ is its equilibrium potential.

The quantity


```{math}
:label: membrane-equation-29

\boxed{V_m-E_i}
```


is its electrical driving voltage.

This expression assumes approximately ohmic behavior over the relevant voltage range. Real channel currents may be nonlinear.

### B. Single-channel conductance

For a single open channel,


```{math}
:label: membrane-equation-30

i_{\mathrm{ch}}=\gamma(V_m-E_i),
```


where $\gamma$ represents its unitary conductance.

Consider a potassium channel with a conductance of 20 pS, an equilibrium potential of −90 mV and a membrane voltage of −40 mV.


```{math}
:label: membrane-equation-31

i_K=20\times10^{-12}\times0.050
```



```{math}
:label: membrane-equation-32

\boxed{i_K=1\ \mathrm{pA}.}
```


This is an outward current carried by positive ions.

If the channel instead conducts chloride, the sign of the conventional electrical current is opposite to the direction of chloride-ion movement.

(membrane-lab-10)=
### C. Virtual laboratory 10 — Single-channel I–V characteristic

#### Ion-channel current–voltage explorer


bioem24-widget-10


Investigate what happens when the voltage crosses the orange dashed line.

The current reverses direction without requiring the channel protein itself to change its ion selectivity.

### D. Many ion channels operating together

If a membrane contains $N$ identical independent channels, each with a unitary conductance $\gamma$, the average total conductance can be expressed as


```{math}
:label: membrane-equation-33

\boxed{g=N\gamma P_o}
```


where $P_o$ is the probability that a channel is open.

For example, consider 1,000 channels, each with a conductance of 20 pS and an open probability of 0.1.


```{math}
:label: membrane-equation-34

g=1000\times20\ \mathrm{pS}\times0.1 =2\ \mathrm{nS}.
```


Opening and closing molecular channels therefore changes the macroscopic electrical conductance of the membrane.

The conductance is a population-level quantity that depends on the number, molecular type and gating state of the proteins.

### E. The membrane equivalent circuit


bioem24-figure-8

Figure 2.4.8 — Simplified membrane circuit with capacitance, ion-selective conductance branches, signed equilibrium-potential sources and an active outward pump-current source. The battery symbols represent electrochemical equilibrium potentials, not literal physical batteries.

The electrical components have specific biological meanings.

| Equivalent component          | Biological origin                          |
| ----------------------------- | ------------------------------------------ |
| Capacitor                     | Charge separation across the membrane      |
| Ionic conductances            | Passive pathways provided by open channels |
| Equilibrium-potential sources | Maintained electrochemical gradients       |
| Active current source         | Electrogenic transport                     |
| Variable conductances         | Channel gating                             |

Applying current conservation at the membrane gives


```{math}
:label: membrane-equation-35

\boxed{ C_m\frac{dV_m}{dt} = I_{\mathrm{inj}} -\sum_i g_i(V_m-E_i) -I_{\mathrm{pump}}. }
```


We take $I_{\mathrm{inj}}$ as positive inward injected current and $I_{\mathrm{pump}}$ as positive outward pump current.

This is one of the fundamental bridges between your electrical engineering background and cell biology.

### F. Resting voltage in an ohmic conductance model

At a steady voltage, with no external injected current,


```{math}
:label: membrane-equation-36

0=\sum_i g_i(V_m-E_i)+I_{\mathrm{pump}}.
```


For constant conductances,


```{math}
:label: membrane-equation-37

\boxed{ V_{\mathrm{rest}} = \frac{\sum_i g_i E_i-I_{\mathrm{pump}}} {\sum_i g_i}. }
```


When pump current is omitted, the voltage is a conductance-weighted combination of equilibrium potentials.

**Do not confuse this with the GHK equation.** They arise from different transport approximations. Permeability and conductance are related physical concepts but are not generally interchangeable.

(membrane-lab-11)=
### G. Virtual laboratory 11 — Active and passive biological electrical balance

#### Steady-state membrane circuit


bioem24-widget-11


The total current is zero at the displayed steady voltage.

However, the individual branch currents are generally nonzero.

This is exactly the distinction between an electrical steady state and electrochemical equilibrium that we introduced earlier.

### H. Time-dependent behavior of a passive membrane

For an equivalent circuit containing one effective conductance $g_m$ and one effective resting voltage $E_m$,


```{math}
:label: membrane-equation-38

C_m\frac{dV_m}{dt} =I_{\mathrm{inj}}-g_m(V_m-E_m).
```


The membrane time constant is


```{math}
:label: membrane-equation-39

\boxed{\tau_m=\frac{C_m}{g_m}=R_mC_m.}
```


This describes how rapidly the membrane voltage approaches a new steady value after a change in current.

It is analogous to the familiar RC transient from circuit theory, but now the capacitor and resistor arise from molecular biological structures.

(membrane-lab-12)=
#### Virtual laboratory 12 — Passive membrane dynamics


bioem24-widget-12


Observe that increasing capacitance slows the voltage response, while increasing conductance reduces both the time constant and the steady voltage change produced by a fixed current.

This will later help us understand how cellular dimensions, membrane conductance and external stimulation waveforms influence biological electrical responses.

(membrane-s11)=
## 2.4.11 Voltage-dependent gating and cellular excitability

Until now, we have treated an ion channel as either open or closed, or assigned it a constant conductance.

Living cells possess something much more interesting: proteins whose conductive states change in response to the membrane voltage itself.

Such proteins allow biological electrical activity to become nonlinear, regenerative and time dependent.

### A. How can an electric field influence a protein's shape?

Recall from Lesson 2.2 that proteins contain charged and polar amino-acid groups organized into complex three-dimensional structures.

Certain voltage-gated channels possess specialized regions called voltage-sensing domains.

bioem24-preview-1477

bioem24-preview-1479

bioem24-preview-1481


In many voltage-gated sodium and potassium channels, one important structural component is the S4 transmembrane helix, which contains several positively charged amino-acid residues.

Changes in the membrane potential alter the electrostatic free-energy landscape associated with these charged structures.

This can favor particular molecular conformations and thereby influence whether the pore conducts ions.

The voltage-sensing region and the ion-conducting pore are therefore functionally coupled.

This molecular connection between electric potential and protein conformation is among the most directly relevant mechanisms in BioEM.

[image](https://www.google.com/s2/favicons?domain=https://www.rcsb.org\&sz=32)

rcsb.org



### B. Opening, closing and inactivation

A channel can possess several distinct molecular states.


bioem24-figure-9

Figure 2.4.9 — Idealized states of an inactivating channel. Actual channels possess multiple conformational states, and mechanisms of inactivation differ among channel families.

The difference between closed and inactivated states is important.

A closed channel may be available for activation when a suitable stimulus arrives.

An inactivated channel is temporarily unavailable for normal activation until it recovers under appropriate conditions.

This mechanism is important for understanding the refractory behavior of electrically excitable cells.

### C. Channel gating is probabilistic

Individual ion channels do not necessarily open deterministically at one exact voltage.

At a given membrane voltage, their molecular states are influenced by thermal fluctuations and voltage-dependent free-energy differences.

A simple phenomenological model for the steady-state activation of a depolarization-activated channel is


```{math}
:label: membrane-equation-40

\boxed{ P_\infty(V_m)= \frac{1}{ 1+\exp\left[-(V_m-V_{1/2})/s\right] }. }
```


Here, $V_{1/2}$ is the half-activation voltage and $s$ is a positive slope parameter in units of voltage.

At $V_m=V_{1/2}$, the activation probability is 0.5.

This is an illustrative equilibrium-like description of activation. It does not represent the complete kinetics of a biological channel.

(membrane-lab-13)=
### D. Virtual laboratory 13 — Voltage sensing

#### Voltage-dependent channel activation


bioem24-widget-13


Changing the half-activation voltage shifts the entire voltage-response curve.

Changing the slope determines how rapidly activation changes with voltage.

In real cells, channel subtypes differ in their voltage sensitivity, time constants and inactivation properties.

This is one reason a single universal electrical stimulation model cannot describe all biological cell types.

### E. Biological origin of an action potential

The full mathematical and spatial theory of action potentials will be developed in the later electrophysiology material.

Here, we will understand their molecular origin.

An action potential is a transient regenerative change in the membrane voltage of an excitable cell.

In a typical sodium-dependent neuronal action potential:

1. Depolarization activates voltage-gated sodium channels.
2. Sodium entry produces further depolarization, activating additional channels.
3. Sodium-channel inactivation and activation of potassium channels reduce and oppose the inward current.
4. Potassium efflux helps repolarize the membrane.
5. The membrane recovers toward its resting state.

This is an example of a biological positive-feedback process followed by mechanisms that terminate the excitation.

(membrane-lab-14)=
### F. Virtual laboratory 14 — Follow the molecular events of an action potential

#### Action-potential biological mechanism explorer


bioem24-widget-14


#### Scientific interactive resource

bioem24-preview-1605

**Neuron — University of Colorado Boulder, PhET**

Follow the movement of ions and the sequence of channel-state changes during electrical excitation.

[Open the interactive simulation](https://phet.colorado.edu/sims/html/neuron/latest/neuron_en.html?utm_source=chatgpt.com)

The important conclusion for our present lesson is that biological membranes are not simply passive RC networks.

Their conductances can change in response to the same voltage that those conductances help determine.

(membrane-s12)=
## 2.4.12 Electrical communication between cells

Now that we understand the origin of electrical activity in an individual cell, we need one additional biological concept before advancing to Lesson 2.5.

How can electrical activity in one cell influence another cell?

### A. Direct electrical coupling — Gap junctions

bioem24-preview-1625

bioem24-preview-1627

bioem24-preview-1629


In many animal tissues, adjacent cells can be connected through specialized structures called gap junctions.

A conventional connexin-based gap junction contains two associated molecular hemichannels, one contributed by each adjacent cell.

Together, they provide a pathway connecting their intracellular environments.

This allows certain ions and small molecular substances to pass directly between cells.

Gap junctions are particularly important for coordinated electrical activity in cardiac muscle and for electrical communication in certain neuronal networks.

[image](https://www.google.com/s2/favicons?domain=https://www.ncbi.nlm.nih.gov\&sz=32)

ncbi.nlm.nih.gov+1



(membrane-lab-15)=
### B. Virtual laboratory 15 — Electrical coupling between two cells

Consider a simplified electrical model of two cells connected through a junctional conductance $g_j$.

Cell 1 is maintained at a specified voltage. Cell 2 has a fixed passive membrane conductance and a resting voltage of −70 mV.

#### Cell-to-cell electrical coupling


bioem24-widget-15


This simple model establishes an important principle: electrical coupling creates a route through which a voltage change in one biological cell can influence the electrical state of a neighboring cell.

We will extend this concept to multicellular tissues in Lesson 2.5.

### C. Chemical-to-electrical signal conversion

Not all cell-to-cell communication involves a direct conductive pathway.

In a chemical synapse, one cell releases signaling molecules that bind to receptors on another cell.

Certain receptors are ligand-gated ion channels.

bioem24-preview-1691

[quizlet.com](https://quizlet.com/265570983/synaptic-cleft-diagram/?utm_source=chatgpt.com)

The binding event changes the availability of conductive pathways and thereby can alter the electrical state of the receiving cell.

| Electrical synapse                   | Chemical synapse with ionotropic receptors             |
| ------------------------------------ | ------------------------------------------------------ |
| Direct passage of ionic current      | Chemical signaling produces a subsequent ionic current |
| Gap-junction channels                | Ligand-gated channels                                  |
| Can permit rapid electrical coupling | Provides chemically regulated electrical signaling     |

This connects molecular recognition, cellular communication and bioelectricity.

Detailed neurotransmitter biology and neural-network physiology are intentionally reserved for later lessons.

(membrane-s13)=
## 2.4.13 Experimental electrophysiology and computational laboratories

*الکتروفیزیولوژی تجربی و محاسباتی*

At this stage, it is important to examine how researchers determine whether the biological mechanisms we have described actually occur.

Many of the central discoveries in membrane biology were made using electrical measurements.

### A. How can a researcher measure the voltage of a living cell?

bioem24-preview-1717

bioem24-preview-1719

bioem24-preview-1721


An experimental system may contain a microscopic electrode coupled to the intracellular environment, a reference electrode in the surrounding solution and a high-input-impedance measurement amplifier.

The measured potential difference provides information about the cell's electrical state.

Unlike many electronic systems, the biological signal originates from molecular ion transport rather than metallic conduction within the cell.

This creates particular measurement challenges:

- High electrode and seal resistance.
- Very small ionic currents.
- Electrode and stray capacitance.
- Electrical interference and noise.
- Maintaining physiological conditions during measurement.

These are areas in which electrical engineering and experimental biology are directly connected.

### B. The patch-clamp technique

The patch-clamp technique allows researchers to investigate the electrical activity of biological membranes, including currents through individual ion channels.

Erwin Neher and Bert Sakmann received the 1991 Nobel Prize in Physiology or Medicine for discoveries concerning single ion channels in cells.

bioem24-preview-1747

**Historical experimental configuration**

A patch pipette coupled to the membrane of a muscle fiber.

bioem24-preview-1753

**Experimental current recordings**

Electrical traces obtained under different holding voltages.


bioem24-figure-10

Figure 2.4.10 — Historical single-channel electrophysiology, reproduced in Celebrating 50 Years of Single-Channel Recording with the Patch Clamp, Journal of Membrane Biology. These are experimental materials rather than synthetic teaching data.

[Read the original scientific review and inspect the complete figures](https://link.springer.com/article/10.1007/s00232-025-00362-3?utm_source=chatgpt.com).

Observe the step-like changes in the recorded current. These events provide experimental evidence of individual conductive molecular states.

[image](https://www.google.com/s2/favicons?domain=https://pmc.ncbi.nlm.nih.gov\&sz=32)

pmc.ncbi.nlm.nih.gov



### C. Patch-clamp configurations

bioem24-preview-1773

**Cell-attached**

A pipette forms a high-resistance seal around a small membrane region, leaving the cell largely intact.

bioem24-preview-1779

**Whole-cell**

The membrane patch beneath the pipette tip is opened, permitting electrical access to the intracellular environment and measurement of whole-cell electrical responses.

bioem24-preview-1785

**Inside-out**

An excised membrane patch exposes its cytoplasmic surface to the experimental solution.

bioem24-preview-1791

**Outside-out**

An excised patch exposes its extracellular surface to the surrounding solution, permitting controlled investigation of extracellular signals.

The configurations are useful for investigating different questions about molecular gating and membrane electrical behavior.

### D. Voltage clamp versus current clamp

This distinction is essential before reading experimental BioEM or electrophysiology papers.

**Voltage clamp**

A feedback system attempts to hold the membrane at a specified voltage and measures the current needed to do so.

**Current clamp**

A specified current is injected, and the resulting time-dependent membrane voltage is measured.

A voltage-clamp experiment is especially useful for characterizing ionic conductance and voltage-dependent channel kinetics.

A current-clamp experiment is especially useful for investigating cellular voltage responses and excitability.

(membrane-lab-16)=
### Laboratory 16 — Synthetic single-channel recording

Let's create a simplified stochastic ion-channel experiment.

The following laboratory generates synthetic current traces for a channel that transitions between two states: open and closed.

It allows us to connect molecular gating with experimental current measurements.

#### Single-channel voltage-clamp simulator


bioem24-widget-16


#### Your experimental tasks

Change the holding voltage while maintaining the open probability and channel conductance.

The step amplitude changes because the ionic driving voltage changes.

Then increase the open probability while maintaining the holding voltage.

The channel spends more of its time in the conducting state, but the ideal open-state current amplitude remains unchanged.

Finally, generate multiple independent traces using the same parameters.

The measured fraction of time spent open varies from trace to trace. This is a fundamental feature of stochastic molecular behavior and finite-duration measurements.

(membrane-lab-17)=
### Laboratory 17 — Extract conductance from experimental-style I–V data

Suppose a researcher obtains the following idealized measurements from a single ion channel.

The dataset below is synthetic, intentionally constructed for our analysis exercise.

-2 pA0 pA2 pA4 pA-120-80-40040

| Holding voltage (mV) | Current (pA) |
| -------------------- | ------------ |
| −120                 | −0.8         |
| −100                 | −0.4         |
| −80                  | 0.0          |
| −60                  | +0.4         |
| −40                  | +0.8         |
| −20                  | +1.2         |
| 0                    | +1.6         |
| +20                  | +2.0         |

#### Interpret the I–V data


bioem24-widget-17


Can you determine the ion selectivity of this unknown channel solely from its reversal potential?

Not conclusively.

You need knowledge of the experimental ionic concentrations and may need to repeat the measurement after changing the composition of the solutions.

This is an excellent example of an inverse problem in biological measurement.

(membrane-lab-18)=
### Laboratory 18 — Computational simulation in Python

#### Objective

Develop a numerical model of a passive cell membrane and compare it with the analytical response from Virtual Laboratory 12.

This is intended to consolidate our biological equivalent-circuit model, rather than repeat your undergraduate circuit theory.

The following program represents an isopotential cell using membrane capacitance, a passive conductance and a specified current stimulus.


bioem24-widget-18


#### Expected response

-72 mV-66 mV-60 mV-54 mV-48 mV051012.5152025303540455060708090100


bioem24-figure-11

Figure 2.4.11 — Representative samples calculated from the analytical model. The numerical program has not been independently execution-tested.

The expected time constant is 10 ms. At the end of the current pulse, the analytical membrane voltage is approximately −51.64 mV.

#### Research extensions

Investigate the effect of changing the cell's capacitance and conductance separately. Reduce the numerical time step to examine convergence. Then compare cells of different sizes while keeping their specific capacitance and specific membrane conductance constant.

Ask yourself whether the same injected total current produces the same voltage response in cells of different sizes.

The resulting model will form a foundation for more advanced voltage-dependent and spatial biological models.

(membrane-lab-19)=
### Laboratory 19 — Authentic molecular-structure investigation

Use the five experimentally determined PDB structures introduced in this lesson.

#### Molecular structural laboratory notebook


bioem24-widget-19


For each structure, distinguish what can be observed directly in the model from what must be inferred using additional biochemical and electrophysiological evidence.

A static structure alone does not prove a specific gating mechanism, transport rate or physiological response.

(membrane-s14)=
## 2.4.14 Direct connections to bioelectromagnetics

We can now examine why biological membranes occupy such a central position in our course.

We have not merely studied a cellular structure. We have studied a biological system that simultaneously contains dielectric boundaries, ionic conductors, nonlinear electrical elements, active electrochemical sources and voltage-sensitive molecular machines.

### A. Endogenous and externally induced electrical phenomena

**Endogenous bioelectricity**

Ion channels, pumps and metabolic processes maintain the biological electrical state.

**Externally induced bioelectricity**

An applied field can redistribute charge and modify local transmembrane electrical conditions.

An important distinction: the externally induced change in membrane voltage generally depends on cellular geometry, local field, frequency, duration and the electrical properties of the surrounding materials.

It is not necessarily uniform across the cell surface.

We will derive and investigate the relevant electromagnetic models in the later field-interaction chapters.

### B. Why biological membranes respond differently at different frequencies

The membrane has a capacitive component.

Consequently, its effective electrical behavior changes with excitation frequency.

At relatively low frequencies, an intact poorly conducting membrane can strongly impede ionic conduction across the cell boundary while permitting charge accumulation at interfaces.

At higher frequencies, the capacitive contribution becomes increasingly important, and the contrast between the electrical responses of the membrane and surrounding fluids changes.

This contributes to the frequency-dependent electrical response of cell suspensions and biological tissues.

bioem24-preview-2000

[read.nxtbook.com](https://read.nxtbook.com/ieee/microwave/microwave_april_2023/dielectric_spectroscopy.html?utm_source=chatgpt.com)

You do not need to memorize biological dielectric dispersion mechanisms yet. The important biological prerequisite is recognizing the cell membrane as a nanometer-scale heterogeneous electrical interface.

The quantitative dielectric spectra and effective-medium models belong to the relevant future lessons.

### C. Electrical excitation versus electroporation

These are two biological responses to electrical conditions that must not be confused.

bioem24-preview-2012

**Electrical excitation**

Voltage-dependent proteins change their conductive states. Ion movement through existing molecular channels can produce a biological electrical response.

bioem24-preview-2018

**Electroporation**

Suitable electrical perturbations can cause the membrane to become more permeable, including through transient structural rearrangements of the lipid bilayer.

In ordinary physiological excitation, selective protein channels mediate much of the ionic movement.

In electroporation, changes in membrane structure can permit transport that would not occur through an intact membrane. Lipid rearrangements, membrane proteins and other molecular changes may contribute to electropermeabilization.

[image](https://www.google.com/s2/favicons?domain=https://www.annualreviews.org\&sz=32)

annualreviews.org



These mechanisms differ biologically and should not be represented automatically by the same model.

We will study electroporation in depth when we reach the appropriate electromagnetic interaction chapter.

### D. The hierarchy of biological electrical modeling

bioem24-preview-2040

**Level 1 — Molecular**

Study individual ions, water molecules, lipid structures and membrane proteins.

Suitable approaches: molecular dynamics, structural biology and molecular electrostatics.

bioem24-preview-2048

**Level 2 — Interfacial electrodiffusion**

Resolve ionic concentrations, local potentials and transport near biological interfaces.

Suitable approaches: Poisson–Nernst–Planck and related continuum formulations when their assumptions are appropriate.

bioem24-preview-2056

**Level 3 — Cellular equivalent circuits**

Represent the membrane through capacitance, conductances and electrochemical driving potentials.

Suitable approaches: Python, MATLAB, conductance-based models and circuit simulations.

bioem24-preview-2064

**Level 4 — Spatial cellular electromagnetics**

Investigate electric fields, potentials and current distributions across geometrically resolved cells.

Suitable approaches: finite-element and other numerical field-solving methods.

bioem24-preview-2072

**Level 5 — Multicellular tissues and organs**

Represent coordinated electrical activity, tissue conduction and physiological sources.

Suitable approaches: tissue continuum, cable, reaction–diffusion, bidomain and electromagnetic volume-conductor models.

These are not competing approaches to the same problem.

They resolve different biological and physical scales.

A molecular simulation is not generally necessary to predict the electric field throughout a macroscopic organ. Conversely, an effective tissue conductivity cannot explain the molecular selectivity of a potassium channel.

Selecting an appropriate physical scale is one of the most important skills in BioEM research.

### E. Which simulation tool or physical interface should we eventually use?

Given your engineering background, it is useful to establish the following distinction.

| Research objective                                | Suitable modeling approach                                          |
| ------------------------------------------------- | ------------------------------------------------------------------- |
| Passive voltage response of one isopotential cell | Electrical equivalent circuit or ordinary differential equations    |
| Dynamic opening and closing of ion channels       | Conductance-based or stochastic channel models                      |
| Ionic concentrations and local potentials         | Electrodiffusion with appropriate electrostatic coupling            |
| Field-induced voltage across a cell membrane      | Electroquasistatic field model with appropriate membrane boundaries |
| Frequency-dependent electrical polarization       | Complex material properties and frequency-domain field solutions    |
| Excitation propagation through tissue             | Spatial electrophysiological models                                 |
| Molecular channel structure and selectivity       | Structural analysis and molecular-scale models                      |

In a program such as COMSOL, choosing a physics interface is therefore not simply a question of whether the specimen is a biological cell.

It depends on which physical mechanism is being investigated.

We will develop these simulation workflows in their proper sequence rather than introducing an unnecessarily complex model here.

### F. One fundamental rule for scientific research

If an experiment detects a change in membrane potential following an applied electromagnetic exposure, it does not automatically identify the biological mechanism.

Possible explanations may include:

- A directly induced transmembrane voltage.
- Changes in ion-channel gating.
- Thermal effects on transport kinetics.
- Changes in ionic gradients or metabolic state.
- Altered membrane permeability.
- Measurement artifacts.

These mechanisms must be distinguished experimentally.

The fact that ion channels contain charged voltage-sensitive structures is established biology. The claim that a particular weak electromagnetic exposure alters a particular channel requires separate experimental and physical justification.

(membrane-s15)=
## 2.4.15 Examination, homework and learning assessment

This examination focuses exclusively on biological concepts with high or very high relevance to Bioelectromagnetics.

You will not be examined on unrelated lipid chemistry, detailed metabolic pathways or general molecular biology.

### Part A — Interactive conceptual examination

20 questions · Recommended duration: 30 minutes · Target score: 18/20


bioem24-widget-exam


### Part B — University-level written examination

**Duration:** 90 minutes

**Total:** 100 marks

You should be able to explain the biological origin of every electrical parameter used in your calculations.

#### Question 1 — Molecular origin of membrane electrical properties

15 marks

Draw a biological membrane. Explain why the lipid bilayer is poorly permeable to ions, how channels and pumps differ, and how the structure can maintain an electrical potential while bulk fluids remain approximately electroneutral.

bioem24-answer


#### Question 2 — Ion selectivity and active transport

15 marks

Explain why potassium channels can discriminate against sodium despite sodium's smaller bare ionic radius. Describe the Na⁺/K⁺-ATPase cycle and distinguish the pump's direct and indirect contributions to membrane voltage.

bioem24-answer


#### Question 3 — Electrochemical equilibrium

20 marks

Derive the Nernst equation from electrochemical potential. At 310 K, calculate Eₖ for intracellular potassium of 140 mM and extracellular concentrations of 5 mM and 15 mM. Explain the biological consequence of increasing extracellular potassium.

bioem24-answer


#### Question 4 — Electrical properties of a cell membrane

20 marks

Consider a spherical cell with radius 8 µm, specific capacitance 1 µF/cm² and membrane voltage −75 mV. Calculate its total capacitance, charge magnitude on either side and number of elementary-charge equivalents. Explain why this does not imply a strongly charged cytoplasm.

bioem24-answer


#### Question 5 — Cellular equivalent circuit

20 marks

A cell has Cₘ=30 pF, gₖ=4 nS, gₙₐ=1 nS, Eₖ=−90 mV and Eₙₐ=+60 mV. Ignore active pump current for the instantaneous electrical model. Calculate its steady voltage, input resistance and passive time constant. Explain how opening additional sodium channels would affect its voltage.

bioem24-answer


#### Question 6 — Experimental reasoning

10 marks

Explain the difference between voltage clamp and current clamp. Design a conceptual experiment for distinguishing a change in single-channel conductance from a change in channel open probability.

bioem24-answer


### Part C — Homework

These assignments emphasize quantitative biological understanding and experimental reasoning relevant to BioEM.

Homework completion

**0/10**

**1. The biological membrane as an electrical interface**

Biological foundations

Draw a membrane cross-section containing phospholipids, a potassium channel and the Na⁺/K⁺ pump. Label the aqueous compartments, principal ion distributions and sources of electrical behavior.

bioem24-answer


**2. Nernst potentials**

Electrochemical modeling

At 310 K, calculate equilibrium potentials for Na⁺ (12 mM inside, 145 mM outside), Cl⁻ (8 mM inside, 120 mM outside) and Ca²⁺ (0.0001 mM inside, 1.5 mM outside).

bioem24-answer


**3. Multi-ion resting potential**

GHK equation

Use Pₖ:Pₙₐ:P꜀ₗ=1:0.03:0.4 and concentrations K⁺ 140/5, Na⁺ 12/145 and Cl⁻ 10/110 mM (inside/outside). Calculate Vₘ at 310 K.

bioem24-answer


**4. Single-channel current**

Molecular electrophysiology

A K⁺ channel has conductance 30 pS and Eₖ=−90 mV. Calculate its current at membrane potentials of −110, −90, −70 and +10 mV. Explain the ion-flow direction.

bioem24-answer


**5. Membrane scaling**

Cellular geometry

Compare smooth spherical cells of radii 5 and 20 µm, assuming the same specific membrane capacitance and membrane voltage. Determine the ratios of total capacitance, excess capacitive charge and intracellular volume.

bioem24-answer


**6. Biological active transport**

Electrogenic currents

An illustrative cell contains 2×10⁵ sodium–potassium pumps operating at 50 cycles/s. Calculate the net pump current and total ATP molecules consumed per second.

bioem24-answer


**7. Passive membrane transients**

Computational laboratory

Run Laboratory 18 in Python. Compare membrane capacitances of 10, 20 and 40 pF with conductance fixed at 2 nS. Compare the time constants and the response to the same short current pulse.

bioem24-answer


**8. Channel activation**

Molecular electrical response

For a channel with half-activation voltage −30 mV and slope parameter 10 mV, calculate activation probabilities at −50, −30 and −10 mV. Explain what changing the half-activation voltage means biologically.

bioem24-answer


**9. Authentic structural investigation**

Research laboratory

Complete Laboratory 19 using all five PDB structures. Explain how molecular architecture is associated with selectivity, voltage sensing, mechanical gating and active transport.

bioem24-answer


**10. Mechanism-oriented BioEM report**

Integrated research reasoning

Write a two-page report entitled 'The biological cell membrane as an active electrochemical interface'. Explain why a passive dielectric model can be appropriate for some BioEM problems but inadequate for others.

bioem24-answer


## Essential biological glossary

**Plasma membrane**

The selectively permeable molecular boundary separating a cell from its surroundings.

**Lipid bilayer**

Two layers of amphiphilic lipid molecules forming a principal membrane structure.

**Electrolyte**

A medium containing mobile ionic charge carriers.

**Permeability**

A measure of the ability of a species to cross a specified barrier or membrane.

**Ion channel**

A membrane protein providing an ion-conducting pathway.

**Selectivity filter**

A molecular region responsible for favoring permeation by particular ions.

**Gating**

Changes between conductive and nonconductive molecular states.

**Leak channel**

A channel contributing to baseline membrane ionic permeability.

**Voltage sensor**

A molecular domain whose state depends on membrane electrical potential.

**Ligand**

A molecular species that binds to another molecule.

**Active transport**

Energy-coupled transport capable of moving species against electrochemical gradients.

**Electrogenic pump**

A pump whose transport cycle produces net charge transfer.

**Electrochemical potential**

Combined chemical and electrical contribution to the free energy of an ionic species.

**Nernst potential**

Electrical potential difference at electrochemical equilibrium for an individual ionic species.

**Resting membrane potential**

The actual membrane voltage of a cell under defined resting conditions.

**Reversal potential**

The voltage at which a specified ionic current changes direction.

**Conductance**

The electrical current response per driving voltage in an ohmic model.

**Unitary conductance**

Conductance of an individual open ion channel.

**Open probability**

Probability or stationary fraction of time that a channel is conductive.

**Specific membrane capacitance**

Capacitance per unit membrane area.

**Depolarization**

A positive-going change in membrane voltage, often making a negative voltage less negative.

**Hyperpolarization**

A negative-going change in membrane voltage.

**Repolarization**

Return toward a preceding or resting polarized state.

**Action potential**

A transient regenerative electrical response of an excitable membrane.

**Inactivation**

A channel state temporarily unavailable for ordinary activation.

**Gap junction**

An intercellular molecular channel connecting adjacent cell interiors.

**Voltage clamp**

A method that controls membrane voltage while measuring the associated current.

**Current clamp**

A method that controls injected current while measuring membrane voltage.

**Patch clamp**

An electrophysiological technique using a closely sealed micropipette to study membrane electrical behavior.

**Electroporation**

Electrically induced formation of permeation pathways associated with membrane structural changes.

30 of 30 terms

## Essential formula sheet

The mathematical relationships introduced in this lesson are selected because they directly describe biological electrical phenomena.

| Physical concept               | Mathematical relationship                          |
| ------------------------------ | -------------------------------------------------- |
| Membrane voltage               | $V_m=\phi_{\mathrm{in}}-\phi_{\mathrm{out}}$ |
| Electrochemical potential      | $\widetilde{\mu}=\mu^\circ+RT\ln a+zF\phi$     |
| Nernst potential               | $E_i=\frac{RT}{z_iF}\ln(a_o/a_i)$              |
| Membrane capacitance           | $C_m=c_mA$                                     |
| Capacitive charge              | $Q=C_mV_m$                                     |
| Capacitive current             | $I_C=C_m\\,dV_m/dt$                            |
| Ohmic ionic current            | $I_i=g_i(V_m-E_i)$                             |
| Average population conductance | $g=N\gamma P_o$                                |
| Sodium–potassium pump current  | $I_{\mathrm{pump}}=Nef$                       |
| Membrane time constant         | $\tau_m=C_m/g_m$                               |
| Junctional current             | $I_j=g_j(V_1-V_2)$                             |

#### Core multi-ion voltage relationship


```{math}
:label: membrane-equation-41

V_m=\frac{RT}{F} \ln\left( \frac{ P_K[K^+]_o+P_{Na}[Na^+]_o+P_{Cl}[Cl^-]_i }{ P_K[K^+]_i+P_{Na}[Na^+]_i+P_{Cl}[Cl^-]_o } \right)
```


#### Core dynamic membrane relationship


```{math}
:label: membrane-equation-42

C_m\frac{dV_m}{dt}= I_{\mathrm{inj}} -\sum_i g_i(V_m-E_i) -I_{\mathrm{pump}}.
```


#### Simplified voltage-dependent activation


```{math}
:label: membrane-equation-43

P_\infty(V_m)= \frac{1}{1+\exp[-(V_m-V_{1/2})/s]}.
```


Understanding the biological meaning and limitations of these equations is more important than simply memorizing them.

(membrane-reading)=
## Academic references

### 1. Recommended textbooks

For this lesson, our literature shifts from general biology toward membrane biophysics and cellular electrophysiology.

bioem24-preview-2427

**Essential Cell Biology — Alberts et al.**

Start here. Focus specifically on membrane structure and membrane transport.

Foundation level

bioem24-preview-2435

**Molecular Biology of the Cell — Alberts et al.**

Study the molecular mechanisms of channels, pumps and electrical membrane behavior.

Intermediate level

bioem24-preview-2443

**Ion Channels of Excitable Membranes — Bertil Hille**

One of the principal academic references for ion-channel permeation, gating, selectivity and membrane electrophysiology.

Advanced reference — particularly important for BioEM

bioem24-preview-2451

**Foundations of Cellular Neurophysiology — Johnston and Wu**

Particularly suitable for an electrical engineer because it connects cellular mechanisms to rigorous mathematical and electrical models.

[Textbook information](https://mitpress.ublish.com/book/foundations-of-cellular-neurophysiology?utm_source=chatgpt.com)

bioem24-preview-2459

**Bioelectromagnetism: Principles and Applications of Bioelectric and Biomagnetic Fields — Malmivuo and Plonsey**

Our reference for the transition from cellular electrophysiology to macroscopic biological electric and magnetic fields.

[Online textbook](https://www.bem.fi/book/?utm_source=chatgpt.com)

### 2. Required open-access readings

| Reading                                                                                                                                  | Principal subject                  |
| ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| [Alberts — Membrane Structure](https://www.ncbi.nlm.nih.gov/books/NBK21055/?utm_source=chatgpt.com)                                      | Molecular architecture             |
| [Alberts — Principles of Membrane Transport](https://www.ncbi.nlm.nih.gov/books/NBK26815/?utm_source=chatgpt.com)                        | Channels, carriers and pumps       |
| [Alberts — Ion Channels and the Electrical Properties of Membranes](https://www.ncbi.nlm.nih.gov/books/NBK26910/?utm_source=chatgpt.com) | Cellular bioelectricity            |
| [OpenStax — Passive Transport](https://openstax.org/books/biology-2e/pages/5-2-passive-transport?utm_source=chatgpt.com)                 | Foundational biological mechanisms |
| [OpenStax — Active Transport](https://openstax.org/books/biology-2e/pages/5-3-active-transport?utm_source=chatgpt.com)                   | Energy-coupled transport           |
| [Neuroscience — The Forces that Create Membrane Potentials](https://www.ncbi.nlm.nih.gov/books/NBK11102/?utm_source=chatgpt.com)         | Nernst potential                   |
| [Neuroscience — The Ionic Basis of the Resting Membrane Potential](https://www.ncbi.nlm.nih.gov/books/NBK10931/?utm_source=chatgpt.com)  | Multi-ion electrical behavior      |
| [Neuroscience — Electrical Synapses](https://www.ncbi.nlm.nih.gov/books/NBK11164/?utm_source=chatgpt.com)                                | Intercellular electrical coupling  |

I recommend reading Alberts before Hille. Hille is considerably more advanced and will be more useful after you have developed a clear molecular understanding of biological membranes.

### 3. Selected scientific papers

These publications illustrate how biological membrane models were established experimentally and theoretically.

**Paper 1 — The molecular structure of a potassium channel**

Doyle, D. A., et al. (1998). *The structure of the potassium channel: molecular basis of K⁺ conduction and selectivity*. Science, 280, 69–77.

[DOI: 10.1126/science.280.5360.69](https://www.science.org/doi/10.1126/science.280.5360.69)

bioem24-preview-2492

[pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC5037345/?utm_source=chatgpt.com)

Related structural illustration from a later 2016 study of potassium-channel conductance, rather than a figure from the 1998 Science article.

Focus on the biological origin of selective ionic conduction.

**Paper 2 — The structure of a voltage-gated channel**

Long, S. B., et al. (2007). *Atomic structure of a voltage-dependent K⁺ channel in a lipid membrane-like environment*. Nature, 450, 376–382.

[DOI: 10.1038/nature06265](https://www.nature.com/articles/nature06265)

Focus on the voltage-sensing region and its spatial relationship to the pore.

**Paper 3 — Direct measurements of individual channels**

Neher, E., and Sakmann, B. (1976). *Single-channel currents recorded from membrane of denervated frog muscle fibres*. Nature, 260, 799–802.

[DOI: 10.1038/260799a0](https://www.nature.com/articles/260799a0)

Focus on the experimental evidence for discrete molecular conduction events.

**Paper 4 — The origin of the constant-field model**

Goldman, D. E. (1943). *Potential, impedance, and rectification in membranes*. Journal of General Physiology, 27, 37–60.

[DOI: 10.1085/jgp.27.1.37](https://pmc.ncbi.nlm.nih.gov/articles/PMC2142582/)

Read the introduction and investigate the physical assumptions rather than memorizing the complete derivation.

**Paper 5 — Understanding modern use of the GHK equation**

Alvarez, O., and Latorre, R. (2017). *The enduring legacy of the “constant-field equation” in membrane ion transport*. Journal of General Physiology.

[Read the open scientific article](https://rupress.org/jgp/article/149/10/911/43579/The-enduring-legacy-of-the-constant-field-equation?utm_source=chatgpt.com)

Focus on the assumptions and limitations of constant-field theory.

**Paper 6 — Electrically induced membrane permeability**

Kotnik, T., et al. (2019). *Membrane electroporation and electropermeabilization: mechanisms and models*. Annual Review of Biophysics, 48, 63–91.

[DOI: 10.1146/annurev-biophys-052118-115451](https://www.annualreviews.org/content/journals/10.1146/annurev-biophys-052118-115451)

This is a preview reference for a later chapter. At present, read only the introduction to understand the distinction between physiological channel conduction and electrically induced permeability changes.

## Recommended learning schedule

I recommend dividing the lesson into nine study sessions.

Session 1

75 min

Membrane architecture, permeability and biological ions

Session 2

90 min

Electrochemical transport and ion-channel anatomy

Session 3

90 min

Channel selectivity, gating and molecular pumps

Session 4

90 min

Origin of membrane potential and the Nernst equation

Session 5

105 min

GHK equation, resting voltage and capacitance

Session 6

105 min

Ionic currents, equivalent circuits and RC dynamics

Session 7

90 min

Voltage sensing, excitability and cellular coupling

Session 8

105 min

Patch clamp, experimental data and Python laboratory

Session 9

75 min

BioEM modeling hierarchy, revision and examination preparation

Total core study time: 13 hours and 45 minutes. Extended readings, homework and examinations require additional time.

(membrane-progress)=
## Learning progress checklist

### Biological membranes, pumps and channels


bioem24-widget-checklist


## Final perspective


bioem24-figure-12

Figure 2.4.12 — The connection between molecular membrane biology and bioelectromagnetic phenomena.

In Lesson 2.1, we studied cellular organization.

In Lesson 2.2, we studied the molecular constituents of living matter.

In Lesson 2.3, we studied the biochemical and electrochemical mechanisms that supply cellular energy.

In Lesson 2.4, these concepts have come together.

We can now understand how a living cell develops electrical potentials, maintains ionic gradients, regulates molecular conductance and generates electrical responses.

**A biological membrane is not merely a dielectric boundary. It is an active, selective, dynamic electrochemical interface.**

This is one of the most important biological foundations of Bioelectromagnetics.

### Teaching edition summary

## 15

Teaching sections

## 19

Numbered laboratories

## 5

Experimental 3D structures

## 20

Conceptual exam questions

## 10

Homework assignments

## 42

Learning milestones


bioem24-widget-old-status


## Next lesson — 2.5

### From cells to organs: brain, heart and kidney

*از سلول‌ها تا اندام‌ها: مغز، قلب و کلیه*

bioem24-preview-2774

**Brain**

Neural electrical activity and the biological origins of measurable brain fields.

bioem24-preview-2780

**Heart**

Coordinated electrical activation, cellular coupling and cardiac bioelectric sources.

bioem24-preview-2786

**Kidney**

Epithelial ion transport, transepithelial potentials and electrical properties.

In this next lesson, we will move from individual biological cells toward multicellular organization and organ-level physiology.

We will maintain your revised relevance criterion: **deep study of high- and very-high-relevance BioEM mechanisms, without unnecessary general biology or premature repetition of future electromagnetic theory.**
