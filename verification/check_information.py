"""Exact finite checks of the information-loss proof. Python 3.9+, stdlib."""

from fractions import Fraction as F
from math import prod
from random import Random


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def transpose(a):
    return list(map(list, zip(*a)))


def scale(c, a):
    return [[c * x for x in row] for row in a]


def add(a, b, c=1):
    return [[x + c * y for x, y in zip(row, other)]
            for row, other in zip(a, b)]


def mul(a, b):
    columns = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in columns]
            for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def image(k, r):
    return mul(mul(k, r), transpose(k))


def kron(a, b):
    return [[x * y for x in row for y in other] for row in a for other in b]


def solve(a, b):
    """Gauss-Jordan solve over the rationals."""
    rows = [row + [y] for row, y in zip(a, b)]
    for i in range(len(rows)):
        j = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j, row in enumerate(rows):
            if j != i:
                rows[j] = [x - row[i] * y for x, y in zip(row, rows[i])]
    return [row[-1] for row in rows]


def score(r, a, t):
    """Solve the score equation without diagonalizing r. Real examples."""
    n = len(r)
    unit = eye(n)
    system = add(scale(1 - t, kron(unit, transpose(r))), kron(r, unit), t)
    flat = solve(system, [x for row in a for x in row])
    x = [flat[i:i + n] for i in range(0, n * n, n)]
    require(add(scale(1 - t, mul(x, r)), mul(r, x), t) == a, "score")
    return x


def information(x, a):
    return trace(mul(transpose(x), a))


def instrument(rng):
    """Random rational orthogonal matrix, first four columns, three outcomes."""
    q = eye(6)
    for _ in range(4):
        v = [[F(rng.randrange(1, 7))] for _ in range(6)]
        vv = mul(v, transpose(v))
        q = mul(add(eye(6), vv, -2 / trace(vv)), q)
    k = [row[:4] for row in q]
    require(mul(transpose(k), k) == eye(4), "instrument completeness")
    return [k[i:i + 2] for i in range(0, 6, 2)]


def check_loss():
    rng = Random(9041)
    p = [[F(2, 3), 0], [0, F(1, 3)]]
    dp = [[F(1, 4), F(1, 3)], [F(1, 3), F(-1, 4)]]
    z = [[1, 0], [0, -1]]
    half = scale(F(1, 2), eye(2))
    r = kron(p, half)
    a = add(kron(dp, half), kron(p, z), F(1, 2))
    require(trace(a) == 0 and mul(r, a) != mul(a, r), "noncommuting input")
    count = 0
    for _ in range(4):
        ops = instrument(rng)
        for t in (F(1, 8), F(1, 3), F(1, 2), F(2, 3), F(7, 8)):
            x = score(r, a, t)
            initial = information(x, a)
            require(initial == information(score(p, dp, t), dp) + 1,
                    "each fresh qubit adds one per direction")
            output = loss = classical = F(0)
            for k in ops:
                s, ds = image(k, r), image(k, a)
                require(mul(s, ds) != mul(ds, s), "noncommuting output")
                y = score(s, ds, t)
                output += information(y, ds)
                classical += trace(ds) ** 2 / trace(s)
                u = add(mul(k, x), mul(y, k), -1)
                v = add(mul(x, transpose(k)), mul(transpose(k), y), -1)
                loss += (1 - t) * trace(image(u, r))
                loss += t * trace(image(transpose(v), r))
            require(initial - output == loss > 0, "two weighted squares")
            # False control: retaining only normalized conditional derivatives
            # discards the information in the recorded outcome probabilities.
            require(initial - (output - classical) != loss, "missing record")
            count += 1
    print(f"Exact loss and fresh-score checks pass for {count} cases")
    print("Dropping the classical outcome information fails every case")


def check_filter():
    ts = [F(j, 20) for j in range(1, 10)]
    poles = [(1 - 2 * t) ** 2 for t in ts]

    def ratio(a, b):
        return ((a - b) / (a + b)) ** 2

    for eps in (F(1, 10), F(1, 1000), F(1, 10**12), F(0)):
        roots = [ratio(F(1), eps), ratio(F(2), eps),
                 ratio(F(2), eps), F(1)]
        weights = [
            prod(1 - 1 / (z * x) for x in roots)
            / prod(1 - w / z for w in poles if w != z)
            for z in poles
        ]

        def filtered(x):
            return sum(a / (1 - z * x) for a, z in zip(weights, poles))

        require(sum(weights) == 1, "fresh score scaling")
        for x in roots + [F(0), F(1, 7), F(2, 3)]:
            target = (prod(1 - x / r for r in roots)
                      / prod(1 - z * x for z in poles))
            require(filtered(x) == target, "partial fractions")
        for x in roots:
            require(filtered(x) == 0, "crossing survives")
        for p, q in [(F(1), eps), (F(2), eps), (F(2), F(3))]:
            pair = sum(
                w * (p + q) / 4 *
                (1 / (t * p + (1 - t) * q) + 1 / (t * q + (1 - t) * p))
                for t, w in zip(ts, weights)
            )
            require(pair == filtered(ratio(p, q)), "paired score identity")
    print("Rational filters pass with repeated roots and vanishing eigenvalues")


if __name__ == "__main__":
    check_loss()
    check_filter()
