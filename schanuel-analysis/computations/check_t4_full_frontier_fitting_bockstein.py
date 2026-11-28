from pathlib import Path
from math import comb, factorial, prod

from flint import fmpz_mat
import sympy as sp

try:
    from computations.check_t4_variable_good_affine_augmented_bockstein import (
        coeff_vector,
        full_frontier_directions,
        good_seed,
        observation,
        row_hnf_lattice,
        W,
        Z,
    )
except ModuleNotFoundError:
    from check_t4_variable_good_affine_augmented_bockstein import (
        coeff_vector,
        full_frontier_directions,
        good_seed,
        observation,
        row_hnf_lattice,
        W,
        Z,
    )


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FULL-FRONTIER-FITTING-BOCKSTEIN-AUDIT.md"


def v2(n):
    n = abs(int(n))
    assert n
    return (n & -n).bit_length() - 1


def top_fitting_v2(rows):
    """v_2 of the top determinantal divisor of a full-row-rank matrix."""
    M = fmpz_mat(rows)
    S = M.snf()
    diagonal = [
        abs(int(S[i, i]))
        for i in range(min(S.nrows(), S.ncols()))
        if int(S[i, i])
    ]
    assert len(diagonal) == M.nrows()
    return sum(v2(d) for d in diagonal)


