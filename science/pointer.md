# A pointer with a finite number of coherent levels

Use $`X_i`$ and $`\Theta`$ from the [two-block model](return.md). Fix a mesh $`\delta\gt 0`$, nonnegative unit vector $`w=(w_0,\ldots,w_{D-1})`$ and real nonnegative even unit amplitude $`\psi`$ of finite second moment $`v`$. Keep the first row coherent. The early classical outcome $`c\in\mathbb R`$ has memory amplitude density

```math
\sum_{r=0}^{D-1} w_r\,\psi(c+\delta r-X_1)|r\rangle .
```

Integrating its squared norm over $`c`$ gives one. A fresh classical random variable $`U`$ uniform on $`[0,1)`$ supplies a common rounding offset for all sectors of block two. Conditional on $`X_2`$, implement the isometry $`|r\rangle\mapsto|r+\ell\rangle`$ with $`\ell=\mathrm{round}(X_2/\delta+U)`$. Use a sufficiently large, newly supplied local register. Leave no copy of $`r`$ or $`\ell`$. Undo the diagram computation at each stage and release that block. Measure only the final integer $`y`$ and report the inverse-transformed value of $`Y=c+\delta(y-U)`$.

The reported position has independent errors of density $`\psi^2`$ and uniform width $`\delta`$ added to the sum of the two controls. This follows by integrating $`c`$ at each $`r`$ and using the uniform rounding offset. Thus the limiting risk is $`1+v+\delta^2/12`$. The classical variables can be continuous under the stated model. At fixed sample size the [finite-outcome reduction](return.md) after clipping and fine rounding also gives a finite realization with the same memory and negligible change in risk.

For two independent copies of the latent controls put $`A=X_1-X_1'`$, $`B=X_2-X_2'`$. These tend to independent standard normals. The two shifts use the same $`U`$. With $`j=\ell-\ell'`$ a common final outcome requires $`r'=r+j`$. Integrating over the same first record $`c`$ gives overlap

```math
R_j C_\psi(A+\delta j),\quad R_j=\sum_r w_rw_{r+j},\qquad
C_\psi(t)=\int\psi(z)\psi(z+t)\,dz ,
```

where weights off their range vanish. Conditional on the second labels the probability of $`j`$ under the dither is $`(1-|B/\delta-j|)_+`$. The averaged integrand is bounded and continuous, so the normal limit applies uniformly. In terms of standard normal density $`\phi`$,

```math
F=\sum_j R_j P_j G(\delta j),\quad
P_j=\int_{-\delta}^{\delta}(1-|u|/\delta)\phi(\delta j+u)\,du,\quad
G(t)=\mathbb E_{A\sim N(0,1)} C_\psi(A+t).
```

Dephasing the memory before the shift removes every term except $`j=0`$ without changing the estimates. Thus comparing only the risk would miss the role of the quantum register.

## Ten levels

Take $`\delta=3/10`$, $`w=(3,4,5,6,6,6,6,5,4,3)/\sqrt{244}`$. Let $`\psi`$ be proportional to $`3g_{0.108}+g_{0.376}`$ where $`g_s`$ is the positive square root of a centered normal density of **standard deviation** $`s`$. Set $`c_i=(3,1)_i`$, $`s_i=(0.108,0.376)_i`$, $`b_{ik}=s_i^2+s_k^2`$. Normalize the four positive weights $`\alpha_{ik}\propto c_i c_k\sqrt{2s_i s_k/b_{ik}}`$ to sum to one. Gaussian integration gives

```math
v=\sum_{ik}\alpha_{ik}\frac{2s_i^2s_k^2}{b_{ik}},\qquad
G(t)=\sum_{ik}\alpha_{ik}
\frac{\sqrt{2b_{ik}}}{\sqrt{1+2b_{ik}}}\exp\!\left(-\frac{t^2}{2+4b_{ik}}\right).
```

Pair $`u`$ and $`-u`$ in $`P_j`$. Using $`\cosh(\delta ju)\ge1`$ and $`e^{-u^2/2}\ge1-u^2/2`$ gives $`P_j\ge\delta\phi(\delta j)(1-\delta^2/12)`$. Also $`P_0\le\delta\phi(0)`$. Rational square root bracketing, the bounds $`333/106\lt \pi\lt 355/113`$ and degree-23 lower Taylor polynomials for negative exponentials certify

```math
1+v+\delta^2/12\lt 1.031197\lt 33/32,\qquad
F\gt 0.197283\gt \pi/16,\qquad P_0G(0)\lt 0.039.
```

The [verification script](../verification/check_pointer.py) checks the bounds. A direct integration averaging the first wavefunction and the second shift before squaring gives $`F\simeq0.197875072`$. This witness places no lower bound on how many levels are needed to beat the classical ceiling.

## Approaching the collective frontier

For the [optimum pointer](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/ce49bab64aa1bf77bfa7b6c5252c0b7e018efa59/science/frontier.md) at budget $`b`$, shrink its coordinate by $`t=\sqrt{1-\delta^2/(12b)}`$ so that the rounding cost fits the budget. Take $`w_r=\sqrt{2/(D+1)}\sin(\pi(r+1)/(D+1))`$ and $`\delta=D^{-1/2}`$ for sufficiently large $`D`$. Then $`R_1=\cos(\pi/(D+1))`$ by the sine addition identity. The triangle inequality for integer translates of the zero-extended vector gives $`1-R_j\le j^2(1-R_1)`$. Under the dither $`\mathbb E j^2\le\delta^{-2}+1/4`$ since the conditional mean is $`B/\delta`$ and the rounding variance is at most $`1/4`$. Thus the loss from $`R_j`$ is $`O(1/D)`$.

The dither linearly interpolates $`G`$ between adjacent grid points. Because $`|C_\psi|\le1`$ and $`G=\phi*C_\psi`$, the second derivative is bounded by $`\|\phi''\|_1`$, giving interpolation error at most $`\delta^2\|\phi''\|_1/8`$. With no interpolation or taper loss, the dilated pointer gives the original autocorrelation averaged against $`N(0,2/t^2)`$. The density changes in integral norm by $`O_b(\delta^2)`$ from $`N(0,2)`$ by differentiating the Gaussian density in its variance near two. Together these prove

```math
0\lt C_\infty(b)-C_D(b)\le K_b/D\quad\text{for some finite }K_b.
```

This is an upper bound on the deficit after the large-sample limit. For any allowance $`D_N\to\infty`$, select successively larger fixed designs only once their uniform risk and fidelity errors are small and they fit all later allowances. Conversely a nondiverging sequence has a bounded subsequence, which has a strict gap. Unbounded spikes alone can suffice for an upper limit, whereas convergence requires divergence. No matching asymptotic lower rate is asserted.

[Memory theorem with return](return.md) · [Numerical checks](../verification/README.md) · [Causal return in the spectrum problem](https://github.com/GoGoKo699/Gentle-Spectrum-Estimation/blob/main/science/return.md)
