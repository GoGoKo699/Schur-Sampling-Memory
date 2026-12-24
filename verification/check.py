"""Small exact tests for Schur-label compression. Run with Python 3.9+."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import prod


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def patterns(top):
    """All integral interlacing arrays, longest row first."""
    if len(top) == 1:
        yield (top,)
        return
    intervals = (range(b, a + 1) for a, b in zip(top, top[1:]))
    for row in product(*intervals):
        for tail in patterns(row):
            yield (top,) + tail


def height(array):
    return sum(a - b for row in array for a, b in zip(array[0], row))


def check_patterns():
    shapes = total = 0
    for d in (2, 3, 4):
        for parts in combinations_with_replacement(range(6), d - 1):
            top = parts[::-1] + (0,)
            arrays = set(patterns(top))
            dimension = prod(F(top[i]-top[j]+j-i, j-i)
                             for i in range(d) for j in range(i+1, d))
            require(len(arrays) == dimension, top)
            fibers = Counter()
            for arr in arrays:
                folded = tuple(tuple((a + b + 1) // 2 for a, b in zip(top, row))
                               for row in arr)
                fibers[folded] += 1
                sums = [0] + list(map(sum, reversed(arr)))
                wt = [b - a for a, b in zip(sums, sums[1:])]
                h = height(arr)
                require(folded in arrays and 2 * height(folded) <= h, arr)
                require(h == sum(i * (b - a) for i, (a, b) in enumerate(zip(top, wt))), arr)
                require(sum(abs(a - b) for a, b in zip(top, wt)) <= 2 * h, arr)
            require(max(fibers.values()) <= 2 ** (d * (d - 1) // 2), top)
            total += len(arrays)
            shapes += 1
    print(f"Interlacing and height pass for {total} arrays in {shapes} shapes")


S3 = list(permutations(range(3)))


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


def permute(v, p):
    return tuple(v[i] for i in p)


def projector_column(shape, v):
    """One column of six times the sector projector, in the tensor basis."""
    col = Counter()
    for p in S3:
        sym, alt = 1, sign(p)
        mixed = 6 * (p == (0, 1, 2)) - sym - alt
        col[permute(v, p)] += (sym, mixed, alt)[shape]
    return col


def physical_trace(shape, x):
    """Tr(W P X P X), X=diag(x) on the first qutrit."""
    # Suffix dimensions 6 and 3 give W = (9 I + 3 SWAP_23) / 2.
    value = 0
    for v in product(range(3), repeat=3):
        flipped = (v[0], v[2], v[1])
        for u, a in projector_column(shape, v).items():
            b = projector_column(shape, u)
            value += x[v[0]] * x[u[0]] * a * (9 * b[v] + 3 * b[flipped])
    return F(value, 2 * 6**2)


def adjoint_copies(nu):
    """Weyl integral of |chi_nu|^2 times the adjoint character for U(3)."""
    # The Weyl denominator cancels. In the two alternating determinants,
    # exponent differences must match the zero weight (twice) or a root.
    powers = tuple(a + 2 - i for i, a in enumerate(nu))
    count = 0
    for p, q in product(S3, repeat=2):
        distance = sum(abs(powers[i] - powers[j]) for i, j in zip(p, q))
        count += sign(p) * sign(q) * (2 * (distance == 0) + (distance == 2))
    return F(count, 6)


def check_completion():
    sectors = [(3, 0, 0), (2, 1, 0), (1, 1, 1)]
    for i, nu in enumerate(sectors):
        dim = sum(1 for _ in patterns(nu))
        mult = adjoint_copies(nu)
        require(mult == (1, 2, 0)[i], nu)
        for x in ((1, 0, 0), (1, 1, 1), (1, 2, 0)):
            scalar = F(sum(x)**2, 3)
            adj = sum(v*v for v in x) - scalar
            completed = dim**2 * (scalar + mult * adj / 8)
            actual = physical_trace(i, x)
            require(actual <= completed and (actual == completed) == (i == 2), (nu, x))
            if x == (1, 0, 0):
                require(actual == (F(40, 3), F(50, 3), F(1, 3))[i], nu)
                print(f"Qutrit {nu} with rank-one filter gives {actual} <= {completed}")


def check_list():
    # Two spin-one systems. Discard the first one. The second is maximally
    # mixed under every normalized sector projector by rotational symmetry.
    prior = [F(2*j+1, 9) for j in range(3)]
    success = sum(p for j, p in enumerate(prior) if abs(j-1) <= 1)
    close = sum(p*q for j, p in enumerate(prior)
                for k, q in enumerate(prior) if abs(j-k) <= 1)
    exact = sum(p*p for p in prior)
    require(close == F(71, 81) < success**2 == 1 <= 3 * exact, (close, success))
    print(f"Constant answer succeeds with {success}, independent nearby guess with {close}")


def spin_law(m, t):
    """Measure total spin on a filtered singlet of two spin-m/2 registers."""
    # Covariance and singlet invariance let us use the north-pole branch.
    # The basis is |j-k, -j+k> with j=m/2. Factors common to all k cancel.
    v = [(-1)**k * max(t-k, 0) for k in range(m+1)]
    norm = sum(a*a for a in v)
    cross = [(k+1)*(m-k) for k in range(m)]
    diagonal = [m + 2*k*(m-k) for k in range(m+1)]

    def casimir(z):
        out = [a*b for a, b in zip(diagonal, z)]
        for k in range(m):
            out[k] += cross[k]*z[k+1]
            out[k+1] += cross[k]*z[k]
        return out

    # Lagrange interpolation of the spectral projectors using integers.
    spectrum = [j*(j+1) for j in range(m+1)]
    law = []
    for target in spectrum:
        z, den = v, norm
        for other in spectrum:
            if other != target:
                z = [b - other*a for a, b in zip(z, casimir(z))]
                den *= target - other
        law.append(F(sum(a*b for a, b in zip(v, z)), den))
    require(min(law) >= 0 and sum(law) == 1, (m, t))
    mean = sum(a*p for a, p in zip(spectrum, law))
    energy = F(sum(cross[:t]), norm)  # squared taper differences are one
    require(mean == energy <= F(3*m, 2*t), (m, t, mean))
    return law


def check_spin():
    count = 0
    for m in (2, 5, 8, 16):
        for t in range(1, m+2):
            spin_law(m, t)
            count += 1
    print(f"Filtered singlet laws and Casimir means pass for {count} filters")


def check_local_moments():
    """Test a finite projective 2-design by counting surviving phase terms."""
    for d in (2, 3, 4):
        # Compare the second-moment tensor with (identity + swap)/[d(d+1)].
        # For a flat vector, independent cube-root phases survive iff each
        # exponent is 0 mod 3. Each individual exponent lies between -2 and 2.
        for i, j, k, l in product(range(d), repeat=4):
            exponent = [int(i == a) + int(k == a) - int(j == a) - int(l == a)
                        for a in range(d)]
            flat = int(all(e % 3 == 0 for e in exponent))
            coordinate = int(i == j == k == l)
            target = int(i == j and k == l) + int(i == l and j == k)
            require(flat + coordinate == target, (d, i, j, k, l))
    # Independent check using the six Pauli eigenstates on a singlet.
    # A pair of unit Bloch vectors has dot product x and Born mass (1-x)/36.
    # The local inverse has Bloch radius 3. The true partition is (1,1).
    counts = {1: 6, -1: 6, 0: 24}
    masses = {x: F(count * (1-x), 36) for x, count in counts.items()}
    loss = sum(mass * 9*(1+x) for x, mass in masses.items())
    require(sum(masses.values()) == 1 and loss == 6, (masses, loss))
    print("Local second moments pass for d=2,3,4 and singlet squared loss is 6")


if __name__ == "__main__":
    check_patterns()
    check_completion()
    check_list()
    check_spin()
    check_local_moments()
