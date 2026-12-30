# Schur sampling memory

**How much quantum memory does a detector need to measure total spin if the particles arrive in two batches?**

For $`n`$ qubits split as evenly as possible, allowing a spin error of $`w`$ reduces the required number of coherent levels from order $`n`$ to order $`n/(w+1)^2`$, down to a minimum of one. A sufficiently large multiple of $`\sqrt n`$ in allowed error makes a classical record alone sufficient, even if the particles arrive one by one.

The input may be entangled across the arrivals. The detector may keep unlimited classical information. Only the quantum dimension surviving the gap is charged. There is no auxiliary shared entanglement. Both batches can be processed collectively.

## Consuming a stream of identical qubits

For identical independent qubits received one at a time, how much memory suffices to sample the **whole total-spin law** with vanishing total variation error, uniformly over spectra and axes? The quantum dimension must tend to infinity. **Any rate of divergence suffices.**

The [binary test](science/iid.md) distinguishes the maximally mixed state from Bloch length $`2/\sqrt n`$ along one common hidden uniform axis. With equal priors the collective success tends to 0.71942248. Every fixed quantum dimension has a strict asymptotic gap, even with unlimited classical feedback. The [information bound](science/information.md) explains why four fresh qubits already expose a loss when one qubit persists.

[One-Qubit Spectrum Sampling](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md) supplies the sampler. It combines classical descriptions of measured spin states near equal eigenvalues with a one-qubit count sampler farther away. This result consumes the copies. The next experiment tests their return.

## Returning a sample changes the memory question

Suppose instead that the input consists of identical qubits and the first batch must be returned before the second arrives. The task is to estimate the spectrum while preserving the joint purification. [Gentle Spectrum Estimation](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/main/science/return.md) gives the collective fidelity and shows how one pointer can interact with both batches on time.

The [finite-memory theorem](science/return.md) shows that **no fixed number of coherent levels reaches that optimum**. Arbitrarily slow growth suffices. At scaled risk $`33/32+o(1)`$, a [ten-level detector](science/pointer.md) preserves fidelity above 0.197283, while every classical record alone gives at most 0.145762 in the limit. Recording which level was used leaves the same estimate and reduces this detector’s fidelity below 0.039.

## The label-only result for qudits

Weak Schur sampling returns the symmetry label of the full state, a partition of $`n`$ into at most $`d`$ rows. For fixed local dimension $`d`$, define $`p=d(d-1)/2`$. The optimal two-batch dimension for additive error at most $`w`$ in **every row** with probability at least two thirds is

```math
D_*=\Theta_d\!\left(\max\!\left\{1,\frac{n}{(w+1)^2}\right\}^{p}\right).
```

For a general input the guarantee couples the reported distribution to the ideal one. For a definite symmetry sector it means recovering that label within tolerance. The output is classical. No quantum state needs to be returned.

| Arrival pattern | Resolution | What is established |
| --- | --- | --- |
| Two balanced batches or any fixed number of equal batches | Any integer $`w\ge0`$ | Matching dimension bounds, with constants allowed to depend on the batch count |
| One site at a time | Exact label, constant failure | $`\Theta_d(n^p)`$ levels |
| One site at a time | Exact law, zero error | Largest irrep dimension after $`n-1`$ sites, exactly $`n`$ levels for qubits |
| One site at a time | Classical memory alone | Necessary and sufficient tolerance of order $`\sqrt n`$ |

**For arbitrary joint inputs, the remaining gap** is the cost of a site-by-site stream at growing intermediate tolerance. The two-batch lower bound still applies. The upper bound for one compression does not establish that repeating it is safe.

## How the detector works

The first batch is reduced to its symmetry label and an internal quantum register. A measurement selects a frame and smoothly downweights levels far from its highest weight. Only the surviving subspace must cross the gap. The second batch is then coupled to the decoded register. A bound on the filter's commutators limits the displacement of the reported rows.

The converse lets a decoder give a list of plausible labels. Even with arbitrary classical records, a small quantum register cannot support a short enough list on the test ensemble. At coarse resolution a simpler detector sums local measurement results into a classical matrix and reads its eigenvalues.

## Reading paths

- Start with the [worked spin-one example](science/README.md) or the [precise theorem](science/model.md).
- Follow the [representation facts](science/representations.md) to the [filter](science/filter.md), [list converse](science/converse.md), [streaming results](science/streaming.md) and [finite circuits](science/implementation.md).
- Learn from [Watrous on symmetry and fidelity, with Harrow on the Schur transform](learning/HARROW_BRIDGE.md) and the [30 milestones](learning/MILESTONES.md).
- Compare [prior results](references/RELATED_WORK.md) and the [bibliography](references/references.bib). The [retrieval guide](llms.txt) maps specific questions to their sources.

## Reproduce the small cases

From the repository root with Python 3.9 or later, run

```sh
python3 verification/check.py
python3 verification/check_pointer.py
python3 verification/check_iid.py
python3 verification/check_information.py
```

The [verification guide](verification/README.md) explains the exact rational tests and their limits.

## Detecting a burst with fixed quantum memory

For ρ = diag(0.8,0.2) and σ = (I+0.4X)/2, false alarm at most exp(−mD(σ‖ρ)−m^(1/3)) forces acceptance of σ to decay exponentially at every fixed quantum memory dimension. A retained qubit already loses information over four arrivals.

The symmetric subspace reveals what an instrument with a small quantum output loses, even when its classical labels are unrestricted. See also [Quantum-Transient-Detection](https://github.com/GoGoKo699/Quantum-Transient-Detection). The rare-event test fixes the divergence per arrival needed to accept a burst with appreciable probability.

[Result and argument](science/fixed-memory-bursts.md)

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
