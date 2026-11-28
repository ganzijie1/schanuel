"""Low-memory local Smith valuations over Z_p for the T3 linearization.

At each level, unit row/column pivots split off the valuation-zero invariant
factors.  The remaining block is divisible by p and is divided by p.  This
recovers the p-adic invariant-factor histogram without global integer SNF.
"""

from math import factorial

from t3_primitive_selector_index import linearized


def local_exponents(M, p, rank, precision=32):
    modulus = p**precision
    a = [[int(M[i, j]) % modulus for j in range(M.ncols())] for i in range(M.nrows())]
    level = 0
    exponents = []

    while len(exponents) < rank:
        nr = len(a)
        nc = len(a[0]) if nr else 0
        pivot_count = 0
        lim = min(nr, nc)

        while pivot_count < lim:
            pos = None
            for i in range(pivot_count, nr):
                for j in range(pivot_count, nc):
                    if a[i][j] % p:
                        pos = (i, j)
                        break
                if pos is not None:
                    break
            if pos is None:
                break

            i0, j0 = pos
            a[pivot_count], a[i0] = a[i0], a[pivot_count]
            for row in a:
                row[pivot_count], row[j0] = row[j0], row[pivot_count]

            inv = pow(a[pivot_count][pivot_count], -1, modulus)
            a[pivot_count] = [(x * inv) % modulus for x in a[pivot_count]]

            # Clear the pivot column by row operations.
            prow = a[pivot_count]
            for i in range(nr):
                if i == pivot_count:
                    continue
                c = a[i][pivot_count]
                if c:
                    a[i] = [(x - c * y) % modulus for x, y in zip(a[i], prow)]

            # Clear the pivot row by column operations.  After column clearing,
            # earlier identity pivots remain fixed because their entries in the
            # current pivot row are zero.
            for j in range(nc):
                if j == pivot_count:
                    continue
                c = a[pivot_count][j]
                if c:
                    for i in range(nr):
                        a[i][j] = (a[i][j] - c * a[i][pivot_count]) % modulus

            pivot_count += 1

        exponents.extend([level] * pivot_count)
        if len(exponents) >= rank:
            break

        a = [
            [a[i][j] // p for j in range(pivot_count, nc)]
            for i in range(pivot_count, nr)
        ]
        modulus //= p
        level += 1
        if modulus == 1 or not a or not a[0]:
            raise RuntimeError("insufficient precision or incorrect rational rank")
        if any(x % p for row in a for x in row):
            continue
        # The next loop is allowed to have no unit pivots; retain empty levels.

    return exponents[:rank]


def expected_full_rank(A, B, q):
    return (B + 1) * ((A + 1) * (q + 1) + A * (A + 1) // 2)


def selected_valuation(A, B, L, K, q, target, p, precision=32):
    full, rest = linearized(A, B, L, K, q, target)
    # The Ferrers count is only an upper bound in anisotropic windows.  For
    # example (A,B,L,K,q)=(4,1,4,12,2) has ranks 48/47 rather than 50/49,
    # although the selected row is still independent.  Using the expected
    # rank here made the local algorithm run past the nonzero Smith factors.
    rf = full.rank()
    erank = rest.rank()
    if rf != erank + 1:
        raise ValueError(
            f"target row is not selected: full/rest ranks are {rf}/{erank}"
        )
    ef = local_exponents(full, p, rf, precision)
    er = local_exponents(rest, p, erank, precision)
    return sum(ef) - sum(er), ef, er


if __name__ == "__main__":
    A, B = 2, 2
    for K in range(3, 7):
        vals = {}
        for p in (2, 3):
            vals[p] = selected_valuation(A, B, 6, K, 1, (2, 2), p)[0]
        print(dict(A=A, B=B, K=K, valuations=vals))
