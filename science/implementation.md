# Finite circuits and classical data

The memory law charges the **live dimension across a gap**. A finite receiver can achieve it with polynomially many operations for fixed $`d`$ in an ideal rotation model. This page gives a deliberately generous construction. The one-site coarse receiver has a particularly small classical record.

## Frames with exact moments

For $`U(d)`$ we need finitely many matrices and positive weights summing to one that integrate every monomial of total degree at most $`4n`$ in entries and conjugates. Here is a direct recipe.

In dimension $`a`$ from $`d`$ down to two, start with real rotations in planes $`(i,i+1)`$, applied in increasing order $`i=1,\ldots,a-1`$. Each sends the first axis of its plane to cosine times that axis plus sine times the second. Independently choose

- squared cosine $`u_i`$ with beta density $`(a-i)(1-u_i)^{a-i-1}`$ on the unit interval,
- independent fair signs for both square roots $`\sqrt{u_i},\sqrt{1-u_i}`$,
- a diagonal matrix of independent uniform phases acting **after** the rotations.

Multiply this matrix on the right by $`\mathrm{diag}(1,H)`$ with an independent recursive sample $`H`$ from dimension $`a-1`$. In dimension one use a uniform phase.

The first column breaks unit mass into fractions $`u_i`$ of what remains and a final remainder. The change of variables gives uniform density on the simplex, equivalently the squared moduli of normalized independent complex Gaussians. Its phases are uniform. For each realized first column the remaining columns are a fixed completion followed by an independent Haar rotation of its complement. This gives Haar measure by induction.

Replace every phase by a uniform choice of $`4n+1`$ roots of unity. For each beta variable use positive Gaussian quadrature of order $`2n+1`$ for its displayed density. Each matrix entry has degree at most one in each individual rotation pair and each phase. No nonzero phase frequency in range survives. Independent signs remove odd powers of either square root. What remains has degree at most $`2n`$ in each beta variable and is integrated exactly. To generate the quadrature, orthogonalize monomials with the beta moments, use the roots of the monic orthogonal polynomial, and integrate the corresponding Lagrange basis. Division by that polynomial proves exactness through degree twice the order minus one. Integrating squares of the basis polynomials gives positivity.

There are $`p`$ rotation pairs and $`d(d+1)/2`$ phases. The resulting frame count $`F`$ is bounded by

```math
F\le [4(2n+1)]^p (4n+1)^{d(d+1)/2}.
```

Thus a frame index takes $`O_d(\log n)`$ bits. For a prefix of $`k`$ systems, the entries of $`U_\lambda(g)`$ have degree $`k`$ in the fundamental matrix, by restriction of its tensor power. The [averaged filter channel](filter.md) needs degree at most $`4k`$. The quadrature reproduces the whole channel, including its normalization. Individual frames in that instrument occur with state-dependent probability.

## Building the two-batch receiver

Start with the supplied qudits, blank classical storage and fresh local zero ancillas. Process the first batch by successive Clebsch–Gordan steps as in the [exact stream](streaming.md). Given the recorded label, use an isometry whose block for frame $`g`$ of weight $`q_g`$ is

```math
\sqrt{\frac{q_g L}{\mathrm{Tr}(X^2)}}\,
J X U_\lambda(g)^\dagger .
```

Here $`J`$ packs the supported basis vectors into consecutive indices and vanishes on the orthogonal complement. The sum of block effects is the identity. Measure the frame index and keep the packed register. No rejection or retry occurs. After the gap apply $`U_\lambda(g)J^\dagger`$ on the occupied support. Couple the remaining qudits in sequence to that register and read the last partition. This decoder never needs the discarded permutation path.

### Explicit compilation budget

The following accounting uses exact algebraic data, ideal one-qubit rotations and controlled NOT gates with measurements and classical control. To make the local blocks without a Clebsch–Gordan oracle, use the following finite linear algebra.

