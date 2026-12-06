"""Compute 2-adic Eisenstein congruence lengths in even weights at level 4."""

from fractions import Fraction
from math import comb, gcd


def add(a: list[int], b: list[int], limit: int) -> list[int]:
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(limit + 1)]


def scale(a: list[int], scalar: int, limit: int) -> list[int]:
    return [scalar * (a[i] if i < len(a) else 0) for i in range(limit + 1)]


def mul(a: list[int], b: list[int], limit: int) -> list[int]:
    out = [0] * (limit + 1)
    for i, ai in enumerate(a[:limit + 1]):
        if not ai:
            continue
        for j, bj in enumerate(b[:limit + 1 - i]):
            if bj:
                out[i + j] += ai * bj
    return out


def power(a: list[int], exponent: int, limit: int) -> list[int]:
    out = [1] + [0] * limit
    base = a[:limit + 1]
    while exponent:
        if exponent & 1:
            out = mul(out, base, limit)
        base = mul(base, base, limit)
        exponent //= 2
    return out


def theta_generators(limit: int) -> tuple[list[int], list[int]]:
    # theta_3(2*tau) = sum_{n in Z} q^(n^2).
    theta3 = [0] * (limit + 1)
    theta3[0] = 1
    n = 1
    while n * n <= limit:
        theta3[n * n] += 2
        n += 1
    x = power(theta3, 4, limit)

    # Z=theta_2(2*tau)^4/16
    #  =q*prod_n (1-q^(2n))^4 (1+q^(2n))^8.
    product = [1] + [0] * limit
    for n in range(1, limit // 2 + 1):
        step = 2 * n
        factor = [0] * (limit + 1)
        for j in range(5):
            if j * step <= limit:
                factor[j * step] += (-1) ** j * comb(4, j)
        plus = [0] * (limit + 1)
        for j in range(9):
            if j * step <= limit:
                plus[j * step] += comb(8, j)
        product = mul(product, mul(factor, plus, limit), limit)
    z = [0] + product[:limit]
    return x, z


def sigma_power(n: int, exponent: int) -> int:
    return sum(d**exponent for d in range(1, n + 1) if n % d == 0)


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    result = 0
    while n % 2 == 0:
        n //= 2
        result += 1
    return result


def bernoulli_number(n: int) -> Fraction:
    values = [Fraction(0) for _ in range(n + 1)]
    for m in range(n + 1):
        values[m] = Fraction(1, m + 1)
        for j in range(m, 0, -1):
            values[j - 1] = j * (values[j - 1] - values[j])
    return values[0]


def congruence_length(weight: int) -> tuple[int, list[int]]:
    assert weight >= 6 and weight % 2 == 0
    r = weight // 2
    bound = r  # weight*[SL2:Gamma0(4)]/12 = weight/2.
    x, z = theta_generators(bound)
    cusp_generator = mul(mul(x, z, bound), add(x, scale(z, -16, bound), bound), bound)

    basis = []
    for j in range(r - 2):
        basis.append(mul(cusp_generator,
                         mul(power(x, r - 3 - j, bound), power(z, j, bound), bound),
                         bound))
    target = [0] * (bound + 1)
    for n in range(1, bound + 1, 2):
        target[n] = sigma_power(n, weight - 1)

    approximation = [0] * (bound + 1)
    coefficients = []
    for j, vector in enumerate(basis):
        pivot = j + 1
        assert vector[pivot] == 1
        coefficient = target[pivot] - approximation[pivot]
        coefficients.append(coefficient)
        approximation = add(approximation, scale(vector, coefficient, bound), bound)

    residual = [target[n] - approximation[n] for n in range(bound + 1)]
    assert all(residual[n] == 0 for n in range(1, r - 1))
    length = min(v2(residual[r - 1]), v2(residual[r]))
    return length, residual


def quotient_coordinates(weight: int) -> tuple[list[int], tuple[int, int, int]]:
    """Coordinates of G_weight in Z[X,Z]/(XZ(X-16Z))."""
    r = weight // 2
    x, z = theta_generators(r)
    monomials = [mul(power(x, r - j, r), power(z, j, r), r)
                 for j in range(r + 1)]
    target = [0] * (r + 1)
    for n in range(1, r + 1, 2):
        target[n] = sigma_power(n, weight - 1)

    approximation = [0] * (r + 1)
    coefficients = []
    for j, vector in enumerate(monomials):
        assert vector[j] == 1
        coefficient = target[j] - approximation[j]
        coefficients.append(coefficient)
        approximation = add(approximation, scale(vector, coefficient, r), r)
    assert approximation == target

    # The cusp relations are e_j-16e_(j+1), 1<=j<=r-2.
    # In the primitive quotient, e_j=16^(r-1-j)e_(r-1).
    mixed = sum(coefficients[j] * 16 ** (r - 1 - j) for j in range(1, r))
    return coefficients, (coefficients[0], mixed, coefficients[r])


def global_theta_lattice_audit(weight: int) -> tuple[int, int, tuple[int, int, int]]:
    """Move from Z=theta_2^4/16 to the global theta generator Y=16Z."""
    coefficients, _ = quotient_coordinates(weight)
    denominator_exponent = max(4 * j - v2(c) for j, c in enumerate(coefficients) if c)
    global_coefficients = [
        c * 2**denominator_exponent // 16**j for j, c in enumerate(coefficients)
    ]
    assert all(c * 2**denominator_exponent % 16**j == 0
               for j, c in enumerate(coefficients))
    # The global cusp generator is X*Y*(X-Y), giving relations e_j-e_(j+1).
    coordinates = (
        global_coefficients[0],
        sum(global_coefficients[1:-1]),
        global_coefficients[-1],
    )
    primitive_length = min(v2(value) for value in coordinates)
    return denominator_exponent, primitive_length, coordinates


def main() -> None:
    total = 0
    print("weight  v2(congruence)  predicted  cumulative  odd residual part")
    for weight in range(6, 82, 2):
        length, residual = congruence_length(weight)
        total += length
        r = weight // 2
        predicted = (2 * weight - 4 if weight % 4 == 2
                     else 2 * weight - 6 - v2(weight))
        assert length == predicted
        _, quotient = quotient_coordinates(weight)
        quotient_length = min(v2(value) for value in quotient)
        assert quotient_length == length
        _, global_length, _ = global_theta_lattice_audit(weight)
        assert global_length == 0
        terminal = residual[r - 1] or residual[r]
        rk = Fraction((2**weight - 1), 2 * weight) * bernoulli_number(weight)
        closed_terminal = ((2 ** (2 * weight - 1)) * rk if weight % 4 == 2
                           else -(2 ** (2 * weight - 4)) * rk)
        assert closed_terminal.denominator == 1
        assert abs(closed_terminal.numerator) == abs(terminal)
        odd_part = terminal // (2**length)
        _, _, global_coordinates = global_theta_lattice_audit(weight)
        global_content = 0
        for value in global_coordinates:
            global_content = gcd(global_content, abs(value))
        assert global_content == abs(odd_part)
        assert odd_part % 2
        print(f"{weight:6d}  {length:14d}  {predicted:9d}  "
              f"{total:10d}  {odd_part}")


if __name__ == "__main__":
    main()
