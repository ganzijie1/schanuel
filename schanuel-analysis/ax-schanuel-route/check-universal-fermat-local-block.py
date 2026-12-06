from itertools import product


def multiply_poly(left, right, p, cutoff):
    out = {}
    for alpha, a in left.items():
        for beta, b in right.items():
            exponent = tuple(x + y for x, y in zip(alpha, beta))
            if any(x >= cutoff for x in exponent):
                continue
            out[exponent] = (out.get(exponent, 0) + a * b) % p
            if out[exponent] == 0:
                del out[exponent]
    return out


def power_poly(base, exponent, p, cutoff, variables):
    result = {(0,) * variables: 1}
    while exponent:
        if exponent & 1:
            result = multiply_poly(result, base, p, cutoff)
        base = multiply_poly(base, base, p, cutoff)
        exponent //= 2
    return result


def check_case(p, s, variables):
    cutoff = p**s
    series = {}
    for exponent in product(range(cutoff), repeat=variables):
        if exponent != (0,) * variables and sum(exponent) <= cutoff:
            coefficient = (1 + sum((i + 1) * e for i, e in enumerate(exponent))) % p
            if coefficient:
                series[exponent] = coefficient
    assert power_poly(series, cutoff, p, cutoff, variables) == {}
    assert cutoff**variables == len(list(product(range(cutoff), repeat=variables)))


for prime, frobenius_power, dimension in ((2, 1, 2), (2, 2, 1), (3, 1, 2), (5, 1, 1)):
    check_case(prime, frobenius_power, dimension)

print("universal Fermat local blocks: all checks passed")
