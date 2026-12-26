# How many coherent levels preserve the best spectrum estimate?

The first $`n=N/2`$ qubits have to go back to their owner before the second $`n`$ arrive. The detector may use joint operations within each batch, an unlimited classical record and at most $`D`$ coherent levels across the gap, without shared entanglement. Both batches are returned. In contrast to [label sampling](model.md), the input here is $`N`$ identical copies of a qubit with common unknown eigenbasis and larger eigenvalue $`p\in[0.6,0.8]`$.

At worst normalized risk $`N\mathbb E[(\hat p-p)^2/(p(1-p))]\le1+b+o(1)`$, write $`C_D(b)`$ for the best limiting worst joint purification pass probability after forgetting the records. Take the risk and fidelity worst cases separately. The reference is inaccessible. The [collective benchmark](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/ce49bab64aa1bf77bfa7b6c5252c0b7e018efa59/science/frontier.md) is $`C_\infty(b)`$. For every fixed $`b\gt 0`$, convergence to that benchmark is possible **exactly when the allowed dimension tends to infinity**. The fidelity upper bound below applies even to the upper limit at fixed $`D`$. The [finite pointer](pointer.md) proves sufficiency and gives a ten-level example.

The [classical bound and causal construction](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/main/science/return.md) use $`h(r)=2\arcsin\sqrt r`$ near the parameter interval. Smoothly extend it with bounded derivatives elsewhere. The first row $`k_i`$ in block $`i`$ supplies the coherent control $`X_i=\sqrt N h(k_i/n)/2`$. Centering at half of $`\Theta=\sqrt N h(p)`$ gives a variance of $`1/2`$ in the limit. Only the operations controlled by those rows remain after uncomputing the labels. A physical measurement of the first row would erase the very coherences tested here.

## Local coordinates

In the Gaussian experiment let $`x_i`$ be independent with laws $`N(\theta/2,1/2)`$. Write $`z=x_1+x_2`$ and $`u=x_1-x_2`$. Their laws are independent $`N(\theta,1)`$ and $`N(0,1)`$. These are coherent controls before readout. For a vector of branch amplitudes $`a`$, the purification score is $`\|\mathbb E a\|^2`$ because a diagonal Kraus trace is the average of its diagonal entries. Using a classical observation in place of a control would change that score.

## Admissible instruments

Choose a compactly supported unit vector function $`A\in L^2(\mathbb R;\mathbb C^D)`$, a measurable isometry $`W(t):\mathbb C^D\to\mathbb C^J`$ at each real $`t`$, finite $`J`$ and real offsets $`y_j`$. Unit norm for $`A`$ means $`\int\|A(t)\|^2dt=1`$. Write

```math
a_j(z,u)=\left[W((z-u)/2)A((z+u)/2)\right]_j .
```

Let $`P`$ be the projection onto constants in the second coordinate with its standard normal law $`\phi(u)du`$. Let $`T`$ denote convolution by the centered Gaussian of variance two in the first coordinate. Use the norm and inner product on $`dz\,\phi(u)du`$. Define

```math
B=\frac12\sum_j\|(z-y_j)a_j\|^2,\qquad
Q=\frac12\sum_j\langle a_j,(T\otimes P)a_j\rangle .
```

**Exact formula.** $`C_D(b)`$ is the supremum of the mean $`Q`$ over finite probability mixtures of such choices with mean $`B\le b`$. The formula retains the isometry constraint. Optimizing unrelated rank-bounded functions could enlarge the feasible set.

Record $`c`$ in the first round with vector amplitude density $`A(x_1-c)`$ in memory. In the second round apply $`W(x_2-c)`$ and read $`j`$, reporting $`Y=2c+y_j`$. Both rounds leave their controls available for uncomputation. At fixed $`c`$ translate both coordinates by $`-c`$. The parameter becomes $`\theta-2c`$. Integrating over $`c`$ gives half the integral over this translated parameter. The Gaussian identities

```math
\int \phi(z-t)(t-y)^2dt=1+(z-y)^2,\quad
\int \phi(z-t)\phi(z'-t)dt=(4\pi)^{-1/2}e^{-(z-z')^2/4}
```

