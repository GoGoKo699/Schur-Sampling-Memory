# Why fixed memory loses information at the mixed state

Take independent qubits with the same Bloch vector $`u`$, in state $`(I+u\cdot\sigma)/2`$. Evaluate information about the **three coordinates** of $`u`$ at $`u=0`$. Each qubit supplies one unit per coordinate. The axis is unknown and the derivative of an axis average would vanish here.

**Prefix bound.** After $`k`$ arrivals let $`J_k`$ be the trace of the symmetric logarithmic derivative (SLD) Fisher information matrix of the entire classical record and remaining quantum register. For every fixed register dimension $`D\ge1`$ there exists $`\delta_D\gt0`$ such that

```math
J_k\le 3k-\delta_D\lfloor k/b\rfloor,
\qquad b=D^2 .
```

This includes arbitrary classical feedback. It holds even if each successive block of $`b`$ fresh qubits can be processed collectively. A single qubit of memory means $`D=2`$ and blocks of four. The [testing argument](iid.md) explains why this local bound rules out matching a particular binary decision. A deficit in Fisher information alone would leave that step open.

The idea is to look at the fully symmetric subspace of a fresh block. It has $`D^2+1`$ levels. An information-preserving branch would have to act isotropically on all of them, yet the two memory indices can supply at most $`D^2`$ independent vectors. To rule out **arbitrarily small** losses we must also control memory eigenvalues approaching zero.

## Scores and the exact loss

For a state $`R`$, derivative $`A`$ in one coordinate and $`0\lt t\lt1`$, define

```math
\begin{aligned}
A&=(1-t)X_t R+t R X_t,\\
F_t(R,A)&=\mathrm{Tr}(X_t^\dagger A).
\end{aligned}
```

These formulas also apply to subnormalized states. In an eigenbasis with eigenvalues $`p_i`$, divide $`A_{ij}`$ by $`(1-t)p_j+t p_i`$, setting a doubly null entry to zero. All derivatives here live on the support. Indeed each branch is a fixed positive map applied to input states bounded above and below by positive multiples of the null input in a neighborhood of zero. The same bounds pass to the output. At fixed prefix length each derivative is bounded above and below by fixed multiples of the null state in matrix order, so these information integrals are finite. In fact $`|A_{ij}|\le C\sqrt{p_i p_j}`$ follows by conjugating with the inverse square root on the support. Extend registers by zeros to dimension $`D`$ as needed.

At $`t=1/2`$ the score is Hermitian and gives the SLD information. For every $`t`$, the information is real and at least the SLD value. Pair the entries $`ij,ji`$ and use convexity of the reciprocal. At a maximally mixed input all scores coincide.

Write $`K`$ for a Kraus operator of an instrument, with $`\int K^\dagger K\,d\mu=I`$. Retain its label. Set $`R_K=KRK^\dagger`$, $`A_K=KAK^\dagger`$ and denote the corresponding output score by $`Y_t`$. With $`\|\cdot\|_2`$ the Hilbert–Schmidt norm define

```math
\begin{aligned}
U&=(KX_t-Y_tK)\sqrt R,\\
V&=\sqrt R(X_tK^\dagger-K^\dagger Y_t),\\
L_t(K)&=(1-t)\|U\|_2^2+t\|V\|_2^2.
\end{aligned}
```

Then

```math
F_t(R,A)-\int F_t(R_K,A_K)\,d\mu
=\int L_t(K)\,d\mu .
```

Expand both squares. Completeness gives the input term. The terms quadratic in the output score give the output information. The cross terms subtract twice that amount by the defining equation for $`X_t`$. This calculation keeps the derivative of each outcome probability.

For a classical record, integrate the information of its subnormalized states. Writing one such state as $`wR`$ with $`\mathrm{Tr}R=1`$ adds the scalar $`\dot w/w`$ to the conditional score on its support. The information becomes $`\dot w^2/w+wF_t(R,\dot R)`$ since $`\mathrm{Tr}\dot R=0`$. Thus the block loss conditional on a history gets multiplied by its null probability. A zero-weight history contributes zero.

A block includes the full intervening adaptive instrument. Keep extra Kraus labels for analysis and let later operations ignore them. For continuous outcomes use the trace of the instrument's Choi measure as dominating measure. Columns of the positive square root of its density give measurable Kraus operators, reshaped as matrices. Equivalently one can form these densities jointly with the preceding null history measure and use completeness almost everywhere. The input dimension is finite at each block. Normalize nonzero operators to $`\|K\|_2=1`$ by absorbing their squared norms into the measure. These changes preserve the original protocol when extra labels are forgotten. Forgetting cannot increase SLD information, since for each derivative its variational formula is

```math
F_{1/2}(R,A)=\sup_{H=H^\dagger}
\mathrm{Tr}(2HA-H^2R).
```

This follows by completing a square. A common choice of $`H`$ after forgetting is allowed before forgetting as well.

## One block must pay a positive loss

Average the information over the following fixed list and sum over all three coordinates. Take $`s=2D^2+1`$ distinct $`t_1,\ldots,t_s`$ in $`(0,1/2)`$, each paired with $`1-t_j`$. Use equal weights throughout. Each new qubit adds three units to this average before the instrument. Indeed the input score in direction $`a\in\{x,y,z\}`$ on memory and fresh block is, on the occupied subspace,

