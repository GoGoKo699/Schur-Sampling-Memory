# What changes when a symmetry measurement can be imprecise?

A detector can reproduce a classical label while losing nearly all the state that produced it. The [memory theorem](../science/model.md) asks how many coherent levels the detector must keep between two batches when the reported partition may move by a prescribed number of boxes in each row. An unrestricted classical record accompanies the quantum register. Both batches can contain parts of one entangled state.

## Which part of the Schur transform is needed?

[Harrow’s thesis](https://arxiv.org/abs/quant-ph/0512255v1) gives a route through the representation theory. Sections 5.2–5.3 distinguish the unitary and permutation registers. Section 6.2 interprets the label as a quantum type. Sections 7.1–7.2 build subgroup-adapted bases and explain how to add one system at a time. [Bacon, Chuang and Harrow](https://arxiv.org/abs/quant-ph/0601001v1) give the circuit construction using successive Clebsch–Gordan transforms.

| Earlier result | What it supplies here |
| --- | --- |
| [Cervero-Martín and Mančinska](https://arxiv.org/abs/2309.11947v1), Theorem 1 and Table I | Their streaming algorithm samples the Young label on arbitrary inputs using logarithmic quantum memory at fixed local dimension. Keeping the current representation register gives the exact-label upper bound. |
| [Cervero-Martín, Mančinska and Theil](https://arxiv.org/abs/2410.15793v2), Algorithm 1 and Lemma 7 | Unitary mixed Schur sampling also retains quantum information in the unitary register. Our receiver needs only a classical answer. |
| [Brahmachari et al.](https://arxiv.org/abs/2508.05046v2) and [Bene Watts et al.](https://arxiv.org/abs/2610.06737v1), especially Algorithm 4 and Theorem 14 of the latter | Random SWAP tests on qubits and anti-symmetrization on qudits offer other ways to sample the label. The latter weak sampling algorithm accepts an arbitrary joint state and bounds the sum of absolute probability errors. It repeatedly accesses the remaining quantum registers. |

A bound on distributional error controls exact-label performance. Moving all probability from one label to a neighboring label can meet a row tolerance of one with certainty. The [filter](../science/filter.md) limits the distance moved. The [converse](../science/converse.md) charges for the number of true labels consistent with one answer.

## What is being compressed?

[Bisio et al.](https://arxiv.org/abs/1112.3853v1), Proposition 3 and Theorem 3, characterize memory in quantum strategies with classical assistance through rank-constrained decompositions. Their distinction between optimizing one gap and realizing a full strategy matters for the [streaming bounds](../science/streaming.md). The same dimension may be achievable at each gap separately without a single strategy attaining it at every gap.

[Bluhm, Rauber and Wolf](https://arxiv.org/abs/1708.04898v4) study compression followed by a common decompression channel preserving a specified set of observable statistics. [Yang et al.](https://arxiv.org/abs/1701.03372v8) compress identical copies from parametric state families for faithful recovery. Here the decoder can combine the first record and memory directly with the second batch. The rank bound applies even when the decoder never reconstructs the first batch.

The measurement comparison of [Barnum and Knill](https://arxiv.org/abs/quant-ph/0004088v2), Sections V–VI, motivates the use of the pretty-good measurement. For a row tolerance, the acceptance effects for different labels can overlap. The proof keeps the resulting list-size factor explicitly.

## Spin, exchange and classical readout

[Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0310009v3) use total spin to estimate the relative orientation of two spins. [Kofler and Brukner](https://arxiv.org/abs/quant-ph/0609079v3) study coarse magnetic projection measurements of a large spin. Their square-root width concerns a spin component. The width here refers to the total spin of the two batches and must work on every sector.

For two equal symmetric qubit blocks, the parity of the total spin determines exchange symmetry up to a known sign. The [one-pair Werner bound](https://github.com/GoGoKo699/Werner-Parity-Readout/blob/main/science/memory.md) therefore gives a direct check on the qubit lower bound at zero tolerance. The [entanglement-assisted SWAP test](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test) and [SWAP measurement with feedback](https://github.com/GoGoKo699/SWAP-Measurement-Feedback) price shared entanglement and reverse communication for this binary observable. Once adjacent labels can share an answer, their exchange signs can disagree.

For a coarse one-particle-at-a-time readout, the local reconstruction rule goes back to tight rank-one measurements ([Scott, Eq. 56](https://arxiv.org/abs/quant-ph/0604049v6)). [Huang, Kueng and Preskill](https://arxiv.org/abs/2002.08953v2) develop classical shadows, including local random measurements. The additional step here is to control the row error on a single joint input, where different sites can be correlated.

[Scientific account](../science/README.md) · [Bibliography](references.bib) · [Project overview](../README.md)

## The cost of returning an early batch

[Watrous](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), Proposition 3.31, gives the Kraus trace formula. We square his mapping fidelity to obtain the purification pass probability. [Gentle Spectrum Estimation](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/ce49bab64aa1bf77bfa7b6c5252c0b7e018efa59/science/frontier.md) identifies the collective optimum by a weighted convolution. Its [causal construction](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/main/science/return.md) couples one pointer to both Schur rows. Our [memory result](../science/return.md) uses the earlier rank restriction on each outcome, now applied to a returned channel. The joint purification test keeps track of coherence that a list of plausible labels need never preserve.

## A consumed stream near the maximally mixed state

[Acharya and Guţă](https://arxiv.org/abs/1708.04941v2) use qubit spin probabilities in minimax estimation. Here the spin distribution is itself the target. The [one-qubit counter](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/b0a292cd24058df430b4ef3a3bae06f05540553b/science/sampler.md) simulates an ordered count away from equal eigenvalues. The [spin construction](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md) transfers that guarantee and treats the center separately.

[Gao, Li, Marvian and Rouzé](https://arxiv.org/abs/2302.02341) study sufficiency for quantum information metrics, including why SLD information alone need not characterize recoverability. [Tomography under limited entanglement](https://arxiv.org/abs/2609.05718) allows adaptive block measurements with no surviving quantum memory between blocks. Our [loss proof](../science/information.md) allows the input to every block to include a parameter-dependent memory. A finite family of weighted scores removes small-eigenvalue couplings before the rank argument. The [translated-ball argument](../science/iid.md) then connects a single radial decision to the information of the prefix. Neither a tomography risk bound nor the earlier arbitrary-input label converse would by itself imply this decision gap.
