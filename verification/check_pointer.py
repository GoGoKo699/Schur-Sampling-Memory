"""Ten-level return protocol. Run with Python 3.9+ and no dependencies."""

from fractions import Fraction as F
from math import erf, erfc, exp, factorial, fsum, isqrt, pi, sqrt


STEP = F(3, 10)
TAPER = (3, 4, 5, 6, 6, 6, 6, 5, 4, 3)
COMPONENTS = ((3, F(108, 1000)), (1, F(376, 1000)))


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def roots(x):
    """Enclose sqrt(x) between consecutive multiples of 10^-14."""
    scale = 10**14
    j = isqrt(x.numerator * scale**2 // x.denominator)
    return F(j, scale), F(j + 1, scale)


def exp_lower(x):
    """The degree-23 Maclaurin polynomial bounds exp(-x) from below."""
    require(0 <= x <= 4, ("exponent", x))
    return sum((-x)**i / factorial(i) for i in range(24))


def certify():
    """Bound all three quantities with rational arithmetic only."""
    d = STEP
    norm = sum(a*a for a in TAPER)
    require(len(TAPER) == 10 and norm == 244, ("taper", TAPER))
    # The normal peak is 1/sqrt(2*pi). Use 333/106 < pi < 355/113.
    peak_lo = roots(F(113, 710))[0]
    peak_hi = roots(F(53, 333))[1]
    # At offset k, the triangular dither kernel against the normal density
    # has mass at least d * phi(k*d) * (1 - d^2/12). Pair the two sides
    # using cosh(x) >= 1, then use exp(-u^2/2) >= 1 - u^2/2.
    terms = []
    for k in range(len(TAPER)):
        corr = F(sum(a*c for a, c in zip(TAPER, TAPER[k:])), norm)
        shift = (k*d)**2
        mass = d * peak_lo * (1 - d*d/12) * exp_lower(shift/2)
        require(mass > 0, ("dither mass", k))
        terms.append((shift, (1 if k == 0 else 2) * corr * mass))

    # The pointer is a sum of amplitudes. Keep both mixed terms in its
    # squared norm, second moment and overlap.
    norm_lo = norm_hi = moment = score = dephased = F(0)
    for c, s in COMPONENTS:
        for e, t in COMPONENTS:
            b = s*s + t*t
            lower, upper = roots(2*s*t/b)
            lower *= c*e
            upper *= c*e
            norm_lo += lower
            norm_hi += upper
            moment += upper * 2*s*s*t*t/b
            g_lo, g_hi = roots(2*b/(1 + 2*b))
            # Dephasing kills all offsets except zero. Its mass is at
            # most the area of the triangle times the peak density.
            dephased += upper * g_hi * d * peak_hi
            for shift, weight in terms:
                overlap = g_lo * exp_lower(shift / (2 + 4*b))
                require(overlap > 0, ("pointer overlap", shift, s, t))
                score += weight * lower * overlap

    risk = 1 + moment/norm_lo + d*d/12
    fidelity = score/norm_hi
    dephased /= norm_lo
    require(risk < F("1.031197") < F(33, 32), ("risk", risk))
    require(fidelity > F(".197283") > F(355, 113*16), ("fidelity", fidelity))
    require(dephased < F(".039"), ("dephased", dephased))
    print("Certified risk < 1.031197, fidelity > 0.197283, dephased fidelity < 0.039")


def check_amplitudes():
    """Integrate the returned amplitudes independently of the certificate."""
    d = float(STEP)
    levels = [a / sqrt(244) for a in TAPER]
    pairs = [(c, float(s)) for c, s in COMPONENTS]

    def wave(x):
        return sum(c * (2*pi*s*s)**(-0.25) * exp(-x*x/(4*s*s))
                   for c, s in pairs)

    def mean_wave(x):
        # Average wave(x - X1) over X1 of variance 1/2 before squaring.
        return sum(c * (2*pi*s*s)**(-0.25) * 2*s / sqrt(1 + 4*s*s)
                   * exp(-x*x/(1 + 4*s*s)) for c, s in pairs)

    dx = 0.004
    grid = [j*dx for j in range(-2500, 2501)]
    scale = fsum(wave(x)**2 for x in grid) * dx
    risk = 1 + fsum((x*wave(x))**2 for x in grid) * dx/scale + d*d/12
    require(abs(risk - 1.03119685492) < 1e-10, ("risk quadrature", risk))

    # Cache the inner products in the continuous first record. The
    # diagonal alone survives if the memory level is also recorded.
    gram = [fsum(mean_wave(x) * mean_wave(x + k*d) for x in grid) * dx/scale
            for k in range(len(levels))]

    def cdf(x):
        return (1 + erf(x))/2  # X2 also has variance 1/2.

    steps = 64
    total = dephased = 0.0
    shifts = range(-25, 26)
    for i in range(steps):
        u = (i + 0.5)/steps
        prob = {j: cdf(d*(j + 0.5 - u)) - cdf(d*(j - 0.5 - u)) for j in shifts}
        # For outcome y the incoming amplitude r contributes only when
        # the second block shifts by y-r. The shift has no extra record.
        mass = 0.0
        for y in range(shifts.start, shifts.stop + len(levels) - 1):
            row = [a * prob.get(y-r, 0.0) for r, a in enumerate(levels)]
            mass += sum(a*a * prob.get(y-r, 0.0) for r, a in enumerate(levels))
            total += sum(a*b * gram[abs(r-t)] for r, a in enumerate(row)
                         for t, b in enumerate(row)) / steps
            dephased += sum(a*a for a in row) * gram[0] / steps
        require(abs(mass - 1) < 1e-12, ("outcome mass", i, mass))

    require(abs(total - 0.1978750722) < 2e-9, ("coherent fidelity", total))
    require(abs(dephased - 0.0381663042) < 2e-9, ("dephased fidelity", dephased))
    require(dephased < 0.039 < pi/16 < 0.197283 < total, (dephased, total))
    print(f"Quadrature gives risk {risk:.10f}, fidelity {total:.10f}, "
          f"dephased fidelity {dephased:.10f}")


def check_classical():
    v = 1/33
    bound = 2*pi*v * exp(v) * erfc(sqrt(v/2))**2
    require(abs(bound - 0.14576183089887246) < 1e-13, ("classical bound", bound))
    require(bound < 2*pi/33 < pi/16 < 1/sqrt(17), bound)
    print(f"Classical bound evaluates to {bound:.10f}")


if __name__ == "__main__":
    certify()
    check_amplitudes()
    check_classical()
