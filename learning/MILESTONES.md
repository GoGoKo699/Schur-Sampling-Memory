# Thirty milestones for understanding the memory law

The first twelve milestones build the problem from a pair of spins to an instrument acting across a gap. The next eighteen connect the filter and its converse to three experiments. The last steps separate arbitrary inputs, copies that must be returned and independent copies consumed one at a time. Each change of assumptions needs its own argument about the information left in the register.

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

### M21 · Which inputs make short lists hard to produce?

Turn a row tolerance into a list and remove the dependent last row. Choose a staircase with separated rows to obtain a large prefix register. Reweight the suffix multiplicities, checking why one copy of each type can be embedded back into the physical sites.

Builds on M05, M09, M11 · [List size and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Test ensemble](../science/converse.md#a-test-ensemble-with-a-weighted-suffix)

### M22 · How can an unlimited record be bounded?

Refine the instrument, apply Cauchy–Schwarz and keep the list factor. Check the spin-one counterexample to dropping it. In the resulting trace bound, add the missing dual components of a character kernel. Use the four-qubit example to determine the direction of the inequality.

Builds on M03, M16, M21 · [Watrous 2.22](HARROW_BRIDGE.md#the-record-and-the-register) · [Record and character sum](../science/converse.md#keeping-the-classical-record-free)

### M23 · How do small and large types compete?

Delete one long interval in each array row with fixed sum. This caps the multiplicity of a conjugation type independently of the ambient label. Use the branch rank to bound the small types and orthogonality on the rest. Balance the estimates to recover the list exponent.

Builds on M08, M16, M22 · [Harrow §6.2, 7.1](HARROW_BRIDGE.md#follow-the-register) · [Converse](../science/converse.md#how-rank-limits-the-low-modes)

### M24 · How often can the detector compress?

Match M19 and M23 for two batches. Use last-site commutation to see why an exact label law on arbitrary states needs a full representation register. At coarse resolution derive the classical matrix estimate from swap moments. Explain why the error bound for a fixed number of batches weakens as the stream grows.

Builds on M10, M17, M19, M23 · [From one gap to many](HARROW_BRIDGE.md#which-memory-law-applies) · [Streaming](../science/streaming.md)

### M25 · What must cross the gap if both blocks go back?

Switch to two equal blocks of identical qubits and a spectral estimate. Trace a classical offset and a coherent register through the two rounds. Compare the estimate and the joint return probability before and after dephasing the register.

Builds on M03, M12, M20 · [Watrous 3.30–3.32](HARROW_BRIDGE.md#the-record-and-the-register) · [Finite pointer](../science/pointer.md)

### M26 · Why does every fixed register lose return fidelity?

Explain why the second isometry constrains whole families of branches. Show how rank excludes the best translated pointer even in the limit. Use the tapered pointer to see why any diverging allowance suffices at fixed positive excess risk.

Builds on M12, M18, M25 · [Return and rank](HARROW_BRIDGE.md#which-memory-law-applies) · [Fidelity bound](../science/return.md) · [Approximation](../science/pointer.md)

### M27 · How can a consumed stream of identical copies test memory?

Take Bloch lengths a/√n and c/√n for fixed distinct nonnegative radii a and c. Draw one uniform direction for the run. Derive the radial likelihood ratio after averaging, then use the limiting spin threshold for radii zero and two. Explain why redrawing the direction at every step would destroy this test.

Builds on M01, M11, M15 · [Watrous §§3.1, 7.2](HARROW_BRIDGE.md#what-can-one-decision-reveal) · [Collective decision](../science/iid.md#radial-likelihoods-and-the-benchmark)

### M28 · How can one decision require three coordinates?

Hold the first part of a run fixed and vary the state supplied to the remaining detector. The inner decision region becomes a translated ball. Recover the prefix vector from its center and explain why near-optimal decisions force the stored output to preserve almost all three components of Fisher information. Each coordinate may use a different observable.

Builds on M03, M27 · [Ball example](HARROW_BRIDGE.md#what-can-one-decision-reveal) · [From decisions to information](../science/iid.md#why-this-one-decision-constrains-all-three-directions)

### M29 · Where does a fixed memory lose information?

Group fresh qubits in blocks of D². Express the information loss using several weighted scores. Explain why a linear combination eliminates couplings to vanishing memory eigenvalues. Trace over the incoming register and compare the rank limit D² with the D²+1 symmetric levels. Sum this positive loss over the prefix.

Builds on M04, M15, M22, M28 · [Watrous 2.22](HARROW_BRIDGE.md#the-record-and-the-register) · [Information bound](../science/information.md)

### M30 · Which guarantee determines the memory cost?

Compare the row tolerance law for arbitrary states with the fidelity requirement for returned copies. For consumed independent qubits, combine M28 and M29 to exclude every bounded subsequence of memory dimensions from uniform sampling in total variation. Explain why slowly growing blocks suffice and when a promised spectral gap lets a single qubit suffice. Identify the direction of the reduction from sampling to testing.

Builds on M11, M24, M26–M29 · [Three experiments](HARROW_BRIDGE.md#which-memory-law-applies) · [Label theorem](../science/model.md) · [Return](../science/return.md) · [Sampling threshold](../science/iid.md) · [Sampler](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md)

[Project overview](../README.md) · [Scientific contents](../science/README.md)
