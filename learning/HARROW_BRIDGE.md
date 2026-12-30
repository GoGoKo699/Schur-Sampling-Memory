# From a symmetry measurement to a memory bound

[Thirty milestones](MILESTONES.md) · [Label experiment](../science/model.md) · [Returning both blocks](../science/return.md) · [Consuming identical copies](../science/iid.md)

A detector sees a pair of particles today and another pair tomorrow. It can write down today's spin. Will that tell it tomorrow's total spin? And if both pairs must go back to their source, what traces of the measurement can an outside observer detect?

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The [author’s manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) connects symmetry with measurements, quantum channels, discrimination and fidelity. The bounds on the size of the memory require the project arguments below.

## Two actions on the same particles

**M01–M02, M04–M09, M15.** In Watrous §7.1, Theorem 7.15 relates operators commuting with collective unitaries to the span of permutations. For a pair of qubits the swap already splits the space into symmetric and antisymmetric sectors. A common change of basis preserves each sector. For more particles write a sector as $`V_\lambda\otimes M_\lambda`$. Rotations act on the first factor and permutations on the second. The row lengths of $`\lambda`$ name the sector. In the qubit case half the difference of the two rows gives total spin.

Section 7.2 supplies the invariant measure used to average over orientations. On the irreducible space $`V_\lambda`$, the average of a rotated filter effect commutes with every rotation, so it is a scalar. Its trace fixes the scalar. This explains the normalization of the [filter](../science/filter.md) even for an input with no preferred axis.

## The record and the register

**M03, M10–M12, M22, M25–M26, M29.** Use Watrous Theorem 2.22 to write each completely positive operation as a sum over Kraus operators. Refine the classical label until one operator $`A_x`$ remains per branch. In the [label experiment](../science/model.md) its output fits in $`D`$ levels, so its rank is at most $`D`$. The decoder can see $`x`$ for free. The bound is on the largest quantum register carried between arrivals.

When the first batch goes back, the early operator also produces that output. Its total rank can now be large. The memory is the only quantum link to the second operation. To see why this matters, use Definition 3.30 and Propositions 3.31–3.32. Write $`\sigma`$ for the input density operator and $`K_j`$ for the operators of the full returned channel, including hidden labels. We square Watrous’s mapping fidelity in Eq. (3.199) to obtain the probability of passing the joint purification test,

```math
 F_{\mathrm e}=\sum_j \left|\mathrm{Tr}(\sigma K_j)\right|^2 .
```

For two sectors of equal probability a sharp label readout gives two traces of size one half, hence a pass probability of one half. The identity channel gives one trace of size one and passes with certainty. On a block-diagonal input both leave the local density operator unchanged. Measuring a prefix label can preserve every later total-label probability and still cost this coherence.

## Follow the register