give risk $`1+B`$ and fidelity $`Q`$, independently of $`\theta`$. The normalization $`\sum_j\|a_j\|^2=2`$ follows by first integrating in $`z`$. Hidden labels may share an offset.

For the physical detector use the two Schur controls above with independent uniform jitters of half-width $`1/2`$ in the counts, one random number per block shared across all its sectors. The jittered law is uniformly close in total variation to the Gaussian law with $`\theta=\Theta`$. This follows from the [jittered count approximation](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/ce49bab64aa1bf77bfa7b6c5252c0b7e018efa59/science/statistics.md), followed by the smooth monotone change of variables on every bounded standardized interval, whose rescaled derivative tends uniformly to one. Tails are negligible by uniform moments. Report the inverse transform of $`Y/\sqrt N`$ after clipping that argument to the image of a slightly larger interior interval. The amplitude as a vector in $`L^2(dc;\mathbb C^J)`$ has norm one pointwise. Ignoring the classical jitter averages squared norms, at least the squared norm after averaging amplitudes by Jensen. Total variation thus transfers the lower bound. The report satisfies $`|Y-\Theta|\le2|X_1-\Theta/2|+2M+\max_j|y_j|`$ for support in $`[-M,M]`$, giving uniform integrability and the same risk limit by Taylor expansion using $`h'(p)=1/\sqrt{p(1-p)}`$. Finite mixtures preserve both conclusions.

## Why this covers all causal instruments

### Finite reports and branches

Fix one basis. Clip reports to the allowed parameter range and round to mesh $`o(N^{-1/2})`$. This preserves the channel and changes the clipped risk by $`o(1)`$ by Cauchy–Schwarz. For each early Kraus operator $`L`$ from the first block to its return and memory, normalize $`\mathrm{Tr}(L^\dagger L)=1`$ and absorb the removed factor in a positive measure. Pair this operator with its entire late instrument, a tuple of positive Choi matrices obeying trace preservation in sum. These pairs form a compact set in finite dimensions. The tuple of $`L^\dagger L`$ and all composed Choi matrices is continuous. Its integral, after dividing by the first input dimension, lies in the compact convex hull. Carathéodory gives a finite representation preserving first-round completeness and the whole instrument. For a continuous early instrument take densities with respect to the trace of its Choi measure and refine using columns of its positive square root. Refine the late operations as well.

### Preserve the physical factorization

On each input basis word $`r`$, split the first output word by its bitwise difference from $`r`$, return $`r`$ unchanged and place the old output coefficient vector on the memory. Include the difference as an extra classical label. The second instrument ignores this extra label. On a second input word $`s`$ do the same with the late output, keeping each row acting on memory. Norm and inner-product completeness hold on each controlled word since this just reindexes the old output basis. Different words remain orthogonal on return. On the diagonal input, report probabilities are unchanged. The two zero-difference flags give exactly the original Kraus traces, and other branches add nonnegative fidelity. No decoder gets the first word.

### Types and Gaussian controls

Draw one random representative word uniformly per type on each side, independently, by classical tables chosen before the experiment. Use the representative's vector or row controlled on the type. This reproduces the report law on averaging. Jensen applied to the squared norm of the mean branch vector shows fidelity can only increase. Include table randomness in the early record. The resulting form is $`[W_t(x_2)A_t(x_1)]_j`$ with $`\sum_t\|A_t(x_1)\|^2=1`$ and $`W_t^\dagger W_t=I`$ pointwise. Fix interior $`p_0`$ and use $`p=p_0+\sqrt{p_0(1-p_0)}\theta/\sqrt N`$ on $`|\theta|\le L`$. Let $`K_i`$ count the more likely letter in block $`i`$. Use jittered counts $`x_i=(K_i+U_i-np_0)/\sqrt{Np_0(1-p_0)}`$ with independent $`U_i`$ uniform on $`[-1/2,1/2]`$. Extend the vector and isometry by the endpoint types beyond their cells. Clip the analogously scaled report to $`[-L,L]`$. At each fixed $`L`$, the Gaussian substitution costs $`o(1)`$ uniformly for the bounded loss and unit-norm amplitude vectors. The frozen risk metric changes by a factor tending uniformly to one. Discretization can be taken arbitrarily fine.

### Recover a covariant mixture

