# How a local operation moves a global label

A filter acts on vectors. Its ability to move a measured row is controlled by how the **operator itself** transforms under rotations. We need two estimates on these operator components. One limits motion, and the other counts the components capable of hiding in a small memory.

## Labels and weights

Use the standard highest-weight convention for $`U(d)`$. An irreducible representation $`V_\alpha`$ has a weakly decreasing integer label. A common integer shift twists by a power of the determinant and leaves dimensions unchanged. Physical tensor powers have nonnegative rows. Operator spaces and duals can have negative rows.

A weight $`a`$ records how a diagonal rotation acts, through the monomial $`\prod_i z_i^{a_i}`$. In a tensor power these entries count occurrences of each letter. In general they sum to the sum of the highest weight, and each lies between $`\alpha_d`$ and $`\alpha_1`$. The highest weight has multiplicity one.

We use the standard Weyl dimension formula and Gelfand–Tsetlin branching rule, reviewed in the [source guide](../references/RELATED_WORK.md). Write $`x^{(d)}=\alpha`$. An orthonormal basis is indexed by integer arrays with

```math
x_i^{(s+1)}\ge x_i^{(s)}\ge x_{i+1}^{(s+1)},
\qquad 1\le i\le s\lt d .
```

The sum of row $`s`$ is $`\sum_{i=1}^s a_i`$. Iterating interlacing puts each free entry in the interval from $`\alpha_{i+d-s}`$ to $`\alpha_i`$. There is one such interval per pair of indices. The dimension is

```math
d_\alpha=\prod_{i\lt j}
\frac{\alpha_i-\alpha_j+j-i}{j-i}.
```

The product of the integer interval lengths is at most $`d_\alpha\prod_{i\lt j}(j-i)`$. This comparison, including zero gaps, will keep our estimates uniform near repeated rows.

## A selection rule with multiplicities

For three irreducible modules, the number of copies of $`V_\tau`$ in $`V_\mu\otimes V_\nu`$ is at most the dimension of the weight space $`V_\mu[\tau-\nu]`$.

To see this, take a nonzero highest vector of weight $`\tau`$. Among the second-factor weights occurring in it choose $`b`$ maximizing $`\sum_i(d-i)b_i`$. Apply a simple raising operator. Its action on the second factor at $`b`$ cannot cancel against first-factor raising, since the second weight one step higher was absent. Thus each second-factor coefficient there is killed by all simple raising operators. This forces $`b=\nu`$. Projection to the highest line in the second factor is therefore injective on the space of highest vectors of weight $`\tau`$. The remaining weight in the first factor must be $`\tau-\nu`$.

In particular, let $`m_{\alpha\mu}`$ count copies of $`V_\mu`$ under conjugation on $`\mathrm{End}(V_\alpha)`$. Moving the dual factor across an intertwining map gives

```math
m_{\alpha\mu}
=\dim\mathrm{Hom}_{U(d)}(V_\mu\otimes V_\alpha,V_\alpha)
\le\dim V_\mu[0].
```

Here $`\sum_i\mu_i=0`$. Put $`t=1+\mu_1-\mu_d`$. Then

```math
m_{\alpha\mu}\le C_d\,d_\mu\,t^{-(d-1)} .
```

Indeed, choose an adjacent gap at index $`h`$ of size at least $`(t-1)/(d-1)`$. In each free row $`s`$ the interval for $`i=\min(s,h)`$ crosses this gap. It contains at least $`t/(d-1)`$ integers. A zero weight fixes all row sums to zero, so delete that entry in each row before counting. Each deleted entry is recovered uniquely from the others. Bounding the remaining choices by the product of their interval lengths proves the claim. Multiplicity cannot generally be replaced by one. For example the traceless three-by-three matrices support two adjoint couplings, given by the commutator and the traceless part of the anticommutator.

## A quadratic cost for moving rows

Let $`E_{ij}`$ denote the complexified matrix-unit generators in the representation in use, with $`E_{ij}^\dagger=E_{ji}`$. Their quadratic Casimir has eigenvalue

```math
C(\alpha)=\sum_i\alpha_i(\alpha_i+d+1-2i)
=\|\alpha\|_2^2+\sum_{i\lt j}(\alpha_i-\alpha_j).
```

Indeed $`\sum_{ij}E_{ji}E_{ij}`$ commutes with the action by the matrix-unit commutation relations. On the highest vector the raising terms vanish, and commuting each raising operator past its lowering partner gives the displayed gap sum. For conjugation, each generator acts by commutation. Writing $`\Pi_\mu`$ for Hilbert–Schmidt projection onto **all** equivalent copies of type $`\mu`$ therefore gives

```math
\sum_{ij}\|[E_{ij},X]\|_{\mathrm{HS}}^2
=\sum_\mu C(\mu)\|\Pi_\mu X\|_{\mathrm{HS}}^2 .
```

If an operator of type $`\mu`$ takes total sector $`\nu`$ to $`\tau`$ with nonzero amplitude, evaluation is an intertwiner from $`V_\mu\otimes V_\nu`$ to $`V_\tau`$ after choosing multiplicity indices. The selection rule gives

```math
\|\tau-\nu\|_\infty^2\le \max_i|\mu_i|^2\le C(\mu).
```

Tensoring a prefix operator with the identity on the suffix preserves its conjugation type. This is why its local quadratic cost controls a global reading.

[Model](model.md) · [Filter construction](filter.md) · [Converse](converse.md)
