# What must cross the gap?

Suppose a detector receives four qubits today and four tomorrow. If each batch is internally symmetric, each carries spin two. Their joint spin can be any integer from zero to four. Learning both local spins leaves the question unanswered. A receiver that preserves the first spin exactly can wait and add the second. How much can it forget if the final reading may be off by one?

## The experiment

There are $`n\ge 2`$ distinguishable systems with local Hilbert space $`\mathbb C^d`$, with $`d\ge 2`$ fixed. The state is arbitrary. The first $`k=\lfloor n/2\rfloor`$ arrive together, followed by $`m=n-k`$. The first instrument may retain an unrestricted classical record and a quantum register of dimension at most $`D`$ on **every** branch. The second measurement may depend on the record. There is no other quantum link, shared entanglement or feedback. Processing within each batch is unrestricted.

The target of weak Schur sampling is the classical label of the collective unitary representation. For $`s`$ systems the Schur decomposition is

```math
(\mathbb C^d)^{\otimes s}
=\bigoplus_{\lambda\vdash s} V_\lambda\otimes M_\lambda .
```

Throughout, partitions have at most $`d`$ rows, padded with zeros. Collective rotations act on $`V_\lambda`$ and permutations on $`M_\lambda`$. Write $`d_\lambda=\dim V_\lambda`$. The ideal probability for a total label $`\nu`$ is $`\mathrm{Tr}(\rho P_\nu)`$, with $`P_\nu`$ the projector onto the full summand at $`s=n`$. In particular the answer does not include a multiplicity index or the corresponding quantum state.

For integer $`w\ge 0`$ the receiver returns a partition $`Y`$ of $`n`$. For every input the ideal and actual output distributions must admit a joint distribution satisfying

```math
\Pr\{\|Y-\nu\|_\infty\le w\}\ge 2/3 .
```

A coupling compares two distributions. It requires no second measurement of the physical input. On a state supported in a single sector the test is simply whether the estimate is near that sector. At zero tolerance the criterion is total variation error at most one third. For positive tolerance it permits moving a point mass one row step even if that move changes the law by unit total variation.

## Memory theorem

Put $`p=d(d-1)/2`$ and $`r=d-1`$. The minimum dimension satisfies

```math
D_*(n,d,w)=\Theta_d\!\left(
  \max\!\left\{1,\frac{n}{(w+1)^2}\right\}^{p}
\right).
```

Constants are uniform over $`n,w`$. The lower bound needs only success on every input in each individual sector. The construction satisfies the stronger all-input formulation. The order is unchanged for any fixed success strictly between zero and one, with constants depending also on that success. A memory of dimension $`D`$ costs $`\lceil\log_2 D\rceil`$ qubits. Dimension one means no quantum memory.

| Local system | Label | Dimension at bounded tolerance | Dimension at $`w=\lfloor n^{1/4}\rfloor`$ |
| --- | --- | --- | --- |
| Qubit | $`j=(\nu_1-\nu_2)/2`$ | $`\Theta(n)`$ | $`\Theta(\sqrt n)`$ |
| Qutrit | Three rows of fixed sum | $`\Theta(n^3)`$ | $`\Theta(n^{3/2})`$ |

The qubit distance is exactly the change in total spin in units of $`\hbar`$. A tolerance of order $`\sqrt n`$ gives bounded dimension. Zero qubits suffice at a sufficiently large constant times this scale. The order law alone does not identify the smallest such constant.

## Proof map

The [filter](filter.md) keeps a small neighborhood of the highest weight in a randomly oriented frame. Its smooth edge limits the motion of the final rows. The [converse](converse.md) gives an arbitrary decoder a list of acceptable labels and prices the size of that list. Both use the [representation facts](representations.md). The [streaming results](streaming.md) separate the consequences for a detector receiving one particle at a time from the full two-batch theorem.

[Scientific contents](README.md) · [Project overview](../README.md)