Restrict each $`A_t`$ to $`|x_1|\le L/2-\sqrt L`$ and call its new norm $`m_t`$. Normalize each nonzero vector and use probabilities $`m_t^2/(L-2\sqrt L)`$, retaining its own $`W_t`$ and offsets equal to the clipped reports. These weights sum to one. By the integrated identities, mixture fidelity and risk equal the respective trimmed integrals over all $`\theta`$, divided by $`2(L-2\sqrt L)`$. For $`|\theta|\le L-4\sqrt L`$ discarding the rest changes the mean vector norm by at most $`\Pr(|N(0,1/2)|\gt \sqrt L)`$. The dropped boundary fraction vanishes. Fidelity outside is nonnegative. For risk, trimming can only decrease the integral on $`[-L,L]`$. The remaining integral is bounded by

```math
\int_{|\theta|\gt L} (|\theta|+L)^2
\Pr\{|N(\theta/2,1/2)|\le L/2-\sqrt L\}\,d\theta=o(1).
```

Take the sample size to infinity first and then $`L`$ to infinity. An excess $`o(1)`$ above budget can be removed by mixing in a vanishing weight of one fixed choice with $`B\lt b`$. Such a choice uses a scalar $`A`$ concentrated near zero and a finite fine quantizer of $`x_2-c`$ as the offset, clipped far in the tails. In the $`B`$ integral $`x_1`$ is then near zero and $`x_2=x_1-u`$ has uniform Gaussian tails up to that bounded shift. Pad unused memory columns by orthogonal outputs. This proves the converse. A diagonal sequence of nearly best mixtures proves attainability in the limiting sense.

## Why finite memory falls strictly short

Translate $`z`$ by each report offset so that the cost is centered at zero. This translates both input coordinates by the same constant and preserves their separation rank. Each resulting amplitude $`a`$ is a sum of at most $`D`$ products of one function per input. Set $`w_s(z)=(s+z^2)^{-1/2}`$. The [spectral proof](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/ce49bab64aa1bf77bfa7b6c5252c0b7e018efa59/science/frontier.md) gives a contact value $`s\gt 0`$ with $`C_\infty(b)=k_s(s+b)`$, where $`k_s=\|w_s T w_s\|`$ is a simple isolated eigenvalue of this compact positive operator and $`u_s`$ its positive unit eigenvector. For every nonzero amplitude define $`v=\sqrt{s+z^2}\,a/\|\sqrt{s+z^2}\,a\|`$. The Rayleigh quotient is

```math
\frac{\langle a,(T\otimes P)a\rangle}{s\|a\|^2+\|za\|^2}
=\langle v,((w_s T w_s)\otimes P)v\rangle .
```

The supremum of this ratio over the rank-restricted amplitudes is strictly smaller than $`k_s`$. Otherwise compactness, positivity and simplicity force a maximizing sequence of $`v`$ to converge, up to phases, in norm to $`u_s(z)1(u)`$. Multiplication by $`w_s`$ then forces the normalized amplitudes to converge on every bounded rectangle of the original two coordinates in ordinary square norm to $`f(x_1+x_2)`$ with $`f=w_s u_s\ne0`$. The Gaussian weight is bounded below on those rectangles. Rank at most $`D`$ is closed there by the singular-value characterization for square-integrable kernels.

This would force $`D+1`$ distinct translates of $`f`$ to be linearly dependent. Indeed choose the shifts in a fixed interval outside the exceptional sets of sections for countably many expanding rectangles. Dependence on each bounded interval gives nested nonzero subspaces of coefficients in $`\mathbb C^{D+1}`$, hence a common dependence on the whole line. Fourier transformation makes a finite exponential polynomial vanish on the positive-measure support of $`\widehat f`$. It must vanish identically, impossible for distinct shifts and a nonzero coefficient vector.

Thus there exists $`\eta_D\gt 0`$ uniform in all branches, offsets and mixtures. Summation gives $`C_D(b)\le(k_s-\eta_D)(s+b)\lt C_\infty(b)`$. One cannot replace the complex amplitude by its modulus, which can increase rank. Nor would the nonexistence of a single exact optimizer alone have implied the strict gap.

[Finite pointer and convergence](pointer.md) · [Label-only model](model.md) · [Sources](../references/RELATED_WORK.md)