def fitting_certificate(A, B, T, R):
    C = observation(A, B, T, R)
    g0 = coeff_vector(good_seed(1), A, B)
    raw0 = C * g0
    assert all(int(x) % 16 == 0 for x in raw0)
    y0 = [int(x) // 16 for x in raw0]

    directions = []
    for poly in full_frontier_directions(A, B):
        raw = C * coeff_vector(poly, A, B)
        assert all(int(x) % 16 == 0 for x in raw)
        directions.append([int(x) // 16 for x in raw])

    rows = [
        [int(C[i, j]) for j in range(C.cols)]
        + [direction[i] for direction in directions]
        for i in range(C.rows)
    ]
    before = top_fitting_v2(rows)
    after = top_fitting_v2(
        [row + [y0[i]] for i, row in enumerate(rows)]
    )
    return before, after, len(directions)


def hnf_target_coordinates(A, B, T, R):
    C = observation(A, B, T, R)
    y0 = [int(x) // 16 for x in C * coeff_vector(good_seed(1), A, B)]
    directions = [
        [int(x) // 16 for x in C * coeff_vector(poly, A, B)]
        for poly in full_frontier_directions(A, B)
    ]
    rows = [
        [int(C[i, j]) for j in range(C.cols)]
        + [direction[i] for direction in directions]
        for i in range(C.rows)
    ]
    H = sp.Matrix(row_hnf_lattice(fmpz_mat(rows).transpose()))
    return sp.Matrix([y0]) * H.inv()


def translated_good_directions(A, B):
    G = good_seed(1)
    # deg_W(G)=18 and deg_Z(G)=3 in the coefficient convention used here.
    return [
        sp.expand(Z**q * W**t * G)
        for q in range(A - 2)
        for t in range(8, B - 18 + 1)
    ]


def translated_family_lifts(A, B, T, R):
    C = observation(A, B, T, R)
    G = good_seed(1)
    y0 = C * coeff_vector(G, A, B)
    extra = []
    for poly in translated_good_directions(A, B):
        value = C * coeff_vector(poly, A, B)
        assert all(int(x) % 16 == 0 for x in value)
        extra.append(value / 16)
    rows = [
        [int(C[i, j]) for j in range(C.cols)]
        + [int(value[i]) for value in extra]
        for i in range(C.rows)
    ]
    target = [int(x) // 16 for x in y0]
    lattice_rows = [
        [rows[i][j] for i in range(len(rows))]
        for j in range(len(rows[0]))
    ]
    base = row_hnf_lattice(fmpz_mat(lattice_rows))
    augmented = row_hnf_lattice(fmpz_mat(lattice_rows + [target]))
    return base == augmented


def test_hurwitz_divided_moment_and_shift_filtration():
    # mu_h(s)/16 = 2^(3h-3)(2^(h-1)-1)s^h.  Consequently a mask
    # difference has the displayed extra factor s^h-1.
    for h in range(1, 14):
        for s in range(1, 8):
            raw = (16 * s) ** h - 2 * (8 * s) ** h
            divided = 2 ** (3 * h - 3) * (2 ** (h - 1) - 1) * s**h
            assert raw // 16 == divided
            difference = divided - 2 ** (3 * h - 3) * (2 ** (h - 1) - 1)
            assert difference == (
                2 ** (3 * h - 3) * (2 ** (h - 1) - 1) * (s**h - 1)
            )

    # Ordinary Z^q shifts have falling-factorial, generally nonunit,
    # diagonal pivots.  This is the source of the filtered loss.
    falling = lambda h, q: 1 if q == 0 else __import__("math").prod(
        range(h - q + 1, h + 1)
    )
    assert falling(8, 1) == 8
    assert v2(falling(10, 2)) == 1
    assert v2(falling(12, 4)) == 3


def test_first_exact_fitting_failure():
    # There is one direction, K_(0,2), in this box.  At T=40 it still
    # cancels the target; at T=41 a residual order-two class appears.
    assert fitting_certificate(3, 34, 40, 2) == (464, 464, 1)
    assert fitting_certificate(3, 34, 41, 2) == (494, 493, 1)
    coordinates = hnf_target_coordinates(3, 34, 41, 2)
    fractional = [
        (i, coordinates[0, i].q)
        for i in range(coordinates.cols)
        if coordinates[0, i].q != 1
    ]
    assert fractional == [(41, 2)]


def test_translated_same_mark_repair():
    directions = translated_good_directions(3, 34)
    assert len(directions) == 9
    # Every direction starts above the fixed low old-node mark.
    assert all(min(j for _, j in sp.Poly(P, Z, W).monoms()) >= 8 for P in directions)
    # The translated family repairs the first failure of the scale-only
    # family.  This is a fixed certificate, not an active-scale proof.
    assert translated_family_lifts(3, 34, 41, 2)

    # Consecutive translations and the finite-difference basis generate the
    # same integral polynomial lattice (unitriangular binomial transform).
    monomials = [W ** (8 + i) for i in range(5)]
    differences = [sp.expand(W**8 * (W - 1) ** k) for k in range(5)]
    power_coeffs = sp.Matrix(
        [[sp.Poly(P, W).coeff_monomial(W ** (8 + i)) for P in differences] for i in range(5)]
    )
    assert abs(int(power_coeffs.det())) == 1


def test_newton_leading_layers_and_deficit():
    C = observation(3, 34, 9, 3)
    G = coeff_vector(good_seed(1), 3, 34)
    values = [int(x) // 16 for x in C * G]
    assert values[:8] == [0] * 8
    assert values[8] == -71232
    assert values[9:11] == [0, 0]
    assert values[11] == -240
    assert v2(values[8]) == v2(factorial(8)) - 1 == 6
    assert v2(values[11]) == 4

    # In the Newton basis, a longitudinal leading pivot at total order n
    # is n!/8! times the first divided jet.  It is exactly one 2 below the
    # ordinary factorial Smith layer.  The transverse leading pivot lies
    # three powers of two above its ordinary factorial layer.
    for n in range(8, 30):
        pivot = factorial(n) // factorial(8) * values[8]
        assert v2(pivot) == v2(factorial(n)) - 1
    for n in range(2, 30):
        pivot = factorial(n) // factorial(2) * values[11]
        assert v2(pivot) == v2(factorial(n)) + 3

    A, B = 100, 70
    q_max = A - 3
    k_max = B - 26
    distinct_total_orders = q_max + k_max + 1
    assert distinct_total_orders == A + B - 28


def test_confluent_toeplitz_factorization():
    A, B, T, R = 5, 40, 20, 12
    C = observation(A, B, T, R)
    G_poly = good_seed(1)
    base = C * coeff_vector(G_poly, A, B)
    u = [int(base[h]) // 16 for h in range(T)]
    v = [int(base[T + a]) // 16 for a in range(R)]

    for q, t in [(0, 8), (1, 9), (2, 11)]:
        direction = sp.expand(Z**q * W**t * G_poly)
        actual = C * coeff_vector(direction, A, B)
        for h in range(T):
            if h < q:
                predicted = 0
            else:
                n = h - q
                predicted = prod(range(h - q + 1, h + 1)) if q else 1
                predicted *= sum(comb(n, k) * t ** (n - k) * u[k] for k in range(n + 1))
            assert int(actual[h]) // 16 == predicted
        for a in range(R):
            if a < q:
                predicted = 0
            else:
                n = a - q
                predicted = prod(range(a - q + 1, a + 1)) if q else 1
                predicted *= sum(
                    comb(n, k) * t ** (n - k) * (v[k] + t * u[k])
                    for k in range(n + 1)
                )
            assert int(actual[T + a]) // 16 == predicted

    # The shifted Toeplitz factor has diagonal entries C(r+8,8)u_8.
    for r in range(12):
        diagonal = comb(r + 8, 8) * u[8]
        assert v2(diagonal) == 6 + v2(comb(r + 8, 8))


def confluent_minor_formula(nodes, multiplicities):
    size = sum(multiplicities)
    columns = []
    for t, multiplicity in zip(nodes, multiplicities):
        for q in range(multiplicity):
            columns.append([
                0 if r < q else factorial(r) // factorial(r - q) * t ** (r - q)
                for r in range(size)
            ])
    matrix = sp.Matrix(size, size, lambda r, c: columns[c][r])
    predicted = 1
    for multiplicity in multiplicities:
        for q in range(multiplicity):
            predicted *= factorial(q)
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            predicted *= (nodes[j] - nodes[i]) ** (
                multiplicities[i] * multiplicities[j]
            )
    return int(matrix.det()), predicted


def collision_energy(nodes):
    return sum(v2(nodes[j] - nodes[i]) for i in range(len(nodes)) for j in range(i + 1, len(nodes)))


def test_parameterized_confluent_minor_and_collision_minimum():
    for nodes, multiplicities in [
        ([0, 1, 2], [2, 2, 2]),
        ([8, 9, 10, 11], [1, 2, 3, 2]),
        ([3, 7, 12], [3, 1, 2]),
    ]:
        determinant, predicted = confluent_minor_formula(nodes, multiplicities)
        assert abs(determinant) == abs(predicted)

    # For n distinct integers, the energy is the sum over 2-adic residue
    # collisions.  Consecutive nodes balance every residue partition and
    # minimize it.  Exhaustion here only checks the fixed examples used by
    # the report; the proof is the convex residue-count argument.
    import itertools

    for n in range(2, 6):
        consecutive = collision_energy(list(range(n)))
        tested = [collision_energy(list(choice)) for choice in itertools.combinations(range(9), n)]
        assert consecutive == min(tested)

    # Equal multiplicity m gives the exact valuation n F(m)+m^2 E(n).
    n, m = 5, 4
    determinant, _ = confluent_minor_formula(list(range(8, 8 + n)), [m] * n)
    factorial_part = n * sum(v2(factorial(q)) for q in range(m))
    assert v2(determinant) == factorial_part + m * m * collision_energy(list(range(n)))


def shifted_stirling_block(rows, bound):
    # Shift 8 is omitted: multiplication by exp(8z) is a unimodular Pascal
    # row operation and does not alter Smith factors.
    return fmpz_mat([
        [
            (factorial(r) // factorial(r - q) if r >= q else 0)
            * (
                sum((-1) ** (k - i) * comb(k, i) * i ** (r - q) for i in range(k + 1))
                if r >= q else 0
            )
            for q in range(bound)
            for k in range(bound)
        ]
        for r in range(rows)
    ])


def test_universal_mod16_shallow_smith_block():
    block = shifted_stirling_block(36, 6)
    S = block.snf()
    valuations = [v2(abs(int(S[i, i]))) for i in range(36)]
    assert valuations[:12] == [0] * 4 + [1] * 4 + [3] * 4
    assert all(value >= 4 for value in valuations[12:])

    # q!k! is divisible by 16 outside the universal 6 by 6 block.
    assert v2(factorial(6)) >= 4

    # The longitudinal divided seed has a common factor 2^5, while the
    # transverse seed has only 2^4.  Thus shallow matching is not closure.
    C = observation(3, 34, 40, 3)
    values = [int(x) // 16 for x in C * coeff_vector(good_seed(1), 3, 34)]
    longitudinal = [v2(x) for x in values[:40] if x]
    transverse = [v2(x) for x in values[40:] if x]
    assert min(longitudinal) == 5
    assert min(transverse) == 4


def test_longitudinal_seed_divided_power_initial_form():
    G = sp.Poly(good_seed(1), Z, W)
    terms = [(int(c), i, j) for (i, j), c in G.terms()]

    def raw_jet_mod(h, modulus=1024):
        total = 0
        for coefficient, i, j in terms:
            if h < i or (j == 0 and h > i):
                continue
            falling = factorial(h) // factorial(h - i)
            total += coefficient * falling * pow(j, h - i, modulus)
        return total % modulus

    # Modulo 1024 the odd-frequency terms have period dividing 1024 after
    # including the degree-three falling factorials; even frequencies die
    # after a bounded transient.  Two complete periods certify the formula.
    for h in range(2048 + 8):
        value = raw_jet_mod(h)
        assert value % 512 == 0
        expected_odd = h >= 8 and h % 8 in (2, 3, 4, 5)
        assert bool((value // 512) & 1) is expected_odd

    # In Gamma(F_2), gamma_n is the squarefree monomial indexed by the one
    # bits of n.  Direct support comparison verifies the stated factorization
    # in a power-of-two truncation without constructing a matrix.
    for m in range(4, 9):
        T = 1 << m
        support = {h for h in range(T) if h >= 8 and h % 8 in (2, 3, 4, 5)}
        factored = set()
        for high_mask in range(1, 1 << (m - 3)):
            high = high_mask << 3
            for low in (2, 3, 4, 5):
                factored.add(high | low)
        assert support == factored


def test_target_first_translated_direction_mod8_alignment():
    A, B, T, R = 3, 34, 45, 8
    C = observation(A, B, T, R)
    G_poly = good_seed(1)
    target = C * coeff_vector(G_poly, A, B) / 16
    translated = C * coeff_vector(sp.expand(W**8 * G_poly), A, B) / 16
    assert all((int(translated[i]) - int(target[i])) % 8 == 0 for i in range(C.rows))


def test_report_status():
    text = REPORT.read_text(encoding="utf-8")
    for marker in [
        "FITTING_BOCKSTEIN_CRITERION:                 PROVED",
        "UNCONDITIONAL_FULL_FRONTIER_SURJECTIVITY:    FALSE",
        "ACTIVE_SCALE_FULL_FRONTIER_SURJECTIVITY:     OPEN",
        "TRANSLATED_SAME_MARK_ENLARGEMENT:             PROVED_GOOD",
        "TRANSLATED_ACTIVE_FITTING_EQUALITY:           OPEN",
        "NEWTON_ORDER_FLAG_BINARY_LAYERS:              A+B-28",
        "ACTIVE_ORDER_FLAG_LONGITUDINAL_DEFICIT:       T-A-B+O(1)",
        "SPECTRAL_SMITH_MATCHING_BEYOND_ORDER_FLAG:    OPEN",
        "CONFLUENT_TOEPLITZ_FACTORIZATION:             PROVED",
        "SHIFTED_STIRLING_FITTING_COMPARISON:          OPEN",
        "PARAMETERIZED_CONFLUENT_MINOR:                PROVED",
        "PREFIX_MINOR_CONSECUTIVE_COLLISION_MINIMAL:   PROVED",
        "UNIT_MINOR_ROUTE:                             FALSE",
        "GLOBAL_QT_FITTING_OPTIMIZATION:               OPEN",
        "MOD16_UNIVERSAL_QK_BLOCK:                     PROVED",
        "LONGITUDINAL_M_C_SHALLOW_SMITH_MATCH:         PROVED",
        "UNIVERSAL_SHALLOW_SPECTRUM:                   1^4,2^4,8^4",
        "AUGMENTED_SHIFTED_WINDOW_FITTING:             OPEN",
        "LONGITUDINAL_SEED_DP_INITIAL_FORM:            PROVED",
        "POWER2_SEED_CONVOLUTION_MOD2_RANK:            T/4",
        "SEED_CONVOLUTION_UNIT_ROUTE:                  FALSE",
        "TARGET_T8_DIRECTION_MULTIPLIER_MOD8_ALIGNMENT: PROVED",
        "MOD2_SEED_RANK_DEFICIT_SEPARATES_TARGET:      FALSE",
        "ROY_SMALL_HITTING_AUDITED_AFTER_THIS_STEP:   NO",
        "SCHANUEL_PROVED:                             FALSE",
    ]:
        assert marker in text


if __name__ == "__main__":
    test_hurwitz_divided_moment_and_shift_filtration()
    test_first_exact_fitting_failure()
    test_translated_same_mark_repair()
    test_newton_leading_layers_and_deficit()
    test_confluent_toeplitz_factorization()
    test_parameterized_confluent_minor_and_collision_minimum()
    test_universal_mod16_shallow_smith_block()
    test_longitudinal_seed_divided_power_initial_form()
    test_target_first_translated_direction_mod8_alignment()
    test_report_status()
    print("PASS: full-frontier Fitting/Bockstein audit")
