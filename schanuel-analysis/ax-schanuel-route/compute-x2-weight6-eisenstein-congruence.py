"""Compute the first Eisenstein congruence modulus for eta(tau)^12 on Gamma(2)."""

from math import comb, gcd


def eta12_coefficients(max_degree: int) -> list[int]:
    # With t=e^{pi*i*tau}, eta(tau)^12=t*prod_{n>=1}(1-t^{2n})^12.
    coeffs = [0] * (max_degree + 1)
    coeffs[0] = 1
    for n in range(1, max_degree // 2 + 1):
        step = 2 * n
        updated = coeffs[:]
        for exponent in range(step, max_degree + 1):
            total = 0
            for j in range(1, 13):
                shift = j * step
                if shift > exponent:
                    break
                total += (-1) ** j * comb(12, j) * coeffs[exponent - shift]
            updated[exponent] += total
        coeffs = updated
    return [0] + coeffs[:max_degree]


def primes_up_to(limit: int) -> list[int]:
    result = []
    for n in range(2, limit + 1):
        if all(n % p for p in range(2, int(n**0.5) + 1)):
            result.append(n)
    return result


def sigma_power(n: int, power: int) -> int:
    return sum(d**power for d in range(1, n + 1) if n % d == 0)


def main() -> None:
    limit = 97
    a = eta12_coefficients(limit)
    modulus = 0
    rows = []
    for p in primes_up_to(limit):
        if p == 2:
            continue
        difference = 1 + p**5 - a[p]
        modulus = gcd(modulus, abs(difference))
        rows.append((p, a[p], difference, modulus))

    for row in rows[:12]:
        print("p=%2d  a_p=%8d  (1+p^5)-a_p=%10d  running_gcd=%d" % row)
    print("final gcd through p<=%d: %d" % (limit, modulus))

    odd_indices = range(1, limit + 1, 2)
    bad = [n for n in odd_indices if (a[n] - sigma_power(n, 5)) % 256]
    if bad:
        print("first failures of full coefficient congruence:", bad[:12])
    else:
        print("a_n == sigma_5(n) (mod 256) for odd n<=%d" % limit)
    exact_gcd = 0
    for n in odd_indices:
        exact_gcd = gcd(exact_gcd, abs(a[n] - sigma_power(n, 5)))
    print("gcd of odd-index coefficient differences through n<=%d: %d" % (limit, exact_gcd))

    # Both forms have weight 6 and level 4.  The Sturm bound is
    # 6*[SL2(Z):Gamma0(4)]/12 = 3.  The odd Eisenstein stabilization is
    # (-E6(z)+33E6(2z)-32E6(4z))/504.
    sturm_bound = 3
    for n in range(1, sturm_bound + 1):
        eisenstein_coeff = sigma_power(n, 5) if n % 2 else 0
        assert (a[n] - eisenstein_coeff) % 256 == 0
    assert (a[3] - sigma_power(3, 5)) == -256
    print("Sturm check through degree 3 proves the global mod-256 congruence.")
    print("The q^3 difference is -256, so mod 512 already fails.")


if __name__ == "__main__":
    main()
