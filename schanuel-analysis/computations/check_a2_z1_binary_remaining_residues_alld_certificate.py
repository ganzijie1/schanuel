"""All-d binary leading-form certificates for rho=0,1,3."""

from __future__ import annotations

from pathlib import Path
import importlib.util

import sympy as sy


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-BINARY-REMAINING-RESIDUES-ALLD-CERTIFICATE.md"
EXPANDED_FILE = ROOT / "computations" / "check_a2_z1_expanded_boundary_closure_e3.py"
REDUCTION_FILE = ROOT / "computations" / "check_a2_z1_two_primary_binary_hasse_reduction.py"


def bit(value: int, order: int) -> int:
    return (1, value & 1, (value * (value - 1) // 2) & 1)[order]


UCOEF = {
    0: [(-4, 0, (1, 3, 3)), (-8, 4, (1, 1, 1)),
        (-12, 8, (-3, -2, -3)), (-16, 12, (-7, -5, -5))],
    1: [(-1, 0, (1, 3, 3)), (-5, 4, (1, 2, 2)),
        (-9, 8, (0, 0, 0)), (-13, 12, (-4, -4, -2))],
    3: [(7, 0, (3, 3, 3)), (3, 4, (3, 3, 4)),
        (-1, 8, (3, 3, 4)), (-5, 12, (3, 3, 3))],
}
VCOEF = {
    0: [(-4, 4, (-1, -1, -1)), (-8, 8, (-4, -4, -4)),
        (-12, 12, (-7, -7, -5)), (-16, 16, (-11, -10, -10))],
    1: [(-1, 1, (-1, -1, -1)), (-5, 5, (-3, -2, -3)),
        (-9, 9, (-5, -5, -5)), (-13, 13, (-8, -8, -7))],
    3: [(7, -7, (-3, -3, -3)), (3, -3, (-3, -2, -1)),
        (-1, 1, (-3, -2, -2)), (-5, 5, (-3, -3, -3))],
}
ROW_TAIL = {
    0: [(-3, 0, 1), (-3, 1, 3), (-3, 2, 5)],
    1: [(-2, 0, 1), (-2, 1, 3), (-2, 2, 5)],
    3: [(0, 1, 2), (0, 2, 4), (0, 3, 6)],
}
COLUMN_TAIL = {
    0: [(-4, -4, -4), (-4, -3, -1), (-4, -2, 0)],
    1: [(-4, -4, -4), (-4, -3, -2), (0, 0, 0)],
    3: [(-3, -3, -3), (-3, -2, -1), (-3, -1, 0)],
}
COLUMN_HEAD = {
    0: [(-8, 4, 3), (-8, 8, -3), (-8, 12, -7)],
    1: [(-8, 1, 2), (-8, 5, -2), (-8, 9, -5)],
    3: [(-8, -7, 0), (-8, -3, -1), (-8, 1, -2)],
}


def row_generic(rho, d, s, r, a):
    aa, bb, cc = UCOEF[rho][r]
    return -8*s*s + 16*s*d + aa*s + bb*d + cc[a]


def column_generic(rho, d, t, h, k):
    aa, bb, cc = VCOEF[rho][h]
    return -8*t*t + 16*t*d - 8*d*d + aa*t + bb*d + cc[k]


def row_potential(rho: int, d: int, j: int, a: int) -> int:
    n = 4*d + rho
    if rho == 0 and j == 0:
        return 4
    if rho == 1 and j == 0:
        return (0, 4, 4)[a]
    if rho == 1 and j == 1:
        return 4*d + (0, 2, 2)[a]
    if rho == 3 and j == 1:
        return 4*d + 3
    if j >= n - 3:
        linear = {0: -4, 1: -1, 3: 7}[rho]
        return 8*d*d + linear*d + ROW_TAIL[rho][j-(n-3)][a]
    s, r = divmod(j, 4)
    return int(row_generic(rho, d, s, r, a))


def column_potential(rho: int, d: int, m: int, k: int) -> int:
    n = 4*d + rho
    if m < 3:
        aa, bb, cc = COLUMN_HEAD[rho][m]
        return aa*d*d + bb*d + cc
    if m >= n - 3:
        return COLUMN_TAIL[rho][m-(n-3)][k]
    t, h = divmod(m, 4)
    return int(column_generic(rho, d, t, h, k))


def integer_quadratic_minimum(poly, variable, lower=None, upper=None) -> int:
    poly = sy.Poly(sy.expand(poly), variable)
    assert poly.degree() <= 2
    aa = int(poly.coeff_monomial(variable**2))
    bb = int(poly.coeff_monomial(variable))
    cc = int(poly.coeff_monomial(1))
    if aa == 0:
        assert bb == 0
        return cc
    assert aa > 0
    center = (-bb) // (2*aa)
    candidates = {center-2, center-1, center, center+1, center+2}
    if lower is not None:
        candidates.add(lower)
    if upper is not None:
        candidates.add(upper)
    candidates = {z for z in candidates
                  if (lower is None or z >= lower) and (upper is None or z <= upper)}
    return min(int(poly.eval(z)) for z in candidates)


def special_row(rho, d, kind, index, a):
    n = 4*d + rho
    j = index if kind == "head" else n + index
    if kind == "head":
        if rho == 0 and j == 0:
            return j, sy.Integer(4)
        if rho == 1 and j == 0:
            return j, sy.Integer((0, 4, 4)[a])
        if rho == 1 and j == 1:
            return j, 4*d + (0, 2, 2)[a]
        if rho == 3 and j == 1:
            return j, 4*d + 3
        s, r = divmod(index, 4)
        return j, row_generic(rho, d, s, r, a)
    linear = {0: -4, 1: -1, 3: 7}[rho]
    return j, 8*d*d + linear*d + ROW_TAIL[rho][index+3][a]


def special_column(rho, d, kind, index, k):
    n = 4*d + rho
    m = index if kind == "head" else n + index
    if kind == "head":
        aa, bb, cc = COLUMN_HEAD[rho][index]
        return m, aa*d*d + bb*d + cc
    return m, sy.Integer(COLUMN_TAIL[rho][index+3][k])


def check_symbolic_dual_feasibility() -> None:
    d, s, t, x, q = sy.symbols("d s t x q", integer=True)
    for rho in (0, 1, 3):
        # Interior/interior edges depend only on x=s+t-d.
        for r in range(4):
            for a in range(3):
                for h in range(4):
                    for k in range(3):
                        if not (bit(h, a) & bit(r, k)):
                            continue
                        expr = ((4*s+r)*(4*t+h)
                                - row_generic(rho, d, s, r, a)
                                - column_generic(rho, d, t, h, k))
                        reduced = sy.expand(expr.subs(t, x+d-s))
                        assert not (reduced.free_symbols - {x})
                        assert integer_quadratic_minimum(reduced, x) >= 0, (rho,r,a,h,k,reduced)

        specials = (("head", 0), ("head", 1), ("head", 2),
                    ("tail", -3), ("tail", -2), ("tail", -1))
        # Special row / generic column.  Head rows use x=t-d; tail rows x=t.
        for kind, index in specials:
            for a in range(3):
                j, uu = special_row(rho, d, kind, index, a)
                for h in range(4):
                    for k in range(3):
                        if not (bit(h, a) & bit(int(sy.expand(j).subs(d, 4)) % 4, k)):
                            continue
                        expr = j*(4*t+h) - uu - column_generic(rho, d, t, h, k)
                        reduced = sy.expand(expr.subs(t, x+d if kind == "head" else x))
                        assert not (reduced.free_symbols - {x})
                        lower = None if kind == "head" else (1 if h < 3 else 0)
                        upper = (rho-4-h)//4 if kind == "head" else None
                        assert integer_quadratic_minimum(reduced, x, lower, upper) >= 0, ("RG",rho,kind,index,a,h,k,reduced)

        # Generic row / special column.  Head columns use x=s-d; tails x=s.
        for kind, index in specials:
            for k in range(3):
                m, vv = special_column(rho, d, kind, index, k)
                for r in range(4):
                    for a in range(3):
                        if not (bit(int(sy.expand(m).subs(d, 4)) % 4, a) & bit(r, k)):
                            continue
                        expr = (4*s+r)*m - row_generic(rho, d, s, r, a) - vv
                        reduced = sy.expand(expr.subs(s, x+d if kind == "head" else x))
                        assert not (reduced.free_symbols - {x})
                        lower = None if kind == "head" else (1 if r < 3 else 0)
                        upper = (rho-4-r)//4 if kind == "head" else None
                        assert integer_quadratic_minimum(reduced, x, lower, upper) >= 0, ("GC",rho,kind,index,k,r,a,reduced)

        # The 36 boundary pairs are polynomials in q=d-4 with nonnegative
        # coefficients, which proves them for every d>=4.
        for rkind, ri in specials:
            for a in range(3):
                j, uu = special_row(rho, d, rkind, ri, a)
                for ckind, ci in specials:
                    for k in range(3):
                        m, vv = special_column(rho, d, ckind, ci, k)
                        jmod = int(sy.expand(j).subs(d, 4)) % 4
                        mmod = int(sy.expand(m).subs(d, 4)) % 4
                        if not (bit(mmod, a) & bit(jmod, k)):
                            continue
                        poly = sy.Poly(sy.expand((j*m-uu-vv).subs(d, q+4)), q)
                        assert all(int(c) >= 0 for c in poly.all_coeffs())


def objective(rho: int, d: int) -> int:
    n = 4*d + rho
    return (sum(row_potential(rho, d, j, a) for j in range(n) for a in range(3))
            + sum(column_potential(rho, d, m, k) for m in range(n) for k in range(3)))


def matrix_layers(rho: int, d: int):
    n = 4*d + rho
    size = 3*n
    zero, one = [], []
    for j in range(n):
        for a in range(3):
            z = o = 0
            for m in range(n):
                for k in range(3):
                    if not (bit(m, a) & bit(j, k)):
                        continue
                    degree = j*m-row_potential(rho, d, j, a)-column_potential(rho, d, m, k)
                    assert degree >= 0
                    if degree == 0:
                        z |= 1 << (3*m+k)
                    elif degree == 1:
                        o |= 1 << (3*m+k)
            zero.append(z)
            one.append(o)
    return zero, one, size


def rref(rows: list[int], width: int):
    rows = rows[:]
    pivots, cursor = [], 0
    for column in range(width):
        pivot = next((i for i in range(cursor, len(rows)) if (rows[i] >> column) & 1), None)
        if pivot is None:
            continue
        rows[cursor], rows[pivot] = rows[pivot], rows[cursor]
        for i in range(len(rows)):
            if i != cursor and ((rows[i] >> column) & 1):
                rows[i] ^= rows[cursor]
        pivots.append(column)
        cursor += 1
    return rows, pivots


def nullspace(rows: list[int], width: int) -> list[int]:
    reduced, pivots = rref(rows, width)
    answer = []
    for free in range(width):
        if free in pivots:
            continue
        vector = 1 << free
        for i, pivot in enumerate(pivots):
            if (reduced[i] >> free) & 1:
                vector |= 1 << pivot
        answer.append(vector)
    return answer


def basis(vectors: list[int], width: int) -> list[int]:
    reduced, pivots = rref(vectors, width)
    return reduced[:len(pivots)]


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def image(rows: list[int], vector: int) -> int:
    return sum(dot(row, vector) << i for i, row in enumerate(rows))


def has_perfect_matching(rows: list[int], size: int):
    owner = [-1]*size
    def augment(i, seen):
        available = rows[i]
        while available:
            low = available & -available
            column = low.bit_length()-1
            available ^= low
            if seen[column]:
                continue
            seen[column] = True
            if owner[column] < 0 or augment(owner[column], seen):
                owner[column] = i
                return True
        return False
    assert all(augment(i, [False]*size) for i in range(size))
    return {(i//3, i%3, c//3, c%3) for c, i in enumerate(owner)}


REWRITES = {
    0: (
        ((4,0,-3,0),(6,1,-1,2),(7,1,-3,2)),
        ((0,0,1,0),(0,1,3,0),(0,2,2,0),(1,0,1,1),(1,1,3,1),(1,2,2,1),
         (2,0,0,2),(2,1,3,2),(2,2,2,2),(3,0,0,1),(3,1,1,2),(3,2,-1,2),
         (4,0,0,0),(6,1,-3,2),(7,1,-3,0))),
    1: (
        ((4,1,-2,0),(4,2,-3,0),(6,0,-1,2),(6,1,-4,2),(6,2,-2,2),(7,2,-3,2)),
        ((0,0,3,0),(0,1,2,0),(0,2,1,0),(1,0,3,1),(1,1,2,1),(1,2,1,1),
         (2,0,3,2),(2,1,0,2),(2,2,2,2),(3,0,-1,2),(3,1,0,1),(3,2,1,2),
         (4,1,0,0),(4,2,-2,0),(6,0,-4,2),(6,1,-2,2),(6,2,-3,2),(7,2,-3,0))),
    3: (
        ((4,0,-3,0),(4,1,-2,0),(6,2,-1,2),(7,0,-4,2)),
        ((0,0,1,0),(0,1,2,0),(0,2,3,0),(1,0,1,1),(1,1,2,1),(1,2,3,1),
         (2,0,1,2),(2,1,2,2),(2,2,3,2),(3,0,0,2),(3,1,0,1),(3,2,-1,2),
         (4,0,-2,0),(4,1,0,0),(6,2,-4,2),(7,0,-3,0))),
}


def check_primal_rewrites() -> None:
    # Finite base plus a translation-identical rewrite proves a zero-edge
    # perfect matching at every later d.
    for rho in (0, 1, 3):
        zero, _, size = matrix_layers(rho, 4)
        matching = has_perfect_matching(zero, size)
        removed, added = REWRITES[rho]
        for d in range(4, 9):
            n = 4*d + rho
            shifted = {(j+4, a, m, k) for j, a, m, k in matching}
            absolute_removed = {(j,a,n+off,k) for j,a,off,k in removed}
            absolute_added = {(j,a,n+off,k) for j,a,off,k in added}
            assert absolute_removed <= shifted
            matching = (shifted-absolute_removed) | absolute_added
            target_n = n+4
            assert len(matching) == 3*target_n
            assert {(j,a) for j,a,_,_ in matching} == {(j,a) for j in range(target_n) for a in range(3)}
            assert {(m,k) for _,_,m,k in matching} == {(m,k) for m in range(target_n) for k in range(3)}
            assert all(bit(m,a) & bit(j,k) for j,a,m,k in matching)
            assert all(j*m-row_potential(rho,d+1,j,a)-column_potential(rho,d+1,m,k) == 0
                       for j,a,m,k in matching)
        # Every edge required by the next rewrite is the shifted image of an
        # edge just added, so the checked set identity iterates indefinitely.
        assert {(j-4,a,off+4,k) for j,a,off,k in removed} <= set(added)


def compressed_nullity(rho: int, d: int):
    zero, _, size = matrix_layers(rho, d)
    n = 4*d+rho
    chunks = []
    if rho:
        chunks.append(list(range(12*d, 3*n)))
    chunks += [list(range(12*t, 12*(t+1))) for t in reversed(range(d))]
    row_chunks = [list(range(12*s, 12*(s+1))) for s in range(d)]
    if rho:
        row_chunks.append(list(range(12*d, 3*n)))
    owner = {c:q for q,ch in enumerate(chunks) for c in ch}
    row_q = [sorted({owner[c] for i in rr for c in range(size) if (zero[i]>>c)&1})
             for rr in row_chunks]
    state_q, state_basis, kernel, records = [], [], 0, []
    for si, rr in enumerate(row_chunks):
        active_q = sorted(set(state_q) | set(row_q[si]))
        offsets, width = {}, 0
        for q in active_q:
            offsets[q] = width
            width += len(chunks[q])
        old_positions = [offsets[q]+p for q in state_q for p in range(len(chunks[q]))]
        constraints = []
        for relation in nullspace(state_basis, len(old_positions)):
            constraints.append(sum(((relation>>p)&1) << newp for p,newp in enumerate(old_positions)))
        cmap = {c:offsets[q]+p for q in active_q for p,c in enumerate(chunks[q])}
        for i in rr:
            constraints.append(sum(((zero[i]>>c)&1) << new for c,new in cmap.items()))
        solutions = nullspace(constraints, width)
        future = {q for qq in row_q[si+1:] for q in qq}
        keep_q = [q for q in active_q if q in future]
        keep = [offsets[q]+p for q in keep_q for p in range(len(chunks[q]))]
        projected = [sum(((v>>old)&1)<<p for p,old in enumerate(keep)) for v in solutions]
        state_basis = basis(projected, len(keep))
        state_q = keep_q
        increment = len(solutions)-len(state_basis)
        kernel += increment
        records.append((len(state_basis), increment, tuple(state_basis)))
    return kernel, records


def check_finite_state_rank_recurrence() -> None:
    # The middle record is literally fixed under the ordinary block update.
    # Boundary records have fixed lengths, hence these assertions are an
    # induction on the number of repeated middle blocks, not a rank scan.
    for rho in (0, 1, 3):
        kernel, records = compressed_nullity(rho, 8)
        if rho == 0:
            stable = records[1][2]
            assert all(record[:2] == (12,0) and record[2] == stable for record in records[1:-2])
            assert records[-1][:2] == (0,0) and kernel == 0
        elif rho == 1:
            stable = records[1][2]
            assert all(record[:2] == (15,0) and record[2] == stable for record in records[1:-2])
            assert records[-2][:2] == (3,0) and records[-1][:2] == (0,0) and kernel == 0
        else:
            stable = records[1][2]
            assert records[1][:2] == (9,1)
            assert all(record[:2] == (9,0) and record[2] == stable for record in records[2:-2])
            assert records[-1][:2] == (0,1) and kernel == 2
    # Independent short instances cover the cases before a middle repeat.
    for d in range(4, 8):
        assert compressed_nullity(0,d)[0] == 0
        assert compressed_nullity(1,d)[0] == 0
        assert compressed_nullity(3,d)[0] == 2


def rho3_bases(d: int):
    n = 4*d+3
    def vector(labels):
        return sum(1 << (3*j+a) for j,a in labels)
    right = [
        vector(((3,0),(3,2))),
        vector(((n-4,1),(n-4,2),(n-1,2))),
    ]
    left = [
        vector(((0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(3,0),(3,2),(6,1))),
        vector((j,a) for j in range(n-4,n) for a in (1,2)),
    ]
    return right, left


def check_rho3_first_bockstein() -> None:
    for d in range(4, 25):
        zero, one, size = matrix_layers(3, d)
        right, left = rho3_bases(d)
        columns = [sum(((zero[i]>>j)&1)<<i for i in range(size)) for j in range(size)]
        assert all(image(zero, v) == 0 for v in right)
        assert all(image(columns, v) == 0 for v in left)
        matrix = [[dot(l, image(one, r)) for r in right] for l in left]
        assert matrix == [[0,1],[1,0]]

    # Symbolic endpoint pairing.  A position is alpha*d+c; all basis
    # supports have alpha 0 or 4.  Every contributing reduced degree loses
    # d identically, so this is the all-d statement behind the finite audit.
    d = sy.symbols("d", integer=True)
    def u_at(alpha, c, a):
        if alpha == 0:
            j = c
            if j == 1:
                return 4*d+3
            s, r = divmod(j, 4)
            return row_generic(3,d,s,r,a)
        assert alpha == 4
        if c == -1:
            return row_generic(3,d,d-1,3,a)
        return 8*d*d+7*d+ROW_TAIL[3][c][a]
    def v_at(alpha, c, k):
        if alpha == 0:
            assert c == 3
            return column_generic(3,d,0,3,k)
        assert alpha == 4
        if c == -1:
            return column_generic(3,d,d-1,3,k)
        return sy.Integer(COLUMN_TAIL[3][c][k])
    left_supports = [
        [(0,j,a) for j,a in ((0,0),(0,1),(0,2),(1,0),(1,1),(1,2),
                              (2,0),(2,1),(3,0),(3,2),(6,1))],
        [(4,c,a) for c in (-1,0,1,2) for a in (1,2)],
    ]
    right_supports = [
        [(0,3,0),(0,3,2)],
        [(4,-1,1),(4,-1,2),(4,2,2)],
    ]
    symbolic_matrix = []
    for left_support in left_supports:
        symbolic_row = []
        for right_support in right_supports:
            parity = 0
            for aj,cj,a in left_support:
                j = aj*d+cj
                for am,cm,k in right_support:
                    m = am*d+cm
                    if not (bit(cm % 4,a) & bit(cj % 4,k)):
                        continue
                    degree = sy.expand(j*m-u_at(aj,cj,a)-v_at(am,cm,k))
                    if degree.free_symbols:
                        qpoly = sy.Poly(sy.expand(degree.subs(d, sy.Symbol("q")+4)), sy.Symbol("q"))
                        assert all(int(coefficient) >= 0 for coefficient in qpoly.all_coeffs())
                        assert int(qpoly.eval(0)) >= 2
                    else:
                        parity ^= int(degree == 1)
            symbolic_row.append(parity)
        symbolic_matrix.append(symbolic_row)
    assert symbolic_matrix == [[0,1],[1,0]]


def check_objectives() -> None:
    # Each sum is a degree-at-most-four polynomial in d.  Five points prove
    # the identity; extra points guard the implementation.
    for rho in (0,1,3):
        for d in range(4, 12):
            n = 4*d+rho
            mu = n*(n-1)*(n-2)//2+n+7
            assert objective(rho,d) == mu-(2 if rho == 3 else 0)


def check_small_orders() -> None:
    spec = importlib.util.spec_from_file_location("a2_expanded_small", EXPANDED_FILE)
    expanded = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(expanded)
    for n in range(7, 16):
        mu = n*(n-1)*(n-2)//2+n+7
        precision = mu+1
        columns = [(m,k) for m in range(n) for k in range(3)]
        matrix = expanded.hasse_matrix(range(n), columns, precision)
        assert expanded.determinant_order(matrix, precision) == mu
    reduction_spec = importlib.util.spec_from_file_location("a2_binary_reduction_small", REDUCTION_FILE)
    reduction = importlib.util.module_from_spec(reduction_spec)
    assert reduction_spec.loader is not None
    reduction_spec.loader.exec_module(reduction)
    reduction.check_exact_normalization()
    reduction.check_binary_orders()
    reduction.check_n5_kernel_and_second_page()


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "rho=0 binary leading coefficient for every d>=4               1",
        "rho=1 binary leading coefficient for every d>=4               1",
        "rho=3 first Bockstein for every d>=4               ANTI_IDENTITY_2",
        "rho=3 binary leading coefficient for every d>=4               1",
        "BinaryDoubleHasseStrictness              PROVED for n=3,4 and every n>=6",
        "TwoPrimaryPrimitiveContent                        PROVED for every n>=3",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_symbolic_dual_feasibility()
    check_objectives()
    check_primal_rewrites()
    check_finite_state_rank_recurrence()
    check_rho3_first_bockstein()
    check_small_orders()
    check_report()
    print({
        "residues": (0,1,3),
        "range": "ALL d>=4",
        "constant_layer_nullities": {0:0,1:0,3:2},
        "rho3_first_bockstein": "ANTI_IDENTITY_2",
        "leading_coefficients": {0:1,1:1,3:1},
        "all_n_from": 7,
        "rational_binary_equality": "ALL n>=7",
        "binary_strictness": "n=3,4 and n>=6; n=5 singular",
        "two_primary_primitive_content": "ALL n>=3",
        "A2_BINARY_REMAINING_RESIDUES_ALLD": "PASS",
    })


if __name__ == "__main__":
    main()
