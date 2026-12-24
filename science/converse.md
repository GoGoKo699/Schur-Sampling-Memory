# A memory lower bound for arbitrary decoders

Why should a small quantum register fail when the classical log can be arbitrarily long? Each log entry can specialize the decoder, but its quantum branch has small rank. We test that rank against an ensemble in which the second batch supplies many different representation spaces. The decoder is even allowed to answer with a list.

## The list theorem

Retain $`p=d(d-1)/2`$ and $`r=d-1`$. Suppose a list of at most $`K`$ total labels includes the correct one with probability at least $`s`$ on every state supported in any individual sector. Then

```math
D\ge c_d\,n^p\,s^{2d}/K^d .
```

An estimate to tolerance $`w`$ gives such a list of size at most $`(2w+1)^r`$, since the final row is determined by the others. Thus $`rd=2p`$ gives the [claimed lower bound](model.md) together with $`D\ge1`$. No covariance assumption on the instrument or its decoder is used.

## A test ensemble with a weighted suffix

Fix a prefix irrep $`V_\lambda`$ in one copy of the first $`k`$ sites. Take $`\lambda`$ equal to $`\lfloor k/p\rfloor`$ times the staircase $`(d-1,\ldots,0)`$ and add the leftover boxes to the first row. The [dimension formula](representations.md) gives $`L=d_\lambda=\Theta_d(n^p)`$, adjusting constants for small sizes.

Use the following auxiliary space for the remaining $`m`$ sites.

```math
W=\bigoplus_{\beta\vdash m} V_\beta\otimes\mathbb C^{d_\beta},
\qquad B_m=\dim W=\binom{m+d^2-1}{d^2-1}.
```

To see the identity, decompose the degree-$`m`$ symmetric power of $`\mathbb C^d\otimes\mathbb C^d`$ by applying Schur duality to each side. Simultaneous permutation invariance pairs two identical symmetric-group irreps once and different ones zero times, since they are self-dual. This gives $`\sum_\beta d_\beta^2`$.

The weights in $`W`$ need not be the physical multiplicities. The decoder can read $`\beta`$, discard the extra index and embed into one true copy of $`V_\beta`$ on the suffix. These steps preserve the total sector because the projectors are block diagonal in $`\beta`$ and identity on the copy index. Therefore any protocol with the stated physical guarantee succeeds on this test too.

On $`V_\lambda\otimes W`$ use the total projectors $`P_\nu`$ with subnormalized prior states $`P_\nu/(LB_m)`$. Their sum is maximally mixed. Zero projectors have no prior weight.

## Keeping the classical record free

Refine the early instrument to individual Kraus outcomes $`A_x`$. The decoder may ignore the refinement. Put $`X_x=(A_x^\dagger A_x)^{1/2}`$. Each has rank at most $`D`$ and $`\sum_x\mathrm{Tr}(X_x^2)=L`$. For continuous outcomes, take the trace measure of the finite-dimensional Choi measure, take its positive matrix density, and use its square-root columns as vectorized Kraus operators. Sums over the classical outcome then denote integrals.

Suppress identities on $`W`$. Set $`H_{x\nu}=A_xP_\nu A_x^\dagger`$ and $`S_x=\sum_\nu H_{x\nu}=(A_x A_x^\dagger)\otimes I_W`$. Let $`M_{x\nu}`$ be the decoder effect for including $`\nu`$. Each effect is a contraction and $`\sum_\nu M_{x\nu}\le K I`$. On the support of $`S_x`$ apply Hilbert–Schmidt Cauchy–Schwarz over all $`x,\nu`$ to

```math
S_x^{-1/4}H_{x\nu}S_x^{-1/4},
\qquad S_x^{1/4}M_{x\nu}S_x^{1/4}.
```

The inner products sum to at least $`sLB_m`$. The squared norms of the second family sum to at most $`KLB_m`$ because each term is at most $`\mathrm{Tr}(S_x M_{x\nu})`$. For the first family use $`A_x^\dagger S_x^{-1/2}A_x=X_x`$ with the suffix identity understood, by polar decomposition. The result is

```math
s^2\le\frac{K}{LB_m}\sum_{x,\nu} T_\nu(X_x),
\qquad
T_\nu(X)=\mathrm{Tr}\!\left[(P_\nu(X\otimes I)P_\nu)^2\right].
```

The list factor has a job. For two spin-one systems and tolerance one, always returning spin one succeeds perfectly. After discarding the first system, every normalized sector has the same second marginal. Two independent samples from the dimension prior $`(1,3,5)/9`$ agree within one with probability only $`71/81`$. Comparing the squared success directly with this nearby-guess probability would fail.

## Completing the character sum

