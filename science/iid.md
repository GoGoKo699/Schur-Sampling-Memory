# A single total-spin decision defeats fixed memory

[Overview](../README.md) · [Information bound](information.md) · [Construction](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md) · [Numerical checks](../verification/check_iid.py)

A detector gets identical independent qubits, one at a time. It consumes them and can keep any classical history, use feedback and perform arbitrary local instruments. Across each arrival boundary at most $`D`$ quantum levels survive, including any retained ancilla. There is no additional quantum link. The initial memory is independent of the input. The target is the **distribution** of the spin $`j`$ of all the qubits, with no demand to return a state.

## The test and the sampling threshold

Fix $`0\le a\lt c`$. With equal prior probabilities the Bloch length is $`a/\sqrt n`$ or $`c/\sqrt n`$. Draw the axis uniformly **once for the whole stream**. Write $`P_{n,D}`$ for the supremum success of the streaming tests and $`P_{n,*}`$ for the unrestricted optimum. Then

```math
\limsup_n P_{n,D} \lt \lim_n P_{n,*}
\quad\text{for each fixed } D .
```

For $`(a,c)=(0,2)`$ the right side is **0.719422481406838…**. The proof establishes strictness without computing the best one-qubit success or a numerical gap.

The hidden-axis states commute with all rotations and permutations. By the [Schur decomposition](model.md) they are scalar on each full spin sector. Thus reading $`j`$ and choosing the likelier hypothesis attains the collective optimum at every size. A sampler with worst-case total variation error $`\epsilon_n`$ would change the success by at most $`\epsilon_n`$ after averaging and applying that decision. The gap forces a **positive liminf** of the best uniform error for fixed memory. It applies along every bounded-memory subsequence.

