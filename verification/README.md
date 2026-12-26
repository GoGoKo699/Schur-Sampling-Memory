# Checks for Schur sampling memory

Run both scripts from the repository root with Python 3.9 or newer. They use only the standard library.

```sh
python3 verification/check.py
python3 verification/check_pointer.py
```

A successful run exits with code zero. An unexpected value raises an assertion identifying the case.

## Schur labels

`check.py` uses exact integer and rational arithmetic.

- **Weight and dimension.** Enumerate 7,131 Gelfand–Tsetlin arrays for 83 highest weights in dimensions two through four. Check Weyl dimensions, the height formula, and the size of the fibers after halving the deficits.
- **Character completion.** On three qutrits, construct the projectors from permutations of the tensor basis. Give the two suffix sectors multiplicities six and three. Compare the resulting traces to an independent sum over Weyl determinant terms. The adjoint multiplicities are 1, 2 and 0. For a rank-one prefix filter the pairs of physical and completed traces are `(40/3, 125/3)`, `(50/3, 32)` and `(1/3, 1/3)`. The first two cases show why completing the suffix gives an inequality.
- **Lists.** For two spin-one systems with the first discarded, the constant answer one always succeeds at tolerance one. A fresh guess from the exact sector prior succeeds within that tolerance with probability `71/81`. This distinguishes the list bound from a direct comparison with nearby guesses.
- **Filtered singlet.** For 35 combinations of block size and filter width, recover the full spin distribution by spectral projection of the total angular momentum squared. Its mean Casimir agrees with the discrete energy of the linear taper.
- **Classical readout.** Check every component of the finite projective second moment for two through four levels. For a qubit singlet, a separate six-outcome local measurement gives expected squared matrix error six. Treating the two measured spins as independent would give nine.

These tests exercise finite instances. The general bounds and their assumptions are in the [scientific account](../science/README.md).

The [spin-one example](../science/README.md) uses `spin_law(2, 2)`. In that function the angular momentum squared has eigenvalues j(j+1). For a two-row displacement the unitary-group Casimir uses twice that normalization. The [filter proof](../science/filter.md) keeps this factor explicit.

## Returning both blocks

`check_pointer.py` tests the [ten-level pointer](../science/pointer.md) in the limiting Gaussian experiment. The [finite-memory characterization](../science/return.md) explains the return requirement and the passage from qubits to this experiment.

| Quantity | Rational certificate | Independent quadrature |
| --- | --- | --- |
| Normalized risk | Below 1.031197 | 1.0311968549 |
| Entanglement fidelity | Above 0.197283 | 0.1978750722 |
| Fidelity after dephasing the memory | Below 0.039 | 0.0381663042 |

- **Certificate.** Bound square roots by integer arithmetic and exponentials from below by their degree-23 Taylor polynomials. The risk upper bound is below $`33/32`$ and the fidelity lower bound exceeds $`\pi/16`$. These comparisons use exact fractions.
- **Amplitude check.** Integrate the first record on a grid, then sum over the final readout for 64 dither values. Check that the output probabilities sum to one at each dither. The numerical calculation also evaluates the classical upper bound at approximately 0.1457618309.
- **Dephasing control.** Recording the memory level leaves the readout probabilities and risk unchanged. It removes the cross terms between different levels in the fidelity. The last row measures the effect.

The quadrature values are numerical checks. Only the rational inequalities in the middle column are certified by this script.