```math
M_{t,a}\otimes I+I\otimes S_a,
\qquad S_a=\sum_{i=1}^b \sigma_a^{(i)} ,
```

where $`M_{t,a}`$ is the score of the conditional memory. The fresh part is traceless with normalized second moment $`b`$. We may use the displayed extension on the memory kernel because it preserves the support and does not affect the weighted losses.

Suppose the average block loss could tend to zero along a sequence of conditional memories and instruments. Call the incoming memory state $`P`$ and put $`m=2^b`$. The block input at zero is $`R=P\otimes I/m`$. Let $`\Pi`$ be the fully symmetric projection of rank $`d=b+1`$. Each branch has

```math
w_K=\mathrm{Tr}\big[K(P\otimes\Pi)K^\dagger\big]
\in[0,1].
```

By completeness $`\int w_K\,d\mu=d`$ and $`\int d\mu=Dm`$. The set $`w_K\ge d/(2Dm)`$ has measure at least $`d/2`$. Select a branch there with loss tending to zero. Every coordinate and every listed score then has vanishing residual on that branch.

Diagonalize the incoming state $`P`$ and normalized outgoing state $`Q=R_K/\mathrm{Tr}R_K`$ separately. Pass to a subsequence on which both spectra and the entries of $`K`$ in these bases converge. Let $`E,G`$ be the coordinate projections onto eigenvalues with **positive limits** for the input and output memory, respectively. Write

```math
B=G K(E\otimes\Pi)
```

as a map from the retained input coordinates and symmetric block to the retained output coordinates. Its limit is nonzero. Incoming columns outside $`E`$ have vanishing weight in $`w_K`$. Outgoing rows outside $`G`$ contribute at most $`m\,\mathrm{Tr}[(I-G)R_K]`$, which tends to zero.

## Removing the couplings to vanishing eigenvalues

The first square in the loss gives

```math
G(KX_t-Y_tK)(E\otimes\Pi)\longrightarrow0
```

for each listed score. On the input columns used here $`\sqrt R`$ has a uniformly bounded inverse. But $`KX_t`$ and $`Y_tK`$ still involve intermediate indices outside $`E,G`$. Their scores may diverge. Simply deleting those indices at this point would not follow from convergence of the states.

For either memory spectrum and any pair with positive sum put

```math
x=\left(\frac{p_i-p_j}{p_i+p_j}\right)^2,
\qquad z_l=(1-2t_l)^2 .
```

The average of scores at $`t_l,1-t_l`$ is Hermitian. Entrywise it multiplies the SLD by $`1/(1-z_l x)`$, by the two scalar denominators above. The rule is unchanged by normalizing the output spectrum while retaining the probability derivative in the output score.

List the values $`x_c`$ for all pairs crossing from $`E`$ to its complement in the input memory or from $`G`$ to its complement in the output memory. There are at most $`2D^2`$ and all tend to one. For each sufficiently late member of the sequence form

```math
f(x)=\frac{\prod_c(1-x/x_c)}
              {\prod_{l=1}^s(1-z_l x)}
=\sum_{l=1}^s\frac{a_l}{1-z_l x}.
```

The partial fractions exist because the numerator has lower degree and the poles are distinct. The real coefficients stay bounded. Multiplying by $`1-z_l x`$ and evaluating at $`1/z_l`$ leaves a bounded numerator divided by a fixed nonzero number. Also $`\sum_l a_l=f(0)=1`$. Repeated crossing values cause no problem.

Take that same linear combination of the paired residual equations. The coefficients can have either sign because the residuals already tend to zero separately. Every crossing term cancels **exactly** and the fresh score survives unchanged. Restrict $`S_a`$ to the symmetric subspace, which it preserves. For Hermitian matrices $`H_a,T_a`$ on the two retained memory spaces we obtain

```math
B(H_a\otimes I+I\otimes S_a)-T_a B
\longrightarrow 0 .
```

No bound on the norms of these two matrices is needed.

## The rank contradiction

Multiply on the left by $`B^\dagger`$ and subtract the adjoint. Since $`B`$ is bounded, this gives

```math
[B^\dagger B,H_a\otimes I+I\otimes S_a]
\longrightarrow0 .
```

Trace out the incoming memory. Its commutator term vanishes identically by cyclicity on that factor. Therefore $`C=\mathrm{Tr}_{E}(B^\dagger B)`$ has a nonzero positive limit commuting with all three spin generators. On the symmetric subspace this forces a scalar. The eigenvalues of $`S_z`$ are distinct there and the raising operator joins all adjacent weights.

But $`C`$ is the sum of at most $`D^2`$ rank-one matrices, one per input and output memory index. Its limit has rank at most $`D^2`$, whereas a nonzero scalar on this subspace has rank $`D^2+1`$. This contradiction proves a uniform positive lower bound $`\delta_D`$ on the averaged loss of a complete block, including over arbitrarily ill-conditioned conditional memories.

The initial record and memory are independent of the source. Add the losses along the stream, using only nonnegativity on the last incomplete block. The averaged information dominates the SLD trace, proving the prefix bound. The proof gives no numerical value of $`\delta_D`$ and does not keep it uniform as $`D`$ grows.

[Testing and sampling](iid.md) · [Finite checks](../verification/check_information.py) · [Scientific contents](README.md)