For supplementary details on the transform, use Aram Wettroth Harrow’s MIT doctoral thesis, [*Applications of coherent classical communication and the Schur transform to quantum information theory*](https://arxiv.org/pdf/quant-ph/0512255v1), arXiv version 1 (2005). These are the coordinates used inside a sector.

| Read in the thesis | Translate into this project | Use it here |
| --- | --- | --- |
| [Sections 5.2–5.3, pp. 116–122](https://arxiv.org/pdf/quant-ph/0512255v1#page=116) | Harrow’s $`Q_\lambda^d`$ is our $`V_\lambda`$. His permutation space $`P_\lambda`$ is our $`M_\lambda`$. Here $`P_\nu`$ denotes a **projector**. | [M01–M06](MILESTONES.md) and the [model](../science/model.md) |
| [Section 6.2, pp. 128–130](https://arxiv.org/pdf/quant-ph/0512255v1#page=128) | An occupation vector is a weight $`a`$. A partition $`\lambda`$ is the highest weight of a full module. The same occupation can occur in different modules. | M07 and the [selection rule](../science/representations.md) |
| [Section 7.1, pp. 140–143](https://arxiv.org/pdf/quant-ph/0512255v1#page=140) | The subgroup basis gives the interlacing arrays used to count levels inside a filter. | M08–M09 and the [height calculation](../science/filter.md) |
| [Section 7.2, pp. 144–147](https://arxiv.org/pdf/quant-ph/0512255v1#page=144) | Adding a defining representation amounts to processing one new site. A measured branch becomes classical side information. | M10–M12 and the [exact stream](../science/streaming.md) |

## Work a small case

For two qubits the shapes are $`(2,0)`$ and $`(1,1)`$. The first is spin one, with three possible bottom entries in the array. The second is spin zero, with only one. Both sectors admit one particle in each of the two basis states. The occupation alone cannot tell a singlet from the zero-magnetization triplet.

Now place two symmetric qubits on each side of the gap. After the prefix label is known, the detector has a three-level spin register. The array has one free entry $`x`$, and its height is $`2-x`$. At width two the diagonal coefficients in descending order of $`x`$ are $`1,1/2,0`$. This saves a level. Read the [singlet calculation](../science/README.md) to see why the zero coefficient does not imply a catastrophic label error.

## Which memory law applies?

**M13–M20.** For an arbitrary joint state we need the law of a label. The [filter](../science/filter.md) limits how many levels have to be saved in one frame. A commutator measures how abruptly the filter changes between neighboring levels. A smooth edge controls the motion of the final rows. The [circuit](../science/implementation.md) replaces the integral over frames by a finite weighted sum.

**M21–M23.** One estimate may cover a list of true labels. For two spin-one blocks, always guessing spin one covers all total spins to tolerance one. Two spin-two blocks can have joint spin zero or four, so no single guess works. The [list argument](../science/converse.md) tests the rank of each early branch against an ensemble with many possible suffixes. For qubits a guess to tolerance $`w`$ covers at most $`2w+1`$ labels. The list bound divides the linear memory cost by the square of the list size. This gives the same order as the filter, $`\max\{1,n/(w+1)^2\}`$ coherent levels for $`n`$ sites. A register with $`D`$ levels fits in $`\lceil\log_2 D\rceil`$ qubits.

**M24.** In a [stream](../science/streaming.md), an exact label law forces the whole representation to survive the penultimate gap. At sufficiently coarse resolution the detector needs only a classical matrix. Correlations between distinct sites appear in its second moment through swaps. The errors of many successive compressions can accumulate, leaving an intermediate range open when the number of arrivals grows.

**M25–M26.** Now the source supplies two equal batches of identical qubits with a common unknown basis and larger eigenvalue $`p\in[0.6,0.8]`$. For $`N`$ copies in total, require worst-case scaled error $`N\mathbb E[(\hat p-p)^2/(p(1-p))]\le1+b+o(1)`$. Hand back the first batch before seeing the second, then hand back the second as well. The [collective reference value](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/main/science/return.md) comes from shifting one pointer coherently by a rescaled row from each batch. The classical record remains free and shared entanglement is unavailable.

Let $`x_1,x_2`$ be these two controls in the limiting normal experiment. The first measurement can retain an offset $`c`$ and put the memory in a vector with amplitudes $`A_r(x_1-c)`$. For output label $`j`$, the second operation combines those amplitudes as

```math
 a_j=\sum_{r=1}^{D} W_{jr}(x_2-c) A_r(x_1-c).
```

At each second control, the columns of $`W`$ must be orthonormal so that summing over all outputs preserves probability for every memory state. The readout reports $`2c+y_j`$ for a fixed offset $`y_j`$ on outcome $`j`$. The column constraint ties different answers together. Each answer separately contains at most $`D`$ products of one function per block. The [variational formula](../science/return.md) explains why mixtures of these instruments suffice even though a general strategy can use adaptive records.

The ideal pointer depends on $`x_1+x_2`$. Varying $`x_1`$ produces arbitrarily many linearly independent translates of its wavefunction. Compactness of the weighted overlap operator and closure of the rank bound on rectangles turn this into a strict fidelity gap for every fixed $`D`$ at positive $`b`$. The [finite pointer](../science/pointer.md) brings the limiting fidelity within a constant times $`1/D`$ of the optimum, with the constant depending on $`b`$. This upper bound on the deficit makes any diverging allowance sufficient. A matching lower rate is unknown here.

For a concrete check, take $`b=1/32`$. In the ten-level design, a shift by two sends level zero to level two. A different second-block sector can call for a shift by one, sending level one to that same output. If both histories have the same classical record, their amplitudes can interfere in the return test. Dephasing before the shift preserves the estimate distribution but removes all terms pairing distinct levels. The coherent score exceeds $`\pi/16`$, while this dephased design scores below $`0.039`$. The upper bound of $`0.145762`$ on **all** classical strategies needs the separate [classical converse](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/main/science/return.md). These comparisons leave the smallest useful dimension undetermined.

## What can one decision reveal?

**M27–M28.** Send independent copies of a single qubit state, one copy at a time. Consume them and ask only for a sample from the exact spin distribution. Watrous §3.1 relates the optimal binary decision to trace distance. Combine it with §7.2 by drawing one uniform axis for the whole stream. Averaging over that axis leaves the two hypotheses scalar within each spin sector. A decision based on spin then attains the collective optimum. Redrawing the axis for every copy would make the averaged inputs identical.

For Bloch lengths zero and 2/√n, compare twice the measured spin divided by √n to a limiting threshold of about 2.053. To see what this demands of the memory, write each half of the maximally mixed stream as a mixture over spin labels and spin coherent states, with the multiplicity register maximally mixed. Each is a highest-weight vector rotated to a chosen direction within its spin register. In the limit the scaled spin vectors add. Write them as x and y.

Take x = (1, 0, 0). The suffix vectors y favoring the maximally mixed state fill a ball centered at (−1, 0, 0). Their average under uniform volume is the center of this ball. Changing the first part translates the ball, so averaging the accepted y values recovers the negative of x. The [testing proof](../science/iid.md#why-this-one-decision-constrains-all-three-directions) explains how to recover this volume average from the Gaussian limit of the suffix distribution and control the tails. Each coordinate may use a separate observable. The proof requires no joint measurement of the three components.

**M29.** At zero Bloch vector, the three sums of Pauli operators describe the first-order changes with the three coordinates. A nearly optimal decision would preserve almost all their Fisher information in the record and memory. The [information bound](../science/information.md) tests this conclusion for every instrument. For one memory qubit, group four fresh qubits together. Their symmetric subspace has five levels. After tracing out the incoming memory, a branch can supply at most four independent vectors, one for each pair of incoming and outgoing memory indices. Preserving the information would require a nonzero scalar operator on all five levels. Several weighted scores let the proof retain this contradiction even when some memory eigenvalues approach zero.

**M30.** A sampler with small total variation error works for every decision on the label. A loss on this one decision therefore excludes a sampler at any fixed memory dimension. To prove sufficiency one must control the entire law. The [construction](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md) processes slowly growing blocks near equal eigenvalues and samples a count far from equality. Any memory dimension tending to infinity suffices for all spectra. A single qubit suffices on the interval of Bloch lengths at least gₙ exactly when √n gₙ tends to infinity. These statements concern a consumed stream. The two-block return problem above requires a separate fidelity argument.

[Milestones](MILESTONES.md) · [Project overview](../README.md)

## Detecting a burst with fixed quantum memory

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), Theorem 5.35 and §7.1.1 alongside the existing milestones. List the five symmetric count states of four qubits. Compare the span of the output rows for a retained qubit with the orbit generated by the two input spectra.

[Work through the argument](../science/fixed-memory-bursts.md).
