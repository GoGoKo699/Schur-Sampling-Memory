# A smooth filter for the first batch

For a spin, keeping only the highest magnetic levels in one fixed frame would miss states pointing the other way. The frame itself must be a measurement outcome. Even then a sharp cutoff has a large commutator at its edge. The protocol uses a taper to control both problems.

## The instrument

Schur transform the first $`k`$ systems and measure the prefix partition $`\lambda`$. Keep the unitary register $`V_\lambda`$ of dimension $`L=d_\lambda`$ for the local calculation. The total projectors are integrals of collective rotations, so they commute with this prefix measurement and act trivially on its permutation multiplicity. The latter may be traced out, even on inputs entangled with the second batch.

For integer $`R\ge1`$ and weight $`a`$ set

```math
h(a)=\sum_i(d-i)(\lambda_i-a_i),
\qquad X|_{a}=\max\{0,1-h(a)/R\}\,I .
```

The [array rule](representations.md) identifies $`h`$ with the sum of the $`p`$ nonnegative deficits $`\lambda_i-x_i^{(s)}`$ below the top row. Consequently the support has dimension at most $`R^p`$. Write $`N(u)`$ for the number of basis vectors of height at most $`u`$.

For normalized Haar measure on $`U(d)`$ take Kraus density

```math
K_g=\sqrt{\frac{L}{\mathrm{Tr}(X^2)}}\,
U_\lambda(g)XU_\lambda(g)^\dagger .
```

The integral of $`K_g^\dagger K_g`$ is the identity by irreducibility and its trace. Record $`g`$ and $`\lambda`$ classically. Rotate back to encode the known support of the branch in at most $`R^p`$ levels. After the gap invert the encoding, restore the frame, and measure the exact total label with the second batch. Every branch is used. A [finite circuit realization](implementation.md) replaces the integral by an exactly matched weighted sum.

## Counting near the highest weight

Replace each free entry by the ceiling of its average with $`\lambda_i`$. Interlacing survives because both original and maximal arrays interlace and the same rounding is monotone. This halves every deficit with downward rounding. There are at most two preimages per entry, so

```math
N(2u)\le 2^p N(u),
\qquad \mathrm{Tr}(X^2)\ge N(R/2)/4.
```

These inequalities hold even when many top rows coincide. In particular $`N(R+d)\le A_d\,\mathrm{Tr}(X^2)`$ with $`A_d=4\cdot 2^{p\lceil\log_2(2+2d)\rceil}`$. Only the dependence on dimension matters below.

## From smoothness to row accuracy

On a weight vector, $`E_{ij}`$ changes height by $`i-j`$ or annihilates it. Hence the commutator costs at most $`d/R`$ times the generator norm on that vector, and it vanishes outside $`h\le R+d`$. At weight $`a`$ the sum of the squared off-diagonal generator norms on any unit vector equals

```math
C(\lambda)-\|a\|_2^2
\le 4kh+(d-1)k .
```

Indeed the partial sums of $`\lambda-a`$ are nonnegative with total $`h`$, so $`\|\lambda-a\|_1\le2h`$ by differencing. Every coordinate of either weight lies between zero and $`k`$. Use the gap sum in the [Casimir formula](representations.md) for the remaining term. Diagonal generators commute with the filter. It follows that

```math
\frac{\sum_{ij}\|[E_{ij},X]\|_{\mathrm{HS}}^2}
{\mathrm{Tr}(X^2)}
\le B_d\,\frac{k}{R},
\qquad B_d=d^2(5d+3)A_d .
```

To interpret the ratio, decompose $`X`$ into conjugation types $`X_\mu=\Pi_\mu X`$. The averaged channel is the sum of the channels obtained from these components with the original normalization. In the vectorized Kraus outer product the cross terms between inequivalent types vanish by Schur orthogonality. Equivalent copies are kept together. Within a type the integrated effect is scalar, again by irreducibility on $`V_\lambda`$. Its probability on any normalized joint input is

```math
q_\mu=\frac{\|X_\mu\|_{\mathrm{HS}}^2}{\mathrm{Tr}(X^2)} .
```

This decomposition is for analysis only. The hardware compresses the original low-rank filter. An individual component need not have small rank.

On a total-sector input $`\nu`$, type $`\mu`$ can move a row by at most $`\sqrt{C(\mu)}`$. The expected squared row error is therefore at most $`\sum_\mu q_\mu C(\mu)`$, precisely the ratio just bounded. For general inputs the induced label effects $`F_y`$ commute with collective rotations by covariance, hence with every $`P_\nu`$. The probabilities

```math
\pi(\nu,y)=\mathrm{Tr}(\rho P_\nu F_y P_\nu)
```

have both desired marginals. Conditioning on $`\nu`$ gives the same bound, including after averaging over the prefix label. This argument handles coherences between total sectors without making a physical measurement in advance.

An integer error exceeding $`w`$ costs at least $`(w+1)^2`$ in squared loss. Take

```math
R=\max\{1,\lceil 3B_d k/(w+1)^2\rceil\}.
```

Markov's inequality gives failure at most one third. One can always keep the smaller full irrep if the cutoff exceeds its height range. Replacing 3 by the reciprocal of any fixed allowed failure proves the other fixed-confidence upper bounds.

## Why a sharp edge loses the estimate

On the symmetric power of $`k`$ qubits the heights are $`0,\ldots,k`$. For real diagonal entries $`f_s`$ the ratio above equals

```math
\frac{2\sum_{s=0}^{k-1}(s+1)(k-s)(f_s-f_{s+1})^2}
{\sum_{s=0}^k f_s^2}.
```

This follows from the two spin ladders. The hard projector onto the first $`R\le k`$ levels gives $`2(k-R+1)`$. At $`k=2R`$ this grows with the spin, whereas the taper has bounded cost. On a singlet of two such spins the final mean of $`j(j+1)`$ is exactly half the ratio, by the identification of the second spin with the dual. The [exact checks](../verification/README.md) reconstruct the probability law directly by spectral projection. A large second moment alone would not rule out every possible tail guarantee for a different filter.

[Model](model.md) · [Finite implementation](implementation.md) · [Lower bound](converse.md)
