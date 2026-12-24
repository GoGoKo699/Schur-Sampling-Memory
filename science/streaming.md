# One particle at a time

A streaming detector must meet its memory budget after every arrival. Grouping its inputs into two batches can only help. The [list converse](converse.md) therefore applies without any change. Repeated compression needs a separate error analysis.

## The exact-label end

The standard [incremental Schur algorithm](../references/RELATED_WORK.md) couples the retained irrep to the next site via a Clebsch–Gordan transform. It records the new partition classically and keeps its unitary register. Measuring intermediate labels is allowed because their projectors commute with every later total-label projector. The discarded path is multiplicity information. Hence the ideal law is reproduced for arbitrary inputs and Weyl's formula bounds the largest dimension by $`O_d(n^p)`$. For bounded $`w`$ the matching lower bound holds even with constant failure.

There is an exact finite answer if the distribution must be reproduced with **zero** error. With only persistent registers charged it is

```math
D_{\mathrm{exact}}=\max_{\lambda\vdash n-1} d_\lambda .
```

This maximum never decreases with the number of sites, because adding one box to the first row never decreases a factor of the dimension formula. Thus the incremental algorithm fits. For necessity restrict the penultimate prefix to any one copy of $`V_\lambda`$. Refine a classical outcome there to one Kraus operator $`A`$. The total-label effects from that branch sum to $`A^\dagger A\otimes I_d`$. Each effect is supported on its designated total sector since the sum over all branches for that answer is the exact projector. For a continuous record, zero trace on each forbidden sector forces the same support almost everywhere. Thus $`A^\dagger A\otimes I_d`$ commutes with all the projectors and with their Casimir.

The two local Casimirs are scalar. The cross term is $`2\sum_{ij} E_{ij}\otimes |j\rangle\langle i|`$. Independence of the last-site matrix units forces $`A^\dagger A`$ to commute with every prefix generator, making it scalar on the irrep. A nonzero branch must have full rank there. Maximizing over the prefix proves necessity. For qubits the answer is exactly $`n`$ levels. This argument uses sharp effects and does not by itself imply a robust lower bound.

## The coarse end uses only a classical matrix

With no quantum memory at all, the following single-site receiver attains

```math
\Pr\{\|Y-\nu\|_\infty\gt w\}
\le \frac{4n(d^2+d-2)}{(w+1)^2}.
```

1. On each site measure the rank-one POVM with density $`d\,vv^\dagger`$ against the uniform probability measure on unit vectors. Add $`B(v)=(d+1)vv^\dagger-I`$ to a classical Hermitian accumulator $`Z`$ initially zero.
2. Sort the eigenvalues of $`Z`$ in decreasing order. Return a partition of $`n`$ with at most $`d`$ rows closest in maximum coordinate distance, breaking ties lexicographically. Negative eigenvalues of the accumulator are allowed.

The local inverse is familiar from [tight rank-one measurements](../references/RELATED_WORK.md). The sites can be entangled. The proof never treats their outcomes as independent samples from a common state.

The reported law is invariant under collective rotations and permutations. Each answer effect therefore acts as a scalar on each full Schur sector by Schur–Weyl duality. On a sector $`\nu`$ we may evaluate on a highest vector in any copy. The uniform second moment of $`vv^\dagger`$ is $`(I+F)/(d(d+1))`$ for the swap $`F`$, by symmetry and unit trace. Consequently the integral of $`B(v)_{ij}`$ against the local POVM is $`|j\rangle\langle i|`$. On this vector $`\mathbb E Z=\mathrm{diag}(\nu)`$, since the diagonal generators read the weight and the off-diagonal ones change it.

For two distinct sites the expected trace of the product of their increments equals the expectation of their swap, by applying the local identity on both sites. Each self term is exactly $`\mathrm{Tr}(B(v)^2)=d^2+d-1`$. Expanding the collective Casimir gives $`nd I+\sum_{a\ne b}F_{ab}`$ with ordered pairs. Combining these facts yields

```math
\begin{aligned}
\mathbb E\|Z-\mathrm{diag}(\nu)\|_{\mathrm{HS}}^2
&= n(d^2-1)+C(\nu)-\|\nu\|_2^2\\
&\le n(d^2+d-2).
\end{aligned}
```

The maximum displacement of the ordered eigenvalues is at most the operator norm of the difference, bounded by its Hilbert–Schmidt norm. Rounding to the closest partition costs at most a second copy of that error since $`\nu`$ was feasible. The probability bound follows by Markov's inequality and integrality. For arbitrary inputs use the sector probabilities as the first marginal and the scalar answer laws as the conditional distributions.

In particular, $`w+1\ge\sqrt{12n(d^2+d-2)}`$ suffices at success two thirds. Conversely $`D=1`$ requires $`w+1=\Omega_d(\sqrt n)`$ by the list theorem. The threshold **order** thus holds even for the full stream. A [finite implementation](implementation.md) uses counts and a common random frame.

## More than two batches

For a fixed number $`b\ge2`$ of equal batches with $`b`$ dividing $`n`$, the two-batch order still holds, with constants depending on $`b`$. Cut after $`\lfloor b/2\rfloor`$ batches. The prefix is still a constant fraction of the sites and the suffix is at least half, as required in the counting argument.

For the upper bound compress the accumulated prefix at each gap using the [filter](filter.md) with common width $`R`$. At each new arrival decode, add the fresh batch and repeat. For analysis lift a compression to the full input by leaving the suffix untouched. One can restore a fixed vector in a discarded permutation register. Subsequent prefix rotations and projectors act trivially there, and the lifted channel is covariant.

Compare the ideal final-label distributions of the states just before and just after one such channel. The one-gap proof gives a coupling of squared maximum displacement at most $`B_d n/R`$ in expectation for **each** comparison. Glue consecutive pairwise couplings by their common marginals. This is a classical comparison of laws, with no physical measurements inserted. The triangle inequality in mean square gives total root mean square at most $`(b-1)\sqrt{B_d n/R}`$. Taking $`R`$ at least $`3B_d n(b-1)^2/(w+1)^2`$ and at least one suffices.

The factor depending on the number of gaps prevents this argument from proving the full tradeoff in a site-by-site stream. For growing $`w`$ well below $`\sqrt n`$ the sharp full-stream dimension remains open here.

[Scientific contents](README.md) · [Finite implementation](implementation.md) · [Exact checks](../verification/README.md)