Together with the [growing-memory sampler](https://github.com/GoGoKo699/One-Qubit-Spectrum-Sampling/blob/main/science/schur.md) this proves that $`D_n\to\infty`$ is necessary and sufficient over all spectra and axes. For one qubit and the interval of lengths $`[g_n,1]`$, the criterion is $`\sqrt n\,g_n\to\infty`$. Indeed, whenever the scaled lower endpoint stays bounded on a subsequence, take both local radii above that bound. The construction handles the other direction by simulating a count. Matching one test in isolation would give no such construction.

## A classical representation of the product states

Write $`\rho_v=(I+v\cdot\sigma)/2`$ and consider $`l`$ inputs. Set $`m=2j`$, $`k=(l-m)/2`$. Under the maximally mixed reference the law of $`m`$ is

```math
q_l(m)=2^{-l}\binom{l}{k}\frac{(m+1)^2}{l-k+1}.
```

Indeed the multiplicity is the difference of consecutive weight counts $`\binom{l}{k}-\binom{l}{k-1}`$. The admissible $`m`$ range from $`l\bmod 2`$ to $`l`$ in steps of two. Independently draw a uniform unit vector $`u`$. Prepare the pure spin coherent state $`|u\rangle^{\otimes m}`$ on the symmetric spin representation and the maximally mixed multiplicity register. Here $`|u\rangle`$ has Bloch vector $`u`$. These states average to the reference.

For $`|v|\lt 1`$ the **same** preparation gives $`\rho_v^{\otimes l}`$ if we multiply the reference probabilities by

```math
W_l(v;m,u)=
\frac{(1-|v|^2)^{(l+m)/2+1}}
     {(1-v\cdot u)^{m+2}} .
```

To see this, put $`A=I+v\cdot\sigma`$. On spin $`m/2`$ the product $`A^{\otimes l}`$ acts by $`(\det A)^k A^{\otimes m}`$ on the symmetric representation, with identity on multiplicities. The determinant powers come from the two-box columns, each carrying the antisymmetric representation. For a complex Gaussian two-vector with covariance $`A`$, the radial integral of its unnormalized $`m`$-copy projector gives

```math
\int\frac{(|u\rangle\langle u|)^{\otimes m}}
{\langle u|A^{-1}|u\rangle^{m+2}}\,du
=\frac{\det A}{m+1} A^{\otimes m}\big|_{\mathrm{sym}}.
```

Here $`du`$ is uniform probability. In radial coordinates the integral over the length is proportional to $`\int_0^\infty r^{2m+3}e^{-r^2\langle u|A^{-1}|u\rangle}\,dr`$. Equivalently apply $`\sqrt A`$ to a standard Gaussian and fix the constant at $`A=I`$ by taking the trace. Substituting $`A^{-1}=(I-v\cdot\sigma)/(1-|v|^2)`$ gives the formula including for $`m=0`$. This is a positive ensemble representation. The receiver never gets its latent variables.

## Radial likelihoods and the benchmark

Let $`l/n\to\lambda\gt0`$ and define $`X_n=(m+2)u/\sqrt n`$. Under the reference this converges to $`X\sim N(0,\lambda I_3)`$. Indeed Stirling's formula in $`q_l`$ gives the limiting density for $`m/\sqrt l`$ on the grid of mesh $`2/\sqrt l`$,

```math
f_0(r)=\sqrt{2/\pi}\,r^2e^{-r^2/2},\qquad r\ge0 .
```

The approximation is uniform on compact subintervals of positive radii. This density has mass one, so no probability escapes. Also $`\mathbb E[m(m+2)]=3l`$ by tracing the squared total Pauli vector. Hence $`\mathbb E|X_n|^2\to 3\lambda`$. Couple the radii by their increasing quantiles, using the same direction. Then $`X_n\to X`$ almost surely and in mean square by convergence of second moments.

For fixed $`h`$ and unit $`w`$, Taylor expansion gives

```math
\log W_l(hw/\sqrt n;m,u)
=h w\cdot X_n-\lambda h^2/2+o(1)
```

almost surely, uniformly in $`w`$, since $`m=O(\sqrt n)`$ on each convergent path. For the full sample average over $`w`$. The limiting likelihood relative to the reference is

```math
L_h(r)=e^{-h^2/2}\frac{\sinh(hr)}{hr}
```

with the continuous value at zero argument. The finite averaged weight depends only on $`m`$ and is exactly the spin likelihood. Convergence is in $`L^1`$ because the weights are nonnegative with mean one and the limit is a mixture of Gaussian likelihoods of mean one. Equivalently integrate the minimum of each weight and its limit.

The ratio $`L_c/L_a`$ increases strictly from below one to infinity. Differentiate its logarithm and use strict increase of $`x\coth x`$ for $`x\gt0`$, with value one at zero. Write $`R`$ for the unique crossing and $`F_h`$ for the CDF of density $`f_0 L_h`$. The optimal limiting decision reports the smaller radius inside the ball. The limiting success equals

```math
P_*=\tfrac12[1+F_a(R)-F_c(R)] .
```

For zero against two, $`\sinh(2R)=2Re^2`$ at the positive root $`R=2.05291275559926\ldots`$. The two CDFs there are 0.76078093549 and 0.32193597268. Redrawing the axis on every site would instead average both hypotheses to the maximally mixed product, giving success one half.

## Why this one decision constrains all three directions

Split at $`l=\lfloor n/2\rfloor`$. Under the reference couple the two independent ensemble labels to independent $`X,Y\sim N(0,I_3/2)`$ as above, obtaining $`X_n,Y_n`$. Under either hypothesis multiply the two weights **before** averaging over their common axis. Their averaged product $`L_{n,h}`$ converges in $`L^1`$ to $`L_h(|X+Y|)`$ by the same expansion and mean-one argument.

Let $`\tau_n(X)`$ be the joint state of the prefix record and register when fed the prepared prefix for $`X_n`$. For any fixed suffix label from $`Y=y`$, running the continuation on that prepared suffix induces an effect $`0\le M_n(y)\le I`$ on the prefix output, for the decision to report $`a`$. This just evaluates an existing test on a specified state. It does not allow the detector to choose the suffix. Traces against a classical–quantum state below include integration over the record.

Suppose a subsequence approached $`P_*`$. With $`d_n=\mathrm{Tr}[\tau_n(X)M_n(Y)]`$, its success is $`(1+\mathbb E[(L_{n,a}-L_{n,c})d_n])/2`$. Put

```math
B(x,y)=\mathbf{1}\{|x+y|\le R\}.
```

Replacing the weights by their limits costs $`o(1)`$. The shortfall from the optimal limit is now half the expectation of $`|L_a-L_c|\,|d_n-B(X,Y)|`$, at radius $`|X+Y|`$. The weight vanishes only on a null sphere. By first discarding weights below a fixed positive cutoff and then lowering it to zero, we get

```math
\mathbb E|d_n-B(X,Y)|\longrightarrow0 .
```

This is much stronger than recovering one fixed bit from the prefix. Different suffixes test membership in balls centered at every translate. The first moment of a translated ball recovers its center. With $`V=4\pi R^3/3`$,

```math
-\frac1V\int y_i B(x,y)\,d^3y=x_i .
```

For rigor truncate the integral to $`|y|\le T`$ and call it $`f_{i,T}(x)`$. Define the bounded Hermitian observable $`H_{n,i,T}`$ by the same truncated integral with $`M_n(y)`$ replacing $`B(x,y)`$. For each fixed $`T`$,

```math
\mathbb E_X\,\mathrm{Tr}\,\tau_n(X)
 (H_{n,i,T}-f_{i,T}(X)I)^2\longrightarrow0 .
```

Indeed $`(M-BI)^2\le M`$ for $`B=0`$ and $`(M-BI)^2\le I-M`$ for $`B=1`$. Cauchy–Schwarz for the integral in the state seminorm $`\|A\|_\tau^2=\mathrm{Tr}(\tau A^\dagger A)`$ bounds the error by a constant depending on $`T,R`$ times the mean decision error above. The Gaussian density of $`Y`$ has a positive lower bound on the truncation ball. Finally $`|f_{i,T}(X)|\le |X|+R`$ and $`f_{i,T}(X)\to X_i`$. Using mean-square convergence of $`X_n`$, the error with $`X_{n,i}`$ in place of $`f_{i,T}`$ tends to zero in the order limsup in $`n`$, then $`T\to\infty`$.

## The contradiction at the prefix

Differentiate the prepared prefix with respect to the local vector $`z=\sqrt n\,v`$ at zero **before** averaging any axis. The derivative of its weight is exactly $`X_{n,i}`$. Thus the prefix output has reference state $`\bar\tau_n=\mathbb E\tau_n(X)`$ and derivative $`A_i=\mathbb E[X_{n,i}\tau_n(X)]`$. The SLD information in coordinate $`i`$ is the supremum over Hermitian $`H`$ of

```math
\begin{aligned}
2\mathrm{Tr}(H A_i)-\mathrm{Tr}(H^2\bar\tau_n)
&=\mathbb E X_{n,i}^2\\
&\quad-\mathbb E\,\mathrm{Tr}\,\tau_n(X)
 (H-X_{n,i}I)^2 .
\end{aligned}
```

The translated observables force the sum of the three suprema to have liminf at least $`3/2`$. Each coordinate has its **own** observable. No joint measurability is assumed. But the [fixed-memory information bound](information.md) gives for that sum

```math
\frac{J_l}{n}\le
\frac{3l-\delta_D\lfloor l/D^2\rfloor}{n}
\longrightarrow \frac32-\frac{\delta_D}{2D^2}.
```

The factor $`1/n`$ converts the Bloch-vector derivatives to local coordinates. This contradiction excludes every sequence approaching the collective limit, including near-optimizers of the suprema. It already holds with unrestricted processing of the suffix. The deficit comes from repeated restrictions on the prefix. A single cut with a freely processed first batch would not justify the information bound.

[Scientific contents](README.md) · [Related results](../references/RELATED_WORK.md)
