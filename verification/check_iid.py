"""Independent finite spin, positive mixture and radial tests. Python 3.9+."""
from math import comb, erf, exp, expm1, fsum, isclose, lgamma, log, log1p, pi, sinh, sqrt


def close(a, b, tol=2e-11):
    if not isclose(a, b, rel_tol=tol, abs_tol=tol):
        raise AssertionError((a, b))


def integrate(f, lo, hi, n=8192):
    step = (hi - lo) / n
    return step / 3 * (f(lo) + f(hi) + fsum(
        (4 if i % 2 else 2) * f(lo + i * step) for i in range(1, n)))


def check_ensemble():
    # In the eigenframe, integrate each diagonal matrix entry of the
    # proposed positive mixture. Azimuthal phases kill all other entries.
    for length in range(1, 9):
        for m in range(length % 2, length + 1, 2):
            k = (length - m) // 2
            for t in (0, .21, .6):
                def weight(z):
                    return (1 - t*t)**(length-k+1) / (1-t*z)**(m+2)
                for i in range(m + 1):
                    def ray(z):
                        return comb(m, i) * ((1-z)/2)**i * ((1+z)/2)**(m-i)
                    value = (m+1)/2 * integrate(lambda z: weight(z)*ray(z), -1, 1)
                    close(value, (1+t)**(length-k-i)*(1-t)**(k+i))
                    derivative = (m+1)/2 * integrate(lambda z: (m+2)*z*ray(z), -1, 1)
                    close(derivative, m-2*i)


def spin(n, h):
    # Multiplicity times geometric weight sum, evaluated in logs.
    s = h / sqrt(n)
    p, q = (1-s)/2, (1+s)/2
    for k in range(n//2 + 1):
        m = n - 2*k
        log_mult = (lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
                    + log(m+1)-log(n-k+1))
        log_ratio = log1p(-s) - log1p(s)
        series = expm1((m+1)*log_ratio)/expm1(log_ratio) if s else m+1
        yield exp(log_mult + k*log(p) + (n-k)*log(q)) * series


def radial(a, c):
    def likelihood(h, r):
        return exp(-h*h/2) * (sinh(h*r)/(h*r) if h*r else 1)

    lo, hi = 0., 12.
    for _ in range(80):
        x = (lo+hi)/2
        if likelihood(a, x) > likelihood(c, x):
            lo = x
        else:
            hi = x

    def cdf(h):
        # Integrate by conditioning on the displaced Cartesian coordinate.
        # The squared remaining radius is chi-squared with two degrees.
        def slice_mass(z):
            return exp(-(z-h)**2/2)/sqrt(2*pi) * (-expm1((z*z-x*x)/2))
        answer = integrate(slice_mass, -x, x)
        radius_mass = integrate(lambda r: sqrt(2/pi)*r*r*exp(-r*r/2)*likelihood(h, r), 0, x)
        close(answer, radius_mass)
        return answer

    if a == 0:
        close(cdf(0), erf(x/sqrt(2)) - sqrt(2/pi)*x*exp(-x*x/2))
    return x, (1+cdf(a)-cdf(c))/2


def check_decisions():
    for a, c in [(0, 2), (1, 2), (2, 3)]:
        x, limit = radial(a, c)
        print(f"radii {a}, {c}   boundary {x:.12f}   limit {limit:.12f}")
        if a == 0:
            close(limit, .7194224814068383)
            close(x, 2.05291275559926)
        for n in (31, 128, 4095, 16384):
            pa, pc = list(spin(n, a)), list(spin(n, c))
            close(fsum(pa), 1, 1e-9)
            close(fsum(pc), 1, 1e-9)
            success = fsum(map(max, pa, pc))/2
            print(f"  n={n:5d}   finite {success:.10f}")
            if n >= 4095:
                close(success, limit, .001)
    # A fresh fair sign on every site gives I/2 on every site. A common
    # random direction instead changes even the singlet probability.
    close(list(spin(2, 0))[1], .25)
    close(list(spin(2, sqrt(2)*.6))[1], .16)


if __name__ == "__main__":
    check_ensemble()
    check_decisions()
    print("Coherent mixtures and radial tests passed.")
