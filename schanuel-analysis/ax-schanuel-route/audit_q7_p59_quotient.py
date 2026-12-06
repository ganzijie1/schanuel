#!/usr/bin/env python3
"""Audit, but do not certify, a quotient extracted from the mod-59^3 kernel.

The final mismatch is intentional: it is a regression check showing that
the present truncated-kernel data may not yet be passed to naive Velu sums.
"""

P = 59
MODULUS = P**3
PAIR_DEGREE = 29

W1 = {0:44,4:33,6:2,8:22,10:32,12:3,14:54,16:27,18:41,20:22,22:11,
      24:6,26:47,28:25,30:33,32:25,34:52,36:15,38:32,40:18,42:13,
      44:4,46:26,48:9,50:7,52:17,54:34,56:36}
W2 = {0:41,2:18,4:2,6:10,8:49,10:8,12:10,14:21,16:9,18:19,20:17,
      22:21,24:28,26:5,28:3,30:49,32:22,34:54,36:13,38:17,40:22,
      42:52,44:40,46:49,48:14,50:3,52:27,54:24,56:48}


def valuation(value):
    if value == 0:
        return 100
    result = 0
    while value % P == 0:
        value //= P
        result += 1
    return result


def multiply(left, right, kernel):
    n = PAIR_DEGREE
    result = [0] * (2 * n - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] = (result[i + j] + x * y) % MODULUS
    for degree in range(2 * n - 2, n - 1, -1):
        leading = result[degree]
        for i in range(n):
            result[degree - n + i] = (
                result[degree - n + i] - leading * kernel[i]
            ) % MODULUS
    return result[:n]


def ratio(numerator, denominator, precision):
    common = valuation(denominator)
    assert valuation(numerator) >= common
    modulus = P**precision
    return (
        numerator // P**common * pow(denominator // P**common, -1, modulus)
    ) % modulus


def audit():
    n = PAIR_DEGREE
    # W(t)=K(t^2).
    kernel = [
        (P * W1.get(2 * i, 0) + P * P * W2.get(2 * i, 0)) % MODULUS
        for i in range(n)
    ] + [1]

    a = -7 * pow(12, -1, MODULUS) % MODULUS
    b = -5 * pow(54, -1, MODULUS) % MODULUS

    # In O[z]/K solve u=z*v and v=1+A*z^2*v^2+B*z^3*v^3.
    v = [0] * n
    v[0] = 1
    for iteration in range(3 * n):
        v2 = multiply(v, v, kernel)
        v3 = multiply(v2, v, kernel)
        updated = [0] * n
        updated[0] = 1
        for i in range(n - 2):
            updated[i + 2] = (updated[i + 2] + a * v2[i]) % MODULUS
        for i in range(n - 3):
            updated[i + 3] = (updated[i + 3] + b * v3[i]) % MODULUS
        if updated == v:
            break
        v = updated
    else:
        raise AssertionError("u-coordinate iteration did not converge")

    u = [0] * n
    for i in range(n - 1):
        u[i + 1] = v[i]

    # Power sums of z-roots, then traces of powers of u.
    z_sums = [0] * n
    z_sums[0] = n
    for m in range(1, n):
        z_sums[m] = -(
            m * kernel[n - m]
            + sum(kernel[n - j] * z_sums[m - j] for j in range(1, m))
        ) % MODULUS

    def trace(poly):
        return sum(poly[i] * z_sums[i] for i in range(n)) % MODULUS

    power = [0] * n
    power[0] = 1
    u_sums = [0]
    for _ in range(1, n + 1):
        power = multiply(power, u, kernel)
        u_sums.append(trace(power))

    elementary = [0] * (n + 1)
    elementary[0] = 1
    for m in range(1, n + 1):
        numerator = sum(
            (1 if i % 2 else -1) * elementary[m - i] * u_sums[i]
            for i in range(1, m + 1)
        )
        elementary[m] = numerator * pow(m, -1, MODULUS) % MODULUS
    characteristic = [0] * (n + 1)
    characteristic[n] = 1
    for m in range(1, n + 1):
        characteristic[n - m] = (
            (-1 if m % 2 else 1) * elementary[m]
        ) % MODULUS

    assert characteristic[:4] == [100064, 73101, 158769, 183313]
    ratios = [None] + [ratio(characteristic[i], characteristic[0], 2) for i in range(1, 4)]
    q1 = -ratios[1] % (P * P)
    q2 = (ratios[1] ** 2 - 2 * ratios[2]) % (P * P)
    q3 = (-ratios[1] ** 3 + 3 * ratios[1] * ratios[2] - 3 * ratios[3]) % (P * P)

    a2 = -7 * pow(12, -1, P * P) % (P * P)
    b2 = -5 * pow(54, -1, P * P) % (P * P)
    candidate_a = (a2 - 5 * (6 * q2 + 58 * a2)) % (P * P)
    candidate_b = (b2 - 7 * (10 * q3 + 6 * a2 * q1 + 116 * b2)) % (P * P)
    assert (candidate_a, candidate_b) == (885, 531)
    assert (valuation(candidate_a), valuation(candidate_b)) == (1, 1)

    # These valuations imply v_p(j)=1 and j/p=27 mod p, incompatible with
    # the mandatory canonical-quotient special fibre j(E^(p))=j(E)=7.
    candidate_j_div_p = 1728 * 4 * 15**3 * pow(27 * 9**2, -1, P) % P
    source_j = 21952 * pow(9, -1, P) % P
    assert candidate_j_div_p == 27
    assert source_j == 7
    return {
        "iterations": iteration,
        "u_characteristic_low_coefficients_mod_59_cubed": characteristic[:4],
        "negative_power_sums_mod_59_squared": [q1, q2, q3],
        "naive_velu_candidate_mod_59_squared": [candidate_a, candidate_b],
        "candidate_j_valuation": 1,
        "candidate_j_div_59_mod_59": candidate_j_div_p,
        "required_special_fibre_j_mod_59": source_j,
        "verdict": "REJECT: mandatory special-fibre check fails",
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")
