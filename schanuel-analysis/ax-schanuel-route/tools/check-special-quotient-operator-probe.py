"""Finite-field probe for the special quotient function in Note 1784.

This is a reproducible operator-discovery audit, not a proof over Q(q).
"""

from flint import nmod_mat, nmod_poly


PRIMES = (1_000_000_007, 1_000_000_009)
TERM_COUNT = 900
SHIFT_ORDER = 46
N_DEGREE = 10
TRAIN_TERMS = 620


def legendre_solution(parameter, first, second, count, prime):
    values = [first, second]
    for n in range(1, count - 1):
        values.append(
            ((2 * n + 1) * parameter * values[-1] - n * values[-2])
            * pow(n + 1, prime - 2, prime)
            % prime
        )
    return values


def trace_polynomials(count, prime):
    """Coefficient arrays of t_n(y)=x^n+(x/(x-1))^n."""
    traces = [[2], [0, 1]]
    for _ in range(2, 2 * count + 1):
        previous, older = traces[-1], traces[-2]
        current = [0] * (max(len(previous), len(older)) + 1)
        for degree, value in enumerate(previous):
            current[degree + 1] = (current[degree + 1] + value) % prime
        for degree, value in enumerate(older):
            current[degree + 1] = (current[degree + 1] - value) % prime
        traces.append(current)
    return traces


def quotient_components(prime, count=TERM_COUNT):
    needed = 2 * count + 1
    u3 = legendre_solution(3, 1, 3, needed, prime)
    u5 = legendre_solution(5, 1, 5, needed, prime)
    v3 = legendre_solution(3, 0, 1, needed, prime)
    v5 = legendre_solution(5, 0, 1, needed, prime)
    base = [
        (v3[n] * v3[n] * u5[n] + v3[n] * v5[n] * u3[n]) % prime
        for n in range(needed)
    ]
    algebraic = [u3[n] * u3[n] % prime * u5[n] % prime for n in range(needed)]
    traces = trace_polynomials(count, prime)

    def transform(coefficients):
        return [
            sum(coefficients[n] * traces[n][m] for n in range(m, 2 * m + 1))
            % prime
            for m in range(count)
        ]

    return transform(base), transform(algebraic)


def specialize(base, algebraic, q, prime):
    return [(left - q * right) % prime for left, right in zip(base, algebraic)]


def recurrence_matrix(sequence, shift_order, degree, rows, prime):
    data = [
        pow(n, j, prime) * sequence[n + shift] % prime
        for n in range(rows)
        for shift in range(shift_order + 1)
        for j in range(degree + 1)
    ]
    return nmod_mat(rows, (shift_order + 1) * (degree + 1), data, prime)


def candidate_kernel(sequence, prime):
    rows = TRAIN_TERMS - SHIFT_ORDER
    matrix = recurrence_matrix(sequence, SHIFT_ORDER, N_DEGREE, rows, prime)
    kernel, nullity = matrix.nullspace()
    assert nullity == 1
    vector = [int(kernel[index, 0]) for index in range(kernel.nrows())]
    scale = pow(next(value for value in vector if value), prime - 2, prime)
    return [value * scale % prime for value in vector], rows


def verify_relation(sequence, vector, first_n, prime):
    for n in range(first_n, len(sequence) - SHIFT_ORDER):
        value = sum(
            vector[shift * (N_DEGREE + 1) + degree]
            * pow(n, degree, prime)
            * sequence[n + shift]
            for shift in range(SHIFT_ORDER + 1)
            for degree in range(N_DEGREE + 1)
        )
        assert value % prime == 0


def leading_polynomial(vector, prime):
    # Sum_k lc(a_k) y^(r-k), the theta^10 coefficient.
    return nmod_poly(
        [vector[k * (N_DEGREE + 1) + N_DEGREE] for k in range(SHIFT_ORDER, -1, -1)],
        prime,
    )


def main():
    reports = []
    for prime, discovery_q in zip(PRIMES, (2, 7)):
        base, algebraic = quotient_components(prime)
        discovery = specialize(base, algebraic, discovery_q, prime)
        vector, training_rows = candidate_kernel(discovery, prime)
        verify_relation(discovery, vector, training_rows, prime)

        # The same normalized candidate works for independent q-values.
        for q in (2, 7, 12345):
            verify_relation(specialize(base, algebraic, q, prime), vector, 0, prime)

        leading = leading_polynomial(vector, prime)
        assert leading.degree() == 46
        genuine_quadratic = nmod_poly([-1, -88, 8], prime)
        genuine_quartic = nmod_poly([1, 112752, 917232, -196992, 576], prime)
        y_minus_four = nmod_poly([-4, 1], prime) ** 5
        remainder = leading
        for divisor in (genuine_quadratic, genuine_quartic, y_minus_four):
            remainder, residual = divmod(remainder, divisor)
            assert residual == 0
        assert remainder.degree() == 35
        factor_degrees = [(factor.degree(), exponent) for factor, exponent in remainder.factor()[1]]
        reports.append((prime, len(discovery) - SHIFT_ORDER - training_rows,
                        factor_degrees))

        if prime == PRIMES[0]:
            # No recurrence in either containing rectangle. Hence the full
            # boxes (shift <=45, degree <=10) and (shift <=80, degree <=9)
            # are empty modulo this prime.
            lower_shift = recurrence_matrix(discovery, 45, 10, TERM_COUNT - 45, prime)
            assert lower_shift.rank() == lower_shift.ncols()
            lower_degree = recurrence_matrix(discovery, 80, 9, TERM_COUNT - 80, prime)
            assert lower_degree.rank() == lower_degree.ncols()

    print("special quotient operator probe: ok")
    print("candidate: shift order 46, polynomial n-degree / ODE order 10")
    print("excluded boxes mod 1000000007: (shift<=45, degree<=10), (shift<=80, degree<=9)")
    for prime, holdout, factor_degrees in reports:
        print(f"prime {prime}: holdout rows={holdout}, extra-factor degrees={factor_degrees}")


if __name__ == "__main__":
    main()