Write $`U=U_\lambda`$, $`\chi_\nu`$ for a character and $`dg`$ for normalized Haar measure. We claim

```math
T_\nu(X)\le d_\nu^2\int |\chi_\nu(g)|^2
\,\mathrm{Tr}(XU(g)^\dagger XU(g))\,dg .
```

For this one $`\nu`$ extend $`W`$ by each missing irrep $`V_\beta`$ of $`V_\nu\otimes V_\lambda^*`$, giving it $`d_\beta`$ copies. Count a distinct type once in making this addition, regardless of its tensor-product multiplicity. These rational representations may have negative last row. They occur only in the calculation. Each contributes a nonnegative trace square, so the extension can only increase the left side.

Let $`R`$ denote the extended suffix action. Use the character projector

```math
P_\nu=d_\nu\int\overline{\chi_\nu(g)}\,
U(g)\otimes R(g)\,dg
```

in the trace, once adjointed at $`g`$ and once at $`h`$. The suffix gives the kernel $`\sum_\beta d_\beta\chi_\beta(g^{-1}h)`$. For fixed $`g`$ it integrates against

```math
f_g(h)=\overline{\chi_\nu(h)}\,
\mathrm{Tr}(XU(g)^\dagger XU(h)).
```

This is a linear combination of conjugate matrix coefficients of $`V_\nu\otimes V_\lambda^*`$. Matrix-coefficient orthogonality evaluates the integral at $`h=g`$. Indeed each character in the kernel expands as $`\sum_{ij}\overline{R_\beta(g)_{ij}}R_\beta(h)_{ij}`$ and the dimension cancels the orthogonality denominator. This proves the inequality with the indicated dual.

**A strict instance.** For four qubits take $`\lambda=(2,0)`$, $`\nu=(4,0)`$ and $`X=I_3`$. Only the three suffix copies of spin one contribute. The test trace is $`3\cdot5=15`$. The completed trace is $`5^2\cdot3=75`$. The added labels $`(4,-2)`$ and $`(3,-1)`$ contribute $`5(7+5)`$. Equality would miscount even this small instance.

## How rank limits the low modes

Conjugation on $`\mathrm{End}(V_\lambda)`$ splits into types $`\mu`$ with multiplicities $`m_{\lambda\mu}`$. The central function $`|\chi_\nu|^2`$ acts by scalar $`m_{\nu\mu}/d_\mu`$ on type $`\mu`$, by taking its character inner product. Thus the integral without the prefactor is

```math
\sum_\mu\frac{m_{\nu\mu}}{d_\mu}
\|\Pi_\mu X\|_{\mathrm{HS}}^2 .
```

For a Hilbert–Schmidt orthonormal basis $`T_i`$ of a whole type, the sum $`\sum_i T_i^\dagger T_i`$ is invariant. Its trace gives the scalar $`m_{\lambda\mu}d_\mu/L`$. Positivity of $`X`$ and weighted Cauchy–Schwarz give

```math
\begin{aligned}
\|\Pi_\mu X\|_{\mathrm{HS}}^2
&\le \mathrm{Tr}(X)\sum_i\mathrm{Tr}(X T_i^\dagger T_i)\\
&\le D\,\mathrm{Tr}(X^2)\,m_{\lambda\mu}d_\mu/L .
\end{aligned}
```

Split at $`t=1+\mu_1-\mu_d\le Q`$ with $`Q\ge1`$. The [zero-weight estimate](representations.md) gives $`m_{\alpha\mu}\le C_d t^{p-r}`$, using $`d_\mu\le C_d t^p`$. Since the entries sum to zero there are at most $`O_d(Q^r)`$ types below the cutoff. Summing the last inequality with the character weights bounds their contribution by

```math
C_d\,\mathrm{Tr}(X^2)(D/L)Q^{2p-r}.
```

Above the cutoff use $`m_{\nu\mu}/d_\mu\le C_d Q^{-r}`$ and orthogonality, costing at most $`C_d Q^{-r}\mathrm{Tr}(X^2)`$. If $`D\le L`$ choose $`Q=(L/D)^{1/(2p)}`$. The integral is bounded by $`C_d(D/L)^{1/d}\mathrm{Tr}(X^2)`$. For larger memory the list theorem already follows from $`D\ge L`$.

Finally sum over labels and records. The character prefactors sum to $`B_n`$ and $`B_n/B_m\le 2^{d^2-1}`$ for this cut. The record sum costs exactly $`L`$. We obtain $`s^2\le C_d K(D/L)^{1/d}`$, proving the list theorem. The argument bounds the information available even when the final decoder has no obligation to reconstruct the prefix.

[Scientific contents](README.md) · [Achievability](filter.md) · [Streaming implications](streaming.md)