1. Starting with the defining generators, add the new matrix units to the old generators by tensor sum. Split each resulting module into weights. In each weight space solve the common nullspace equations for the simple raising operators. Tensoring with the defining representation is multiplicity free, so each nonempty highest space gives one line. Generate its span under successive lowerings, keeping orthonormal independent vectors within each weight. This recovers the change of basis and the next generator matrices. Choose one cached basis per label. If another path gives another basis, solve the intertwining equations for the generators and normalize the unique map up to phase. A phase on a measured branch is immaterial.
2. The filter uses only weights. Evaluate the rotation matrices inside the same cached spaces. One route is to build them recursively along one path to each label by restricting the preceding matrix tensored with the known fundamental matrix. This avoids ever building a full tensor power.
3. Complete the packed isometry to a unitary by orthonormal completion. Pad unused binary levels, and use two-level elimination followed by controlled rotations along binary Gray paths. Compile the inverse support embeddings by the same method. The measured indices select ordinary classical circuit descriptions. No coherent random-access table is supplied.

For clarity, put $`L_{\max}=\max_{s\le n,\lambda\vdash s} d_\lambda=O_d(n^p)`$ and $`M=2(d+F)L_{\max}`$. There are at most $`(n+1)^d`$ labels over all sizes. Each padded local block has dimension at most $`M`$, using separate scratch qubits for controls. A two-level factor uses $`O(\log^2 M)`$ elementary gates with clean working bits, by swapping along a path of length logarithmic in $`M`$ and undoing the path. At most $`O(M^2)`$ factors per block suffice. Thus a run uses at most

```math
O_d\!\left(n M^2\log^2(2M)\right)
```

elementary gates, $`O_d(\log n)`$ local working qubits beyond supplied sites, and $`O_d(\log n)`$ persistent classical bits if the current label overwrites its predecessor. Only the packed register remains coherent between batches.

Classically, compute the one-dimensional quadratures once, including the roots of $`p`$ polynomials of degree $`2n+1`$ and the phase roots. Beyond root extraction, a loose budget of $`O_d((n+1)^d(F+1) M^8)`$ exact arithmetic operations including square roots covers table generation. Indeed a block uses at most $`M`$ basis extensions per highest line, at most $`M`$ lines, and linear systems of at most $`M^2`$ unknowns with a fixed number of generator equations per entry. Orthogonalization, rotation restrictions and elimination fit the same bound. Descriptions may be indexed classically or scanned once per step, at worst $`n`$ times that budget. These are arithmetic and ideal gate counts. They give neither bit complexity of algebraic numbers nor a fault-tolerant cost estimate.

## A finite single-site receiver

For the [classical matrix estimate](streaming.md), draw a single common frame from the quadrature with its prescribed weights. In its coordinates use this discrete probability law for $`v`$.

- With probability $`1/(d+1)`$ choose a uniform coordinate vector.
- Otherwise take a flat unit vector with independent uniform cube-root phases.

Use POVM effects $`d\,q_v vv^\dagger`$ in that frame. The phase average leaves exactly paired indices in the second moment. Off-diagonal pairs each receive $`1/(d(d+1))`$ and the fully coincident indices receive twice that after including the coordinate vectors. This is precisely the required second moment and its partial trace gives the first.

The rule for reporting the eigenvalues is frame independent. Each report effect for a fixed frame is a sum of rotated product effects of degree $`2n`$. The finite common frame average equals its Haar average, restoring collective invariance exactly. Conditional on any frame the two moment identities used in the proof hold in laboratory coordinates. The resulting sector bound therefore applies unchanged.

Implement each local POVM by stacking its rank-one rows into an isometry, completing and measuring, at constant quantum cost per site for fixed $`d`$ once the selected frame is given. Store a count for each of the at most $`d+3^d`$ local outcomes. These counts and the frame use $`O_d(\log n)`$ bits and no persistent qubits. Form the matrix in frame coordinates at the end, diagonalize it and search the at most $`(n+1)^{d-1}`$ partitions. Classical frame sampling can use the finite product tables or successive measured rotations with the prescribed probabilities. The classical arithmetic convention above also applies to rounding and tie decisions.

[Scientific contents](README.md) · [Filter proof](filter.md) · [Streaming results](streaming.md)
