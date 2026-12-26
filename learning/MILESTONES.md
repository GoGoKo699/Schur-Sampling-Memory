# Thirty milestones for understanding the memory law

The first twelve milestones build the problem from a pair of spins to an instrument acting across a gap. The next eighteen develop a filter that saves memory and a bound on every decoder. The last steps ask which conclusions survive a longer stream and which change when a detector must return the sample.

Use [Watrous’s 2018 text](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) for the channel, symmetry and fidelity foundations. The [bridge](HARROW_BRIDGE.md) connects those passages to the proofs. References to Harrow below give supplementary details on bases and circuits.

## Background and preliminaries

### M01 · What does a spin detector report?

Separate spin length from its projection along a chosen axis. This makes the label meaningful without a preferred direction.

Starting point · [Watrous §7.1](HARROW_BRIDGE.md#two-actions-on-the-same-particles) · [Experiment](../science/model.md)

### M02 · Can two known spins have an unknown sum?

Couple two spin halves into a singlet or triplet. Equal local spins can give different collective outcomes.

Builds on M01 · [Watrous §7.1](HARROW_BRIDGE.md#two-actions-on-the-same-particles) · [Spin example](../science/README.md)

### M03 · What survives between arrivals?

Describe one instrument branch, its classical tag and its remaining quantum state. Identify the dimension that must fit across the gap even on a rare branch. Explain why a system already returned to the source is unavailable to the decoder.

Builds on M02 · [Watrous 2.22](HARROW_BRIDGE.md#the-record-and-the-register) · [Experiment](../science/model.md)

### M04 · What is an irreducible register?

Decompose the collective action into blocks with no proper nonzero subspace invariant under every rotation. This identifies the components a spin addition acts on.

Builds on M01 · [Watrous §7.1](HARROW_BRIDGE.md#two-actions-on-the-same-particles) · [Representation facts](../science/representations.md)

### M05 · Why are there two registers within a sector?

Distinguish the actions of rotations and permutations. This explains why losing a permutation path can preserve a spin measurement.

Builds on M04 · [Watrous 7.15](HARROW_BRIDGE.md#two-actions-on-the-same-particles) · [Experiment](../science/model.md)

### M06 · Which shapes are physical?

Use the site count and local dimension to bound the rows and their sum. Recover the qubit formula from two rows.

Builds on M02, M05 · [Watrous §7.1](HARROW_BRIDGE.md#two-actions-on-the-same-particles) · [Experiment](../science/model.md)

### M07 · What is a weight?

Read occupations from diagonal phases. A weight can vary inside one sector, so learning it is a different measurement.

Builds on M05, M06 · [Harrow §6.2](HARROW_BRIDGE.md#follow-the-register) · [Representation facts](../science/representations.md)

### M08 · How does an array record a basis vector?

Trace interlacing rows through nested groups and obtain the weight by differencing their sums. This gives coordinates inside a sector.

Builds on M07 · [Harrow §7.1](HARROW_BRIDGE.md#follow-the-register) · [Representation facts](../science/representations.md)

### M09 · Where does the dimension exponent come from?

Count intervals between rows of a highest weight. Distinguish generic labels from repeated rows before using Weyl’s formula.

Builds on M08 · [Harrow §7.1](HARROW_BRIDGE.md#follow-the-register) · [Representation facts](../science/representations.md)

### M10 · How is another particle added?

Follow a Clebsch–Gordan step and identify the branch label and retained representation. This supplies a baseline circuit.

Builds on M03, M05, M09 · [Harrow §7.2](HARROW_BRIDGE.md#follow-the-register) · [Streaming](../science/streaming.md)

### M11 · What does an error in a random label mean?

Compare a coupled distance guarantee with total variation by moving a point mass one step. This identifies what a detector can forget.

Builds on M03, M06 · [Worked case](HARROW_BRIDGE.md#work-a-small-case) · [Experiment](../science/model.md)

### M12 · What must any solution demonstrate?

Combine the circuit and the loss model. Explain why an upper bound must work on coherent superpositions and a lower bound may test definite sectors. Show how a sharp prefix measurement can preserve a label law yet disturb a purification.

Builds on M03, M10, M11 · [Watrous 3.30–3.32](HARROW_BRIDGE.md#the-record-and-the-register) · [Experiment](../science/model.md)

## Narrative and innovation

### M13 · Which levels are close to the highest vector?

Convert a weighted occupation difference into nonnegative array deficits. This turns a filter width into a rank bound.

Builds on M08, M12 · [Harrow §6.2, 7.1](HARROW_BRIDGE.md#follow-the-register) · [Filter](../science/filter.md)

### M14 · Why does halving heights help?

Round the averaged array upward and count its preimages. This controls the normalization even at a repeated row.

Builds on M09, M13 · [Harrow §7.1](HARROW_BRIDGE.md#follow-the-register) · [Filter](../science/filter.md)

### M15 · How can one direction cover all inputs?

Average the filter effect over orientations and use irreducibility. Its outcome tells the decoder which small support was saved.

Builds on M04, M14 · [Watrous §7.2](HARROW_BRIDGE.md#two-actions-on-the-same-particles) · [Filter](../science/filter.md)

### M16 · Why can a local filter move the final rows?

View an operator as a vector under conjugation. Project a highest vector onto a highest line to derive the selection rule.

Builds on M07, M15 · [Harrow §5.2.2, 6.2](HARROW_BRIDGE.md#follow-the-register) · [Representation facts](../science/representations.md)

### M17 · What measures the size of the move?

Express the conjugation Casimir as a sum of squared commutators. This replaces many possible transitions by one energy estimate.

Builds on M16 · [Motion of a row](HARROW_BRIDGE.md#which-memory-law-applies) · [Representation facts](../science/representations.md)

### M18 · Why should the edge be smooth?

Compare the hard cut and the linear taper on the spin ladder. Only the taper in this comparison spreads the derivative across the width.

Builds on M14, M17 · [Harrow §7.1](HARROW_BRIDGE.md#follow-the-register) · [Filter](../science/filter.md)

### M19 · How is a bound for one sector lifted to every input?

Use covariance to construct the joint law of ideal and actual labels. Apply the integer failure threshold to finish achievability.

Builds on M11, M15, M18 · [Motion of a row](HARROW_BRIDGE.md#which-memory-law-applies) · [Filter](../science/filter.md)

### M20 · Can an integral be implemented in a finite experiment?

Follow the rotation quadrature and packed isometry. Separate branch probabilities, classical indexing and peak quantum dimension.

Builds on M10, M19 · [Harrow §7.2](HARROW_BRIDGE.md#follow-the-register) · [Circuit](../science/implementation.md)

### M21 · How many labels can one estimate cover?

Turn a row tolerance into a list and remove the dependent last row. This specifies the discrimination problem for the converse.

Builds on M06, M11 · [List size and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Converse](../science/converse.md)

### M22 · What is a demanding first batch?

Choose separated rows in a staircase and compute the irrep size. This forces the decoder to confront the full dimension exponent.

Builds on M09, M21 · [List size and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Converse](../science/converse.md)

### M23 · Why change the suffix multiplicities?

Embed one copy of each suffix type back into physical sites. The extra indices change the test prior while leaving its validity intact.

Builds on M05, M22 · [List size and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Converse](../science/converse.md)

### M24 · How can an unlimited record be bounded?

Refine the instrument, apply Cauchy–Schwarz and keep the list factor. Check the spin-one counterexample to dropping it.

Builds on M03, M21, M23 · [Watrous 2.22](HARROW_BRIDGE.md#the-record-and-the-register) · [Converse](../science/converse.md)

### M25 · What is gained by adding unphysical labels?

Evaluate a character kernel with the missing dual components supplied. Use the four-qubit example to determine the direction of the inequality.

Builds on M16, M23, M24 · [List size and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Converse](../science/converse.md)

### M26 · Why are zero weights a bottleneck?

Delete one long interval in each array row with fixed sum. This caps the multiplicity of a conjugation type independently of the ambient label.

Builds on M08, M16, M25 · [Harrow §6.2, 7.1](HARROW_BRIDGE.md#follow-the-register) · [Representation facts](../science/representations.md)

### M27 · How do small and large types compete?

Spend the branch rank on the small types and use orthogonality on the rest. Balance the estimates to recover the list exponent.

Builds on M24, M25, M26 · [List size and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Converse](../science/converse.md)

### M28 · How often can the detector compress?

Use last-site commutation to see why an exact label law needs a full representation register. At coarse resolution, derive the classical matrix estimate from swap moments even for correlated sites. Explain why the error bound for a fixed number of batches weakens as the stream grows.

Builds on M10, M17, M19, M27 · [From one gap to many](HARROW_BRIDGE.md#which-memory-law-applies) · [Streaming](../science/streaming.md)

### M29 · What must cross the gap if both blocks go back?

Switch to two equal blocks of identical qubits and a spectral estimate. Trace a classical offset and a coherent register through the two rounds. Compare the estimate and the joint return probability before and after dephasing the register.

Builds on M03, M12, M20 · [Watrous 3.30–3.32](HARROW_BRIDGE.md#the-record-and-the-register) · [Finite pointer](../science/pointer.md)

### M30 · Why do the two tasks give different memory laws?

Recover the row tolerance exponent by matching the filter with the list bound. For the return test, explain why the isometry constrains whole families of branches, how rank excludes the best translated pointer even in the limit, and why any diverging allowance suffices at fixed positive excess risk. Translate both dimensions into qubits.

Builds on M19, M24, M27–M29 · [Two tests](HARROW_BRIDGE.md#which-memory-law-applies) · [Label theorem](../science/model.md) · [Fidelity bound](../science/return.md) · [Approximation](../science/pointer.md)

[Project overview](../README.md) · [Scientific contents](../science/README.md)
